# North-ML1/starlight-small-1

## Resumen

Starlight Small 1 es un modelo de generacion de texto desarrollado por North-ML1, un proyecto que publica pesos abiertos bajo el lema "open weights, honest numbers". Se trata de un fine-tune del modelo base Qwen/Qwen3.5-0.8B (752.393.024 parametros totales segun los safetensors), orientado a generacion conversacional y a tareas de agente. Su principal innovacion es la incorporacion de un registro de memoria de agente causal ("causal agent-memory register") despues de cada capa de atencion completa, una modificacion arquitectonica que se suma al backbone transformer original.

La particularidad tecnica mas destacable es que la proyeccion de salida del registro arranca a cero, de modo que en el paso 0 el modelo es funcionalmente identico al Qwen base. Esto sugiere un entrenamiento incremental que preserva el comportamiento del modelo original mientras anade capacidad de memoria persistente entre pasos de generacion. El modelo se distribuye con licencia Apache 2.0 y soporta unicamente ingles.

Con solo 31 descargas y ningun "like" en el momento de la consulta, es un modelo de investigacion de nicho, no un modelo de produccion consolidado. Su relevancia esta en la propuesta arquitectonica (memoria de agente integrada en el backbone) mas que en sus cifras de rendimiento, que son modestas y coherentes con un modelo de menos de mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con registro de memoria de agente causal tras cada capa de atencion completa |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone) + agent_register.pt (registro, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 752 millones de parametros. Sobre ese backbone, North-ML1 inserta un registro de memoria de agente causal despues de cada capa de atencion completa. La proyeccion de salida de dicho registro se inicializa a cero, lo que garantiza que en el paso 0 la salida sea identica a la del modelo Qwen original; a partir de ahi, el registro puede aprender a acumular y reutilizar informacion entre pasos de generacion, algo potencialmente util para razonamiento multi-paso y flujos de agente.

El autor no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta la longitud de contexto nativa. La distribucion es en dos piezas: `model.safetensors` contiene solo el backbone Qwen sin el registro, y `agent_register.pt` debe cargarse con `starlight_arch.py` y engancharse a las capas de atencion completa antes de la generacion. Es decir, el modelo no funciona como un checkpoint unico autocontenido: requiere codigo y pesos auxiliares.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y respuesta a preguntas (evaluado en MMLU y ARC-Challenge).
- Razonamiento aritmetico de varios pasos (evaluado en GSM8K).
- Memoria de agente entre pasos mediante el registro causal, orientada a flujos multi-paso.
- Capacidad multilingue: limitada al ingles segun la model card.
- Tool calling / function calling: no documentado.
- Vision, audio o modo thinking: no documentado.

## Casos de uso

- Experimentacion en investigacion sobre memoria de agente: el registro causal permite estudiar como un modelo pequeno acumula estado entre pasos de generacion sin cambiar el backbone; adecuado para laboratorios que comparan arquitecturas de memoria.
- Prototipado de agentes conversacionales de bajo coste: con menos de mil millones de parametros, cabe en hardware modesto y sirve para validar pipelines de agente antes de escalar a modelos mayores.
- Generacion de texto en ingles para tareas de resumen o respuesta: el modelo produce texto coherente dentro de las limitaciones de su tamano, util en entornos de demo.
- Evaluacion comparativa de fine-tunes sobre Qwen3.5-0.8B: sirve como referencia para medir el efecto de anadir el registro frente al backbone puro.
- Educacion y docencia: su arquitectura documentada y su inicializacion a cero lo hacen un caso didactico de modificacion incremental de un transformer.
- Razonamiento aritmetico asistido en entornos de prueba: con un 32,8% en GSM8K, puede emplearse en tareas de matematicas simples siempre que se validen las salidas.

## Benchmarks y rendimiento

| Benchmark | Puntuacion | Aciertos | Protocolo |
|---|---|---|---|
| MMLU (5-shot) | 45,5% | 6385/14042 | next-token letter, test split |
| ARC-Challenge (25-shot) | 43,4% | 509/1172 | next-token letter, test split |
| HellaSwag (0-shot) | 46,9% | 4709/10042 | ending normalizado por longitud, validation split |
| GSM8K (5-shot) | 32,8% | 433/1319 | generacion greedy, hasta 192 tokens nuevos, test split |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,5 GB solo para pesos (coherente con el tamano del repo de 1,5 GB); en FP32, unos 3 GB.
- VRAM adicional para el registro: no cuantificada por el autor; el fichero `agent_register.pt` anade una carga no especificada.
- Cabe en GPUs de consumo: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090) deberia poder ejecutar el backbone en FP16.
- GPUs profesionales: A100, H100 y similares no son necesarias para este tamano; su uso solo tendria sentido para entrenamiento o evaluacion por lotes.
- Opciones de despliegue: el autor no documenta integracion con vLLM, llama.cpp, Ollama o TGI. El registro requiere cargar `starlight_arch.py` y engancharlo manualmente, lo que complica el uso con runtimes estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Starlight Small 1 | 752 M | no disponible | Apache 2.0 | Fine-tune de Qwen3.5-0.8B con registro de memoria de agente |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | segun Qwen | Modelo base; Starlight iguala su salida en el paso 0 |
| Otros fine-tunes de Qwen3.5-0.8B | ~0,8 B | no disponible | variable | No se dispone de datos comparativos publicados |

No se dispone de comparativas de rendimiento publicadas frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: MMLU 45,5%, ARC-Challenge 43,4%, HellaSwag 46,9% y GSM8K 32,8% son cifras bajas para uso en produccion sin validacion humana.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: inherente a modelos de este tamano; el autor no documenta mitigaciones.
- Sesgos: no documentados por el autor; al derivar de Qwen3.5-0.8B hereda los sesgos del dataset original, no especificado.
- Distribucion en dos piezas: `model.safetensors` no incluye el registro; sin `starlight_arch.py` y `agent_register.pt` el modelo es solo el backbone Qwen.
- Contexto no documentado: se desconoce la ventana maxima, lo que impide planificar cargas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo de nicho con 31 descargas y sin "likes": baja validacion comunitaria; conviene tratarlo como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/North-ML1/starlight-small-1
- Perfil del autor: https://huggingface.co/North-ML1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
