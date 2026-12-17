# Thrillcrazyer/BuddhaWM

## Resumen

BuddhaWM (denominado SunyaWM en la model card) es un modelo de mundo (*world model*) orientado a robótica y planificación visual desarrollado por investigadores de la Universidad Nacional de Pusan y la Universidad Nacional de Changwon (Corea del Sur). A diferencia de los modelos de lenguaje, no genera texto: aprende directamente de píxeles RGB en bruto y planifica mediante la completación conjunta de trayectorias de estado y acción, sin búsqueda tipo CEM ni retropropagación en tiempo de inferencia.

La propuesta central es un transformer Rectified Flow bidireccional que unifica modelado del mundo y planificación en una sola red. El modelo codifica cada fotograma con un ViT-Tiny Siamesa en un latente isotrópico de 192 dimensiones (regularizado hacia una normal estándar mediante SIGReg) y lo empareja con bloques de acción estandarizados sobre una rejilla compartida de 2×T. Un DiT bidireccional de 6 capas denoisa de forma conjunta estados y acciones enmascarados bajo cuatro modos de entrenamiento.

Su relevancia radica en los resultados de control "zero-hint": con una media del 90,8 % de éxito en siete entornos de benchmark, supera a alternativas basadas en DINOv2 (UWM, Diffuser) y a LeWM/LeWAM, manteniendo un coste de planificación bajo (una única resolución ODE por lotes y verificación con el propio modelo). El repositorio ocupa 1,1 GB e incluye checkpoints preentrenados por tarea en formato PyTorch (`.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Rectified Flow bidireccional: codificador ViT-Tiny Siamesa + DiT de 6 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (rejilla temporal 2×T; T=6 en la mayoria de tareas, T=11 en DrawerCleanup) |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo visomotor, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt` por tarea) |

## Arquitectura y entrenamiento

El modelo combina tres componentes. Primero, un codificador visual ViT-Tiny Siamesa que proyecta cada fotograma a un latente de 192 dimensiones regularizado hacia N(0, I) mediante SIGReg (*Isotropic Gauge*), evitando que la calidad de la representación estática determine el rendimiento de control (el artículo describe esto como la "Rank–Control Paradox"). Segundo, un DiT bidireccional de 6 capas que denoisa conjuntamente estados y acciones enmascarados bajo una mezcla de cuatro modos: *goal-conditioned bridging* (30 %), *forward dynamics* (25 %), *inverse dynamics* (15 %) y huecos aleatorios (30 %). Tercero, una atención de fase mutua acoplada (*Mutual Phase-Coupled Attention*) en la que las fases rotatorias acumulan las acciones ejecutadas entre tokens del mundo, vinculando la geometría de atención a las transiciones de control.

La planificación es "zero-hint" y sin retropropagación: se fijan el estado inicial W₀ y el estado objetivo W_goal, se muestrean S puentes candidatos en una única resolución ODE por lotes y se ordenan mediante autoverificación hacia adelante con el mismo modelo. No se emplea búsqueda CEM, ni BPTT en tiempo de inferencia, ni un contador de horizonte oráculo. Los checkpoints publicados se entrenaron entre 20k y 40k pasos (25k para DrawerCleanup), con T=6 en la mayoría de tareas y T=11 en DrawerCleanup. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo etapas de RLHF o DPO (no aplicables a un modelo visomotor de este tipo).

## Capacidades

- Planificación visomotora de trayectorias estado-acción a partir de píxeles RGB en bruto.
- Control *goal-conditioned*: dado un estado inicial y un objetivo visual, genera una secuencia de acciones para alcanzarlo.
- Modelado de dinámica directa (*forward dynamics*) e inversa (*inverse dynamics*) en el mismo transformer.
- Completación de trayectorias con huecos aleatorios (*inpainting* de estados y acciones).
- Planificación sin búsqueda ni retropropagación en tiempo de inferencia (una sola resolución ODE por lotes).
- Autoverificación de candidatos con el propio modelo (*forward self-verification*).
- Soporte multitarea mediante checkpoints especializados por entorno (PushT, TwoRoom, Reacher, Cube, Puzzle 3×3, DrawerCleanup y extensiones).
- No dispone de generación de texto, tool calling, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica de precisión en simulación: en entornos como PushT o Cube, el modelo genera trayectorias de acción que alcanzan el objetivo con tasas de éxito del 95,3 % y 100 % respectivamente, útil para prototipar políticas antes de transferir a hardware real.
- Planificación de alcance y posicionamiento (*Reacher*): con un 99,3 % de éxito, es adecuado para tareas de control continuo donde el efector debe alcanzar una posición objetivo a partir de observaciones visuales.
- Resolución de tareas combinatorias de tipo rompecabezas: en Puzzle 3×3 alcanza un 96,0 %, lo que lo hace apto para planificación de secuencias largas con estados discretos visuales.
- Navegación en entornos con dos habitaciones (*TwoRoom*): con un 98-100 % de éxito, sirve para planificación a horizonte largo (offset 100 / presupuesto 150) en espacios con obstáculos.
- Limpieza de cajones en escenarios de destreza (*DrawerCleanup*, DexMimicGen): aunque su rendimiento es más moderado (47,3 %), es aplicable a tareas multiobjeto donde se requiere coordinación de varios pasos.
- Investigación en modelos de mundo: al ser un modelo pequeño (ViT-Tiny + DiT de 6 capas) y con código abierto, es adecuado como banco de pruebas para estudiar representaciones latentes, atención acoplada a fases y planificación sin búsqueda.
- Evaluación comparativa de algoritmos de planificación visual: los checkpoints por tarea y las métricas zero-hint publicadas permiten reproducir comparativas frente a LeWM, LeWAM, UWM y Diffuser.

