# tjarvis91/qovaryx-1b-scratch-base-v2

## Resumen
Qovaryx 1B scratch base v2 es un modelo de arquitectura tipo Llama (`LlamaForCausalLM`) de 1.004.769.024 parámetros, publicado por el usuario tjarvis91. No es un modelo entrenado: sus pesos son inicializaciones aleatorias pensadas como punto de partida para preentrenamiento desde cero.

El repositorio incluye un tokenizer byte-level BPE de 32.000 entradas, scripts de verificación (`verify_base.py`), un script de entrenamiento (`train.py`), configuración (`train_config.json`) y documentación (`TRAINING.md`, `DESIGN.md`). Incluye pesos en safetensors en float32 y se carga con transformers estándar sin necesidad de `trust_remote_code`.

Su relevancia es metodológica: proporciona una arquitectura documentada, reproducible y con inicialización escalada por fan-in, útil para equipos que quieren experimentar con preentrenamiento propio sin partir de un modelo ya entrenado. No se declara ninguna capacidad de generación de lenguaje útil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | decoder-only tipo Llama (LlamaForCausalLM), 28 capas, ancho 1792, GQA 28/7 cabezas, SwiGLU, RMSNorm pre-norm, RoPE, embeddings atados |
| Parametros totales | 1.004.769.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (base RoPE 500.000) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se declaran cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only estándar de Llama, con 28 capas y ancho 1792 (más profunda y estrecha que la v1 de 22 capas x 2048), 28 cabezas de atención y 7 cabezas KV (grouped-query attention, tamaño de cabeza 64), anchura feed-forward 4800 con SwiGLU y embeddings atados (57.344.000 parámetros, 5,7 % del total). La inicialización usa desviación 1/√fan-in, escritores residuales escalados por 1/√(2 x capas) y embedding 0,5/√ancho. El tokenizer es byte-level BPE de 32.000 entradas con marcadores de chat y tool y 8 ids libres, compartido entre los cuatro tamaños v2.

No hay entrenamiento: los pesos son de inicialización aleatoria y la model card indica explícitamente que no ofrecen generación de lenguaje útil. El repositorio aporta un script de entrenamiento con AdamW en fp32 como receta de partida. Se descartaron QK-norm, MoE, multi-head latent attention y optimizadores tipo Muon por no estar validados en runs comparados.

## Capacidades
- No dispone de capacidades entrenadas: no genera texto coherente, no razona, no escribe código ni resuelve problemas matemáticos.
- El tokenizer incluye marcadores de chat y de herramientas (tool calling) para que el preentrenamiento posterior pueda usarlos.
- Soporte estructural, no entrenado, para atención con contexto de 8.192 tokens.
- Capacidad de carga mediante AutoModelForCausalLM y AutoTokenizer sin código remoto.
- Compatibilidad con el pipeline `text-generation` de transformers.
- No se declaran capacidades de visión, audio ni modo de razonamiento.

## Casos de uso
- Preentrenamiento experimental desde cero: usar los pesos y el `train.py` incluido para entrenar sobre un corpus propio y estudiar收敛 y estabilidad de la inicialización escalada.
- Investigación sobre inicialización: comparar la receta 1/√fan-in con inicializaciones estándar en modelos de 1B con presupuesto reducido.
- Desarrollo de tokenizadores: emplear el BPE de 32.000 entradas con marcadores de chat y tool como base para pipelines de datos.
- Docencia: mostrar de forma reproducible cómo se construye, carga y entrena un decoder-only de 1B con transformers estándar y safetensors.
- Pruebas de infraestructura: validar pipelines de entrenamiento distribuido, checkpointing y conversión de formatos antes de invertir en un modelo entrenado.
- Base para ajuste controlado: partir de pesos vírgenes si se pretende medir el efecto de un ajuste sin contaminación de conocimiento previo.
- Auditoría de seguridad de carga de modelos: repositorio sin pickle y sin código remoto, útil como referencia para revisar prácticas de distribución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hace declaración alguna de calidad ni de rendimiento (pesos sin entrenar).

## Requisitos de hardware
- VRAM estimada en float32: aproximadamente 4 GB solo para pesos, más estado del optimizador (AdamW en fp32), gradientes y activaciones; el smoke test de 20 pasos con lote 4 y secuencia 128 requiere memoria suficiente para la receta AdamW con maestro fp32.
- GPU recomendadas para entrenamiento: A100 40/80 GB, H100 80 GB o GPU consumer con 24 GB para corridas pequeñas con checkpoints y acumulación de gradientes.
- GPU consumer: cabe la inferencia en RTX 4090/3090/4080 (24 GB) y en GPUs de 8-12 GB si se convierte a bf16/fp16 (no se distribuyen cuantizaciones).
- Opciones de despliegue: transformers (probado), text-generation-inference (etiqueta del Hub); vLLM, llama.cpp y Ollama no se declaran pero son compatibles con arquitecturas Llama tras conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Qovaryx 1B scratch base v2 | 1.004.769.024 | 8.192 | Sin entrenar (init aleatoria) | Apache-2.0 |
| Qovaryx 1B scratch base v1 | no disponible en esta información | 4.096 | Sin entrenar | Apache-2.0 |
| Qovaryx 3B scratch base v2 | no disponible en esta información | no disponible | Sin entrenar | Apache-2.0 |
| Llama-3.2-1B | 1,24B | 128K | Entrenado | Licencia Llama |

La comparación con modelos entrenados de tamaño equivalente (por ejemplo Llama-3.2-1B) no es directa en rendimiento: este repositorio no persigue capacidades de lenguaje, sino servir de base de preentrenamiento.

## Limitaciones y advertencias
- Pesos sin entrenar: cualquier salida generada es ruido; no usar en producción ni para evaluar calidad.
- Sesgos: no evaluables sin entrenamiento; el tokenizer está orientado a inglés.
- Riesgo de alucinación: no aplicable a la base; aparecerá tras el preentrenamiento.
- Idioma: solo se declara inglés en los metadatos.
- Licencia Apache-2.0 con requisito de atribución adicional; revisar la sección Attribution de la model card.
- El script `train.py` ejecuta código del repositorio: revisar dependencias y scripts antes de lanzarlo.
- La forma 28 x 1792 es una interpolación propia del autor entre los modelos de 360M y 3B; no corresponde a ninguna arquitectura publicada.

## Enlaces
- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- v1 1B: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- v3 1B Elastic: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- v2 50M: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- v2 350M: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- v2 3B: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- v3 3B Elastic: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Paper MobileLLM: arxiv:2402.14905
- Paper referenciado: arxiv:2502.02737
- Paper referenciado: arxiv:2305.13245
- Paper referenciado: arxiv:2405.14591
- Paper referenciado: arxiv:2203.03466
- Paper referenciado: arxiv:2405.18392
