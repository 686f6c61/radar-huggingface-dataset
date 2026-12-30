# tjarvis91/qovaryx-50m-scratch-base-v2

## Resumen

Qovaryx 50M scratch base v2 es un modelo de lenguaje de tipo decoder-only con arquitectura Llama que publica el usuario tjarvis91 en Hugging Face. Su rasgo distintivo es que sus 50.055.552 parámetros son pesos aleatorios sin entrenar: el repositorio funciona como punto de partida reproducible para experimentos de preentrenamiento desde cero, no como un modelo generativo utilizable.

Incluye una arquitectura documentada de 24 capas y anchura 384 con contexto de 2.048 tokens, un tokenizador byte-level BPE de 32.000 entradas con marcadores de chat y herramientas, pesos en safetensors en float32 y un script de entrenamiento inicial en PyTorch. Todo se carga con las clases estándar `LlamaForCausalLM` de transformers, sin ejecutar código remoto del repositorio.

Su relevancia es metodológica: permite iniciar un preentrenamiento con inicialización documentada, tokenizador propio y receta de referencia en un entorno seguro, evitando archivos pickle y código personalizado. La licencia Apache 2.0 con atribución facilita su reutilización en investigación y en desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (pre-norm RMSNorm, RoPE, SwiGLU, atención con grouped-query attention, embeddings atados) |
| Parámetros totales | 50.055.552 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (base RoPE 10.000) |
| Tipos de cuantización | no disponible (los pesos publicados están en float32; el repositorio no documenta cuantizaciones) |
| Idiomas soportados | inglés (etiqueta `en` en el Hub) |
| Licencia | Apache 2.0 con atribución |
| Formato de pesos | safetensors (float32) |

Detalles adicionales de la arquitectura: 24 capas, anchura 384, 6 cabezas de atención y 2 cabezas KV (head size 64), anchura de feed-forward 1.024. El embedding atado supone 12.288.000 parámetros, el 24,5 % del total. El tokenizador tiene 32.000 entradas byte-level BPE, con marcadores de chat y herramientas y 8 identificadores libres.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only estándar de la familia Llama, sin capas ni cabezas adicionales: se descartaron QK-norm, mezcla de expertos, atención latente multi-cabeza y optimizadores de la familia Muon. La inicialización sigue una desviación de 1/√fan-in, con los escritores residuales escalados por 1/√(2 × capas) y el embedding a 0,5/√anchura. Respecto a la versión v1 del mismo tamaño, se pasa de 12 capas y anchura 512 a 24 capas y anchura 384, con contexto ampliado de 1.024 a 2.048 tokens.

No ha habido entrenamiento: los pesos son de inicialización aleatoria y el autor no hace ninguna afirmación de calidad ni publica benchmarks. El repositorio incluye un script `train.py`, un `train_config.json` con receta AdamW en fp32 como referencia y un `verify_base.py` que comprueba la carga, el recuento de parámetros y la pasada forward inicial. La receta incluida realiza 20 pasos de optimización sobre un corpus de muestra incluido, solo como prueba de humo, y no evalúa calidad. No se documenta el número de tokens ni la composición de dataset porque no existe fase de entrenamiento.

## Capacidades

- Ninguna capacidad de generación de texto útil: los pesos son aleatorios y el modelo no produce lenguaje coherente.
- No tiene razonamiento, código ni matemáticas aprendidos por entrenamiento.
- Carga segura con `AutoModelForCausalLM` y `AutoTokenizer` de transformers mediante las clases estándar de Llama, sin `trust_remote_code` y sin pickle.
- Tokenizador byte-level BPE de 32.000 entradas con marcadores de chat y de herramientas listo para usar en preentrenamiento y ajuste posterior.
- Punto de partida para preentrenamiento: inicialización reproducible, arquitectura documentada y script de entrenamiento con configuración editable.
- No incluye soporte de tool calling ni de agentes en funcionamiento; los marcadores del tokenizador son solo reservas para futuros ajustes.
- Idiomas soportados: el tokenizador byte-level es funcional sobre cualquier texto, pero el modelo no ha aprendido ningún idioma.

## Casos de uso

