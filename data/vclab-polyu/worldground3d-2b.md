# VCLab-PolyU/WorldGround3D-2B

## Resumen

WorldGround3D-2B es un modelo de visión-lenguaje especializado en *grounding* 3D monocular, desarrollado por VCLab-PolyU (Universidad Politécnica de Hong Kong). Dada una única imagen RGB y un prompt cualquiera —categoría, clic, caja 2D o texto libre—, localiza todos los objetos objetivo y predice sus cajas 3D métricas (centro, tamaño y rotación completa en el marco de la cámara) junto con sus cajas 2D. El modelo se construye sobre el backbone Qwen3.5-2B y sustituye la generación autoregresiva de coordenadas por un decodificador DETR 3D que produce el conjunto completo de objetivos en paralelo.

La propuesta resuelve un problema clásico de la percepción monocular: obtener localización 3D métrica sin depender de nubes de puntos ni de calibración explícita. WorldGround3D acepta intrínsecos de cámara opcionales y, cuando no se proporcionan, estima una cámara canónica mediante una cabeza dedicada. Esto lo hace relevante para robótica, conducción autónoma, anotación automática y agentes encarnados que necesitan responder "¿dónde está en 3D?" a partir de una sola imagen.

El modelo reporta 56,31 ODS en WorldGround3D-Bench (+14,3 sobre el mejor baseline), 35,2 AP3D en Omni3D con prompts de categoría y 38,4 con prompts de caja, además de transferencia zero-shot a Argoverse 2 (46,5 ODS) y ScanNet (55,2 ODS). Se distribuye bajo licencia Apache 2.0 con pesos en safetensors y código de inferencia incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language backbone (Qwen3.5-2B) + decodificador 3D DETR en paralelo |
| Parametros totales | 2B (backbone); total no disponible |
| Parametros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-2B, compuesto por un codificador visual y un LLM híbrido Gated-DeltaNet / full-attention. Los pesos base permanecen congelados y se aplica LoRA all-linear (r=16, α=64) tanto en la torre visual como en la lingüística. Los hidden states de cinco capas uniformemente espaciadas del LLM (1, 6, 11, 16 y 21) se concatenan, se proyectan mediante una capa lineal y RMSNorm hasta una memoria de 1024 dimensiones; los tokens visuales llevan codificación posicional seno-coseno 2D.

El decodificador 3D consta de 6 capas, 16 cabezas y FFN de 4096. Emplea 600 queries aprendidas ancladas a posiciones 2D para prompts de lenguaje, o una query por prompt visual inicializada en el punto o centro de caja. La cabeza de detección produce score de targetness, caja 2D, offset del centro proyectado y profundidad virtual, levantando cada query a 3D métrico a lo largo de su rayo de cámara bajo una focal canónica. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos figuran como no disponibles. El modelo se apoya en las referencias DETR, DAB-DETR, DINO y LoRA.

## Capacidades

