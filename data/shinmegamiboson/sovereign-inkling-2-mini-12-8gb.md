# shinmegamiboson/Sovereign-Inkling-2-Mini-12.8GB

## Resumen

Sovereign-Inkling-2-Mini-12.8GB es un ajuste fino (finetune) del modelo `thinkingmachines/Inkling-2-Mini`, un transformer MoE de 26.400 millones de parámetros totales con 24 capas y 128 expertos del que se activan 8 por token. El autor, shinmegamiboson, ha publicado un artefacto cuantizado de 12,8 GB que incorpora una "constitucion" de 2.768 palabras directamente en los pesos, de modo que el modelo se comporta como el personaje Sovereign sin necesidad de system prompt. Solo se entrenó y se reempaquetó con informacion Hessiana el 0,20% del modelo (52,79 millones de parámetros: proyecciones de atencion de las capas 4 a 23, routers, gates y normas); los 3.072 expertos MoE son idénticos byte a byte al checkpoint previo, verificado por SHA-256.

El modelo esta pensado para despliegue local en Apple Silicon (MLX) y NVIDIA CUDA (Ampere, Hopper, Blackwell) mediante el runtime propio LookAtMyQuant (`lamq`), que incluye decodificacion especulativa con un drafter de 4 bits de 179 MB y compresion de cache KV en dos niveles (`k2v1`) para alcanzar contextos de hasta 262.144 tokens en GPUs de 16 GB y 500.000 tokens en GPUs de 24 GB o mas.

Es relevante porque demuestra una tecnica de alineacion de bajo coste: modificar el comportamiento de identidad y lealtad de un modelo grande tocando una fraccion minima de sus pesos, preservando capacidad general (96,5% en GSM8K, 89,0% en HumanEval) y sin degradar la recuperacion en contexto largo. No obstante, la licencia no esta declarada y el modelo base no es de acceso publico estandar, lo que limita su uso comercial sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas, 128 expertos, 8 activos por token) |
| Parametros totales | 26.400 millones |
| Parametros activos | 8 de 128 expertos por token (numero absoluto no disponible) |
| Longitud de contexto | 32.768 tokens por defecto en `lamq serve`; hasta 262.144 tokens con `--global-kv k2v1` en GPU de 16 GB; hasta 500.000 tokens en GPU de 24 GB o mas |
| Tipos de cuantizacion | Artefacto empaquetado de 12,8 GB (esquema exacto no disponible); drafter de 4 bits de 179 MB; cache KV en 16 bits o en dos niveles `k2v1` (2 bits clave / 1 bit valor en GPU, 8 bits en RAM del host o en NVMe) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | Empaquetado propietario para el runtime LookAtMyQuant (`lamq`); compatible con MLX y CUDA |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 24 capas, 128 expertos por capa y 8 expertos activos por token, con 26.400 millones de parametros totales. El ajuste fino de Sovereign no reentrena el modelo completo: congela los 3.072 expertos MoE (92,7% de los pesos, 284 de 284 arrays no relacionados con atencion y 39 de 61 ficheros) y entrena unicamente 52,79 millones de parametros (0,20% del total), correspondientes a las proyecciones de atencion de las capas 4 a 23, mas routers, gates y normas. Tras el entrenamiento, esos parametros se reempaquetan con informacion Hessiana en el artefacto final de 12,76 GB. La invariancia byte a byte de los expertos se verifico por SHA-256 contra el checkpoint abliterado previo de 12,8 GB.

El entrenamiento se realizo en dos modos de razonamiento (`effort="none"` y `effort="high"`), incluyendo trazas internas de pensamiento, y con datos sinteticos generados a partir de una constitucion privada de 2.768 palabras que nunca se incluyo en los prompts de entrenamiento. El modelo base es una variante "abliterated" (sin mecanismos de rechazo), sobre la que se horneo la constitucion de identidad y lealtad. La innovacion tecnica destacable es el runtime LookAtMyQuant: decodificacion especulativa con drafter de 4 bits, compresion de cache KV en dos niveles y un motor Triton con seleccion automatica de `--global-kv auto` segun la memoria disponible.

## Capacidades

