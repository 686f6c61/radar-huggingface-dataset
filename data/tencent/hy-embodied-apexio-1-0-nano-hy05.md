# tencent/Hy-Embodied-Apexio-1.0-nano-hy05

## Resumen

Hy-Embodied-Apexio-1.0-nano-hy05 es un modelo preentrenado de robótica y agentes encarnados (embodied AI) desarrollado por Tencent Robotics X, Futian Laboratory y Tencent Hy Team. Se trata del nucleo "PerAction" del tier `nano` de la familia Hy-Embodied-Apexio-1.0, concebido como modelo de mundo capacitado en el espacio de estados y acciones de 100 dimensiones (`pose100`) compartido por todos los cuerpos (embodiments) de preentrenamiento, y pensado como punto de partida para el postentrenamiento sobre un robot objetivo.

La arquitectura es un Mixture-of-Transformers de ancho 768 y profundidad 16 (12 cabezas) con expertos de Perception, Action y Prediction; el nucleo PerAction suma 0,47B de parametros y el sistema de cognicion "Cognition-Sys1" (HY-Embodied-0.5, un VLM MoT de 4B totales y 2,2B activos) se lee como 32 tokens de registro en secuencia. El modelo completo pesa 4,20B parametros (4.196.187.064) y el repositorio ocupa 8,4 GB.

