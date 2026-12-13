# xumanba/UniWAM

## Resumen

UniW(A)M es un framework unificado de modelos mundo (world models) y modelos mundo-accion (world-action models) para robotica, construido sobre una arquitectura de mezcla de expertos (MoE) con bloques Diffusion Transformer (DiT). Lo desarrolla el grupo Tsinghua FIB Lab (autoria principal de Jingbo Xu y Yong Li, entre otros) y esta publicado en el repositorio `xumanba/UniWAM` bajo licencia Apache 2.0. El modelo aborda un problema recurrente en el aprendizaje por imitacion robotico: la fragmentacion de interfaces entre modelado del mundo condicionado por accion (AC-WM) y las distintas variantes de world-action model (Joint-WAM, IDM-WAM, Action-Centric y Action-Only), que hasta ahora requerian arquitecturas y entrenamientos separados.

La propuesta tecnica consiste en un backbone DiT unico en el que cada FFN se replica en cinco expertos, con un router inicializado a cero, de modo que los expertos compartidos capturan dinamicas comunes y los expertos atomicos (VGM, VLA, WM, IDM) se reutilizan entre interfaces. Un componente adicional, el router adaptativo de interfaz PAIR (plug-in adaptive interface router), selecciona la interfaz adecuada para cada chunk de accion manteniendo el backbone congelado, lo que permite adaptar el modelo a dominios nuevos sin reentrenar el cuerpo principal.

El repositorio incluye checkpoints para inicializacion (~31 GB), despliegue real de plegado de ropa con brazos duales AgileX (~44 GB), evaluacion en simulacion sobre LIBERO y sobre RoboTwin 2.0, con un tamano total de repo de 78,8 GB. Es relevante ahora porque unifica en un solo backbone tareas de generacion de video, vision-lenguaje-accion, modelado del mundo e inferencia de dinamica inversa, lo que simplifica el stack de investigacion en robotica basada en modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con mezcla de expertos (MoE); cada FFN replicado en 5 expertos y router inicializado a cero |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 5 expertos; numero de expertos activos por token no especificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo usa encoder de texto umT5, pero no se declaran idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch, tag diffusers) |

## Arquitectura y entrenamiento

UniW(A)M se construye sobre un Diffusion Transformer en el que la capa feed-forward de cada bloque se sustituye por una capa MoE con cinco expertos copiados de la inicializacion original y un router con pesos a cero. Esta inicializacion garantiza que, al arrancar, la mezcla de expertos se comporta como el modelo denso de partida, y el enrutamiento se aprende durante el entrenamiento. El backbone unifica cinco modos de operacion: modelado del mundo condicionado por accion (AC-WM) y cuatro interfaces de world-action model (Joint-WAM, IDM-WAM, Action-Centric y Action-Only). Los expertos se organizan en dos familias: expertos compartidos que capturan dinamicas comunes y expertos atomicos que corresponden a capacidades concretas (VGM, VLA, WM, IDM), reutilizados entre interfaces.

El componente PAIR (plug-in adaptive interface router) es una innovacion destacable: dado un chunk de accion, selecciona que interfaz debe activarse, y se entrena de forma independiente con el backbone congelado. Esto permite adaptar el modelo a un dominio nuevo (por ejemplo, un robot o una tarea distintos) entrenando solo el router sobre datos del dominio objetivo, sin tocar los pesos principales. El checkpoint de plegado de ropa incluye el DiT, los encoders de texto e imagen y el VAE; el tokenizador umT5 no esta incluido y debe pasarse por separado (por ejemplo, `google/umt5-xxl` de Wan2.2-TI2V-5B). No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Modelado del mundo condicionado por accion: predice la evolucion visual del entorno dada una secuencia de acciones del robot.
- Generacion de video condicionada (VGM) como capacidad atomica dentro del MoE.
- Vision-lenguaje-accion (VLA): interpreta instrucciones en lenguaje natural y las traduce en comandos motores.
- Modelado del mundo (WM) e inferencia de dinamica inversa (IDM): a partir de observaciones, infiere las acciones que las produjeron.
- Cuatro interfaces de world-action model unificadas en un solo backbone: Joint-WAM, IDM-WAM, Action-Centric y Action-Only.
- Seleccion adaptativa de interfaz por chunk de accion mediante el router PAIR, con backbone congelado.
- Control de robots manipuladores de un solo brazo y de brazos duales (checkpoint real con AgileX).
- Evaluacion en entornos simulados estandar de robotica: LIBERO (Spatial, Object, Goal, Long) y RoboTwin 2.0.
- Soporte de tool calling, agentes multi-paso o modo thinking: no disponible.