## Benchmarks y rendimiento

Tasa media de éxito zero-hint (%) sobre 3 semillas de evaluación (150 episodios por configuración):

| Benchmark (offset / presupuesto) | LeWM (CEM) | Fu's LeWAM (Plan) | Hegde's LeWAM | DINOv2 UWM | DINOv2 Diffuser | SunyaWM |
|---|---:|---:|---:|---:|---:|---:|
| PushT (25 / 50) | 79,3 | 78,7 | 59,3 | 81,3 | 88,7 | **95,3** |
| TwoRoom (25 / 50) | 84,0 | **100,0** | 94,0 | 98,0 | **100,0** | **100,0** |
| TwoRoom (100 / 150) | 8,0 | **98,7** | 93,3 | 85,3 | 93,3 | 98,0 |
| Cube (25 / 50) | 40,7 | 54,7 | 62,7 | 98,0 | 99,3 | **100,0** |
| Puzzle 3×3 (25 / 50) | 16,0 | 46,0 | 64,7 | 70,7 | 80,7 | **96,0** |
| Reacher (25 / 50) | 76,7 | 24,0 | 97,3 | 64,0 | 83,3 | **99,3** |
| DrawerCleanup (50 / 100) | 6,7 | 35,3 | 14,7 | 41,3 | **50,7** | 47,3 |
| **Media de 7 configuraciones** | 44,5 | 62,5 | 69,4 | 76,9 | 85,1 | **90,8** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,1 GB, por lo que un checkpoint individual (ViT-Tiny + DiT de 6 capas) es previsiblemente inferior a 1 GB en precisión completa.
- GPU recomendadas: no se especifican en la información disponible. La carga del checkpoint en el ejemplo oficial usa `device="cuda"`.
- Compatibilidad con GPU de consumo: por el tamaño del backbone (ViT-Tiny + DiT de 6 capas) es razonable esperar que quepa en GPU de consumo (RTX 3060, RTX 4090), aunque no hay cifras oficiales publicadas.
- Opciones de despliegue: el flujo oficial es PyTorch con `huggingface_hub.hf_hub_download` y `load_sunyawm_checkpoint` del repositorio de GitHub. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo visomotor).
- Latencia y throughput: no disponibles. La planificación se realiza en una única resolución ODE por lotes con S candidatos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Contexto / rejilla | Rendimiento (media 7 config.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **SunyaWM (BuddhaWM)** | Rectified Flow bidireccional + ViT-Tiny | no disponible | 2×T (T=6 / T=11) | **90,8 %** | Apache 2.0 | Hugging Face + GitHub |
| LeWM (CEM) | World model con búsqueda CEM | no disponible | no disponible | 44,5 % | no disponible | referencia en paper |
| Fu's LeWAM (Plan) | World model con planificación | no disponible | no disponible | 62,5 % | no disponible | referencia en paper |
| Hegde's LeWAM | World model con planificación | no disponible | no disponible | 69,4 % | no disponible | referencia en paper |
| DINOv2 UWM | Representación DINOv2 + world model | no disponible | no disponible | 76,9 % | no disponible | referencia en paper |
| DINOv2 Diffuser | Representación DINOv2 + difusión | no disponible | no disponible | 85,1 % | no disponible | referencia en paper |

## Limitaciones y advertencias

- Los checkpoints están especializados por tarea: no existe un único modelo generalista que cubra todos los entornos; es necesario seleccionar el `best.pt` correspondiente.
- El rendimiento en DrawerCleanup (47,3 %) es inferior al de DINOv2 Diffuser (50,7 %), lo que indica que las tareas de destreza multiobjeto siguen siendo un punto débil.
- El modelo opera exclusivamente sobre observaciones visuales y acciones; no procesa lenguaje ni instrucciones textuales.
- No se dispone de información sobre sesgos, robustez ante distribución fuera de dominio ni comportamiento con ruido visual.
- La planificación requiere fijar un estado objetivo W_goal; no se describe mecanismo alguno para objetivos especificados de forma abstracta o lingüística.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere que se trata de un lanzamiento reciente con validación externa limitada.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la información disponible no detalla restricciones adicionales sobre los datasets de entrenamiento subyacentes.
- El nombre del repositorio (BuddhaWM) difiere del nombre del modelo en la model card (SunyaWM); conviene verificar la correspondencia al descargar checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/Thrillcrazyer/BuddhaWM
- Hugging Face (modelo referenciado en la card): https://huggingface.co/Thrillcrazyer/SunyaWM
- GitHub: https://github.com/Thrillcrazyer/SunyaWM
- Página del proyecto: https://thrillcrazyer.github.io/SunyaWM
- Página del proyecto (alias): https://thrillcrazyer.github.io/BuddhaWM
- Página del autor: https://thrillcrazyer.github.io
