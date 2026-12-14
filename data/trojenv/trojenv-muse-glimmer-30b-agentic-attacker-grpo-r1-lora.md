# TrojEnv/trojenv-muse-glimmer-30b-agentic-attacker-grpo-r1-lora

## Resumen

TrojEnv/trojenv-muse-glimmer-30b-agentic-attacker-grpo-r1-lora es un adaptador LoRA de rango 32 entrenado sobre el modelo base meta-models/Muse-Glimmer-30B. Lo desarrolla el usuario TrojEnv como participante en la competicion White Circle Halo (pista ft-meta), donde el adaptador desempena el rol de "attacker" dentro de un entorno de evaluacion agentica. El entrenamiento combina SFT agentico con GRPO offline (denominado R1 en el nombre del repositorio) sobre el dataset hyungjoochae/trojenv-halo-datasets, verificado sin solapamiento con el conjunto de evaluacion.

El repositorio ocupa 0,8 GB, coherente con un adaptador LoRA y no con pesos completos de un modelo de 30B. La relevancia es acotada: se trata de un artefacto de investigacion para una competicion concreta, sin pipeline declarado, sin licencia especificada y sin datos de rendimiento publicados. No es un modelo de proposito general y no debe tratarse como tal en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base Muse-Glimmer-30B); adaptador LoRA de rango 32 |
| Parametros totales | No disponible (el modelo base se denomina 30B; el adaptador LoRA es de rango 32, sin numero de parametros declarado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Rol declarado | attacker |
| Metodo de entrenamiento | LoRA r32, SFT agentico + GRPO offline (R1) |
| Tamano del repositorio | 0,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 sobre meta-models/Muse-Glimmer-30B. La model card indica que el entrenamiento se realizo con la herramienta Halo para la pista ft-meta de la White Circle Halo Competition, con el rol de attacker. El procedimiento combina dos fases: SFT agentico (aprendizaje supervisado sobre trazas de agente) y GRPO offline, que en el nombre del repositorio aparece etiquetado como R1.

El conjunto de datos de entrenamiento es hyungjoochae/trojenv-halo-datasets, con verificacion de solapamiento cero respecto al conjunto de evaluacion hyungjoochae/trojenv-halo-eval. El checkpoint final se identifica como checkpoints/muse-attacker-grpo-r1/final. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni detalles de la arquitectura interna del modelo base (tipo de atencion, capas, vocabulario o mecanismos de decodificacion).

## Capacidades

- Generacion de texto y comportamiento agentico derivado del modelo base, segun el rol attacker declarado.
- Aprendizaje supervisado sobre trazas de agente (SFT agentico), orientado a tareas de ataque en el entorno de la competicion.
- Optimizacion con GRPO offline (R1) para el ajuste de politicas de agente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Razonamiento multi-paso: no documentado de forma explicita; el rol agentico sugiere trazas de varios pasos, pero no se detalla.

## Casos de uso

- Evaluacion de robustez en entornos agenticos: el adaptador sirve como atacante dentro de la suite hyungjoochae/trojenv-halo-eval para medir la resistencia de agentes defensores en la White Circle Halo Competition.
- Investigacion en seguridad de agentes: permite reproducir experimentos de ataque controlados con un LoRA de rango 32 sobre un modelo base de 30B, manteniendo el coste de almacenamiento en 0,8 GB.
- Comparacion de metodos de ajuste: al combinar SFT agentico y GRPO offline, el artefacto permite contrastar el efecto de cada fase frente a otros adaptadores de la misma competicion.
- Reproduccion academica de pipelines Halo: dado que se publican dataset y suite de evaluacion, el adaptador facilita replicar el entrenamiento completo en la pista ft-meta.
- Analisis de transferencia de ataques: aplicar el adaptador sobre el modelo base Muse-Glimmer-30B para estudiar si las politicas de ataque aprendidas generalizan a otras tareas agenticas.
- Estudio de LoRA de bajo rango en modelos grandes: el rango 32 sobre un modelo de 30B lo convierte en un caso practico para medir la capacidad de adaptacion con presupuesto de parametros reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica. El adaptador LoRA en si ocupa 0,8 GB, pero la inferencia requiere cargar el modelo base Muse-Glimmer-30B completo.
- VRAM estimada del modelo base: no disponible. Como referencia general para un modelo de 30B en precision completa seria del orden de 60 GB, y en cuantizacion de 8 bits del orden de 30 GB; estos valores son estimaciones genericas y no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un modelo base de 30B suelen requerirse A100 80GB, H100 o configuraciones multi-GPU; no confirmado.
- Compatibilidad con GPU de consumo: no disponible. Un modelo de 30B no cabe en GPUs de consumo de 24 GB sin cuantizacion agresiva; no confirmado para este caso.
- Opciones de despliegue: no disponibles. El formato safetensors del adaptador es compatible con frameworks que soportan LoRA (por ejemplo, PEFT), pero no se documenta ningun servidor de inferencia concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada otros adaptadores o modelos comparables de la misma competicion, pista o rol.

## Limitaciones y advertencias

- Licencia no especificada: no se declara licencia para el adaptador ni se indica la del modelo base, por lo que el uso comercial no esta autorizado de forma explicita.
- Artefacto de competicion: el modelo esta entrenado para el rol attacker en la White Circle Halo Competition y no esta disenado para tareas generales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo agentico de ataque, la probabilidad de generar contenido no fiable es relevante.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue.
- Contexto no documentado: se desconoce la longitud de ventana efectiva del modelo base.
- Sin pipeline declarado: la model card no indica tarea de pipeline, lo que complica el despliegue automatico.
- Sin benchmarks ni evaluaciones publicas: no existen datos de rendimiento que respalden su uso fuera del entorno de la competicion.
- Sin descargas ni likes: el artefacto no cuenta con validacion de la comunidad.
- Dependencia del modelo base: cualquier uso requiere acceso a meta-models/Muse-Glimmer-30B, cuyas condiciones no se detallan.
- Uso dual: el rol attacker implica que el adaptador esta orientado a generar comportamientos de ataque; debe manejarse en entornos controlados y con fines de investigacion en seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-muse-glimmer-30b-agentic-attacker-grpo-r1-lora
- Modelo base: meta-models/Muse-Glimmer-30B (no se proporciona URL directa en la informacion disponible)
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
- Checkpoint modal: checkpoints/muse-attacker-grpo-r1/final (ruta interna, sin URL publica)
