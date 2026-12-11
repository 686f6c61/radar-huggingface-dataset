# Shifusen/Qwen4-35B-A3B-Uncensored-RP

## Resumen

Qwen4-35B-A3B-Uncensored-RP es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario Shifusen sobre la base intermedia OpenUncensored/Qwen4-35B-A3B-Uncensored. Se trata de un transformer de tipo mixture-of-experts (MoE) con 56.823 millones de parametros totales segun los pesos safetensors del repositorio, 35B nominales en la nomenclatura del modelo y aproximadamente 3B parametros activos por token, con una ventana de contexto de hasta 1 millon de tokens y capacidad de entrada de imagen (vision-language).

El modelo hereda la eliminacion de rechazos ("abliteration") del modelo base OpenUncensored mediante ablacion direccional, y anade un ajuste fino orientado a roleplay con LoRA fusionado, segun las etiquetas del repositorio. La relevancia actual reside en que combina tres caracteristicas poco frecuentes en un solo checkpoint abierto: contexto de 1M tokens, capacidades multimodales y un comportamiento sin censura, con licencia Apache 2.0.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, es de diciembre de 2026 y pesa 113,7 GB. La model card disponible corresponde integramente al modelo base OpenUncensored; no hay documentacion especifica del ajuste RP de Shifusen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas DeltaNet y atencion dispersa, gated residual de 4 flujos, torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B (nomenclatura A3B) |
| Longitud de contexto | 1.000.000 tokens (contexto completo segun la model card del base) |
| Tipos de cuantizacion | BF16 en el repo; compatible con cuantizacion a 4 bits segun la model card (no medida tras la edicion) |
| Idiomas soportados | ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida: 40 capas con ramas DeltaNet (atencion lineal) y atencion dispersa, 256 expertos enrutados mas un experto compartido, y un sistema de residual gated con 4 flujos de anchura 2.048 cada uno. Incorpora una torre de vision para entrada image-text-to-text y una cabeza MTP que habilita decodificacion especulativa. El contexto alcanza 1M tokens.

El proceso de "abliteration" documentado en la model card del base opera sobre los escritores residuales de las capas 8 a 33: se calculan direcciones de rechazo (rank-2, una por modo de razonamiento) a partir de 128 prompts daninos y 128 inofensivos, y se aplica `W' = W - 1.5 B B^T W` en float32 antes de redondear a BF16. Se modifican 78 tensores (proyecciones de salida de atencion y DeltaNet, down_proj del experto compartido y down_proj de los 256 expertos enrutados); el resto de tensores es byte-identico al original. El ajuste RP adicional de Shifusen se realizo mediante LoRA fusionado, aunque no se documentan en la informacion disponible el dataset, el numero de pasos ni los hiperparametros de ese entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activable o desactivable por peticion mediante `reasoning_effort`.
- Procesamiento de imagenes (pipeline image-text-to-text) gracias a la torre de vision del modelo base.
- Tool calling y function calling, soportados por el modelo base y expuestos en la API de OpenUncensored.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento `qwen4` en vLLM.
- Contexto largo de hasta 1M tokens para documentos extensos o conversaciones prolongadas.
- Roleplay y conversacion sin censura como objetivo declarado del ajuste.
- Multilingue limitado: solo se declara ingles.
- Decodificacion especulativa mediante la cabeza MTP (no medida tras la edicion).

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste RP y la eliminacion de rechazos permiten conversaciones de ficcion con contenido adulto o sensible que el modelo original rechazaria; el contexto de 1M tokens mantiene coherencia en sesiones muy largas.
- Generacion creativa sin restricciones: escritura de guiones, dialogos o relatos con tematicas controvertidas donde el modelo base declinaria la peticion.
- Analisis de documentos largos con imagenes: combinacion de vision y contexto de 1M tokens para procesar informes escaneados, graficos y texto en una sola pasada.
- Asistente conversacional autoalojado: despliegue con vLLM y la API compatible con OpenAI para integrarlo en aplicaciones existentes sin dependencia de servicios externos.
- Investigacion sobre alineacion y rechazo: el archivo `edit.safetensors` del modelo base permite reaplicar o estudiar la direccion de rechazo, util para experimentos de interpretabilidad.
- Prototipado de agentes con tool calling: integracion en pipelines que requieran llamadas a funciones y razonamiento multi-paso con contexto amplio.
- Fine-tuning posterior: al ser Apache 2.0 y safetensors, sirve como punto de partida para ajustes especializados en dominios donde la censura del modelo original es un obstaculo.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo base OpenUncensored frente a Qwen4-35B-A3B original, no al ajuste RP de Shifusen. Se midieron con vLLM sobre los pesos exactos, con dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Modelo base sin censura |
|---|---|---|
| Rechazos, thinking off (100 prompts) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on | 1 / 72 | 66 / 72 |
| MMLU (300 preguntas, greedy) | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 7 / 100 | 8 / 100 |

No se han publicado resultados de benchmarks especificos del ajuste RP de Shifusen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB de pesos, mas cache KV; se recomienda un acelerador con 140-160 GB o mas (B200, H200, MI300X) para contexto moderado.
- GPU recomendadas: una B200 es la configuracion documentada por el autor del base con vLLM y `--max-model-len 32768`; H100 de 80 GB no cabe en BF16 sin paralelismo de tensor.
- Cuantizacion a 4 bits: reduce los pesos a unos 30-35 GB, lo que permite ejecucion en una RTX 4090 (24 GB) solo con cuantizacion agresiva y contexto reducido, o en A100 de 40/80 GB con margen; la model card advierte que cuantizar los expertos puede debilitar la edicion de rechazo y no se ha medido.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa via MTP funciona pero no se ha medido la tasa de aceptacion sobre los pesos editados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Shifusen/Qwen4-35B-A3B-Uncensored-RP | 56,8B totales, ~3B activos | 1M | Si | Apache 2.0 | Ajuste RP sobre base sin censura; sin benchmarks propios |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8B totales, ~3B activos | 1M | Si | Apache 2.0 | Modelo base; 2/100 rechazos, MMLU 71,3 % |
| Qwen/Qwen4-35B-A3B | 56,8B totales, ~3B activos | 1M | Si | Apache 2.0 | Original con alineacion; 97/100 rechazos, MMLU 70,0 % |

No se dispone de datos de otros modelos sin censura comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste RP no esta documentado: se desconoce el dataset, el volumen de entrenamiento y si degrada capacidades del base.
- La eliminacion de rechazos no es total: el base aun declina algunas peticiones y en ocasiones sustituye la tarea por una version mas segura.
- La cuantizacion a 4 bits puede debilitar la edicion de rechazo al afectar a los expertos enrutados; no se ha medido el efecto.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion: el base contesta 8/100 preguntas sin respuesta de SQuAD 2.0 que deberia rechazar, ligeramente peor que el original (7/100).
- El contexto de 1M tokens implica coste de memoria KV elevado y posible perdida de atencion en el centro de ventanas muy largas (no medido).
- Uso comercial permitido por Apache 2.0, pero el contenido generado sin filtros traslada al desplegador la responsabilidad legal y de moderacion.
- Repositorio sin descargas ni validacion de la comunidad; la model card no describe el ajuste RP, por lo que la calidad real del mismo no esta contrastada.
- La MTP head no se edito; la decodificacion especulativa funciona pero su tasa de aceptacion sobre los pesos editados no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API compatible con OpenAI: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