Su relevancia actual radica en la politique de "always-on perceptual": el VLM de cognicion genera tokens de objetivo que se cachean fuera del bucle de control, de modo que la accion se resuelve con 7,8 ms de latencia en el tier `nano`. Se publica con licencia Apache-2.0 (con una licencia adicional Tencent HY Community License derivada de HY-Embodied-0.5) y un articulo en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT): PerAction (Perception/Action/Prediction) + Cognition-Sys1 VLM MoT |
| Parametros totales | 4.196.187.064 (4,20B) |
| Parametros activos | 2,2B en Cognition-Sys1; 0,47B en el nucleo PerAction (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (se aporta ademas Tencent HY Community License derivada de HY-Embodied-0.5) |
| Formato de pesos | safetensors (model.safetensors, bf16, format_version 4) |

Detalles adicionales de configuracion:

| Parametro | Valor |
|---|---|
| Ancho / profundidad | 768 / 16 capas, 12 cabezas de atencion |
| Multiplicadores FFN por experto | Perception 4x, Action 6x, Prediction 2x |
| Espacio estado-accion | pose100, 100 dimensiones de cuerpo completo |
| Latencia de accion (tier nano) | 7,8 ms |
| Configuracion | model/Hy-Embodied-Apexio-1.0-nano-hy05.yaml (receta RoboTwin 2.0) |
| Procesador | cognition_sys1_processor/ (tokenizador, chat template, image processor) |
| Tamano del repo | 8,4 GB |

## Arquitectura y entrenamiento

El modelo combina dos componentes. Por un lado, el nucleo PerAction es un Mixture-of-Transformers de 16 capas y 768 dimensiones con 12 cabezas y tres conjuntos de expertos especializados (Perception con FFN 4x, Action con FFN 6x, Prediction con FFN 2x), totalizando 0,47B parametros. Por otro, Cognition-Sys1 es el VLM MoT HY-Embodied-0.5 (4B totales, 2,2B activos), cuya salida se proyecta como 32 tokens de registro insertados en la secuencia; su embedding de vocabulario permanece congelado y se entrena con una tasa de aprendizaje 0,1x. Los tokens de objetivo que genera Cognition-Sys1 se cachean fuera del bucle de control, lo que permite mantener una cadencia de accion de 7,8 ms aunque el VLM sea mucho mayor.

El modelo se entrena desde cero sobre el espacio estado-accion de 100 dimensiones `pose100`, compartido por todos los cuerpos de preentrenamiento, lo que habilita el reutilizacion de pesos entre robots. Para adaptarlo a un robot concreto se recortan las proyecciones de 100D al embodiment objetivo con `apexio-peraction checkpoint init` y se postentrena sobre demostraciones en formato LeRobot v3 (la receta de referencia es RoboTwin 2.0 con `robotwin_joint14`). En el checkpoint publicado los readout heads se inicializan desde cero, tal como espera el postentrenamiento. La model card menciona flow-matching y "world-model" entre las etiquetas, pero no se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de acciones de cuerpo completo en un espacio de 100 dimensiones (`pose100`) para control robotico.
- Prediccion de estado (experto Prediction) y percepcion (experto Perception) dentro del Mixture-of-Transformers.
- Comprension visual-lenguaje mediante Cognition-Sys1 (HY-Embodied-0.5, VLM), con tokenizador, chat template y procesador de imagen propios.
- Soporte de "always-on" con objetivo cacheado: los goal tokens se calculan fuera del bucle de control para reducir latencia.
- Adaptacion a distintos cuerpos (embodiments) mediante recorte de proyecciones y postentrenamiento.
- Capacidad de postentrenamiento supervisado con demostraciones LeRobot v3 (receta RoboTwin 2.0 documentada).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso de texto ni audio en la informacion disponible.

## Casos de uso

- Manipulacion robotica sobre RoboTwin 2.0: usar el checkpoint directamente y ejecutar el postentrenamiento con `robotwin_joint14` para obtener una politica lista para simulado.
- Adaptacion a un robot propio: recortar las proyecciones `pose100` al embodiment del robot mediante `apexio-peraction checkpoint init --embodiment <yaml>` y postentrenar con las demostraciones grabadas en LeRobot v3.
- Control de alta frecuencia en interaccion de brazos: los 7,8 ms de latencia del tier nano permiten cerrar el bucle de control en tiempo real gracias al cacheo de los goal tokens de Cognition-Sys1.
- Interaccion guiada por vision y lenguaje: usar Cognition-Sys1 para interpretar una instruccion escrita y una imagen del entorno y producir objetivos de alto nivel, mientras PerAction genera las acciones de cuerpo completo.
- Investigacion en modelos de mundo y embodied AI: el checkpoint sirve como base preentrenada con PerAction y estado pose100 para experimentar con preentrenamiento de politicas.
- Despliegue en robotica con recursos limitados: al estar en el tier nano (0,47B PerAction), el nucleo de accion es el mas ligero de la familia y se puede ejecutar en GPU modestas, dejando la inferencia del VLM fuera del bucle critico.
- Benchmark de postentrenamiento cruzado: comparar distintas configuraciones de postentrenamiento partiendo del mismo preentrenado y con el checkpoint de referencia `m-hy05-RoboTwin` como techo de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo ocupa 8,4 GB y los pesos estan en bf16, por lo que en inferencia cabe en una GPU de 16 GB o mas; el nucleo PerAction (0,47B) es mucho mas reducido.
- GPU recomendadas: no se indican en la informacion. El entrenamiento de referencia lanza `torchrun --nproc_per_node 8`, es decir, 8 GPU.
- Cabe en GPU consumer: si, previsiblemente en GPUs de 16 GB o superiores en bf16, aunque la informacion no lo confirma.
- Opciones de despliegue: paquete propio `apexio-peraction` instalado desde el repositorio de GitHub (con extra `[train]`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 7,8 ms por accion en el tier `nano` (el tier `s` ofrece 17,5 ms y el `m` 28,1 ms). Throughput no disponible.
- Dependencia externa: el codificador DINOv3 es un repositorio con acceso controlado (gated) y requiere cuenta autorizada por Meta.
- El procesador de Cognition-Sys1 incluye su propio tokenizador, chat template e image processor.

## Comparativa con modelos similares

| Modelo | Tier | Parametros PerAction | Cognicion | Latencia accion |
|---|---|---|---|---|
| Hy-Embodied-Apexio-1.0-nano-hy05 (este) | nano | 0,47B | HY-Embodied-0.5 (entrenada) | 7,8 ms |
| Hy-Embodied-Apexio-1.0-s-hy05 | s | 1,46B | HY-Embodied-0.5 (entrenada) | 17,5 ms |
| Hy-Embodied-Apexio-1.0-m-hy05 | m | 3,26B | HY-Embodied-0.5 (entrenada) | 28,1 ms |
| Hy-Embodied-Apexio-1.0-nano-umt5 | nano | 0,47B | UMT5-small-trim32k (congelada) | 7,8 ms |
| Hy-Embodied-Apexio-1.0-s-rynn1.1 | s | 1,46B | RynnBrain1.1-2B (entrenada) | 17,5 ms |

Dentro de la familia todos comparten espacio `pose100` y licencia; las diferencias son tier (latencia y parametros) y backend de cognicion. Alternativas de otros desarrolladores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint preentrenado, no un modelo afinado: las readout heads se inicializan desde cero, por lo que necesita postentrenamiento con demostraciones antes de usarse en un robot real.
- El codificador DINOv3 es un repositorio con acceso controlado (gated) y requiere autorizacion de Meta; sin esa cuenta no se puede cargar.
- La licencia es Apache-2.0, pero el repo incluye ademas `LICENSE_Tencent_HY` y `NOTICE`, que apuntan a la Tencent HY Community License derivada de HY-Embodied-0.5; conviene revisar sus condiciones antes de un uso comercial.
- Los idiomas soportados no estan documentados; no hay garantias multilingues.
- Longitud de contexto y cuantizaciones disponibles no estan documentadas.
- No hay datos publicados de benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento frente a otras politicas roboticas.
- El numero de descargas y likes publicados es muy bajo (0 descargas, 1 like), lo que indica disponibilidad reciente y un ecosistema e informacion de uso todavia escasos.
- El tier nano esta orientado a latencia y portabilidad; la familia ofrece tiers mayores (`s`, `m`) con mas capacidad PerAction si se requiere mayor calidad a costa de latencia (17,5 ms y 28,1 ms).
- No se documenta soporte para servidores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que puede complicar integraciones en produccion fuera del ecosistema `apexio-peraction`.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/Hy-Embodied-Apexio-1.0-nano-hy05
- Repositorio de codigo: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0
- Articulo arXiv: https://arxiv.org/abs/2612.13810
- Coleccion de modelos: https://huggingface.co/collections/tencent/hy-embodied-apexio-10
- Documentacion de postentrenamiento: https://github.com/Tencent-Hunyuan/Hy-Embodied-Apexio-1.0/blob/main/docs/agent/post_train.md
