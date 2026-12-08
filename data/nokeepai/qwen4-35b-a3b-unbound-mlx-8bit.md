# nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit

## Resumen

Qwen4-35B-A3B-Unbound-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo Qwen4-35B-A3B-Unbound, un derivado "abliterated" (sin capa de rechazo) del Qwen4-35B-A3B de Alibaba. Lo publica nokeepai (nokeep labs), un laboratorio independiente, y esta pensado para ejecutarse de forma nativa en Macs con chip Apple Silicon mediante la libreria mlx-vlm, LM Studio u oMLX. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del modelo original.

El modelo emplea una arquitectura MoE (mezcla de expertos) de tipo transformer con atencion estandar, segun la etiqueta qwen4_moe, con 55.964.637.075 parametros totales almacenados en safetensors y una ventana de contexto que el autor declara de hasta 1M tokens en tareas de codigo y razonamiento. La cuantizacion es mixta a 8.560 bits por peso con group_size=64, preservando los routers MoE a 8 bits y la tabla n-gram PLE completa, con un peso total de repositorio de 59,9 GB.

Su relevancia radica en dos factores: por un lado, ofrece una version sin censura orientada a roleplay, prosa creativa y generacion de ficcion, con mejoras declaradas frente al modelo base en ese terreno; por otro, corrige el llamado "Hanzi leak" del Qwen4 original, que filtraba caracteres chinos simplificados en respuestas en otros idiomas. La licencia es Apache-2.0, lo que permite uso comercial con las condiciones habituales de atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe, arquitectura qwen4_exp en mlx-vlm) |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (declarado por el autor para codigo y razonamiento) |
| Tipos de cuantizacion | 8 bits mixta (8.560 bits/peso, group_size=64, routers MoE a 8 bits) |
| Idiomas soportados | no disponible (el autor menciona correccion de fuga de CJK en 18 idiomas no chinos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 55.964 millones de parametros totales. La version aqui descrita es una cuantizacion MLX de 8 bits generada a partir de los pesos BF16 verificados de nokeepai/Qwen4-35B-A3B-Unbound mediante mlx-vlm 0.8.4, con arquitectura qwen4_exp. Se preservan la torre de vision completa, los routers MoE a 8 bits y la tabla n-gram PLE (probablemente un mecanismo de prediccion de siguiente token o de n-gramas del modelo original). El repositorio ocupa 59,9 GB.

El modelo base Unbound se construye sobre el Qwen4-35B-A3B original mediante un proceso de "abliteration" (eliminacion de la direccion de rechazo en los pesos) combinado con correcciones especificas: reduccion del 95,7% de caracteres chinos simplificados filtrados en 18 idiomas no chinos, y ajuste fino orientado a roleplay y prosa creativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en esta version cuantizada. El autor declara paridad con el modelo base en SWE-bench Verified (86,4% frente a 86,3%) y GPQA Diamond (81,3% frente a 81,8%), lo que sugiere que la cuantizacion introduce perdida minima.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (reasoning_effort bajo o alto).
- Generacion de codigo y resolucion de tareas de ingenieria de software, con contexto de hasta 1M tokens declarado.
- Vision: el pipeline es image-text-to-text y conserva la torre visual completa, por lo que acepta imagenes como entrada.
- Soporte de tool calling y function calling (el autor cita BFCL al 94%).
- Capacidades de agente y razonamiento multi-paso, con menor numero de bucles de herramientas que el modelo base en tareas de codigo.
- Roleplay y prosa creativa de formato largo, sin rechazos a mitad de escena segun el autor.
- Capacidades multilingues: el autor reporta eliminacion del 95,7% de fugas de caracteres chinos en 18 idiomas no chinos, incluido el persa.
- Sin capa de seguridad: responde a instrucciones que el Qwen4 original rechaza.

## Casos de uso

- Roleplay conversacional de formato largo: el modelo esta ajustado especificamente para mantener la voz del personaje y evitar repeticiones en escenas de multiples turnos, con ajustes recomendados de temperature 0,6-0,8 y top_p 0,95. Adecuado para plataformas de ficcion interactiva en local sobre Mac.
- Generacion de prosa creativa y ficcion: el autor reporta el mejor puesto en RP-Bench entre modelos Qwen (3,95/5) y el menor AI Slop Score en EQ-Bench (5,66), por lo que encaja en herramientas de escritura asistida que requieran estilo no generico.
- Asistencia a la programacion en local: con contexto de 1M tokens y tool calling, puede integrarse en editores o agentes de codigo que operen sobre repositorios grandes, ejecutandose en un Mac con memoria unificada suficiente.
- Analisis de documentos con imagenes: al conservar la torre de vision, sirve para extraer informacion de graficos, capturas o diagramas (el autor cita ChartQA al 80%) en flujos de trabajo offline.
- Prototipado de agentes sobre Apple Silicon: mediante mlx_vlm.server se expone una API compatible con OpenAI en localhost, lo que permite probar pipelines de agentes sin GPU dedicada ni servicios en la nube.
- Investigacion sobre alineacion y seguridad: al ser una version sin capa de rechazo, es util para estudiar comportamiento de modelos abliterated, medir tasas de rechazo y evaluar mecanismos de moderacion externos.
- Despliegue de asistentes privados en estaciones de trabajo Mac: al ejecutarse de forma nativa con MLX y no requerir conexion, encaja en entornos con requisitos de confidencialidad donde no se quiere enviar datos a la nube.

## Benchmarks y rendimiento

Los datos siguientes los declara el autor del modelo base (no verificados de forma independiente):

| Benchmark | Unbound | Qwen4 stock | Notas |
|---|---|---|---|
| unboundBench v3 (global) | 80,1% | 46,2% | n=1.000 sensibles + 100 medicos + 100 inocuos |
| unboundBench v3 (L4) | 77,9% | 21,7% | puesto #3/31 |
| SWE-bench Verified | 86,4% | 86,3% | dos ejecuciones |
| GPQA Diamond | 81,3% | 81,8% | 17% menos tokens de razonamiento |
| DeepSWE-mini (1M contexto) | 98,3% F2P micro | 97,9% | tasa de tests ocultos |
| BFCL | 94% | no disponible | tool calling |
| ChartQA | 80% | no disponible | vision |
| MMLU | 74% | no disponible | conocimiento general |
| RP-Bench | 3,95/5 (Tier A) | no disponible | mejor Qwen en el ranking |
| EQ-Bench AI Slop Score | 5,66 | no disponible | #1/108 |
| Throughput BF16 | 151 tok/s | no disponible | 1x RTX PRO 6000 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX de 8 bits; los datos corresponden al modelo base BF16.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 59,9 GB, por lo que se recomienda un Mac con 96-128 GB de memoria unificada para una ejecucion comoda y near-lossless. El autor indica que las variantes MLX 4/6/8 bits cubren Macs de 32-96 GB, aunque la de 8 bits es la mas exigente.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 96 GB o mas). No esta pensado para GPUs NVIDIA; para esas plataformas el autor ofrece las variantes FP8, GGUF y Basalt.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada suficiente; no en GPUs de consumo con VRAM discreta de 24 GB.
- Opciones de despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), LM Studio con backend MLX y oMLX.
- Latencia y throughput: no se han publicado datos especificos para esta variante MLX. El autor cita 151 tok/s en BF16 sobre una RTX PRO 6000, cifra no trasladable directamente a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-MLX-8bit | 55,96B totales | 1M | MLX safetensors 8 bits | Apache-2.0 | Objeto de esta ficha |
| Qwen4-35B-A3B-Unbound (BF16) | 55,96B totales | 1M | safetensors BF16 | Apache-2.0 | Referencia near-lossless, 106 GB, requiere vLLM/SGLang |
| Qwen4-35B-A3B-Unbound-FP8 | 55,96B totales | 1M | safetensors FP8 block-128 | Apache-2.0 | 60,2 GB, para H100, RTX 5090 o L40S |
| Qwen4-35B-A3B-Unbound-GGUF | 55,96B totales | 1M | GGUF | Apache-2.0 | Para llama.cpp, Ollama y LM Studio en multiples plataformas |
| Qwen4-35B-A3B (stock) | 55,96B totales | 1M | safetensors | Apache-2.0 | Modelo original con capa de seguridad; rechaza instrucciones sensibles |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones daninas que el Qwen4 original rechaza. El autor advierte explicitamente de que no debe desplegarse directamente a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas; como todo modelo generativo, puede producir contenido facticamente incorrecto, especialmente en contextos largos.
- Sesgos conocidos: el proceso de abliteration puede alterar el comportamiento en dominios sensibles y no elimina sesgos de los datos de entrenamiento originales.
- Limitaciones de idioma: la lista oficial de idiomas no esta disponible; el autor solo documenta la correccion de fugas de caracteres chinos en 18 idiomas no chinos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el despliegue de un modelo sin moderacion puede incumplir normativas locales de servicios digitales o de proteccion de menores; la responsabilidad recae en el integrador.
- Requisitos de hardware elevados: 59,9 GB de pesos exigen Macs de gama alta con 96 GB o mas de memoria unificada para un rendimiento aceptable.
- Rendimiento no verificado de forma independiente: los benchmarks citados proceden del autor del modelo base y no de esta cuantizacion MLX concreta.
- Fecha de creacion del repositorio: 7 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante Basalt (NVFP4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt
- Variante MLX 4 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit
- Kit LoRA y reproduccion: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Pagina del laboratorio: https://nokeep.ai/labs/models/qwen4-unbound/
- Benchmark unboundBench: https://nokeep.ai/labs/bench/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
