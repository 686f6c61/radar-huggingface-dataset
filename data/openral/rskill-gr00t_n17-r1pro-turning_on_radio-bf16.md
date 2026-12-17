# OpenRAL/rskill-gr00t_n17-r1pro-turning_on_radio-bf16

## Resumen

`rskill-gr00t_n17-r1pro-turning_on_radio-bf16` es un checkpoint de vision-language-action (VLA) publicado por OpenRAL, obtenido mediante ajuste fino de `nvidia/GR00T-N1.7-3B` (aproximadamente 3,1 B de parametros) para la tarea `turning_on_radio` del benchmark BEHAVIOR-1K 2026. El modelo controla un robot simulado Galaxea R1 Pro: consume tres flujos de imagen RGB (camara de cabeza ZED y dos camaras de muneca RealSense) mas un vector de propiocepcion de 61 dimensiones, y emite una accion movil-bimanual de 23 dimensiones.

El paquete no contiene los pesos en si: incluye el manifiesto de OpenRAL y la configuracion del adaptador, mientras que el checkpoint del organizador se descarga por separado desde la pagina de baselines de BEHAVIOR. La relevancia de esta ficha es acotada: es un artefacto de evaluacion especifico de una tarea, con 0 descargas y 0 likes en el momento de la consulta, y su ejecucion por defecto depende de OpenRAL Pro por el uso de cuantizacion NF4.

