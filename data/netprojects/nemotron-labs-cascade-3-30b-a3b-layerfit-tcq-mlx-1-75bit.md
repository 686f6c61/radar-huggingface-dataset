# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit es una compilación cuantizada a 1,75 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario netprojects. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parámetros con aproximadamente 3.000 millones activos por token, diseñado por NVIDIA para generación de código agéntico, uso de herramientas (tool calling) y razonamiento, con una ventana de contexto declarada de 1 millón de tokens. La compilación aplica la técnica LayerFit TCQ (trellis-coded quantization), que codifica los pesos por grupos siguiendo una retícula en lugar de hacerlo peso a peso, de modo que el modelo comprimido se mantenga más cerca del original pese a su reducido tamaño.

Esta build pesa 9,1 GB en disco y está pensada para Macs con Apple Silicon, apuntando específicamente a equipos con 16 GB de memoria y prompts cortos. Es la compilación más pequeña de Cascade 3 publicada por el autor para MLX: 2,5 GB menos que su versión de 2 bits y con mayor fidelidad al original que esta. Requiere cargar código personalizado (el decodificador `cascade_trellis.py` incluido en el repositorio) mediante `--trust-remote-code` en mlx-lm, o usar el paquete `mlx-tcq` del autor.

La licencia del modelo base es OpenMDW 1.1, una licencia abierta de modelo. En el momento de la ficha (31 de diciembre de 2026) el repositorio acumula 726 descargas y 11 likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) híbrida con capas Mamba, tipo `nemotron_h` (tags: mamba, mixture-of-experts) |
| Parámetros totales | 30B (según model card; recuento no verificado) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1M tokens (según model card del modelo base) |
| Tipos de cuantización | 1,75 bits, LayerFit TCQ (trellis-coded quantization), formato MLX |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | safetensors en MLX (repo de 9,1 GB); requiere `custom_code` para el decodificador |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de NVIDIA con 23 capas de expertos, cada una con 128 expertos, y capas Mamba (familia `nemotron_h`). Está diseñado para razonamiento y uso de herramientas, con un modo de pensamiento activado por defecto: la respuesta comienza con razonamiento encerrado en etiquetas think. NVIDIA recomienda `temperature=1.0` y `top_p=0.95`; el modo directo se obtiene pasando `enable_thinking=False` a `apply_chat_template`.

La compilación de netprojects se generó a partir de la revisión `69f8b672` de los pesos de NVIDIA. La técnica LayerFit TCQ cuantiza los pesos de cada experto de forma conjunta a lo largo de una retícula (trellis), reduciendo la deriva respecto a los pesos originales frente a la cuantización individual. La model card no ofrece detalles sobre el entrenamiento del modelo base (volumen de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline: text-generation, conversational).
- Razonamiento con modo de pensamiento (thinking) activado por defecto, desactivable mediante `enable_thinking=False`.
- Generación de código y matemáticas (la model card cita pruebas con prompts de código, texto, matemáticas y tool calling).
- Soporte de tool calling / function calling, con servidor compatible con OpenAI tanto en `mlx-tcq` como en `mlx_lm.server`.
- Capacidades agénticas y de razonamiento multi-paso (el modelo base fue creado por NVIDIA para coding agéntico y uso de herramientas).
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información).
- Integración con Apple Silicon: `mlx-tcq`, `mlx-lm` y oMLX.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar funciones completas y refactorizaciones con `mlx-tcq generate`, lo que permite un flujo de trabajo offline y privado en un MacBook sin depender de la nube.
- Agentes de uso de herramientas en Apple Silicon: el servidor OpenAI-compatible de `mlx_lm.server` más tool calling permite conectar el modelo a clientes que ya consuman la API de OpenAI, ejecutando herramientas de forma local.
- Razonamiento con presupuesto de memoria reducido: el modelo cabe en 9,5 GB de pico con prompts cortos, apto para Macs de 16 GB, y mantiene 47/50 en GSM8K (muestra de 50 preguntas), por lo que sirve para tareas matemáticas y de razonamiento en equipos de gama media.
- Resolución de preguntas sobre documentación técnica: con un porcentaje de coincidencia del 82,4 % en el siguiente token sobre documentos respecto al BF16 original, es adecuado para asistentes de documentación con salidas que toleran pequeñas desviaciones léxicas.
- Prototipado de aplicaciones de IA en local: la API compatible con OpenAI permite arrancar un servidor en el puerto 8000 y conectar clientes existentes sin cambiar código, útil para pruebas de concepto rápida en macOS.
- Razonamiento de cadena con salida directa: con `enable_thinking=False` el modelo ofrece respuestas directas, apropiado para asistentes conversacionales que no desean exponer el razonamiento.
- Evaluación de fidelidad de cuantización: útil para investigadores que comparan estrategias de cuantización (TCQ frente a cuantización por peso), con las métricas KL publicadas de 0,073 (respuestas propias) y 0,208 (documentos).

## Benchmarks y rendimiento

