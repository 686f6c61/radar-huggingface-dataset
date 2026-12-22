# xiaojun666/entia-3s2

## Resumen

ENTIA-3s2 es un modelo del mundo (world model) de tipo "entity-native structured world model" desarrollado por xiaojun666 y publicado como research preview bajo licencia Apache-2.0. A diferencia de los modelos del mundo basados en píxeles o en representaciones latentes estilo JEPA, ENTIA opera directamente sobre un conjunto de entidades con estado físico explícito (posición, orientación, velocidad lineal y angular, parámetros estáticos) y predice el siguiente estado, incluyendo logits de contacto. No recibe imágenes ni etiquetas semánticas de clase como entrada.

El checkpoint principal, `entia_3s2_soup.pt` (v0.2, interno `best_v13`), es un model soup de pesos iguales de cuatro checkpoints cercanos al mejor, y avanza 2 frames físicos por llamada (stride 2, equivalente a 1/30 s), de modo que 30 llamadas cubren 1 segundo a 60 Hz. Con 1.691.911 parámetros y un tamaño de checkpoint de 6,8 MB, es un modelo muy pequeño orientado a investigación y simulación física en MuJoCo, no a propósito general.

Su relevancia actual es acotada pero específica: propone un contrato de entrada/salida estructurado (schema 1.1, 36 dimensiones por entidad más 7 dimensiones globales, hasta 32 entidades) y publica métricas de error de predicción a distintos horizontes (h6, h24, h60, h120) con intervalos de confianza y contratos de verificación ("hard contracts"). Es un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención por "inducing points" (hidden dim 128, 4 capas, 8 cabezas, 32 inducing), predicción estructurada por entidad |
| Parametros totales | 1.691.911 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; opera sobre hasta 32 entidades y horizontes de rollout de hasta 120 pasos (h120) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de física, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`); checkpoint de 6,8 MB |

Datos adicionales del contrato: stride 2 (2 frames físicos por llamada), schema 1.1 (36-D por entidad + 7-D global), máximo 32 entidades, entradas `entity_mask [B,N]` y `time_mask [B,T]`.

## Arquitectura y entrenamiento

ENTIA es un transformer de 4 capas y dimensión oculta 128 con 8 cabezas de atención y 32 puntos inductores, diseñado para procesar un grafo de entidades con estado físico explícito. Cada entidad se representa con 36 dimensiones: 15 estáticas (masa normalizada con `log1p(mass)/log1p(20)`, fricción en [0,1], restitución normalizada por 0,95, amortiguación lineal y angular normalizadas por 0,5, one-hot de tipo dinámico/estático/cinemático, semiejes normalizados por 16 m y one-hot de forma caja/esfera/cilindro/cápsula), 3 de posición en metros en marco mundo, 6 de rotación (rot6), 3 de velocidad lineal en marco mundo, 3 de velocidad angular en marco del cuerpo (rad/s) y 6 de acción (fuerza en N y par en N·m en marco mundo). A esto se añade un vector global de 7 dimensiones (dt, gravedad, uso de gravedad, etc.). La salida incluye posición, cuaternión, velocidad lineal, velocidad angular, logit de contacto y deltas de velocidad lineal y angular; las entidades estáticas quedan bloqueadas.

El entrenamiento se realizó sobre `data/shards_v11`, con 94.534 estados de MuJoCo (la model card se corta en ese punto, por lo que no se dispone del número total de tokens ni de la composición completa del dataset). El checkpoint v0.2 es un model soup de pesos iguales de cuatro checkpoints: `best_v12`, `p5_acted4_stageB`, `post_v11_h30_s1` y `post_v11_h30_p0_s1`. Existe además una variante opcional `entia_3s2_classjoint.pt` entrenada con un fine-tune conjunto `v11 + 20×class`, en la que las etiquetas de clase/material se usaron solo para muestrear escenas de entrenamiento, no como entrada del modelo. No se menciona RLHF ni DPO, lo cual es coherente con un modelo de predicción física sin componente de lenguaje.

## Capacidades

- Predicción de estado físico siguiente para un conjunto de entidades con estado explícito: posición, orientación (cuaternión), velocidad lineal y angular.
- Predicción de logits de contacto entre entidades.
- Predicción de deltas de velocidad lineal y angular (`dv`, `dw`).
- Rollout multi-paso: 30 llamadas equivalen a 1 segundo a 60 Hz; se han evaluado horizontes de hasta 120 pasos.
- Soporte de entidades dinámicas, estáticas y cinemáticas, con bloqueo de entidades estáticas.
- Soporte de máscaras de entidad y de tiempo para lotes con número variable de entidades y pasos.
- No soporta entrada de imagen, texto, audio ni etiquetas semánticas de clase.
- No dispone de tool calling, function calling ni capacidades de agente en el sentido de los LLM.
- Capacidades multilingües: no aplica.

## Casos de uso

- Simulación física rápida en bucle cerrado para MuJoCo: el modelo puede sustituir al simulador en pasos de rollout de 2 frames (1/30 s) cuando se necesita evaluar políticas de control con menor coste computacional que la simulación completa, gracias a sus 1,69 M de parámetros y checkpoints de 6,8 MB.
- Planificación basada en modelo (model-based RL): integrar el rollout de 30 pasos (1 s a 60 Hz) dentro de un planificador para predecir consecuencias de acciones de fuerza y par antes de ejecutarlas en el simulador real.
- Detección temprana de contacto en escenas de manipulación: los logits de contacto permiten anticipar colisiones entre entidades en horizontes cortos (h6, con error de 0,675 en el split frozen), útil para control de agarre o evitación.
- Generación de datos sintéticos de trayectorias: usar el modelo para producir rollouts etiquetados de posición y velocidad a partir de estados iniciales, como aumento de datos para entrenar políticas o estimadores de estado.
- Validación de contratos de física en pipelines de investigación: los 14/14 (v0.1) y 15/15 (v0.2) hard contracts PASS permiten usar el modelo como test de regresión de consistencia física en desarrollos de simulación.
- Evaluación comparativa de world models estructurados: el contrato de entrada/salida schema 1.1 y las métricas publicadas con intervalos de confianza permiten reproducir y comparar variantes (por ejemplo, `entia_3s2.pt` frente a `entia_3s2_classjoint.pt`) en escenas con y sin condicionamiento de clase.
- Escenas con condicionamiento de clase: la variante `entia_3s2_classjoint.pt` reduce el error en el split class heldout un 15,0% (de 10,711 a 9,102) a cambio de un ~1,1% en frozen h60, adecuada cuando las escenas se parecen al piloto class-conditioned.

## Benchmarks y rendimiento

Evaluación del modelo principal `entia_3s2.pt` (todos los splits con stride 2 y frames pares emparejados; valores de error en cm):

| split | h6 | h24 | h60 | h120 |
|---|---:|---:|---:|---:|
| frozen 72 · horizon=60 full windows | 0.675 | 3.249 | 9.881 | — |
| frozen 72 · horizon=120 early | 0.345 | 2.481 | 10.636 | 22.968 |
| independent audit 102 · matched even | 0.491 | 3.432 | 13.453 | 30.304 |
| heldout v12 (168) · h60 | 0.625 | 4.429 | 16.643 | — |
| heldout class (111) · h60 | 0.590 | 3.050 | 10.711 | — |

Comparación con el modelo anterior ENTIA-3 (best_v11) en frozen:

| Métrica | best_v11 | entia_3s2.pt | Cambio | IC 95% bootstrap emparejado |
|---|---:|---:|---:|---|
| horizon60 h60 | 10.793 | 9.881 | −8.46% | [−10.31, −6.63]% (67 victorias / 5 derrotas) |
| horizon120 h60 | 11.330 | 10.636 | −6.13% | [−9.58, −2.44]% |
| audit102 h60 | 14.152 | 13.453 | −4.94% | [−9.29, −0.73]% |
| audit102 h120 | 32.099 | 30.304 | −5.6% | no disponible |

Comparación del model soup v0.2 (`entia_3s2_soup.pt`) frente a v0.1 (`best_v12`) en frozen h60: 9.814 cm, −0.67% (IC 95% emparejado [−1.08, −0.27]%, 54 victorias / 18 derrotas); frozen h120 early: 10.573/22.820; audit102: 13.327/29.953; 15/15 hard contracts PASS. La model card advierte que la mejora es inferior al 1% y que h24, v12 y los slices de clase quedan planos o ligeramente peores.

Comparación de la variante class-joint:

| Modelo | frozen h60 | frozen h120 | v12 heldout | class heldout |
|---|---:|---:|---:|---:|
| `entia_3s2.pt` (principal) | 9.881 | 22.968 | 16.643 | 10.711 |
| `entia_3s2_classjoint.pt` | 9.989 | 23.227 | 16.734 | 9.102 (−15.0%) |

La model card advierte explícitamente de que 9.881 no debe leerse como error esperado en general: el split frozen 72 es más fácil que el audit (13,45) y que los slices heldout/OOD. Tampoco se hace ninguna afirmación de SOTA ni comparación head-to-head con modelos JEPA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.691.911 parámetros y checkpoint de 6,8 MB, el modelo cabe holgadamente en cualquier GPU consumer y en CPU. La memoria real vendrá dominada por el tamaño del lote y el número de entidades (máximo 32) y pasos de rollout.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte PyTorch (incluidas RTX 3060, RTX 4090, A100, H100) es sobrada. El ejemplo de inferencia funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch directo mediante el paquete `vwmodel` incluido en `code/` (importable con `sys.path.insert(0, "code")` o instalable con `pip install -e code --no-deps`). Dependencias: PyTorch y numpy (instalar el wheel CUDA/CPU correspondiente). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card solo indica la relación temporal: 30 llamadas = 1 segundo a 60 Hz (stride 2, 1/30 s por llamada).

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a modelos del mundo comparables (por ejemplo, modelos JEPA o world models basados en píxeles). La model card indica explícitamente que no se hace ninguna comparación head-to-head con JEPA ni afirmación de SOTA. La única comparación disponible es interna, frente a la versión anterior ENTIA-3 (best_v11):

| Modelo | Parámetros | Contexto / horizonte | Error frozen h60 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ENTIA-3 (best_v11) | no disponible | evaluado hasta h120 | 10.793 | no disponible | versión anterior |
| `entia_3s2.pt` (v0.1, best_v12) | 1.691.911 | h120 | 9.881 | Apache-2.0 | Hugging Face |
| `entia_3s2_soup.pt` (v0.2, best_v13) | 1.691.911 | h120 | 9.814 | Apache-2.0 | Hugging Face |
| `entia_3s2_classjoint.pt` | 1.691.911 | h120 | 9.989 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un research preview, no un motor de física de propósito general; la propia model card pide leer la sección de alcance y limitaciones antes de usarlo.
- No acepta píxeles ni imágenes: requiere un estado físico estructurado como entrada, lo que limita su uso a entornos donde ese estado esté disponible (por ejemplo, MuJoCo).
- No hay entrada de clase semántica ni de material en el tensor; las etiquetas de clase solo se usaron para muestrear escenas de entrenamiento en la variante class-joint.
- El error de 9.881 cm en frozen h60 no es representativo en general: el audit independiente da 13,453 y los slices heldout/OOD llegan a 16,643.
- En horizontes muy cortos (h6) el modelo es ligeramente peor que la versión anterior (0,675 frente a 0,682; early-horizon 0,345 frente a 0,321).
- La mejora del model soup v0.2 es inferior al 1% y algunos slices (h24, v12, clase) quedan planos o ligeramente peores.
- La model card se interrumpe en la descripción del dataset de entrenamiento (`data/shards_v11`, 94.534 estados MuJoCo), por lo que no se conoce la composición completa ni el número total de tokens.
- No se han publicado datos de sesgos, alucinación o comportamiento fuera de distribución más allá de los splits heldout/OOD mencionados.
- No se especifican requisitos de hardware ni latencias medidas.
- La licencia Apache-2.0 permite uso comercial, pero el estado de research preview y la ausencia de garantías de rendimiento fuera de los splits evaluados desaconsejan su uso en producción sin validación propia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repo está incompleto; el archivo `UPLOAD_CHECKLIST.md` indica qué queda pendiente antes de la publicación pública.

## Enlaces

- Hugging Face: https://huggingface.co/xiaojun666/entia-3s2
- Código (GitHub): https://github.com/WmjXiaoJun/VWModel
- Archivos incluidos en el repo: `entia_3s2_soup.pt`, `entia_3s2.pt`, `entia_3s2_classjoint.pt`, `config.json`, `eval_results.json`, `inference_example.py`, `requirements.txt`, `code/`, `demo/index.html`, `docs/`, `UPLOAD_CHECKLIST.md`
- Paper, blog o demo online: no disponibles