- Grounding 3D monocular open-vocabulary: detecta categorías, nombres de cola larga y objetos no vistos en entrenamiento.
- Prompts visuales: un clic (x, y) o una caja 2D se elevan exactamente a una caja 3D, en el orden dado.
- Prompts de texto libre: apariencia, relaciones espaciales, ordenación, intención funcional, consultas multi-hop y composicionales.
- Consultas sin objetivo: devuelve un conjunto vacío en lugar de alucinar una caja.
- Predicción conjunta de caja 2D y caja 3D métrica (centro, tamaño y rotación completa en el marco de la cámara).
- Estimación de intrínsecos de cámara cuando no se proporciona K.
- Detección multi-categoría con una única codificación de imagen compartida.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Anotación automática y pseudo-etiquetado 3D: el modelo genera cajas 3D métricas a partir de imágenes sueltas, lo que permite preetiquetar datasets de interior, exterior o conducción y reducir el coste de anotación manual antes de la revisión humana.
- Robótica de manipulación: un agente encarnado puede consultar "la taza roja sobre la mesa" y recibir la caja 3D con rotación, suficiente para planificar la aproximación y el agarre sin reconstrucción densa de la escena.
- Navegación de agentes móviles: con prompts de intención funcional ("¿qué vehículo transporta pasajeros?") el modelo localiza el objetivo en 3D, útil para planificación de rutas en interiores y exteriores.
- Elevación de detecciones 2D a 3D: cualquier detector 2D puede alimentar sus cajas como prompt visual y obtener la caja 3D métrica correspondiente, aprovechando la ventana de 600 queries para múltiples objetos por imagen.
- Conducción autónoma y análisis de escenas viarias: detección de peatones, señales y vehículos con profundidad métrica y orientación, con transferencia zero-shot verificada en Argoverse 2.
- Reconstrucción y análisis de interiores: inventario 3D de mobiliario y objetos en escenas ScanNet, con transferencia zero-shot reportada, para tareas de modelado o auditoría de espacios.
- Asistentes visuales interactivos: un usuario señala con un clic y el modelo devuelve la caja 3D del objeto señalado, habilitando interfaces de realidad aumentada o robótica asistida.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WorldGround3D-Bench | ODS | 56,31 (+14,3 sobre el mejor baseline) |
| Omni3D (prompts de categoria) | AP3D | 35,2 |
| Omni3D (prompts de caja) | AP3D | 38,4 |
| Argoverse 2 (zero-shot) | ODS | 46,5 |
| ScanNet (zero-shot) | ODS | 55,2 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, dado que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 5,0 GB, lo que sugiere que en fp16 el conjunto (backbone + LoRA + decodificador) puede caber en GPUs con 12-16 GB, aunque esta estimación no está confirmada por el autor.
- GPU recomendadas: no especificadas; por tamaño del backbone (2B) es plausible su ejecución en RTX 4090, A100 o H100, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: probable en tarjetas con suficiente VRAM para un modelo de 2B más el decodificador; no confirmado.
- Opciones de despliegue: el código de inferencia está incluido en el repositorio bajo `inference/`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldGround3D-2B | 2B (backbone) | no disponible | Grounding 3D monocular any-prompt | Apache 2.0 | Hugging Face (preview privada) |
| Omni3D (Cube R-CNN) | no disponible | no aplica | Deteccion 3D en el wild | no disponible | Referencia academica |
| DETR / DINO | no disponible | no aplica | Deteccion 2D end-to-end | no disponible | Referencia academica |

La model card no proporciona una comparativa numérica directa con alternativas de la misma categoría más allá de la mejora de +14,3 ODS sobre el mejor baseline en WorldGround3D-Bench. No se dispone de datos de otros modelos de grounding 3D monocular comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está declarado explícitamente para investigación y desarrollo; el uso en producción no está validado por el autor.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- No se documentan sesgos conocidos, pero al entrenarse sobre datasets de percepción (Omni3D, Argoverse 2, ScanNet) puede heredar sesgos de dominio y de composición de escenas.
- Riesgo de alucinación mitigado parcialmente por consultas sin objetivo que devuelven conjunto vacío, pero no eliminado en escenarios ambiguos.
- La estimación de intrínsecos de cámara cuando no se proporciona K introduce error adicional en la profundidad métrica.
- No se detallan los datos de entrenamiento, el número de tokens ni el proceso de alineación, lo que dificulta evaluar la cobertura y los sesgos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el backbone Qwen3.5-2B tiene su propia licencia (también Apache 2.0 según la model card) que debe respetarse.
- El repositorio se publica en "private preview", por lo que la disponibilidad pública estable no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VCLab-PolyU/WorldGround3D-2B
- Pagina del proyecto: https://polyu-vclab.github.io/WorldGround3D-page/
- Demo online: https://huggingface.co/spaces/VCLab-PolyU/WorldGround3D
- Benchmark: https://huggingface.co/datasets/VCLab-PolyU/WorldGround3D-Bench
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Omni3D (paper): https://arxiv.org/abs/2207.10660
- DETR (paper): https://arxiv.org/abs/2005.12872
- DAB-DETR (paper): https://arxiv.org/abs/2201.12329
- DINO (paper): https://arxiv.org/abs/2203.03605
- LoRA (paper): https://arxiv.org/abs/2106.09685
- Codigo de inferencia: https://huggingface.co/VCLab-PolyU/WorldGround3D-2B/tree/main/inference
- README en chino: https://huggingface.co/VCLab-PolyU/WorldGround3D-2B/blob/main/README_zh.md