La model card reporta comparativas de builds cuantizadas del mismo modelo (evaluados frente a los pesos BF16 de NVIDIA en MLX, sobre texto no usado para construir las builds):

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) |
|---|---|---|---|---|---|---|
| 2,5-bit LayerFit | 13,4 GB | 93,7 % | 85,8 % | 0,046 | 0,142 | 47/50 |
| 2,5-bit LayerFit TCQ | 11,4 GB | 94,1 % | 86,8 % | 0,036 | 0,114 | 47/50 |
| 2-bit LayerFit | 11,5 GB | 91,2 % | 81,9 % | 0,090 | 0,221 | 47/50 |
| **1,75-bit LayerFit TCQ (esta build)** | 9,1 GB | 91,8 % | 82,4 % | 0,073 | 0,208 | 47/50 |

En 200 preguntas de GSM8K, esta build obtiene 186 correctas (93 %). En QuantMark, benchmark público con 210 textos de prueba propios, la build obtiene KL 0,2608 (fidelidad 77,0 %) frente a la versión BF16 de NVIDIA; el resultado lo ejecutó el propio autor el 31 de diciembre de 2026 y figura como resultado de comunidad no verificado en el tablero de QuantMark. No se publican resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: esta build pesa 9,1 GB en disco y usa memoria unificada en Apple Silicon. La model card reporta picos de 9,5 GB con prompt corto, 11,1 GB con 512 tokens y 12,6 GB con 4.096 tokens en un MacBook Pro M5 Max. En Macs anteriores a M5 el consumo crece hasta unos 14 GB con prompts largos.
- GPU recomendadas: Apple Silicon; el autor apunta a Macs con 16 GB de memoria para prompts cortos y recomienda la build de 2,5-bit LayerFit TCQ si se dispone de 18 GB o más. No es compatible con NVIDIA ni AMD (para esas plataformas el autor enlaza sus GGUF), ni con LM Studio, Ollama o llama.cpp.
- Cabe en GPU de consumo: sí, en Apple Silicon de 16 GB (con las salvedades de consumo anteriores); no aplica a GPU discreta.
- Opciones de despliegue: `mlx-tcq` (paquete del autor, con comando `generate` y servidor OpenAI-compatible), `mlx-lm` con `--trust-remote-code` (chat y `mlx_lm.server`), y oMLX activando Trust Remote Code.
- Latencia y throughput estimados: en un MacBook Pro M5 Max, aproximadamente 140 tokens/s de escritura y unos 3.500 tokens/s leyendo un prompt de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Esta build (1,75-bit LayerFit TCQ)** | 30B totales, ~3B activos | 1M | GSM8K 186/200; KL 0,073/0,208 | openmdw-1.1 | Hugging Face, MLX (Apple Silicon) |
| 2,5-bit LayerFit TCQ (misma familia) | 30B / ~3B activos | 1M | GSM8K 47/50; KL 0,036/0,114 | openmdw-1.1 | Hugging Face, MLX; requiere `--trust-remote-code` |
| 2-bit LayerFit (misma familia) | 30B / ~3B activos | 1M | GSM8K 47/50; KL 0,090/0,221 | openmdw-1.1 | Hugging Face, MLX; sin código extra |
| Versión GGUF de netprojects | 30B / ~3B activos | 1M | no disponible | openmdw-1.1 | Hugging Face; compatible con LM Studio, Ollama, llama.cpp y GPU NVIDIA/AMD |
| Nemotron-Labs-Cascade-3-30B-A3B (BF16 de NVIDIA) | 30B / ~3B activos | 1M | referencia BF16 | openmdw-1.1 | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 1,75 bits introduce degradación: fidelidad de 77 % en QuantMark y KL de 0,2608 frente al BF16 de NVIDIA, y una coincidencia del 82,4 % en el siguiente token sobre documentos; los resultados en tareas sensibles pueden variar.
- Requiere `--trust-remote-code` en mlx-lm y oMLX, ya que el decodificador `cascade_trellis.py` se carga desde el repositorio; debe revisarse el código antes de ejecutarlo.
- La build apunta a Macs con 16 GB y prompts cortos; con prompts largos el consumo de memoria puede acercarse a 14 GB en Macs anteriores a M5.
- Exclusiva de Apple Silicon en formato MLX: no funciona en NVIDIA, AMD, LM Studio, Ollama ni llama.cpp (el autor remite a sus archivos GGUF para esas plataformas).
- El modelo base está diseñado para razonamiento: el modo thinking viene activado por defecto y puede generar texto extenso antes de la respuesta; si no se desactiva puede consumir tokens de forma innecesaria.
- Riesgo de alucinación propio de los modelos generativos; no se documentan sesgos específicos ni idiomas soportados en la información disponible.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no se detallan restricciones concretas en la información proporcionada.
- La cuantización audaz (1,75 bits) puede no ser adecuada para tareas que requieran fidelidad máxima en formatos estructurados o código crítico en producción; el autor recomienda la build de 2,5-bit TCQ si hay memoria disponible.
- El recuento de parámetros no está verificado y no se ha inferido el tamaño de los pesos a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Versiones GGUF del autor: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build 2,5-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Paquete `mlx-tcq`: https://github.com/internet-projects/mlx-tcq
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- oMLX: https://github.com/jundot/omlx
- QuantMark (resultado de la build): https://kindlingai.github.io/quantmark/models/cascade3-30b/
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
