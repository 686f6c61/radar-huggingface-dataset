# superMohammad/Moh-llm-101m-rl-W8A16-AutoRound

## Resumen

Moh-llm-101m-rl-W8A16-AutoRound es la version cuantizada a 8 bits del modelo de lenguaje Moh-llm-101m-rl, desarrollado por Mohammad Almalke (superMohammad) como proyecto de clase. Se trata de un modelo transformer de arquitectura Qwen3 con 44,8 millones de parametros reales en pesos (etiquetado comercialmente como "101m" por su fase de preentrenamiento), especializado en conversacion bilingue arabe-ingles. La cuantizacion se ha realizado con AutoRound de Intel, aprendiendo el redondeo de cada peso con 256 conversaciones propias de calibracion, manteniendo embeddings y `lm_head` en precision completa.

El modelo resuelve el problema de desplegar un LLM conversacional de muy bajo coste en GPU consumer: reduce el tamano en disco de 403 MB (fp32) a 128 MB (W8A16) sin perdida medible de calidad segun el autor (answer loss identico en arabe e ingles sobre 200 conversaciones de evaluacion). Es relevante por su enfoque de ciclo completo —preentrenamiento con MaxText, SFT, RL con GRPO mediante NeMo Gym/NeMo RL y cuantizacion AutoRound— documentado de forma transparente en una familia de modelos publica.

Sus dimensiones son deliberadamente minimas: 101M parametros implican texto corto fluido pero conocimiento factual y razonamiento debiles, con tendencia a la fabulacion. No dispone de ajuste de seguridad ni de datos de contexto largo publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 44.798.208 (pesos reales en safetensors; etiqueta comercial "101m") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (8 bits en pesos, 16 bits en activaciones), group size 128; embeddings y lm_head en precision completa; existe variante W4A16 y ONNX fp32/q8 |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variante ONNX disponible en otro repo |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3, un transformer decoder-only convencional. La familia se entreno en cuatro fases: preentrenamiento con 2.000 millones de tokens usando MaxText, ajuste supervisado (SFT) para conversacion, aprendizaje por refuerzo con GRPO y recompensa basada en verificador mediante NeMo Gym y NeMo RL, y finalmente cuantizacion. Los datos de SFT incluyen AdaMLLab/SmolKalam-Arabic-Conversational-SFT, HuggingFaceTB/smoltalk, open-r1/OpenR1-Math-220k y arbml/CIDAR (este ultimo orientado a matematicas en arabe). El preentrenamiento empleo AraMix (licencia personalizada), Wikipedia (CC BY-SA) y FineWeb (ODC-By).

La innovacion tecnica principal de esta ficha es la cuantizacion AutoRound: en lugar de redondeo uniforme, se aprende el valor de redondeo de cada peso minimizando el error de reconstruccion de capas, con 256 conversaciones bilingues como conjunto de calibracion. El resultado conserva exactamente la answer loss del modelo fp32 (1,871 en arabe y 1,303 en ingles sobre 200 conversaciones), lo que sugiere que la perdida de calidad es despreciable a 8 bits. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en arabe e ingles.
- Respuestas cortas y fluidas sobre temas cotidianos y preguntas sencillas.
- Razonamiento matematico basico, reforzado por el entrenamiento con OpenR1-Math-220k y CIDAR.
- Plantilla de chat compatible con `apply_chat_template` de transformers.
- Soporte de `text-generation-inference` y endpoints compatibles segun los tags del repo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de pensamiento explicito.
- Capacidad multilingue limitada a arabe e ingles.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en arabe: el modelo cabe en 128 MB y permite iterar en local sobre plantillas de chat sin coste de API, adecuado para validar flujos de producto antes de escalar a modelos mayores.
- Educacion y demos de ciclo completo de LLM: sirve para ilustrar en clase o talleres las fases de preentrenamiento, SFT, RL con GRPO y cuantizacion AutoRound con un modelo que entrena en una sola RTX 3090.
- Despliegue en entornos con recursos minimos: aplicaciones de chat embebidas o edge con GPU de gama baja, donde 128 MB de pesos y requisitos CUDA modestos son determinantes.
- Generacion de respuestas cortas en ingles para formularios o FAQs: con prompts acotados y temperatura baja, puede producir respuestas breves de plantilla sin necesidad de infraestructura dedicada.
- Investigacion sobre cuantizacion: la comparacion fp32 frente a W8A16 con answer loss identico lo convierte en un caso de estudio reproducible para evaluar AutoRound en modelos por debajo de 100M.
- Filtrado o etiquetado ligero de texto bilingue: tareas de clasificacion por generacion (por ejemplo, reformular o resumir frases cortas) donde la latencia y el coste importan mas que la precision factual.
- Experimentacion con ONNX y navegador: la variante ONNX q8 del mismo modelo permite probar inferencia en cliente web con Transformers.js.