El modelo base emplea una arquitectura VLA con un backbone de lenguaje-vision Qwen3-VL y un modulo de accion que produce horizontes de 16 pasos, reducidos a una accion por paso mediante ensamblado temporal. La licencia es la NVIDIA Open Model License y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7; backbone Qwen3-VL con modulo de accion y horizonte de 16 pasos |
| Parametros totales | Aproximadamente 3,1 B |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (4-bit) por defecto en runtime; fp32 en la ruta abierta de OpenRAL; bf16 como precision de almacenamiento de los pesos (`quantization.extra.stored_dtype`); bf16 no soportado en runtime in-process |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`, etiqueta `license: other`) |
| Formato de pesos | Pesos del checkpoint del organizador descargados aparte; el repositorio contiene manifiesto y configuracion de adaptador (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `nvidia/GR00T-N1.7-3B`, un VLA que combina un backbone de lenguaje-vision Qwen3-VL con un cabezal de accion. En este adaptador concreto se aplican dos optimizaciones de memoria en tiempo de carga: cuantizacion NF4 de las capas lineales grandes de todo el modelo, y sustitucion del `lm_head` de Qwen3-VL por una capa `Identity`, ya que el wrapper solo consume estados ocultos y la proyeccion completa de logits sobre el vocabulario es peso muerto.

El entrenamiento se realizo sobre el dataset `behavior-1k/2026-challenge-demos` para la tarea `turning_on_radio` en el embodiment `r1pro`. No se dispone de informacion sobre numero de tokens, composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El articulo asociado es arXiv:2503.14734. El codigo fuente referenciado es el fork `wensi-ai/Isaac-GR00T` en el commit `ace36d9`, rama `behavior`, que se ejecuta en un sidecar aislado de Python 3.10 usando `Gr00tPolicy` y `B1KPolicyWrapper` sin modificaciones, incluyendo el ensamblado temporal y el reparto oficial de modalidades de R1Pro.

Existe una ruta de ejecucion in-process opcional sobre `GrootPolicy` de lerobot 0.7, que reproduce el resto del wrapper: division del estado de 61-D a 25-D, letterbox a 224x224 y modo de control `temporal_ensemble`. Esta ruta coincide tensor a tensor con el sidecar y sus acciones concuerdan dentro de 0,010 bajo el mismo ruido. Sin embargo, la ruta in-process rechaza NF4 (su `nf4_min_params: 1000000` pide empaquetar lineales mas pequenos que los que empaqueta el cuantizador de GR00T de Pro, de 4M en adelante) y no soporta bf16.

## Capacidades

- Generacion de acciones motoras para robot movil-bimanual: salida de 23 dimensiones (velocidad de base 3, torso 4, brazos 7+7, pinzas 1+1).
- Percepcion multimodal: tres camaras RGB (cabeza ZED, muneca izquierda y derecha RealSense) mas propiocepcion de 61 dimensiones en el orden oficial `PROPRIOCEPTION_INDICES["R1Pro"]`.
- Navegacion y manipulacion especifica de la tarea `turning_on_radio`: acciones `rotate` y `push` sobre los objetos `radio`, `dial` y `button` en escenas de salon domestico.
- Horizonte de accion de 16 pasos con ensamblado temporal para devolver una accion por paso del evaluador.
- Control de modo `temporal_ensemble`, el unico soportado por la ruta in-process.
- Capacidades de lenguaje y vision heredadas del backbone Qwen3-VL, sin que se documenten tareas de texto, codigo o matematicas para este adaptador.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de software.

## Casos de uso

- Evaluacion en el benchmark BEHAVIOR-1K 2026: el checkpoint es el artefacto oficial de la tarea `turning_on_radio` para el R1 Pro simulado, pensado para reproducir la linea base del organizador y comparar politicas bajo el mismo contrato de observacion y accion.
- Investigacion en aprendizaje por imitacion de tareas de manipulacion: sirve como punto de partida para estudiar el efecto del ajuste fino sobre un VLA de 3,1 B en tareas de contacto fisico con diales y botones.
- Desarrollo de politicas de robot domestico en simulacion: la tarea cubre navegacion hasta un objeto, agarre y accionamiento de controles, un patron reutilizable para otras tareas de interaccion con electrodomesticos.
- Integracion con el pipeline de despliegue de OpenRAL (`openral deploy sim` con `robots/r1pro/robot.yaml`): permite ejecutar el adaptador en el simulador con el contrato oficial de observacion y accion sin escribir codigo de glue.
- Comparativa de estrategias de cuantizacion en VLA: el repositorio documenta NF4 frente a fp32 y frente a bf16, con mediciones de memoria en host de 8 GB, lo que lo hace util para estudiar el impacto de la cuantizacion en la precision de las acciones.
- Reproduccion de fallos y analisis de robustez: el paquete incluye un clip de un caso de fallo grabado en una ejecucion de OpenRAL, util para diagnosticar modos de fallo de la politica antes de invertir en entrenamiento adicional.
- Pruebas de compatibilidad entre runtimes: la equivalencia documentada entre el sidecar de Python 3.10 y `GrootPolicy` de lerobot 0.7 permite validar portabilidad de checkpoints GR00T entre implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito de la tarea `turning_on_radio`, ni metricas de evaluacion del checkpoint. El unico dato de rendimiento declarado es una latencia de 1500 ms (`latency_ms: 1500.0`) en el manifiesto de OpenRAL.

## Requisitos de hardware

- VRAM estimada: aproximadamente 12 GB en la ruta abierta con `OPENRAL_QUANTIZATION_DTYPE=fp32`; el runtime por defecto usa NF4 (4-bit) y requiere OpenRAL Pro, pero no se publica una cifra de VRAM para ese modo (`min_vram_gb: null`).
- Medidas de memoria en host: se aplican dos, con un presupuesto de 8 GB de memoria de host al cargar el modelo (cuantizacion NF4 de lineales grandes y sustitucion del `lm_head` por `Identity`).
- GPU recomendadas: no disponible. No se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible. Con 12 GB en fp32 es plausible en tarjetas de 16 GB o superiores, pero no se documenta.
- Opciones de despliegue: sidecar aislado de Python 3.10 con `wensi-ai/Isaac-GR00T` rama `behavior` (`Gr00tPolicy` + `B1KPolicyWrapper`); ruta in-process con `GrootPolicy` de lerobot 0.7 en el venv de OpenRAL (`just sync --group gr00t`), solo en fp32 y solo con `temporal_ensemble`; despliegue en simulador via `openral deploy sim`.
- Latencia: 1500 ms declarados en el manifiesto. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `OpenRAL/rskill-gr00t_n17-r1pro-turning_on_radio-bf16` | ~3,1 B | No disponible | `turning_on_radio`, R1 Pro simulado | NVIDIA Open Model License | Manifiesto publico; pesos del checkpoint descargados aparte |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3,1 B | No disponible | VLA generalista, multi-embodiment | NVIDIA Open Model License | Publico en Hugging Face |
| Otros checkpoints `rskill` de OpenRAL para BEHAVIOR-1K | No disponible | No disponible | Otras tareas de BEHAVIOR-1K | NVIDIA Open Model License | No disponible en la informacion proporcionada |

El modelo base es la alternativa natural para tareas distintas de `turning_on_radio` o para reajuste fino propio; este adaptador solo es adecuado para la tarea y el embodiment declarados.

## Limitaciones y advertencias

- Requiere OpenRAL Pro para ejecutarse en su modo por defecto (int4/NF4). En OpenRAL abierto solo se cargan pesos fp32, fp16 y bf16, y la ruta in-process rechaza NF4 y no soporta bf16.
- El sufijo `-bf16` del nombre indica la precision de almacenamiento de los pesos, no la precision de ejecucion por defecto (NF4).
- El repositorio no contiene los pesos: solo manifiesto y configuracion de adaptador. Los pesos se descargan desde un enlace de Google Drive del organizador, lo que anade una dependencia externa y un riesgo de disponibilidad.
- La politica esta especializada exclusivamente en la tarea `turning_on_radio`; no es un VLA generalista y no se espera que generalice a otras tareas sin reajuste.
- El embodiment soportado es unicamente el Galaxea R1 Pro simulado (`r1pro`). No se documenta soporte para robots reales.
- La model card incluye un clip de un caso de fallo de la propia politica, lo que indica que la tasa de exito no es trivial y que el comportamiento en produccion requiere validacion.
- Idioma declarado: solo ingles. No hay soporte multilingue documentado.
- La licencia NVIDIA Open Model License impone condiciones adicionales mas alla de las licencias permisivas habituales; debe revisarse antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion en el sentido de acciones fisicamente invalidas: no se documentan mecanismos de seguridad ni limites de fuerza o velocidad en la salida de 23 dimensiones.
- El campo `inference: false` en los metadatos indica que el repositorio no esta pensado para inferencia directa desde Hugging Face.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenRAL/rskill-gr00t_n17-r1pro-turning_on_radio-bf16
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset: https://huggingface.co/datasets/behavior-1k/2026-challenge-demos
- Codigo fuente del runtime: https://github.com/wensi-ai/Isaac-GR00T/tree/ace36d935b376fbf25cd56371e23877b95407c40
- Articulo: https://arxiv.org/abs/2503.14734
- Pagina de baselines de BEHAVIOR: https://behavior.stanford.edu/challenge/baselines.html
- Galeria de tareas de BEHAVIOR: https://behavior.stanford.edu/challenge/tasks/
- Listado de rSkills de OpenRAL: https://openral.com/rskills
- Clip de ejemplo (caso de fallo): https://huggingface.co/datasets/OpenRAL/website-media/resolve/main/benchmarks/behavior-radio_gr00t-n17_fail/full.mp4
