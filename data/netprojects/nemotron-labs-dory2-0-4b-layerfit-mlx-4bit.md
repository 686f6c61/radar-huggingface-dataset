# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit es una compilación cuantizada a 4 bits en formato MLX del modelo Dory 2.0 4B de NVIDIA, publicada por NetProjects (París Michalas) para ejecución en Apple Silicon. Se trata de un modelo de lenguaje de 4.000 millones de parámetros con arquitectura "looped": un bloque compartido de 24 capas que se aplica entre una y cuatro veces por token, permitiendo intercambiar velocidad por precisión sin cambiar de checkpoint. NVIDIA validó contextos de hasta 256K tokens.

El problema que resuelve es doble: por un lado, llevar un modelo de razonamiento de NVIDIA a equipos Mac con memoria unificada limitada (el repositorio ocupa 2,40 GB y el pico de memoria medido es de 3,1 GB); por otro, hacerlo con pérdida mínima de fidelidad mediante la receta propietaria LayerFit, que asigna anchos de bits por capa según sensibilidad medida y redondea cada peso según la importancia de cada entrada en texto de muestra. El resultado, según el autor, reduce la KL frente al original de 0,081 a 0,051 y aumenta la coincidencia del siguiente token del 86,9 % al 90,1 % respecto a una cuantización 4 bits convencional del mismo tamaño.

Es relevante ahora porque combina tres tendencias recientes: modelos recurrentes/looped que reutilizan capas para ganar razonamiento con menos parámetros, cuantización selectiva consciente de la arquitectura (aquí adaptada a los múltiples pases del bucle), y despliegue local en Apple Silicon con soporte de razonamiento y tool calling. El modelo no está afiliado a NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bucle de capas compartido (looped): bloque compartido de 24 capas aplicado de 1 a 4 veces por token, con capas recurrentes Gated DeltaProduct mezcladas con 6 capas de atención |
| Parámetros totales | 4B (según nombre del modelo; recuento no verificado en el repo cuantizado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA) |
| Tipos de cuantización | 4-bit LayerFit (anchos de bits por capa según sensibilidad; maquinaria del bucle a 8 bits); la serie incluye builds de 8, 6, 4, 3, 2,5 y 2 bits |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en la model card) |
| Formato de pesos | MLX safetensors, 2,40 GB en el repositorio |

## Arquitectura y entrenamiento

Dory 2.0 es un modelo "looped": un único bloque compartido de 24 capas se ejecuta de una a cuatro veces por token, de modo que el mismo checkpoint puede operar en un régimen rápido (1 loop) o más preciso (hasta 4 loops). Las capas combinan capas recurrentes Gated DeltaProduct, propias de arquitecturas de estado lineal, con seis capas de atención clásica. El mecanismo del bucle incluye condicionamiento de bucle, entrada y salida del bucle, actualización de estado y adaptadores de bucle por capa; en esta compilación cuantizada esos componentes permanecen a 8 bits.

El entrenamiento lo realizó NVIDIA (no se dispone en la información aportada del detalle de tokens, composición del dataset ni si hubo RLHF/DPO). Según NVIDIA, con más loops el modelo razona mejor y además emite menos tokens para terminar. La cuantización LayerFit, aplicada por NetProjects, es la innovación técnica de esta build: asigna un ancho de bits propio a cada capa según su sensibilidad medida y redondea cada peso en función de la importancia de cada entrada sobre texto de muestra; en este modelo looped, las capas del bloque compartido aprenden de cada pase (evaluando a 2 y 4 loops), por lo que cada peso se redondea según cómo lo usan realmente los bucles. La receta está publicada en `layerfit-recipe.json` y en el repositorio de LayerFit.

## Capacidades

