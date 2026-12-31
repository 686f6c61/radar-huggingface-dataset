# Thrillcrazyer/SunyaWM

## Resumen

SunyaWM es un modelo del mundo y de acción (world–action model) de extremo a extremo, desarrollado por investigadores de la Pusan National University y la Changwon National University (Corea del Sur). Aprende directamente de píxeles RGB sin representaciones preentrenadas y planifica mediante «joint trajectory completion»: en lugar de búsqueda tipo CEM o backpropagation en tiempo de inferencia, rellena conjuntamente estados y acciones entre un estado inicial y un objetivo.

El modelo acopla un codificador ViT-Tiny siames que proyecta cada fotograma en un latente isotrópico de 192 dimensiones (regularizado hacia una normal estándar mediante SIGReg) con un transformer DiT bidireccional de 6 capas entrenado con Rectified Flow enmascarado en cuatro modos: puente condicionado a objetivo (30 %), dinámica forward (25 %), dinámica inversa (15 %) y huecos aleatorios (30 %). La atención incorpora fases rotatorias acopladas que acumulan las acciones ejecutadas entre tokens del mundo, de modo que la geometría de la atención depende directamente de las transiciones de control.

Su relevancia radica en el hallazgo que los autores denominan «Rank–Control Paradox»: una mejor calidad de representación estática (mayor rango efectivo o decodificabilidad lineal del estado) no implica mejor control. Con planificación sin pistas («zero-hint»), sin búsqueda y sin BPTT, SunyaWM alcanza un 90,8 % de éxito medio en siete entornos de control, frente al 85,1 % de DINOv2 Diffuser y el 69,4 % de Hegde's LeWAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador ViT-Tiny siames + DiT bidireccional de 6 capas con Rectified Flow enmascarado y atención de fase acoplada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de cuadricula $T$ por tarea: $T{=}6$ en la mayoria de tareas, $T{=}11$ en DrawerCleanup) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `float`, sin versiones GGUF/quantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de visión y control robótico, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

SunyaWM es un modelo relacional de mundo y acción totalmente end-to-end. Cada fotograma se codifica con un ViT-Tiny siames en un latente de 192 dimensiones regularizado hacia $\mathcal{N}(0, I)$ (SIGReg), que se combina con bloques de acción estandarizados sobre una cuadricula compartida de $2 \times T$. Un DiT bidireccional de 6 capas denoisa de forma conjunta estados y acciones enmascarados mediante Rectified Flow, con cuatro modos de enmascaramiento durante el entrenamiento: puente condicionado a objetivo (30 %), dinámica forward (25 %), dinámica inversa (15 %) y huecos aleatorios (30 %). La atención de fase mutua acumula las acciones ejecutadas entre tokens del mundo mediante fases rotatorias, acoplando la geometría de la atención a las transiciones de control.

La planificación es «zero-hint» y sin backpropagation: se fijan el estado inicial $W_0$ y el objetivo $W_{\text{goal}}$, se muestrean $S$ puentes candidatos en una única resolución ODE por lotes y se clasifican con autoverificación forward del propio modelo. No hay búsqueda CEM, ni BPTT en inferencia, ni cuenta atrás de horizonte oráculo. Los checkpoints publicados cubren PushT, TwoRoom, Reacher, OGBench Cube, OGBench Puzzle 3×3 y DexMimicGen DrawerCleanup, con 20k–40k pasos de entrenamiento (25k en DrawerCleanup) y variantes extendidas (Cube-Double/Triple, Puzzle 4×4, AntMaze, Hanoi) entrenadas entre 24k y 40k pasos. El número total de tokens de entrenamiento y la composición exacta de los datasets no se detallan en la información disponible.

## Capacidades

- Planificación visual de trayectorias robóticas end-to-end a partir de píxeles RGB.
- Modelado forward de dinámicas (predicción de estados futuros dadas las acciones).
- Modelado inverso de dinámicas (inferencia de acciones dadas las transiciones de estado).
- Planificación condicionada a objetivo mediante joint trajectory completion sin búsqueda ni BPTT.
- Autoverificación forward de candidatos de trayectoria dentro del propio modelo.
- Horizonte variable por tarea ($T{=}6$ o $T{=}11$ según checkpoint).
- Visualización interactiva de despliegues y de patrones de atención (según el repositorio GitHub).
- No soporta lenguaje natural, tool calling, agentes conversacionales ni capacidades multimodales de texto/audio.

## Casos de uso

- Manipulación robótica tipo PushT: el checkpoint `SunyaWM-pusht/best.pt` planifica empujar un objeto en T hasta una pose objetivo con un 95,3 % de éxito sin señales auxiliares, adecuado para benchmarks de control desde píxeles.
- Navegación en entornos TwoRoom: con $T{=}6$ y presupuesto de 50 fotogramas alcanza el 100 % de éxito, útil para planificación de trayectorias en espacios con obstáculos y metas desplazadas.
- Control de brazo robótico Reacher: el checkpoint `SunyaWM-reacher/best.pt` logra un 99,3 % de éxito, aplicable a tareas de posicionamiento continuo en 2D/3D.
- Resolución de tareas OGBench Cube: con un 100 % de éxito en el cubo, sirve como base para benchmarking de manipulación con objetos y validación de pipelines de aprendizaje por imitación.
- Razonamiento visual tipo Puzzle 3×3: el modelo completa puzzles desde píxeles con un 96 % de éxito, útil para investigar planificación de secuencias largas sin búsqueda explícita.
- Automatización de tareas de limpieza en simulación (DrawerCleanup): con $T{=}11$ y horizonte extendido, el checkpoint `SunyaWM-drawer/best.pt` (47,3 % de éxito) sirve para evaluar planificación de horizonte largo en entornos con muchos objetos.
- Investigación en representaciones latentes para control: el par SIGReg + ViT-Tiny permite estudiar el efecto del rango efectivo sobre el rendimiento de control, útil en laboratorios de robot learning.
- Comparativa metodológica frente a enfoques de world models con búsqueda (CEM) o difusión con DINOv2, gracias a la planificación sin backpropagation.

