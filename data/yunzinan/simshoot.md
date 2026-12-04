# yunzinan/SimShoot

## Resumen

SimShoot es un framework de investigacion para la edicion estetica de retratos que aborda el problema del "reshooting" fotografico: mejorar la estetica de un retrato mediante los ajustes disponibles durante una sesion de fotos real (control de camara, pose, expresion y iluminacion). A diferencia de los editores de imagen convencionales, que generan una salida atractiva sin garantizar que se haya aplicado el cambio fotografico solicitado, SimShoot desacopla *que* ajuste realizar de *cuanto* ejecutarlo. Lo desarrolla un equipo academico (Ou-Yang, Chen, Lin y Li) y se publica bajo arXiv 2611.37825 con licencia Apache 2.0.

El sistema combina tres componentes en un bucle cerrado: un planificador vision-lenguaje que propone una accion fotografica cada vez, un modelo de difusion de video adaptado como simulador de acciones que genera la accion como una transicion gradual cuyos fotogramas exponen incrementos progresivos del ajuste, y un selector vision-lenguaje que conserva el fotograma mas adecuado o rechaza la accion e informa la siguiente ronda de planificacion. El repositorio de Hugging Face aloja los adaptadores LoRA de accion unica entrenados sobre el simulador.

En el momento de redactar esta ficha, el repositorio no contiene pesos (tamano 0.0 GB) y la model card indica que los pesos preentrenados de los 7 adaptadores LoRA de accion unica (`cam_orbit`, `cam_translate`, `cam_zoom`, `cam_dof`, `pose`, `expression`, `light`) se subiran proximamente. Se trata, por tanto, de un lanzamiento en fase de anuncio, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video adaptado como simulador de acciones, con adaptadores LoRA de accion unica y planificador/selector vision-lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio vacio en el momento de la ficha) |

## Arquitectura y entrenamiento

SimShoot se articula en un bucle cerrado de tres etapas. Un planificador vision-lenguaje propone una unica accion fotografica por ronda; un modelo de difusion de video, reutilizado como simulador de acciones, genera esa accion como una transicion gradual cuyos fotogramas representan incrementos crecientes del ajuste; y un selector vision-lenguaje elige el fotograma mas adecuado o rechaza la accion, retroalimentando la planificacion de la siguiente ronda. Esta separacion entre "que ajuste" y "cuanto ajuste" es la innovacion central frente a los editores de imagen de una sola pasada.

Para garantizar una ejecucion fiel y aislada de cada accion, el simulador se entrena con videos de accion unica construidos a partir de tres fuentes: trayectorias de camara 3D renderizadas (BlenderSynth), transiciones de retrato condicionadas por extremos (RealSynth) y relighting en luz lineal. Los adaptadores LoRA se entrenan de forma independiente por accion (orbit, translate, zoom, depth of field, pose, expression y light). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon etapas de RLHF o DPO.

## Capacidades

- Edicion de retratos por acciones fotograficas discretas: orbita de camara, traslacion, zoom, profundidad de campo, pose, expresion e iluminacion.
- Simulacion de acciones como transiciones de video con incrementos progresivos, lo que permite controlar la magnitud del ajuste fotograma a fotograma.
- Planificacion vision-lenguaje para decidir que accion aplicar en cada ronda.
- Seleccion vision-lenguaje del fotograma final o rechazo de la accion propuesta.
- Bucle cerrado multi-ronda de planificacion, simulacion y seleccion.
- Generacion image-to-image (pipeline declarado: `image-to-image`).
- No se documentan capacidades de tool calling, agentes genericos, audio ni thinking mode.

## Casos de uso

- Retoque fotografico profesional de retratos: el modelo permite aplicar ajustes de camara (orbita, zoom, profundidad de campo) de forma controlada, simulando una nueva toma en lugar de un retoque pictorico, lo que resulta util en estudios que quieren explorar variantes de una sesion.
- Direccion de arte en publicidad: generar variantes graduales de pose, expresion e iluminacion sobre un retrato base para presentar opciones al cliente, ajustando la intensidad del cambio mediante la seleccion de fotograma.
- Previsualizacion de sesiones de fotos: simular trayectorias de camara 3D sobre un retrato para decidir angulos antes de una sesion real, aprovechando el entrenamiento con BlenderSynth.
- Relighting editorial: modificar la iluminacion de un retrato con control de intensidad, apoyandose en el adaptador de luz entrenado con relighting en luz lineal.
- Herramientas de edicion asistida para fotografia de estudio: integrar el bucle planificador-simulador-selector en un flujo donde el usuario propone una accion y el sistema devuelve el fotograma mas adecuado o lo rechaza.
- Investigacion en edicion generativa de video e imagen: servir de base reproducible para estudiar el desacoplamiento entre tipo y magnitud de edicion en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parametros del modelo base de difusion de video).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el codigo se distribuye en el repositorio de GitHub del proyecto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimShoot | Reshooting de retratos con simulador de video y bucle cerrado | no disponible | no disponible | Apache 2.0 | Repositorio anunciado, pesos pendientes |
| Editores image-to-image de una pasada | Edicion directa de imagen | no disponible | no disponible | variable | no disponible |
| Modelos de difusion de video genericos | Generacion/edicion de video | no disponible | no disponible | variable | no disponible |

La informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto o rendimiento; la comparativa se limita a contrastar el enfoque metodologico.

## Limitaciones y advertencias

- Repositorio sin pesos en el momento de la ficha (0.0 GB); los adaptadores LoRA se anuncian como "proximamente", por lo que no es desplegable aun.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones cuantitativas.
- Ambito restringido a retratos y a siete acciones fotograficas concretas; no es un editor de imagen general.
- No se especifican idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un trabajo de investigacion sin pesos publicados no puede validarse su comportamiento en produccion.
- El pipeline depende de componentes vision-lenguaje (planificador y selector) cuyos modelos base no se detallan, lo que complica estimar requisitos y reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/yunzinan/SimShoot
- Pagina del proyecto: https://shenouy03.github.io/simshoot/
- Paper (arXiv): https://arxiv.org/abs/2611.37825
- HF Paper: https://huggingface.co/papers/2611.37825
- Repositorio de codigo: https://github.com/shenouy03/SimShoot
