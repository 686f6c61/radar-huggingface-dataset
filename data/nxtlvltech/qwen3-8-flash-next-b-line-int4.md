# nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4

## Resumen

Qwen3.8-Flash-Next-B-Line-int4 es una cuantizacion de 4 bits del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario nxtlvltech. No se trata de un modelo original ni de una version oficial: es un "bake" o empaquetado especifico para B-Line, un fork modificado del motor de inferencia Xenithium de Niluthon, disenado para ejecutarse en cuatro tarjetas Intel Arc Pro B70 o B65 (32 GB cada una) dentro de un mismo root complex PCIe. El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades multimodales de imagen, texto y video, segun se deduce de los componentes descritos en la model card (torre de vision, Gated DeltaNet, expertos enrutados en 48 capas).

La relevancia de esta publicacion es acotada y muy especifica: demuestra que es posible ejecutar un modelo grande de Qwen en hardware Intel Arc Pro con cuantizacion int4 calibrada en GPU, alcanzando un acuerdo de token superior del 95,20 % respecto al modelo BF16 en su propio conjunto de prueba. Sin embargo, no carga en transformers, vLLM, SGLang ni llama.cpp, lo que limita drasticamente su utilidad fuera del ecosistema B-Line. El repositorio ocupa 126,3 GB y requiere unos 118 GiB de disco para la descarga.

El modelo esta pensado para desarrolladores que ya dispongan de infraestructura Intel Arc Pro y quieran evaluar el rendimiento de B-Line con Qwen3.8-Flash-Next. No es una opcion generalista ni un artefacto portable: es un checkpoint atado a un motor concreto y a un hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, torre de vision, shared expert y hyper-connection mixers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, 48 capas de expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 g128 simetrico calibrado en GPU (AutoRound-style) para expertos enrutados; BF16 en disco para trunk (attention, Gated DeltaNet, shared expert, lm_head, router, norms, vision tower), convertido a int8 por fila en carga; int8 por fila para tabla PLE; activaciones de 16 bits |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (experts-L00..L47, trunk-00..02, ple-int8-00..07) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos (MoE) con 48 capas de expertos enrutados, complementado por una Gated DeltaNet, un shared expert, hyper-connection mixers y una torre de vision para entrada de imagen y video. La model card no detalla el numero total de parametros, el numero de tokens de entrenamiento ni la composicion del dataset original, por lo que esos datos no estan disponibles. Tampoco se especifica si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica de esta publicacion no reside en el modelo base, sino en el proceso de cuantizacion. Los expertos enrutados se cuantizan a int4 con grupo de 128, simetrico, calibrado en GPU al estilo AutoRound, con rotacion desactivada (`rotate 0`) y activaciones de 16 bits (`act bits 16`). El resto de componentes se mantiene en BF16 en disco y B-Line lo convierte a int8 por fila en el momento de la carga. La tabla de embeddings por capa (PLE) se almacena en int8 por fila. La calibracion uso exclusivamente datos publicos: 30 % Cosmopedia-v2, 25 % Magicoder-Evol-Instruct-110K, 25 % NuminaMath-CoT y 20 % de la mezcla Tulu-3 SFT, con 256 muestras de 2.048 tokens y 200 pasos de ajuste por capa. El autor indica que su pipeline bloquea explicitamente cualquier dato privado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline `image-text-to-text` y la plantilla de chat de Qwen incluida sin modificar.
- Entrada multimodal de imagen y video, gracias a la torre de vision conservada en BF16 y a los ajustes de generacion de imagen y video incluidos en los ficheros de configuracion de Qwen.
- Razonamiento con modo thinking por defecto, segun se describe en las pruebas de velocidad ("thinking default") y en las notas de rc4 sobre llamadas a herramientas dentro del bloque de razonamiento.
- Soporte de tool calling y function calling: las notas de rc4 mencionan 18 de 18 ejecuciones correctas en seis tareas de agente, y el comportamiento con `tool_choice: "none"` (las herramientas no se renderizan en el prompt).
- Capacidades de agente y razonamiento multi-paso, inferidas del soporte de tool calling y de las pruebas de tareas de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking con etiquetas think, mencionado indirectamente en las notas de rc4.