## Casos de uso

- Manipulacion robotica en produccion: el checkpoint `folding_clothes` permite desplegar una politica de plegado de ropa con brazos duales AgileX entrenada durante 150k pasos, sirviendo como base para tareas de manipulacion deformable en entornos reales.
- Investigacion en world models para robotica: el checkpoint `pretrained` (~31 GB) es el punto de partida para entrenar el modelo en tareas nuevas, aprovechando la inicializacion MoE que replica el DiT denso.
- Evaluacion comparativa en simulacion: los checkpoints `libero` y `robotwin2.0` permiten reproducir resultados en los benchmarks estandar de manipulacion y comparar interfaces (Joint-WAM, IDM-WAM, Action-Centric, Action-Only) sobre el mismo backbone.
- Adaptacion a un dominio nuevo con coste reducido: entrenando solo el router PAIR sobre datos del robot o la tarea objetivo, se adapta la seleccion de interfaz sin reentrenar los pesos del backbone, lo que abarata el ajuste a nuevos entornos industriales o de laboratorio.
- Generacion de video predictivo para planificacion: la capacidad VGM permite simular la evolucion del entorno ante acciones candidatas, util para planificacion basada en modelo antes de ejecutar en el robot real.
- Aprendizaje por imitacion con datos heterogeneos: al unificar AC-WM, VLA e IDM en un mismo framework, se pueden mezclar datos de distintas fuentes (demostraciones, videos sin accion, pares observacion-accion) en un unico entrenamiento.
- Investigacion en arquitecturas MoE para robotica: la estructura de cinco expertos con router permite estudiar el enrutamiento por capacidad y la reutilizacion de expertos atomicos entre interfaces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint de inicializacion ocupa aproximadamente 31 GB y el de plegado de ropa aproximadamente 44 GB; el repo completo suma 78,8 GB, por lo que se necesita almacenamiento amplio antes de descargar.
- VRAM estimada: no disponible de forma explicita; por el tamano de los pesos (31-44 GB en precision de entrenamiento), la inferencia requiere GPUs de clase profesional con al menos 40-80 GB de VRAM, o bien cuantizacion (no documentada).
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia sin cuantizar; no se confirma soporte en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; con 44 GB de pesos no cabe en RTX 4090 (24 GB) sin cuantizacion, y no se documentan variantes cuantizadas.
- Opciones de despliegue: los pesos se cargan con el codigo propio de UniW(A)M, no con `diffusers.DiffusionPipeline`; los scripts de entrenamiento, inferencia y evaluacion estan en el repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models con MoE y DiT) ni sus especificaciones.

## Limitaciones y advertencias

- El tokenizador umT5 no esta incluido en el repositorio; hay que pasarlo por separado (por ejemplo, `google/umt5-xxl`), lo que anade un paso de configuracion y una dependencia externa.
- Los pesos del router PAIR son especificos de cada tarea y no forman parte de los checkpoints publicados; para un dominio nuevo hay que entrenar el router con el pipeline PAIR.
- Los pesos no son compatibles con `diffusers.DiffusionPipeline`; requieren el codigo del repositorio oficial, lo que limita la integracion con herramientas estandar.
- El checkpoint de despliegue real esta entrenado para una tarea concreta (plegado de ropa con AgileX de brazos duales); su transferencia a otros robots o tareas no esta garantizada sin ajuste.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue; al ser un modelo de robotica, el riesgo principal es la prediccion incorrecta de acciones o dinamicas, no la generacion de texto.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento ni sobre el uso de los checkpoints en robots reales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad sobre la reproducibilidad de los resultados.
- No se dispone de informacion sobre cuantizacion, por lo que el despliegue en hardware limitado no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/xumanba/UniWAM
- Paper (arXiv 2610.18697): https://arxiv.org/abs/2610.18697
- Project page: https://tsinghua-fib-lab.github.io/UniW-A-M/
- Codigo en GitHub: https://github.com/tsinghua-fib-lab/UniW-A-M
- Guia de inferencia: https://github.com/tsinghua-fib-lab/UniW-A-M/blob/main/docs/inference.md
- Pipeline PAIR: https://github.com/tsinghua-fib-lab/UniW-A-M/blob/main/docs/pair.md
- Repositorio original en HF (referenciado en la model card): https://huggingface.co/tsinghua-fib-lab/UniW-A-M
