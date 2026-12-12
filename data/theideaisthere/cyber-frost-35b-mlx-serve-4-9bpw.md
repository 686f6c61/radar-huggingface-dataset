# theideaisthere/Cyber-Frost-35B-MLX-Serve-4.9bpw

## Resumen

Cyber-Frost-35B-MLX-Serve-4.9bpw es un empaquetado cuantizado del modelo Cyber-Frost-35B de Blackfrost-AI, que a su vez deriva del Qwen/Qwen4-35B-A3B. Lo publica el usuario theideaisthere y está pensado para su uso con la librería mlx-serve sobre hardware Apple Silicon. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 40 capas, dimensión oculta de 2048, 256 expertos enrutados y enrutamiento top-8, orientado a tareas de ciberseguridad y red-team, y con capacidad de visión (pipeline image-text-to-text).

Este pack concreto aplica una cuantización de 4 bits calibrada con una matriz de importancia (imatrix) sobre los pesos BF16 originales, manteniendo el resto de componentes en 8 bits o BF16. El resultado ocupa 45,99 GB en disco, de los cuales 22,95 GB se cargan en memoria (el resto es un sidecar de n-gramas mapeado en memoria). Es relevante para quienes quieran ejecutar el modelo en equipos con memoria unificada de Apple sin renunciar a la cabeza de borrador MTP ni a la torre de visión.

El modelo base suma 36.342.803.091 parámetros reales según los safetensors, aunque al ser MoE solo una fracción (top-8 de 256 expertos) se activa por token. La licencia es Apache 2.0 y la fecha de creación del repo es diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE con atención lineal gated-delta y atención completa con indexador QSA) |
| Parametros totales | 36.342.803.091 |
| Parametros activos | top-8 de 256 expertos enrutados (no se publica el cómputo exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits g8 en expertos enrutados; 8 bits g16 en el resto de pesos cuantizados; BF16 en routers, norms y conv1d; sidecar n-gramas 8 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mlx-serve) |

## Arquitectura y entrenamiento

El modelo base es un `qwen4_moe` de 40 capas con hidden 2048 y 256 expertos enrutados con top-8. Treinta de las capas usan una ruta de atención lineal gated-delta (GDN) y las otras diez usan atención completa con un indexador QSA. Incorpora además hiper-conexiones, embeddings n-gram y una cabeza MTP (multi-token prediction) de borrador con 70 tensores. La torre de visión añade 446.571.248 valores en BF16.

El pack cuantizado se generó con la herramienta iQ-MLX aplicando una imatrix recogida sobre los propios pesos BF16 del checkpoint, con 402.618 tokens y una composición de agente 100.344, código 101.281, prosa 100.804 y matemáticas 100.189 (el código representa el 25,2%). La calibración usó búsqueda de mínimos cuadrados ponderados por la activación media al cuadrado por canal de entrada, con refinamiento alterno de códigos y pares (escala, sesgo). Los expertos enrutados son el único bloque a 4 bits (120 tensores, 89,8% de los valores cuantizados); hiper-conexiones, proyecciones GDN, experto compartido, atención completa, indexador QSA, PLE, lm_head, embeddings y cabeza MTP quedan a 8 bits g16, y routers, norms, conv1d y block_inject_weight en BF16. No se aplica delta sobre el modelo fuente: la única diferencia es la cuantización. El informe del conversor indica `weighted 605 / plain 20`.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline image-text-to-text).
- Comprensión de imágenes gracias a la torre de visión incluida en el pack.
- Razonamiento y tareas de ciberseguridad y red-team, según el ajuste del modelo base Cyber-Frost.
- Soporte de tool calling y function calling: el tag y la composición del corpus (agente y código) lo indican, aunque no se detalla el formato exacto.
- Razonamiento multi-paso y uso como agente, coherente con la porción de agente del corpus de calibración.
- Capacidades multilingües: no se especifican idiomas en la información disponible.
- Cabeza MTP (multi-token prediction) conservada para decodificación especulativa.
- Embeddings n-gram como sidecar para mejorar la generación.

## Casos de uso

- Análisis de tráfico y logs de seguridad: el ajuste cyber del modelo base y su ventana de contexto (no publicada) permiten resumir y correlacionar eventos de red en conversaciones multi-turno.
- Red-team asistido: generación de hipótesis de ataque, payloads de prueba y revisión de superficies expuestas, apoyándose en la porción de código del ajuste.
- Revisión de código con componente visual: al aceptar image-text-to-text, puede analizar capturas de paneles o diagramas junto con el código asociado.
- Asistente de agentes con tool calling: integrado en pipelines que requieran llamadas a funciones y razonamiento multi-paso, aprovechando la cabeza MTP para acelerar la decodificación.
- Despliegue local en Apple Silicon: con 22,95 GB de conjunto residente, cabe en equipos con memoria unificada de 32 GB o más, útil para entornos de desarrollo sin GPU dedicada.
- Generación de documentación técnica y prosa: la mezcla de prosa y matemáticas del corpus de calibración respalda tareas de redacción técnica.
- Experimentación en investigación de cuantización: el pack sirve como referencia reproducible de cuantización imatrix con política por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 22,95 GB de conjunto residente; 45,99 GB en disco (incluye sidecar de n-gramas de 23,04 GB mapeado en memoria).
- Hardware objetivo: Apple Silicon con memoria unificada; requiere mlx-serve ≥ 26.11.4.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por mlx-serve, que es específico de MLX/Apple.
- Cabe en equipos Apple con 32 GB de memoria unificada o superior; con 24 GB no hay margen suficiente.
- Despliegue: `mlx-serve --model theideaisthere/Cyber-Frost-35B-MLX-Serve-4.9bpw --serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-MLX-Serve-4.9bpw | 36,3 B (MoE) | no disponible | 4/8 bits MLX | Apache 2.0 | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 36,3 B (MoE) | no disponible | BF16 | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35 B (MoE, A3B) | no disponible | BF16 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 4 bits de los expertos enrutados puede degradar tareas sensibles al detalle numérico o de código, aunque la imatrix incluyó un 25,2% de código.
- El sidecar de n-gramas de 23,04 GB debe estar presente; sin él el pack no funciona como se describe.
- Dependencia estricta de mlx-serve ≥ 26.11.4 y de hardware Apple Silicon; no es portable a CUDA.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingües o de contexto largo.
- Riesgo de alucinación inherente al modelo base; el ajuste cyber puede producir contenido ofensivo si se usa fuera de entornos controlados de red-team.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B, no indicada aquí.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Cyber-Frost-35B-MLX-Serve-4.9bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