## Casos de uso

- Evaluacion de hardware Intel Arc Pro: el escenario principal es medir el rendimiento de B-Line con Qwen3.8-Flash-Next en cuatro tarjetas B70 o B65, usando el banco `xenithium-bench` y comparando con la version BF16 o con el AutoRound de Intel. Es adecuado porque el checkpoint esta calibrado especificamente para ese hardware y ese motor.
- Despliegue de un asistente multimodal en infraestructura Intel: al conservar la torre de vision y los ajustes de imagen y video, el modelo puede gestionar conversaciones que incluyan imagenes o video, siempre que se ejecute sobre B-Line rc4 o superior.
- Agentes con tool calling en produccion interna: las pruebas de rc4 reportan 18 de 18 ejecuciones correctas en seis tareas de agente, lo que lo hace util para pipelines de agentes que necesiten llamadas a herramientas y razonamiento multi-paso, con la salvedad de que solo se ha validado en el motor B-Line.
- Generacion de codigo y matematicas: la calibracion incluye Magicoder-Evol-Instruct-110K y NuminaMath-CoT, lo que sugiere que el modelo conserva capacidades de codigo y razonamiento matematico, aunque no se han publicado benchmarks publicos que lo confirmen.
- Servicio conversacional multi-usuario: con 64 filas de decodificacion y 16 usuarios, el autor reporta 748,78 tok/s totales en configuracion por defecto, lo que permite atender cargas conversacionales moderadas en un solo servidor de cuatro tarjetas.
- Investigacion sobre cuantizacion int4 calibrada en GPU: el checkpoint sirve como referencia para estudiar el impacto de la calibracion AutoRound-style frente a round-to-nearest y frente al AutoRound de Intel, con metricas de KL y acuerdo de token publicadas.
- Pruebas de robustez de motores de inferencia: las notas de rc4 mencionan un fallo intermitente de timeout en la lectura de filas PLE en rc3 y su posible correccion en rc4, lo que convierte este checkpoint en un caso de prueba util para el desarrollo de B-Line.

## Benchmarks y rendimiento

El autor publica metricas internas de calidad (KLD) y de velocidad, pero no ha ejecutado suites de benchmarks publicas como MMLU, HumanEval o GSM8K. Los datos disponibles son los siguientes.

Calidad frente al modelo BF16, sobre 32.752 tokens reservados (perplejidad BF16 de 3,4640), mismo motor, cuatro tarjetas, activaciones de 16 bits (`tp4-w4a16/rows-4`):

| Version | KL a BF16 (media, menor es mejor) | Mismo token top que BF16 |
|---|---:|---:|
| Esta build | 0,024095 | 95,20 % |
| Intel AutoRound 4-bit (`Intel/Qwen3.8-Flash-Next-W4A16-AutoRound`) | 0,045475 | 94,39 % |
| Round-to-nearest int4 sin calibracion | 0,038336 | 94,47 % |

Con prefill de activaciones de 8 bits (`tp4-w4a8-prefill`): esta build 0,023819 / 95,30 %; Intel AutoRound 0,050948 / 94,24 %. El autor advierte que Intel AutoRound tiene menor perplejidad en estas pruebas (3,3758 frente a 3,4814) y que la ventaja de esta build esta en KL y acuerdo de token, no en perplejidad.

Velocidad en el banco `xenithium-bench` (respuestas naturales, thinking por defecto), cuatro Intel Arc Pro B70 en un root complex PCIe x8 Gen4, 64 filas de decodificacion, medido el 7 de diciembre de 2026:

| Configuracion | 1 usuario | 16 usuarios, total | 64 usuarios, total |
|---|---:|---:|---:|
| Por defecto | 288,55 tok/s | 748,78 tok/s | 951,68 tok/s |
| Decode wires BF16 (`XEN_DECODE_WIRE=bf16`, `XEN_DECODE_MOE_WIRE=bf16`) | 304,50 tok/s | 775,71 tok/s | 993,61 tok/s |

Comparativa B-Line rc3 frente a Xenithium upstream v0.1.0, mismo equipo de cuatro tarjetas, 8 de diciembre de 2026: B-Line dio entre un 37 % y un 53 % mas de tok/s totales con 8 a 16 usuarios (579 frente a 378 con 8; 685 frente a 499 con 16), y un rendimiento similar con 1 a 4 usuarios. El autor advierte que cada lado uso su propio ajuste de thinking, por lo que las filas de respuestas normales no son una comparacion equivalente.

## Requisitos de hardware

- Cuatro tarjetas Intel Arc Pro B70 o B65 de 32 GB cada una, en un mismo root complex PCIe.
- Aproximadamente 118 GiB de disco para la descarga del checkpoint (el repositorio ocupa 126,3 GB).
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni en configuraciones de una sola tarjeta Arc Pro.
- Motor obligatorio: B-Line rc4 o superior, instalado con `scripts/install.sh --model qwen38`. La rama `main` incluye Qwen3.8; la rama antigua `qwen38-preview` no recibe actualizaciones.
- No carga en transformers, vLLM, SGLang ni llama.cpp.
- Throughput medido: 288,55 tok/s con un usuario, 748,78 tok/s totales con 16 usuarios y 951,68 tok/s totales con 64 usuarios, en el equipo de referencia del autor.
- El autor advierte que su equipo de pruebas tiene 12 tarjetas en una misma maquina, por lo que cada tarjeta opera en PCIe x8 Gen4; equipos de escritorio con ranuras x16 podrian obtener cifras superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4 | no disponible | no disponible | 0,024095 (media) | qwen-community-1.0 | Solo B-Line rc4+, 4x Intel Arc Pro B70/B65 |
| Intel/Qwen3.8-Flash-Next-W4A16-AutoRound | no disponible | no disponible | 0,045475 (media) | no disponible | Motor no especificado en la informacion |
| Qwen3.8-Flash-Next (BF16) | no disponible | no disponible | referencia (perplejidad 3,4640) | qwen-community-1.0 | Ecosistema estandar de Qwen |

La comparativa se limita a las tres variantes mencionadas en la model card. No se dispone de datos sobre otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no carga en transformers, vLLM, SGLang ni llama.cpp; solo funciona con B-Line rc4 o superior. Esto lo hace inutil para la mayoria de pipelines de produccion estandar.
- B-Line es un fork no oficial de Xenithium, no esta respaldado por Niluthon, Qwen ni Intel, y no se ha probado en el Xenithium upstream.
- El autor reconoce que Intel AutoRound tiene menor perplejidad en sus pruebas (3,3758 frente a 3,4814); la ventaja de esta build esta en KL y acuerdo de token, no en perplejidad.
- Las metricas de calidad y velocidad provienen de un unico conjunto de prueba y de herramientas propias del autor; no se han ejecutado suites de benchmarks publicas.
- Las notas de rc4 mencionan un fallo intermitente en rc3 (`server: qwen38 model: card 0 timed out waiting for the step's PLE rows`) cuya causa no se ha establecido; rc4 incluye un endurecimiento del lector de filas como posible correccion.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; debe revisarse el fichero LICENSE antes de cualquier despliegue productivo.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica.
- El modelo tiene 13 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.
- El instalador de B-Line usa la lista de checksums de Intel, por lo que imprimira una advertencia al reconocer este checkpoint; el autor indica que el instalador lo detecta por contenido (`experts-Lxx`, `trunk-*`, `ple-int8-*` y la entrada `xenithium_bake` en `config.json`).

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Qwen3.8-Flash-Next-B-Line-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Version Intel AutoRound de referencia: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