## Benchmarks y rendimiento

El autor solo publica metricas de perdida de respuesta (answer loss) sobre 200 conversaciones de evaluacion por idioma, comparando fp32 con W8A16:

| Metrica | fp32 | W8A16 |
|---|---|---|
| Tamano en disco | 403 MB | 128 MB |
| Answer loss, arabe (200 chats) | 1,871 | 1,871 |
| Answer loss, ingles (200 chats) | 1,303 | 1,303 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en W8A16 (128 MB de pesos mas overhead de activaciones y cache KV); la model card exige GPU CUDA.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor entreno la familia en una RTX 3090, por lo que una RTX 3060 o superior es mas que suficiente para inferencia.
- Cabe holgadamente en GPU consumer, incluidas GTX 16xx y RTX 20xx/30xx/40xx con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con `device_map="cuda"` y `pip install auto-round` (requisito indicado por el autor); compatible con text-generation-inference y endpoints compatibles segun tags; variante ONNX para Transformers.js en navegador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moh-llm-101m-rl-W8A16-AutoRound | 44,8M (etiqueta 101M) | no disponible | ar, en | Apache 2.0 | Hugging Face |
| Qwen3 small (familia base) | no disponible en la informacion | no disponible | multilingue | no disponible | Hugging Face |
| SmolLM2 (HuggingFaceTB) | no disponible en la informacion | no disponible | en (principalmente) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria y licencia. No hay benchmarks publicados que permitan situar a Moh-llm frente a alternativas de tamano similar.

## Limitaciones y advertencias

- Con 101M parametros (44,8M reales en pesos) el modelo produce texto corto fluido pero tiene conocimiento factual y razonamiento debiles; el propio autor advierte que inventa hechos y no debe usarse para consejos o datos verificables.
- Entrenado como proyecto de clase en una sola RTX 3090, sin ajuste de seguridad; puede generar contenido inapropiado o sesgado.
- Idiomas limitados a arabe e ingles; no se garantiza calidad fuera de estos.
- Longitud de contexto no documentada; no apto para tareas que requieran ventanas largas.
- Sin soporte documentado de tool calling ni agentes; no recomendado para pipelines que dependan de function calling.
- Licencia Apache 2.0 para los pesos, pero los datos de entrenamiento tienen licencias propias (AraMix con licencia personalizada, Wikipedia CC BY-SA, FineWeb ODC-By); conviene revisar su compatibilidad para uso comercial.
- Requiere GPU CUDA y el paquete auto-round para cargar los pesos cuantizados; no funciona en CPU sin la variante ONNX.
- No hay benchmarks estandar publicados, por lo que la evaluacion de calidad se limita a la answer loss reportada por el autor.
- Riesgo de alucinacion elevado en preguntas factuales; usar con validacion externa en cualquier escenario de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W8A16-AutoRound
- Modelo base: https://huggingface.co/superMohammad/Moh-llm-101m-rl
- Variante W4A16: https://huggingface.co/superMohammad/Moh-llm-101m-rl-W4A16-AutoRound
- Variante ONNX: https://huggingface.co/superMohammad/Moh-llm-101m-rl-ONNX
- Modelo base de preentrenamiento: https://huggingface.co/superMohammad/Moh-llm-101m-base
- Modelo SFT: https://huggingface.co/superMohammad/Moh-llm-101m-sft
- AutoRound (Intel): https://github.com/intel/auto-round
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