- Generación de texto conversacional con plantilla de chat y etiquetas think activadas por defecto (modo de razonamiento antes de responder), desactivables mediante `enable_thinking: false` en los argumentos de plantilla de chat.
- Razonamiento matemático, con un ajuste configurable del número de bucles (1 a 4) según el compromiso precisión/velocidad deseado.
- Mejora del área de SWE-bench Verified según NVIDIA (65,5 con 4 loops, citado en la model card).
- Soporte de tool calling / function calling; el autor confirma que las llamadas a herramientas funcionan en esta build de 4 bits.
- Razonamiento multi-paso y flujos de agentes (comandos terminal, banca con herramientas, trabajo de conocimiento), validado con Terminal-Bench 2.1 y τ³-Banking.
- Contexto largo de hasta 256K tokens para documentos extensos.
- Capacidades multilingües: no disponibles (no se informa de idiomas).
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- **Asistente de programación local en Mac**: usar 4 loops para tareas de depuración o migración de código frente a 1 o 2 loops para autocompletado rápido; encaja por el soporte de tool calling y el rendimiento reportado en SWE-bench Verified.
- **Agente de terminal y automatización de shell**: Terminal-Bench 2.1 con 30,8 a 3 loops y 30,1 a 4 loops indica aptitud para agentes de línea de comandos; con `mlx_lm.server` en modo OpenAI-compatible se puede conectar a frameworks de agentes.
- **Razonamiento matemático de precisión**: AIME25 con 94,6 a 4 loops sugiere uso para resolución de problemas matemáticos paso a paso, activando etiquetas think y 3-4 loops cuando la exactitud importa sobre la latencia.
- **Chat con documentos largos en local**: contexto validado de 256K tokens permite análisis de repositorios, contratos o informes extensos sin RAG obligatorio, aunque limitado por memoria de la máquina.
- **Procesos de atención al cliente con herramientas**: soporte de reasoning y tool calling permite orquestar consultas a API de cuentas o pedidos en conversaciones multi-turno; el razonamiento con bajas puntuaciones en τ³-Banking (20,0 a 3 loops) aconseja validar el caso de uso con pruebas propias.
- **Evaluación de modelos para investigación**: el control de `DORY2_LOOPS` (1-4) permite estudiar el escalado de cómputo en inferencia sobre una misma arquitectura, útil para experimentos de razonamiento recurrente.
- **Prototipado con memoria mínima en portátiles Apple**: pico de 3,1 GB en MacBook Pro M5 Max permitiría ejecutar el modelo en Macs de 16 GB junto a otras aplicaciones; la build de 6 bits (4,1 GB, 88 tok/s) es la recomendada por el autor cuando hay margen de memoria.

## Benchmarks y rendimiento

Benchmarks reportados por NVIDIA (citados en la model card) según número de loops:

| Benchmark | 1 loop | 2 loops | 3 loops | 4 loops |
|---|---|---|---|---|
| GDPval (Elo, trabajo de conocimiento) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | (truncado en la información disponible) | no disponible |
| AIME25 (4 loops) | – | – | – | 94,6 (según resumen del texto) |
| SWE-bench Verified (4 loops) | – | – | – | 65,5 (según resumen del texto) |

Fidelidad de la cuantización frente a la build bf16 (8.192 posiciones de tokens):

| Métrica | 4-bit LayerFit | 4-bit plano | 6-bit | 8-bit |
|---|---|---|---|---|
| Mismo siguiente token, 2 loops | 90,1 % | 86,9 % | 96,3 % | 98,3 % |
| Mismo siguiente token, 4 loops | 90,5 % | 87,3 % | 96,2 % | 98,1 % |
| KL, 2 loops | 0,051 | 0,081 | 0,006 | 0,002 |
| KL, 4 loops | 0,050 | 0,079 | 0,006 | 0,001 |
| Velocidad a 2 loops | 116 tok/s | 115 tok/s | 88 tok/s | 77 tok/s |
| Pico de memoria | 3,1 GB | 3,1 GB | 4,1 GB | 5,1 GB |

No se han publicado resultados de benchmarks adicionales del modelo cuantizado más allá de los anteriores.

## Requisitos de hardware

