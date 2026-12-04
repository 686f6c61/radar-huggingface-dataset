# RCaz/lejepa-id-repro-encoders

## Resumen

`RCaz/lejepa-id-repro-encoders` no es un modelo de lenguaje, sino una coleccion de 64 checkpoints de encoders entrenados como reproduccion a escala reducida del articulo "When Does LeJEPA Learn a World Model?" (Klindt, LeCun y Balestriero, arXiv:2605.26379). El objetivo del trabajo original es estudiar bajo que condiciones el objetivo LeJEPA (una variante auto-supervisada basada en regularizacion de la covarianza, SIGReg) aprende una representacion identificable de las variables latentes de un "world model" generativo, es decir, si el encoder recupera las variables reales del proceso subyacente.

Los encoders son redes MLP muy pequenas (entrada de 2 dimensiones, tres capas ocultas de 256 unidades con activacion GELU y salida de 2 dimensiones), o bien encoders de acoplamiento inverso estilo RealNVP de 4 capas con tanh. Se entrenan sobre latentes muestreados en linea con transiciones de Ornstein-Uhlenbeck, no sobre texto ni imagenes. El repositorio sirve como material de reproducibilidad: permite reentrenar, inspeccionar y verificar los teoremas 5.1, 5.2 y 5.3 del paper.

Su relevancia es metodologica, no de aplicacion directa: aporta evidencia empirica sobre la identificabilidad de representaciones en modelos del mundo y sobre el comportamiento de distintas funciones de perdida (LeJEPA con SIGReg, VICReg con blanqueamiento, InfoNCE) segun la forma de la distribucion latente. No debe confundirse con un modelo generativo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (2-256-256-256-2) con GELU; variante encoder de acoplamiento inverso estilo RealNVP (4 capas, tanh) |
| Parametros totales | No disponible (redes de juguete, orden de ~200 mil parametros por encoder MLP) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 2 dimensiones, sin secuencias) |
| Tipos de cuantizacion | No disponible (checkpoints en `.pt` de PyTorch, no pensados para cuantizacion) |
| Idiomas soportados | No aplica (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dict de PyTorch) |

## Arquitectura y entrenamiento

La arquitectura MLP sigue el encoder del apendice H del paper: `Linear(2,256) → GELU → Linear(256,256) → GELU → Linear(256,256) → GELU → Linear(256,2)`. Para los experimentos con mezcla RealNVP se usa un encoder de acoplamiento inverso emparejado con 4 capas de coupling y activacion tanh. El entrenamiento emplea AdamW con tasa de aprendizaje 3e-3 (10 000 pasos constantes seguidos de decaimiento coseno), batch de 256 y 20 000 pasos. La perdida es la de LeJEPA: una combinacion `λ·SIGReg + (1−λ)·alignment`, con latentes muestreados en linea (gaussianos o normal generalizada, varianza unitaria) y transiciones de Ornstein-Uhlenbeck `z′ = ρz + √(1−ρ²)η`.

El inventario de 64 checkpoints cubre tres familias de experimentos: 12 runs `forward_*` que varian la funcion de mezcla (espiral, banana, sinusoide, NVP) con 3 semillas y ρ=0.95; 36 runs `uniq_*` que cruzan el objetivo (LeJEPA/SIGReg, VICReg con blanqueamiento, InfoNCE) con la forma latente α ∈ {0.5, 1, 2, 4, 8, 32} y 2 semillas; y 16 runs `grid_*` que barren λ ∈ {1e-4, 1e-3, 1e-2, 0.5} y ρ ∈ {0.8, 0.9, 0.95, 0.99}. Cada checkpoint guarda `{z, h, z_grid, h_grid, model_state_dict}`: latentes verdaderos, embeddings, rejilla de evaluacion y pesos.

## Capacidades

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene capacidades conversacionales.
- Aprende una representacion bidimensional identificable de un proceso latente sintetico (world model de juguete).
- Permite evaluar empiricamente la recuperacion de latentes mediante R² entre embeddings `h` y latentes verdaderos `z`.
- Sirve para comparar objetivos de aprendizaje auto-supervisado (LeJEPA/SIGReg frente a VICReg-whitening e InfoNCE) en regimenes gaussianos y no gaussianos.
- Permite auditar el bound teorico del teorema 5.3 (Procrustes centrado + δ crudo con tolerancia del 0,1 %).
- No soporta tool calling, function calling, agentes, vision ni audio.
- No tiene capacidades multilingues ni modo de razonamiento (thinking mode).

## Casos de uso

