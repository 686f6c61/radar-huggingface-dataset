# ShunmeiDong/fawn

## Resumen

FAWN (Future-Aligned World-Model Navigation) es un metodo de navegacion visual con objetivo guiado por imagen (image-goal navigation) que emplea un world model latente. Lo desarrollan Shunmei Dong, Kristjan Jurij Tarantelli, Simone Ferrari, Giorgio Grisetti y Luca Di Giammarino, y esta documentado en el articulo arXiv:2612.14854 (cs.CV), asociado al grupo rvp-group.

El modelo predice estados latentes futuros a partir de la imagen objetivo y de las vistas recientes, y un decoder transforma cada estado predicho en un waypoint que la politica de navegacion debe seguir. Resuelve el problema de dirigir a un agente robotico hacia una meta visual sin necesidad de un mapa metrico explicito, alineando la prediccion del world model con el objetivo.

Su relevancia ahora es metodologica: propone un acoplamiento directo entre world models y decodificacion de waypoints orientada a metas visuales, un area activa en robotica de navegacion. La informacion disponible no detalla arquitectura, tamano de parametros ni longitud de contexto; los checkpoints preentrenados se anuncian como proximos ("coming soon").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model latente con decoder de waypoints (detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision/navegacion) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints annunciados como "coming soon") |

## Arquitectura y entrenamiento

FAWN se plantea como un metodo de world modeling para navegacion: dado un objetivo visual (imagen de meta) y las vistas recientes del agente, el modelo predice estados latentes futuros; un decoder convierte cada estado latente en un waypoint intermedio. Esta combinacion de prediccion en espacio latente con decodificacion a waypoints es la innovacion descrita en la model card.

La informacion disponible no incluye datos sobre la arquitectura concreta (p. ej. si usa transformers, SSMs o modelos hibridos), numero de tokens de entrenamiento, composicion del dataset, ni si se emplea RLHF, DPO u otro esquema de alineamiento. Tampoco se detalla la longitud de contexto visual ni la modalidad exacta de entrada. Se recomienda consultar el articulo arXiv:2612.14854 y el repositorio de codigo para estos detalles.

## Capacidades

- Navegacion visual con objetivo por imagen (image-goal navigation) en entornos roboticos.
- Prediccion de estados latentes futuros mediante un world model condicionado por la imagen objetivo y las vistas recientes.
- Decodificacion de estados latentes en waypoints para el control del agente.
- Razonamiento espacio-temporal implicito orientado a la planificacion de trayectorias.
- Alineacion objetivo-futuro ("future-aligned") entre la meta visual y la prediccion.
- Integracion en pipelines de robotica (pipeline declarado: robotics).
- Capacidades de lenguaje, tool calling, agentes generales o multilingues: no disponibles (el modelo no se presenta como LLM).

## Casos de uso

- Navegacion a punto de interes en robotica movil: un robot terrestre recibe la imagen de una ubicacion objetivo y FAWN produce waypoints sucesivos a partir de las vistas recientes, permitiendo llegar a la meta sin mapa metrico previo.
- Exploracion y busqueda visual en interiores: el agente busca un objeto o lugar descrito por imagen; el world model predice estados futuros plausibles para guiar la trayectoria hacia la meta.
- Integracion en stacks de control de drones y robots domesticos: los waypoints son directamente consumibles por un modulo de planificacion local o control de bajo nivel.
- Investigacion en world models para robotica: FAWN sirve como baseline para comparar esquemas de prediccion latente y decodificacion de acciones en tareas de navegacion visual.
- Simulacion y evaluacion offline: al operar sobre estados latentes, permite evaluar politicas de navegacion en simulacion antes de despliegue real.
- Transferencia entre entornos visuales: al condicionar por imagen objetivo, el metodo es aplicable a distintos escenarios siempre que la meta se exprese como imagen.
- Nota: los usos concretos en produccion quedan sujetos a la disponibilidad futura de checkpoints preentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica tamano de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables/desconocidas; el modelo es de robotica, no un LLM textual, y no se detallan formatos de pesos.
- Latencia y throughput estimados: no disponible.
- Nota: los checkpoints preentrenados se anuncian como "coming soon", por lo que no hay pesos publicados para inferencia actualmente.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FAWN (ShunmeiDong) | Navegacion visual con world model | no disponible | no disponible | no disponible | Checkpoints "coming soon" |
| Alternativas de image-goal navigation | Navegacion visual | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos suficientes para una comparativa cuantitativa con alternativas concretas; no disponible.

## Limitaciones y advertencias

- No hay checkpoints publicados al momento de la ficha ("Pretrained checkpoints coming soon"), por lo que no es desplegable hoy.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- No se documentan sesgos, dominios de entrenamiento ni generalizacion fuera de los entornos evaluados en el articulo.
- Riesgo de alucinacion/error de prediccion latente no cuantificado en la informacion disponible.
- No hay datos de arquitectura, parametros ni contexto, lo que impide estimar requisitos de hardware y latencia.
- Cualquier uso en produccion robotica requiere validacion en el articulo y el repositorio, y verificar disponibilidad de pesos y licencia.

## Enlaces

- Hugging Face: https://huggingface.co/ShunmeiDong/fawn
- Articulo: https://arxiv.org/abs/2612.14854
- Project page: https://rvp-group.github.io/fawn
- Codigo: https://github.com/rvp-group/fawn
