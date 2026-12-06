# netprojects/Qwen3.8-27B-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen3.8-27B de Alibaba Cloud, publicada por NetProjects (Paris Michalas) para su ejecucion en Apple Silicon mediante MLX. El modelo base es un transformer multimodal de tipo image-text-to-text de aproximadamente 28.200 millones de parametros, con una ventana de contexto de 262.144 tokens y una cabeza de prediccion multi-token (MTP) propia. La cuantizacion emplea la tecnica propietaria LayerFit, que asigna precision por capa en lugar de aplicar un unico numero de bits uniforme.

El problema que resuelve es el de ejecutar un modelo de 28B con vision y contexto largo en Macs de 32 GB de memoria unificada: el build ocupa 16,5 GB en disco y mantiene la torre de vision en bf16, mientras que los pesos de lenguaje se cuantizan a 4 bits con presupuesto de tamano fijo. Segun el autor, LayerFit mejora la fidelidad frente a la cuantizacion uniforme de 4 bits (94,0 % de acuerdo top-1 con bf16 frente a 92,7 %, y un 38 % menos de error KL) manteniendo el mismo tamano.

Es relevante ahora porque demuestra que la cuantizacion no uniforme por capa permite conservar capacidades delicadas (tool calling, matematicas, vision) en hardware de consumo, algo que la cuantizacion uniforme agresiva suele degradar. La licencia es Apache-2.0, heredada del modelo base, y los pesos se distribuyen en formato MLX safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion lineal; cabezas MTP incluidas |
| Parametros totales | 28.206.101.232 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | 4 bits con precision mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal que combina bloques de atencion estandar con bloques de atencion lineal, segun la model card del build cuantizado ("every layer's MLP, attention and linear-attention blocks"). Incluye una torre de vision para entrada de imagenes y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como borrador. El contexto alcanza los 262.144 tokens.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base; esos datos corresponden a la model card original de Qwen, no incluida aqui. La innovacion destacable de este build es LayerFit: un procedimiento que mide la sensibilidad de cada capa (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a la cuantizacion agresiva y distribuye un presupuesto fijo de bits donde mas contribuye a la fidelidad. El resultado es un modelo del mismo tamano que una cuantizacion uniforme de 4 bits pero con mayor acuerdo con la version bf16.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada de imagenes (image-text-to-text): descripcion, analisis y preguntas sobre imagenes.
- Razonamiento matematico (evaluado con GSM8K en la model card).
- Generacion de codigo.
- Tool calling / function calling (validado en la model card: 3/3 en coding de tool calls).
- Modo "thinking" (razonamiento extendido), segun las pruebas del autor (2/2 con etiquetas think).
- Decodificacion acelerada mediante la cabeza MTP integrada.
- Contexto largo de hasta 262K tokens.
- Capacidades multilingues: no se detallan los idiomas concretos en la informacion disponible.

## Casos de uso

- Asistente local con vision en Mac: analizar capturas de pantalla, fotos o diagramas y responder preguntas sobre ellos gracias a la torre de vision en bf16 y al pipeline image-text-to-text.
- Analisis de documentos largos: procesar contratos, informes o codigo de hasta 262K tokens en una sola pasada para resumen y extraccion de datos.
- Agente de codigo en local: usar el tool calling validado para integrar el modelo en flujos de edicion de codigo y ejecucion de comandos sobre un Mac de 32 GB.
- Automatizacion de atencion al cliente en local: conversaciones multi-turno con contexto largo sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Razonamiento matematico asistido: resolver problemas paso a paso activando el modo thinking, con un rendimiento medido de 44-46/50 en GSM8K-50.
- Prototipado e investigacion en Apple Silicon: banco de pruebas para estudiar el efecto de la cuantizacion por capa comparando con builds uniformes de mlx-community.
- Generacion de codigo con decodificacion acelerada: usar la cabeza MTP como borrador para aumentar el throughput (33 tok/s a 60 tok/s en M5 Max segun el autor).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (no proceden de la model card oficial de Qwen):

| Prueba | Standard 4-bit uniforme | LayerFit 4-bit |
|---|---|---|
| Acuerdo top-1 con bf16 | 92,7 % | 94,0 % |
| Error KL | baseline | 38 % menor |
| GSM8K-50 (thinking off) | 44/50 | 46/50 |

Resultados adicionales del build LayerFit 4-bit:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 con bf16 (12 prompts) | 96,5 % (KL 0,015) |
| GSM8K-50 (thinking off, dos ejecuciones) | 44-46/50 |
| Tool calls (coding / thinking / imagen) | 3/3, 2/2, pasa |
| Memoria pico con prompt de 8K tokens | 18,2 GB |
| Decodificacion en M5 Max | 33 tok/s; 60 tok/s con MTP |

No se incluyen en la informacion disponible los resultados de benchmarks oficiales de Qwen3.8-27B (MMLU, HumanEval u otros); el autor remite a la model card del modelo base.

## Requisitos de hardware

- Memoria: 16,5 GB en disco; 18,2 GB de memoria pico con un prompt de 8K tokens. Pensado para Macs de 32 GB de memoria unificada.
- Cabe en Macs de 32 GB; para 16 GB existe el build de 2 bits (9,1 GB, solo texto) y el de 2,5 bits (11,5 GB); para 24 GB, el de 3 bits (13,1 GB).
- GPUs dedicadas: no aplica; el formato MLX esta orientado a Apple Silicon. Para A100, H100 o RTX 4090 habria que usar otros formatos (GGUF, safetensors estandar) del modelo base.
- Despliegue: mlx-lm (texto), mlx-vlm (vision), LM Studio. Tambien se puede usar la cabeza MTP como draft model para decodificacion especulativa.
- Rendimiento indicativo: 33 tok/s en M5 Max, 60 tok/s con MTP (medicion del autor, maquina no silenciosa).
- Ajuste opcional de memoria GPU: `sudo sysctl iogpu.wired_limit_mb=12800` para builds "stretch".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-4bit (este) | 28,2B | 262K | 4 bits mixta por capa | Apache-2.0 | Vision en bf16, MTP 8 bits, 16,5 GB |
| Qwen3.8-27B-LayerFit-MLX-3bit | 28,2B | 262K | 3 bits mixta | Apache-2.0 | 13,1 GB, para 24 GB |
| Qwen3.8-27B-LayerFit-MLX-2bit | 28,2B | 262K | 2 bits mixta | Apache-2.0 | 9,1 GB, solo texto, para 16 GB |
| Builds uniformes 6/8 bits (lmstudio-community, mlx-community) | 28,2B | 262K | 6/8 bits uniforme | Apache-2.0 | Recomendados por el autor para 48 GB o mas |

No se dispone de datos para comparar con alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: aunque LayerFit reduce la perdida, no es identica al modelo bf16 (96,5 % de acuerdo top-1 en la prueba del autor).
- Los benchmarks de la model card son del autor, con su propio harness (32 pasajes de 512 tokens, GSM8K-50 con thinking off); no son comparables directamente con cifras oficiales.
- El rendimiento de decodificacion (33/60 tok/s) se midio en un M5 Max concreto y es indicativo, no una garantia.
- Solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA con MLX.
- Los idiomas soportados no estan documentados en la informacion disponible; no se puede confirmar cobertura multilingue concreta.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan sesgos especificos en la model card.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y la licencia del modelo base.
- LayerFit es una marca registrada de NetProjects; el autor declara no estar afiliado a Alibaba Cloud ni al equipo de Qwen.
- La cabeza MTP solo es util como draft model en flujos que la soporten (mlx-vlm con `--draft-kind mtp`).

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