- Reproduccion academica del paper: cargar los checkpoints y recalcular las metricas R² para verificar los resultados reportados (0.985–0.986 en espiral/banana/sinusoide, 0.99999 en NVP).
- Estudio de identificabilidad: analizar como varia la recuperacion de latentes al cambiar la forma de la distribucion (α) y confirmar el colapso en α=0.5 para LeJEPA (R²=0.67) frente a VICReg (0.001).
- Comparacion de funciones de perdida: usar los runs `uniq_*` para contrastar SIGReg, blanqueamiento VICReg e InfoNCE bajo el mismo protocolo de entrenamiento y semillas.
- Audicion del bound teorico: emplear la rejilla `z_grid`/`h_grid` y los pesos guardados para replicar el chequeo del teorema 5.3 con Procrustes centrado.
- Docencia y divulgacion: servir como ejemplo minimo y ejecutable de un experimento de representaciones auto-supervisadas sin necesidad de GPUs ni datasets grandes.
- Punto de partida para nuevas mezclas: reutilizar el codigo de entrenamiento y cambiar la funcion de mezcla (por ejemplo, una espiral deformada) para explorar condiciones de identificabilidad no cubiertas.
- Validacion de pipelines de ML: usar los 64 checkpoints como suite de regresion para comprobar que una implementacion de SIGReg reproduce los resultados esperados.

## Benchmarks y rendimiento

| Experimento | Metrica | Resultado |
|---|---|---|
| Thm 5.1 (forward) | R²(h→z) espiral/banana/sinusoide | 0.985–0.986 |
| Thm 5.1 (forward) | R²(h→z) NVP | 0.99999 |
| Thm 5.1 (forward) | Runs por encima de 0.96 | 12/12 |
| Thm 5.2 (uniqueness) | LeJEPA, pico en α=2 (gaussiano) | 0.985 |
| Thm 5.2 (uniqueness) | LeJEPA, α=0.5 | 0.67 |
| Thm 5.2 (uniqueness) | VICReg-whitening, α=0.5 | 0.001 |
| Thm 5.3 (bound) | Filas LeJEPA que cumplen el bound auditado | 37/37 |
| Thm 5.3 (bound) | Violaciones totales | 11 (todas VICReg-whitening en mundos no gaussianos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para cargar cualquier checkpoint individual en CPU o GPU.
- GPU recomendadas: ninguna en particular; el entrenamiento y la evaluacion caben en CPU, y una GPU consumer (por ejemplo, RTX 3060 o superior) acelera los 20 000 pasos de entrenamiento.
- Cabe en cualquier GPU consumer y en la mayoria de entornos sin GPU.
- Opciones de despliegue: PyTorch nativo (los checkpoints son state dicts `.pt`); no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el coste computacional es despreciable frente a un LLM.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RCaz/lejepa-id-repro-encoders | Encoders MLP/RealNVP de juguete | No disponible (~200 mil por MLP) | No aplica | MIT | Hugging Face |
| klindtlab/lejepa-identifiability | Repositorio oficial del paper (codigo, no pesos publicados como modelo) | No disponible | No aplica | MIT | GitHub |
| Encoders VICReg / InfoNCE equivalentes | Encoders MLP de juguete bajo otros objetivos | No disponible | No aplica | No disponible | No disponible |

No se conocen modelos comparables de la misma categoria publicados como checkpoints en Hugging Face; la comparativa mas directa es con el repositorio oficial del paper.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo utilizable: no procesa texto, imagenes ni audio.
- Entrenado exclusivamente sobre datos sinteticos bidimensionales; no generaliza a dominios reales.
- Los resultados son de escala reducida y pueden no trasladarse a encoders de mayor capacidad ni a datasets reales.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero los checkpoints no deben interpretarse como evidencia de identificabilidad en otros regimenes no evaluados.
- Sesgos conocidos: los resultados dependen de la eleccion de mezcla, forma latente y semillas; el paper y la reproduccion cubren un conjunto acotado de condiciones.
- Licencia MIT: permite uso comercial y modificacion, pero el trabajo deriva del repositorio oficial `klindtlab/lejepa-identifiability`, tambien MIT; conviene citar el paper original.
- Para produccion: no apto como componente de sistemas de atencion al cliente, generacion de codigo ni pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RCaz/lejepa-id-repro-encoders
- Paper: https://arxiv.org/abs/2605.26379
- Repositorio oficial: https://github.com/klindtlab/lejepa-identifiability
- Informe completo: https://huggingface.co/buckets/RCaz/lejepa-id-repro
- Dataset de resultados: https://huggingface.co/datasets/RCaz/lejepa-id-repro-results
- Dashboard de entrenamiento: https://huggingface.co/spaces/RCaz/lejepa-identifiability-repro-trackio
- Traza de sesion: https://huggingface.co/buckets/RCaz/lejepa-id-repro/resolve/main/session-trace.md
- Conversacion cruda: https://huggingface.co/datasets/RCaz/hf-chat-traces/resolve/main/e1e76081.jsonl
