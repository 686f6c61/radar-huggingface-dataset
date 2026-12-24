# RWKV-Agent-Lab/RWKV7-G1n-2.9B-Agent-OpenSource

## Resumen

RWKV7-G1n-2.9B-Agent-OpenSource es un checkpoint de 2,948 millones de parámetros desarrollado por RWKV-Agent-Lab mediante ajuste fino de parámetros completos sobre el modelo base RWKV-7 G1n 2.9B (BlinkDL/rwkv7-g1). Está especializado en flujos agénticos ligeros: subagentes de programación, uso de herramientas (tool-use) y razonamiento multi-turno con contexto largo de hasta 65.536 tokens nativos.

El modelo emplea la arquitectura RWKV-7, una arquitectura de atención lineal (linear attention) con estado de inferencia de memoria constante O(1), lo que permite mantener ventanas de contexto muy largas sin el crecimiento cuadrático de memoria de los transformers clásicos. El entrenamiento se realizó con un currículo WSD (Warmup–Stable–Decay) en dos fases sobre 5,42 mil millones de tokens estrictamente de código abierto, preservando capacidades bilingües (chino e inglés) y de código.

Su relevancia actual radica en que ofrece un modelo agéntico completo y autocontenido (sin adaptadores externos) que cabe en GPUs de consumo de 8 GB o más en BF16/FP16, con licencia Apache-2.0, lo que facilita su despliegue, cuantización e investigación posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 G1n (linear attention, estado de inferencia O(1)) |
| Parametros totales | 2,948B (2.948B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens nativos; entrenado con pack=49.152 y max_ctx=60.544 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor menciona que se soporta cuantizacion posterior) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` BF16 (formato BlinkDL), tokenizer `rwkv_vocab_v20230424.txt` (65.536 tokens) |

## Arquitectura y entrenamiento

La arquitectura es RWKV-7 G1n, una evolución de la familia RWKV basada en atención lineal con estado recurrente de tamaño constante, lo que reduce el coste de memoria durante la inferencia a O(1) independientemente de la longitud del contexto. El modelo base es `rwkv7-g1n-2.9b-20261212-ctx65536` de BlinkDL/rwkv7-g1.

El ajuste fino fue de parámetros completos (full-finetune) sobre 5,42B tokens exclusivamente de código abierto (`--open-only`), con deduplicación completa y filtrado anti-contaminación de benchmarks. El currículo WSD constó de dos fases: una fase Stable (4.070 pasos, 4,36B tokens totales / 3,29B activos, lr constante 1,0e-5, warmup 200) con mezcla amplia de replay de pretraining bilingüe, SFT de matemáticas y código verificable, SFT de seguimiento de instrucciones y trayectorias de rechazo en contexto largo; y una fase Decay (1.526 pasos, 1,05B tokens totales / 0,66B activos, decaimiento coseno de 1,0e-5 a 1,0e-6, warmup 50) centrada en trazas limpias de tool-use multi-turno y subagentes. La pérdida final de entrenamiento fue 0,8293 (fase Decay) y 1,1422 (fase Stable).

Se aplicaron controles de estabilidad específicos de RWKV-7: AdamW exacto en FP32 con ZeRO-1, weight_decay 0,01, grad_clip 1,0, l2wrap 1e-4, y escalado diferencial de learning rate con w0 a 0,1x (para evitar deriva en la vida media de decaimiento en contexto largo) y ln0/emb a 0,2x (para preservar la geometría de tokens y normalizaciones).

## Capacidades

- Generación de texto bilingüe (chino e inglés) con preservación de capacidades generales de lenguaje y código.
- Razonamiento y generación de código orientados a agentes de programación (coding-agent).
- Uso de herramientas (tool-use / function calling) en trazas multi-turno estructuradas.
- Ejecución de subagentes y razonamiento multi-paso dentro de flujos agénticos.
- Manejo de contexto largo de hasta 65.536 tokens nativos con memoria de estado constante.
- Grounding de fidelidad y rechazo (refusal) entrenado en trayectorias específicas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Subagente de programación en pipelines de CI/CD: el modelo puede recibir instrucciones estructuradas y generar parches o comandos de shell dentro de un flujo multi-paso, aprovechando su entrenamiento específico en trazas de coding-agent y su ventana de 65.536 tokens para incluir archivos de contexto extensos.
- Automatización de tool calling en asistentes de desarrollo: soporta trazas multi-turno de llamadas a herramientas con parámetros de muestreo recomendados (temperature 0,3, top_p 0,5), adecuado para orquestadores que delegan acciones concretas a un subagente ligero.
- Análisis de repositorios con contexto largo: gracias a la atención lineal O(1) y a la ventana nativa de 65.536 tokens, puede procesar ficheros y conversaciones extensas sin degradación cuadrática de memoria, útil para revisión de código o resúmenes de documentación.
- Despliegue en entornos con recursos limitados: al caber en GPUs de 8 GB o más en BF16/FP16, es apto para prototipos en estaciones de trabajo o servidores modestos donde no es viable un modelo de mayor tamaño.
- Investigación en RL/SFT sobre modelos agénticos: al ser un checkpoint de parámetros completos con licencia Apache-2.0 y sin adaptadores externos, sirve como base para experimentos posteriores de ajuste fino o cuantización.
- Evaluación de fidelidad y rechazo en asistentes: el entrenamiento incluye trayectorias de refusal y grounding, lo que permite estudiar comportamientos de abstención en dominios sensibles dentro de un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la convergencia del entrenamiento y las sondas de retención general están verificadas (NLL de retención: 1,1765 en fase Stable y 1,2502 en fase Decay), pero las suites estandarizadas de benchmarks agénticos siguen en evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,9 GB en BF16/FP16 para los pesos (5,49 GiB de checkpoint), más overhead de estado y tokenizer; el autor indica que cabe cómodamente en GPUs de 8 GB o más.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM en BF16/FP16; no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más (por ejemplo, gama RTX con 8 GB+), según la model card.
- Opciones de despliegue: servidor local `rwkv_lightning_cuda` (repositorio Alic-Li/rwkv_lightning_cuda), invocado con `--wkv32`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RWKV7-G1n-2.9B-Agent-OpenSource | 2,948B | 65.536 tokens | Apache-2.0 | Full-finetune WSD sobre 5,42B tokens open-only; especializado en agentes y tool-use |
| RWKV-Agent-Lab/RWKV7-Agent-NoRA-OpenSource | no disponible | no disponible | no disponible | Colección de adaptadores ligeros del mismo laboratorio; requiere montar adaptadores externos |
| BlinkDL/rwkv7-g1 (base) | 2,9B (variante G1n) | 65.536 tokens | no disponible | Modelo base oficial sin especialización agéntica |

No se dispone de datos de benchmarks comparativos ni de otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una release de investigación publicada de forma temprana (diciembre de 2026) para pruebas de la comunidad, cuantización e investigación posterior; las suites estandarizadas de benchmarks agénticos aún están en evaluación.
- Riesgo de alucinación y de generación de código o comandos de shell incorrectos: el autor recomienda ejecutar siempre las salidas en sandboxes aislados y revisarlas antes de usarlas en producción.
- Soporte de idiomas limitado a chino e inglés; no se documentan otros idiomas.
- Aunque la licencia Apache-2.0 permite uso comercial, no se incluye garantía alguna y el modelo se distribuye "tal cual".
- El formato de pesos es `.pth` en formato BlinkDL, no safetensors ni GGUF; requiere herramientas específicas (`rwkv_lightning_cuda`) para su despliegue.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La ventana de contexto nativa es de 65.536 tokens, pero el entrenamiento usó max_ctx=60.544 y pack=49.152, por lo que el rendimiento en el extremo superior de la ventana no está verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV7-G1n-2.9B-Agent-OpenSource
- Modelo base (BlinkDL): https://huggingface.co/BlinkDL/rwkv7-g1
- Modelo base (espejo HF Transformers): https://huggingface.co/RWKV/RWKV7-G1n-2.9B-20261212
- Colección de adaptadores NoRA: https://huggingface.co/RWKV-Agent-Lab/RWKV7-Agent-NoRA-OpenSource
- Repositorio de inferencia rwkv_lightning_cuda: https://github.com/Alic-Li/rwkv_lightning_cuda