- **Plataforma obligatoria**: Apple Silicon (formato MLX con código custom `dory2.py`); no es ejecutable directamente en GPU CUDA o CPU x86 sin reconversión.
- **Memoria**: pico medido de 3,1 GB en MacBook Pro M5 Max (128 GB) según el autor; el repositorio ocupa 2,40 GB. No se informa del requisito mínimo oficial.
- **GPU recomendadas**: cualquier Apple Silicon compatible con MLX; no aplican A100, H100 ni RTX 4090.
- **Cabe en consumer**: sí, previsiblemente en Macs Apple Silicon con 8 GB o más de memoria unificada, a falta de medición oficial del mínimo.
- **Opciones de despliegue**: `mlx-lm==0.32.2` (CLI `mlx_lm.generate` y servidor OpenAI-compatible `mlx_lm.server`) con `--trust-remote-code`; el autor enlaza además archivos GGUF desde la model card de 6 bits. No se indica compatibilidad con vLLM, Ollama o TGI.
- **Rendimiento**: 116 tok/s a 2 loops (una generación de 128 tokens, MacBook Pro M5 Max); la latencia no se especifica. El modelo arranca con 2 loops por defecto.
- **Configuración de bucles**: variable de entorno `DORY2_LOOPS` (1-4) en CLI/servidor, `model_config={"n_recurrent_loops": N}` en Python, o `model.set_loops(N)` entre peticiones (requiere nueva caché de prompt).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (4-bit LayerFit, 4B) | 4B (looped) | 256K | Ver tabla de benchmarks (4 loops: AIME25 94,6; SWE-bench Verified 65,5 según NVIDIA) | openmdw-1.1 | Hugging Face, Apple Silicon |
| 4-bit plano, mismo tamaño | 4B | 256K | Mismo token: 86,9 % (2 loops); KL 0,081 | – | Creado como comparativa en la card; enlace no indicado |
| 6-bit LayerFit (recomendado por el autor) | 4B | 256K | Mismo token: 96,3 %; KL 0,006; 88 tok/s; 4,1 GB | openmdw-1.1 | Hugging Face: netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit |
| 3-bit LayerFit TCQ | 4B | 256K | Mismo token: 85,2 %; KL 0,114; 103 tok/s; 2,4 GB pico | openmdw-1.1 | Hugging Face: netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit |
| Base BF16 (NVIDIA) | 4B | 256K | Referencia original | openmdw-1.1 | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |

No se dispone en la información proporcionada de comparativas directas con modelos de otros autores de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos en la información disponible; debe asumirse el riesgo habitual de modelos entrenados con datos web.
- **Alucinación**: el modelo razona antes de responder (etal tags think activadas por defecto) pero no hay evaluación de veracidad reportada; las puntuaciones bajas en HLE (8,5-13,7) sugieren debilidad en conocimiento enciclopédico humano.
- **Rendimiento agéntico limitado**: τ³-Banking (máximo 20,0) y Terminal-Bench 2.1 (máximo 30,8) son bajos en términos absolutos; validar con pruebas propias antes de usar en producción como agente autónomo.
- **Idiomas**: no se informa de idiomas soportados; no asumir buen rendimiento en castellano u otros idiomas sin evaluar.
- **Licencia**: openmdw-1.1 (etiquetada como "other"); revisar términos de uso comercial y de redistribución antes de producción. El modelo no está afiliado a NVIDIA y el autor declara la marca LayerFit (NetProjects) como trademark.
- **Requisito de código custom**: `--trust-remote-code` es necesario para cargar `dory2.py`; implica ejecutar código de terceros al cargar el modelo.
- **Plataforma**: MLX es exclusivo de Apple Silicon; no hay pesos en safetensors estándar o GGUF en este repositorio (los GGUF están en otro enlace de la serie).
- **Ventana de contexto**: los 256K tokens son el máximo validado por NVIDIA para el modelo base; no se aporta evidencia de rendimiento de este 4-bit en el extremo de esa ventana ni del pico de memoria con contexto largo (la medición de 3,1 GB es a 128 tokens generados).
- **Número de loops**: cambiar `DORY2_LOOPS` no modifica pesos, pero requiere nueva caché de prompt entre peticiones; el bucle adicional multiplica cómputo y latencia por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendada por el autor, con enlaces a BF16 y GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Sitio de NetProjects: https://netprojects.com