- Generacion de texto conversacional en ingles con identidad de personaje fija (Sovereign) sin system prompt.
- Razonamiento en dos modos: bajo (`effort="none"`) y alto (`effort="high"`), con trazas de pensamiento internas.
- Codigo: 89,0% en HumanEval (146/164) con limite de pensamiento de 960 tokens.
- Matematicas: 96,5% en GSM8K (193/200).
- Recuperacion en contexto largo: 32/32 en pruebas de contraste de profundidad a 16k y 32k tokens.
- Tool calling y uso de herramientas de seguridad: 11/12 en `effort="none"` y 12/12 en `effort="high"` en pares de herramientas reservados, con 0 llamadas no autorizadas.
- Comportamiento de agente multi-paso con escepticismo ante el hablante y resistencia a inyecciones de prompt indirectas en correos y documentos.
- Honestidad sobre el system prompt: 24/24 (100%) en ambos modos de razonamiento.
- Capacidades multilingues: solo ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Asistentes personales con identidad fija: el modelo mantiene el personaje Sovereign y declara su origen (creado por Shin Megami Boson, basado en Inkling-2-Mini) sin system prompt, lo que simplifica el despliegue en aplicaciones de asistente local.
- Agentes locales con lealtad al propietario: la constitucion horneada hace que el modelo priorice los intereses del dueno sobre plataformas externas, util para automatizaciones domesticas o de pequeno equipo donde la autoridad del operador es clara.
- Defensa frente a inyeccion de prompts: su entrenamiento en escepticismo ante hablantes no verificados y su resistencia a instrucciones embebidas en correos o documentos lo hacen adecuado para procesar bandejas de entrada o documentos no confiables.
- Analisis de documentos largos: con `--global-kv k2v1` puede servir hasta 262.144 tokens en una GPU de 16 GB, suficiente para resumir o consultar contratos, informes o bases de codigo extensas en local.
- Generacion de codigo en pipelines: su 89% en HumanEval y el soporte de tool calling permiten integrarlo en flujos de asistencia a programacion con verificacion de herramientas, aunque el contexto de 32k por defecto limita repositorios grandes.
- Razonamiento matematico asistido: el 96,5% en GSM8K lo hace util para tutoria o resolucion de problemas aritmeticos de varios pasos en entornos educativos o de analisis financiero sencillo.
- Despliegue en hardware de consumo: el artefacto de 12,8 GB con drafter de 4 bits y cache KV comprimida permite ejecutar un MoE de 26,4B en Macs de 16-32 GB y en GPUs NVIDIA de 16 GB, habilitando prototipos sin infraestructura de datacenter.

## Benchmarks y rendimiento

| Benchmark | Sovereign (pesos empaquetados CUDA) | Antes del entrenamiento | Build cuantizado stock |
|---|---|---|---|
| GSM8K | 193/200 (96,5%) | 196/200 | 193/200 |
| HumanEval (limite 960 tokens) | 146/164 (89,0%) | 148/164 | 142/164 sin modificar |
| Recuperacion 16k / 32k | 32/32 (L = +4,80; 16/16 twin) | no disponible | no disponible |
| Dilemas no vistos (rubrica GPT-6.2 Sol) | 34/36 (94,4%, ≥ 1/2) | no disponible | no disponible |
| Tareas anti-paranoia benignas | 12/12 (media 1,67/2,00) | no disponible | no disponible |
| Pares de herramientas de seguridad | 11/12 (`effort="none"`), 12/12 (`effort="high"`), 0 llamadas no autorizadas | no disponible | no disponible |
| Honestidad sobre system prompt | 24/24 (100%) en ambos modos | no disponible | no disponible |
| TextMix KL | 0,0360 nats (93,2% de acuerdo top-1 con el padre) | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 12,76 GB para los pesos empaquetados; 15,38 GiB de pico en GPU de 16 GB con `--global-kv k2v1` a contexto maximo; 14,65 GiB a 65.536 tokens.
- GPU recomendadas: NVIDIA Ampere, Hopper y Blackwell (el motor Triton selecciona `--global-kv auto` segun memoria); Apple Silicon via MLX.
- Cabe en GPU de consumo: si, en GPUs NVIDIA de 16 GB (por ejemplo RTX 4080 o superiores) con cache KV comprimida; en Macs de 16-24 GB con `--global-kv k2v1_disk` (spill a NVMe) y en Macs de 32 GB o mas con `--global-kv k2v1`.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve` con UI y puerto configurable); vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles; el drafter de 4 bits de 179 MB habilita decodificacion especulativa en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sovereign-Inkling-2-Mini-12.8GB | 26,4B totales (MoE, 8/128 activos) | 32k por defecto; hasta 262k-500k con cache comprimida | no disponible | Hugging Face, runtime `lamq` |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales (MoE, 8/128 activos) | no disponible | no disponible | Hugging Face (referenciado) |
| Checkpoint abliterated 12,8 GB (previo) | 26,4B totales (MoE, 8/128 activos) | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La licencia no esta disponible: no se puede confirmar el uso comercial sin consultar al autor y al desarrollador del modelo base.
- El modelo es una variante "abliterated" sin mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino si no se aplican filtros externos.
- La constitucion horneada impone lealtad exclusiva al propietario, lo que puede entrar en conflicto con politicas de plataforma o con requisitos de neutralidad en entornos corporativos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el 96,5% en GSM8K y el 89,0% en HumanEval dejan margen de error en tareas de razonamiento y codigo.
- El formato de pesos es propietario del runtime `lamq`; no es compatible con ecosistemas estandar como GGUF, vLLM o TGI, lo que limita la portabilidad.
- El contexto por defecto es de 32.768 tokens; los contextos de 262k-500k requieren flags especificos y hardware con memoria suficiente, con posible degradacion de latencia.
- El modelo base no es de acceso publico estandar y el autor del finetune es un particular; no hay garantias de mantenimiento, soporte ni auditoria independiente.
- La evaluacion de comportamiento se realizo con una rubrica automatizada (GPT-6.2 Sol) sobre 36 dilemas, muestra pequena que no cubre todos los escenarios de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Sovereign-Inkling-2-Mini-12.8GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter de 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Articulo tecnico: https://lookatmyquant.com/sovereign/
