# TidasSilva/SIGHA_GPT1.5_STORY

## Resumen

SIGHA GPT1.5 STORY es un modelo de generacion de texto derivado de dphn/Dolphin3.0-Llama3.1-8B, publicado por el usuario TidasSilva en Hugging Face. Se trata de un ajuste fino mediante LoRA/QLoRA con Unsloth orientado especificamente a escritura creativa y ficcion, cuyos pesos han sido fusionados (merged) en precision de 16 bits para producir un repositorio autonomo que puede cargarse directamente con `from_pretrained()` sin necesidad de aplicar adaptadores.

El modelo conserva la arquitectura Llama 3.1 de 8B parametros (8.030.277.632 parametros segun los safetensors) y hereda las capacidades conversacionales del Dolphin 3.0 original, sobre el que se ha realizado un SFT adicional con corpus de ficcion (VellumK2T Fiction SFT, Novelist CoT Writing y un corpus de ficcion para adultos). El entrenamiento utilizo una longitud de secuencia de 8.192 tokens y se estructuro en dos etapas con un total de 236 pasos de optimizador.

Su relevancia es acotada: es un modelo de nicho, con 46 descargas y 1 like en el momento de la consulta, pensado para experimentacion en generacion narrativa y no para despliegues de produccion generalistas. La validacion reportada por el autor es minima (una perdida de validacion de 2,325803 frente a una linea base de 2,331790 y una prueba sintetica de recall de contexto largo con 3/3 aciertos), por lo que no debe interpretarse como una evaluacion de calidad o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B) |
| Parametros totales | 8.030.277.632 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con secuencias de 8.192 tokens; contexto nativo de Llama 3.1: 128K, no confirmado para este ajuste) |
| Tipos de cuantizacion | 16-bit (fp16/bf16) en el repositorio; 4-bit via bitsandbytes (`load_in_4bit=True`) segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (transformers); adaptador LoRA original preservado en `adapters/stage2/` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.1, con 8B parametros, tomado como base de dphn/Dolphin3.0-Llama3.1-8B. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA/QLoRA usando Unsloth. El entrenamiento se realizo en dos etapas: una inicial de 180 pasos de optimizador y una segunda de 56 pasos, con longitud de secuencia de 8.192 tokens. Los pesos resultantes se fusionaron en 16 bits, de modo que el repositorio contiene el modelo completo y no solo un adaptador.

Las fuentes de datos citadas son VellumK2T Fiction SFT, Novelist CoT Writing y un corpus de ficcion para adultos. La perdida de validacion de la etapa 2 fue 2,325803 frente a una linea base de 2,331790, una mejora marginal. El autor reporta ademas una prueba sintetica de recall de contexto largo de 8K en la que el modelo respondio correctamente 3 de 3 preguntas sobre frases plantadas. No se documentan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal; no hay informacion sobre el volumen total de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto narrativo y escritura creativa, con enfasis en ficcion y ficcion para adultos.
- Generacion conversacional multi-turno, heredada de la base Dolphin 3.0.
- Razonamiento en cadena de pensamiento orientado a escritura (Novelist CoT Writing en el dataset).
- Recall de contexto largo: el autor reporta 3/3 aciertos en una prueba sintetica con contexto de 8K.
- Capacidades generales de Llama 3.1 8B (codigo, matematicas, instrucciones) potencialmente conservadas, aunque no evaluadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Vision o audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Generacion de ficcion por capitulos: el modelo puede producir narrativa extensa en castellano o ingles manteniendo coherencia dentro de ventanas de 8K tokens, gracias al entrenamiento con secuencias de esa longitud y al corpus de ficcion.
- Asistencia a escritores en borradores: generacion de escenas, dialogos y descripciones a partir de un brief, aprovechando el SFT sobre Novelist CoT Writing para estructurar el razonamiento narrativo.
- Continuacion de manuscritos con recall de contexto: util para mantener personajes, tramas y frases plantadas a lo largo de pasajes largos, segun la prueba sintetica de 8K reportada por el autor.
- Prototipado de chatbots de rol o narrativa interactiva: la base Dolphin 3.0 aporta comportamiento conversacional y el ajuste refuerza el registro creativo.
- Experimentacion en investigacion sobre ajuste fino: el repositorio conserva el adaptador LoRA en `adapters/stage2/`, lo que permite reproducir o analizar la fusion de pesos.
- Generacion de contenido editorial de nicho: ficcion para adultos y generos especificos, con la advertencia de revisar los terminos de uso aceptable de la licencia Llama 3.1.
- Evaluacion comparativa de tecnicas de merge: util como caso de estudio de fusion de LoRA en 16 bits con Unsloth frente a alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos reportados por el autor son:

| Metrica | Valor |
|---|---|
| Perdida de validacion etapa 2 | 2,325803 |
| Perdida de validacion linea base | 2,331790 |
| Prueba sintetica de recall 8K | 3/3 aciertos |

## Requisitos de hardware

- VRAM para inferencia en 16 bits: aproximadamente 16 GB solo para pesos, mas memoria adicional para el contexto y el estado de inferencia.
- VRAM en 4 bits: aproximadamente 5-6 GB para pesos, mas overhead de bitsandbytes y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S para 16 bits con contexto largo; RTX 4090 (24 GB) suficiente para 16 bits con contexto moderado.
- GPU consumer: cabe en RTX 3090/4090 en 16 bits; en tarjetas de 15 GB como la T4 el autor recomienda 4-bit o CPU offload.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag `text-generation-inference`), vLLM y llama.cpp/Ollama no estan documentados pero son compatibles con el formato Llama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| SIGHA GPT1.5 STORY | 8,03B | 8K entrenamiento (nativo Llama 3.1: 128K) | Ficcion creativa (SFT + merge) | Llama 3.1 Community |
| dphn/Dolphin3.0-Llama3.1-8B | 8B | 128K | Conversacional generalista | Llama 3.1 Community |
| Meta-Llama-3.1-8B-Instruct | 8B | 128K | Instrucciones generales | Llama 3.1 Community |

La comparativa con alternativas especializadas en ficcion no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Dolphin 3.0 y de un corpus de ficcion para adultos, puede reproducir sesgos y estereotipos presentes en esos datos.
- Riesgo de alucinacion: elevado en tareas factuales, ya que el ajuste esta orientado a ficcion y no se han realizado evaluaciones de veracidad.
- Limitaciones de contexto: el entrenamiento uso 8.192 tokens; el rendimiento mas alla de esa ventana no esta validado, aunque la arquitectura base soporte 128K.
- Idiomas: no se especifican; el soporte multilingue no esta garantizado ni evaluado.
- Restricciones de licencia: Llama 3.1 Community License, con terminos de uso aceptable que deben revisarse antes de cualquier despliegue comercial; es obligatorio acreditar al modelo Dolphin original y a sus autores.
- Validacion insuficiente: la unica evaluacion reportada es una perdida de validacion marginal y una prueba sintetica de 3 preguntas, insuficiente para garantizar calidad o seguridad en produccion.
- Contenido para adultos: el corpus de entrenamiento incluye ficcion madura; deben aplicarse filtros y politicas de moderacion en despliegues publicos.
- Madurez del proyecto: 46 descargas y 1 like, sin comunidad ni mantenimiento documentado; no recomendable como dependencia critica de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TidasSilva/SIGHA_GPT1.5_STORY
- Modelo base Dolphin 3.0 Llama 3.1 8B: https://huggingface.co/dphn/Dolphin3.0-Llama3.1-8B
- Licencia Llama 3.1 Community: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Unsloth (framework de ajuste fino): https://github.com/unslothai/unsloth