## Benchmarks y rendimiento

Tasa media de éxito (%) con planificación zero-hint sobre 3 semillas de evaluación (150 episodios por configuración), con datasets y presupuestos de fotogramas emparejados:

| Benchmark (offset / presupuesto) | LeWM (CEM) | Fu's LeWAM (Plan) | Hegde's LeWAM | DINOv2 UWM | DINOv2 Diffuser | SunyaWM |
|---|---:|---:|---:|---:|---:|---:|
| PushT (25 / 50) | 79,3 | 78,7 | 59,3 | 81,3 | 88,7 | **95,3** |
| TwoRoom (25 / 50) | 84,0 | **100,0** | 94,0 | 98,0 | **100,0** | **100,0** |
| TwoRoom (100 / 150) | 8,0 | **98,7** | 93,3 | 85,3 | 93,3 | 98,0 |
| Cube (25 / 50) | 40,7 | 54,7 | 62,7 | 98,0 | 99,3 | **100,0** |
| Puzzle 3×3 (25 / 50) | 16,0 | 46,0 | 64,7 | 70,7 | 80,7 | **96,0** |
| Reacher (25 / 50) | 76,7 | 24,0 | 97,3 | 64,0 | 83,3 | **99,3** |
| DrawerCleanup (50 / 100) | 6,7 | 35,3 | 14,7 | 41,3 | **50,7** | 47,3 |
| **Media 7 entornos** | 44,5 | 62,5 | 69,4 | 76,9 | 85,1 | **90,8** |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ViT-Tiny y un DiT de 6 capas más un repositorio de 1,1 GB repartido en múltiples checkpoints, cada checkpoint individual debería caber holgadamente en GPU de consumo, pero no se publican cifras medidas.
- GPU recomendadas: no disponibles; el código de ejemplo usa `device="cuda"` sin especificar modelo de GPU.
- GPU de consumo: presumiblemente compatible con RTX 4090 y similares por el tamaño reducido del backbone, si bien no hay confirmación en la información disponible.
- Opciones de despliegue: el repositorio GitHub incluye utilidades `load_sunyawm_checkpoint` sobre PyTorch; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Backbone | Planificación | Media 7 entornos (%) | Licencia |
|---|---|---|---|---:|---|
| SunyaWM | Rectified Flow enmascarado + SIGReg | ViT-Tiny + DiT 6L | Joint trajectory completion sin backprop | **90,8** | Apache 2.0 |
| DINOv2 Diffuser | Difusión sobre latentes DINOv2 | DINOv2 + difusión | Muestreo difusivo | 85,1 | no disponible |
| DINOv2 UWM | World model latente | DINOv2 | Planificación latente | 76,9 | no disponible |
| Hegde's LeWAM | World–action model | no disponible | Planificación aprendida | 69,4 | no disponible |
| Fu's LeWAM | World–action model | no disponible | Planificación explícita | 62,5 | no disponible |
| LeWM | World model + CEM | no disponible | Búsqueda CEM | 44,5 | no disponible |

## Limitaciones y advertencias

- Sesgos: no disponibles; no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: al ser un modelo de dinámica visual, puede generar trayectorias visualmente plausibles pero inviables físicamente; la autoverificación forward mitiga parcialmente este riesgo pero no lo elimina.
- Limitaciones de contexto: el horizonte está fijado por tarea ($T{=}6$ o $T{=}11$); no hay mecanismo de contexto variable documentado.
- Limitaciones de idioma: no aplica (sin modalidad de texto).
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no se documentan restricciones adicionales.
- Caveats de producción: cada checkpoint está entrenado para una tarea concreta y un horizonte fijo; no hay checkpoint generalista. El rendimiento en DrawerCleanup (47,3 %) es inferior al de DINOv2 Diffuser (50,7 %), por lo que tareas de horizonte largo y muchos objetos siguen siendo un punto débil. El modelo, con 1 like y 0 descargas en la fecha de consulta, es de investigación y no cuenta con validación externa de terceros.
- Dependencia fuerte del código del repositorio GitHub para carga e inferencia; no existen pesos en formatos estándar como GGUF o safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/Thrillcrazyer/SunyaWM
- GitHub: https://github.com/Thrillcrazyer/SunyaWM
- Project page: https://thrillcrazyer.github.io/SunyaWM
- Paper (arXiv): https://arxiv.org/abs/2612.38982
- Página del autor: https://thrillcrazyer.github.io
- Perfil Google Scholar del autor: https://scholar.google.com/citations?user=ycx-lMoAAAAJ&hl=ko
- Web del laboratorio: https://wdslab.github.io/