- Investigación en inicialización y escalado: sirve para replicar experimentos controlados sobre la relación entre profundidad y anchura por debajo de mil millones de parámetros, ya que la inicialización y la arquitectura están documentadas de forma explícita.
- Ablaciones de preentrenamiento: al partir de pesos idénticos y reproducibles, permite comparar recetas de datos, optimizadores o tasas de aprendizaje en condiciones controladas y sin sesgos procedentes de un modelo preentrenado.
- Desarrollo de tokenizadores: el tokenizador de 32.000 entradas con marcadores de chat y herramientas y 8 identificadores libres permite probar estrategias de tokenización o de especialización de tokens antes de invertir en un entrenamiento mayor.
- Integración segura en pipelines: al cargarse con `LlamaForCausalLM` estándar y safetensors, se puede integrar en infraestructura de entrenamiento existente sin revisar ni ejecutar código del repositorio, lo que simplifica las auditorías de dependencias.
- Base para ajuste con instrucciones en un entorno académico: equipos con pocos recursos pueden preentrenar este modelo de 50 millones de parámetros en un corpus pequeño en una sola GPU y luego aplicar SFT para tareas concretas con ventana de 2.048 tokens.
- Pruebas de infraestructura y depuración: un modelo de este tamaño y en fp32 se usa habitualmente para validar scripts de entrenamiento, pipelines de datos o herramientas de evaluación antes de lanzar modelos de cientos de millones de parámetros.
- Evaluación de técnicas de optimización de inferencia: su arquitectura estándar, sin módulos especiales, lo convierte en un banco de pruebas limpio para medir efectos de cuantización, atención lineal o decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no realiza ninguna afirmación de calidad ni de rendimiento, ya que los pesos son de inicialización aleatoria.

## Requisitos de hardware

- El script de entrenamiento incluido usa una receta AdamW con fp32 como maestro; el autor advierte de que requiere memoria suficiente para esa receta, sin cifra concreta disponible.
- Con 50 millones de parámetros en fp32, el modelo ocupa unos 200 MB en disco y una cantidad equivalente de memoria durante la carga; el repositorio completo pesa 0,2 GB.
- Inferencia en GPU: cabe en cualquier GPU de consumo actual, incluida una GTX 1060 o superior con 4 GB de VRAM, dado el tamaño de los pesos.
- Entrenamiento real: un tamaño de lote y una secuencia de 2.048 tokens son manejables en tarjetas de consumo robustas como una RTX 3090 o 4090; no hay datos oficiales de VRAM para entrenamiento.
- GPU de centro de datos recomendadas si se realizan entrenamientos prolongados: A100 o H100 para mayor throughput, aunque no son necesarias para este tamaño.
- Opciones de despliegue: carga directa con transformers; el Hub incluye la etiqueta `text-generation-inference`; cuantización mediante herramientas externas como llama.cpp o Ollama no está documentada en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo, por lo que la comparación se limita a características estructurales con otros modelos pequeños de punto de partida o de tamaño comparable.

| Modelo | Parámetros | Capas × anchura | Contexto | Licencia | Comentario |
|---|---|---|---|---|---|
| Qovaryx 50M scratch base v2 | 50.055.552 | 24 × 384 | 2.048 | Apache 2.0 | Pesos aleatorios sin entrenar |
| Qovaryx 50M scratch base v1 | mismo orden (50M) | 12 × 512 | 1.024 | Apache 2.0 | Requiere `trust_remote_code` y archivo pickle |
| Qovaryx 350M scratch base v2 | 350M | no disponible | no disponible | Apache 2.0 | Misma familia, misma filosofía de pesos sin entrenar |
| SmolLM2-135M | 135M | 30 × 576 | no disponible | Apache 2.0 | Modelo entrenado; referencia citada por el autor para la elección de profundidad |

Entre los modelos monitorizados del mismo autor también figuran las variantes v3 Elastic (1B y 3B) con peso experimental, pero no se dispone de detalles técnicos en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo genera texto incoherente y no debe utilizarse en producción ni en ninguna tarea que espere respuestas correctas.
- No hay sesgos medidos ni evaluación porque no existe entrenamiento; cualquier sesgo aparecerá según los datos que se usen en el preentrenamiento posterior.
- El riesgo de alucinación no aplica en el estado actual, pero será responsabilidad del usuario gestionarlo tras entrenar.
- El tokenizador cubre cualquier texto a nivel de bytes, pero la ventana de contexto de 2.048 tokens es reducida para tareas conversacionales o de razonamiento extenso.
- La licencia es Apache 2.0 con cláusula de atribución; se debe consultar la sección de atribución del repositorio original antes del uso comercial.
- La receta de entrenamiento incluida es solo una prueba de humo de 20 pasos sobre un corpus de muestra y no constituye una guía de calidad; el usuario debe configurar los hiperparámetros para una ejecución real.
- El repositorio incluye scripts ejecutables (`verify_base.py`, `train.py`); aunque la carga del modelo no ejecuta código remoto, los scripts deben revisarse y ejecutarse solo en entornos de confianza.
- La etiqueta del Hub indica `inference: false`, de modo que no está habilitada la inferencia en la infraestructura del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- v1 del mismo tamaño: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Familia scratch base: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2 , https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2 , https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Variantes v3 Elastic: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental , https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Documentación interna del repositorio: `TRAINING.md` y `DESIGN.md`
- Referencias citadas por el autor (arXiv): arxiv:2402.14905, arxiv:2502.02737, arxiv:2305.13245, arxiv:2405.14591, arxiv:2203.03466, arxiv:2405.18392
