# ubm/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere es un empaquetado todo-en-uno en formato `.basalt` (29,1 GB) del modelo Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos por token desarrollado por Alibaba Cloud. Sobre esa base, el usuario UkisAI aplico un fine-tune de tipo *uncensored/abliterated* (con salvaguardas de rechazo reducidas) y el autor ubm lo cuantizo con GSQ-RCO en `IQ3_S` (~3,50 bits por peso) y lo optimizo para GPUs NVIDIA Ampere (`sm_86`, serie RTX 30).

El paquete integra en un unico contenedor los pesos densos y de expertos, la tabla n-gram Engram comprimida (`hc8`), el proyector de vision (`vision/mmproj`), el drafter de decodificacion especulativa DFlash2 y el tokenizador con su plantilla de chat. Esta disenado para ejecutarse en el motor de inferencia Basalt con 8 GB de VRAM y 32 GB de RAM DDR4, soportando contextos de hasta 262.144 tokens (256K) mediante cache KV cuantizada `k8v4` y offload del codificador visual a CPU.

Es relevante porque demuestra que un MoE de 35B puede servir multimodalidad (texto e imagen), contexto de 256K y decodificacion especulativa en una GPU de consumo de gama media con 8 GB, algo tradicionalmente reservado a hardware profesional. Tambien conviene tener en cuenta que el fine-tune reduce las barreras de rechazo del modelo original, con las implicaciones legales y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp`), transformer con mezcla de expertos |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | Hasta 262.144 tokens (256K), verificado en uso activo a 132K+ con cache KV `k8v4` |
| Tipos de cuantizacion | GSQ-RCO `IQ3_S` (~3,50 bpw) + tabla n-gram `hc8` comprimida a 8 bits |
| Idiomas soportados | Ingles (en), aleman (de), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor unico `BASALTMF` (`.basalt`, 29,1 GB) con secciones internas `dense`, `experts`, `hc8`, `vision/mmproj`, `dflash2`, `tokenizer/*` y `gguf`/`meta` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (`qwen4exp`) de 35B parametros totales y 3B activos por token. Incluye un proyector multimodal de vision (`vision/mmproj`) con vocabulario de texto-vision propio, lo que habilita la modalidad image-text-to-text y comprension de video segun las etiquetas del repositorio. El paquete incorpora una tabla n-gram Engram (`hc8`) para acceso por I/O directo desde RAM del host, y pesos de un drafter DFlash2 para decodificacion especulativa embebida.

El fine-tune *Swift* de UkisAI, del que deriva este paquete, introduce un "Swift Thinking Profile" que reduce el numero de tokens de razonamiento redundante entre un 48 % y un 54 %, segun la model card, sin degradar segun el autor el rendimiento en codigo, matematicas o tareas agenticas. Ademas, el ajuste es de tipo uncensored/abliterated, con guardrails de rechazo reducidos respecto a las versiones estandar de Qwen4. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion GSQ-RCO `IQ3_S` la produce ISTA-DASLab y el empaquetado con optimizacion de layout para Ampere (`sm_86`) lo firma ubm para el motor Basalt. El contenedor separa pesos densos (`dense`), pesos de expertos enrutados con layout alineado a Ampere (`experts`), tabla Engram (`hc8`), vision (`vision/mmproj`, `vision/text_vocab`), drafter (`dflash2`) y tokenizador (`tokenizer/*`). No se ha detallado la etapa de alineamiento (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas en el modelo base Qwen4, reforzado por el fine-tune Swift.
- Comprension de imagenes (`image-text-to-text`) mediante el proyector de vision integrado.
- Comprension de video segun las etiquetas del repositorio (`video`, `video-understanding`); la model card no detalla el procedimiento.
- Modo de pensamiento con perfil Swift Thinking, con parametros de muestreo especificos para thinking y modo directo sin pensamiento.
- Multilingue: ingles, aleman y chino, ademas de etiqueta generica multilingue.
- Acceso a una tabla n-gram Engram (`hc8`) para recuperacion de n-gramas de forma directa en RAM.
- Decodificacion especulativa mediante el drafter DFlash2 embebido.
- El fine-tune es uncensored/abliterated, con menos negativas a peticiones.

## Casos de uso

- Automatizacion de analisis de imagenes en produccion: el modelo procesa entradas de imagen y texto con el proyector `vision/mmproj` offloaded a CPU, lo que permite clasificar, describir o extraer informacion de imagenes sin consumir VRAM adicional en la GPU.
- Pipelines de compresion de documentos con contexto largo: los 256K tokens de ventana permiten resumir contratos, informes o expedientes completos en una pasada, usando ademas los 132K+ verificados para contextos activos.
- Investigacion de comprension de video: con las etiquetas `video-understanding` y el proyector integrado, se puede analizar contenido audiovisual segmentado en clip/tokens de texto, aunque la model card no documenta un flujo especifico.
- Asistentes de codigo y agentes multi-paso: el modo thinking y el perfil Swift reducen token de razonamiento, y el drafter DFlash2 (~130 tok/s en el setup documentado) acelera respuestas interactivas en tareas agenticas o de generacion de codigo.
- Servicio self-hosted en GPU de consumo: desplegando con `basalt serve` en una RTX 3060/3070/3080 con 8 GB de VRAM y 32 GB de DDR4 se obtiene un endpoint OpenAI-compatible para pruebas internas, prototipos o entornos sin GPU profesional.
- Analisis de conversaciones y multilingue en ingles, aleman y chino: util para atencion al cliente o moderacion de contenido en esos idiomas, siempre que se controle mediante politicas propias el comportamiento del fine-tune uncensored.
- Investigacion de inferencia eficiente en MoE: el paquete es un banco de pruebas para combinar cuantizacion `IQ3_S`, cache KV `k8v4`, offload de vision y decodificacion especulativa en un solo contenedor.
- Generacion aumentada por recuperacion de n-gramas: la tabla Engram permite, segun la model card, acceso directo de n-gramas sin descargar shards separados, util para experimentos de recuperacion lexica o de n-gramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. La model card unicamente aporta cifras de rendimiento operativo:

| Metrica | Valor | Configuracion |
|---|---|---|
| Throughput de generacion | ~130 tok/s | 8 GB VRAM (RTX 30 / Ampere `sm_86`), 32 GB DDR4, `dflash2`, `--kv k8v4`, `--ple-io direct` |
| Contexto maximo configurado | 262.144 tokens | `--max-context 262144` |
| Contexto activo verificado | 132K+ tokens | misma configuracion |
| Reduccion de tokens de razonamiento | 48–54 % | perfil Swift Thinking |
| Cuantizacion | ~3,50 bpw (`IQ3_S`) | GSQ-RCO |

## Requisitos de hardware

- VRAM minima estimada: 8 GB para el setup verificado de la model card, con `--vram-reserve-mib 384` reservados para el sistema.
- GPU objetivo: NVIDIA Ampere (`sm_86`), es decir RTX 3060, 3070, 3080 y 3090. El contenedor esta optimizado para Ampere; otras arquitecturas no aparecen como soportadas en la informacion disponible.
- RAM del sistema: 32 GB DDR4 en la configuracion verificada, con stream de I/O directo (`--ple-io direct`) de la tabla Engram.
- Cabe en GPU de consumo: si, en la serie RTX 30 de NVIDIA con 8 GB o mas, segun el autor.
- Opciones de despliegue: motor Basalt (`basalt serve`) con servidor OpenAI-compatible. La model card no menciona soporte en vLLM, llama.cpp, Ollama o TGI, pues el formato `.basalt` es propio de Basalt.
- Flags relevantes de despliegue: `--vision cpu` (offload del proyector visual a CPU), `--kv k8v4` (cache KV cuantizada), `--ple-io direct`, `--max-context 262144`.
- Latencia y throughput: ~130 tok/s de generacion en 8 GB VRAM + 32 GB DDR4 con decodificacion especulativa DFlash2. No se informa de latencia por peticion ni de throughput con batch.
- El tamano del fichero es 29,1 GB, por lo que el almacenamiento debe tener al menos ese espacio mas margen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ubm/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere | 35B totales / 3B activos (MoE) | Hasta 262.144 tokens | Apache-2.0 | `.basalt` (BASALTMF) | Uncensored/abliterated, vision integrada, DFlash2, Optimizado Ampere `sm_86` |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos (MoE) | no disponible en la informacion | Apache-2.0 | safetensors (estandar de HF) | Modelo original de Alibaba Cloud, guardrails completos |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos (MoE) | no disponible en la informacion | Apache-2.0 (hereda) | GGUF multiparte | Fine-tune Swift en GGUF, requiere shards separados para vision y drafter |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos (MoE) | no disponible en la informacion | Apache-2.0 (hereda) | GGUF | Cuantizacion GSQ-RCO del modelo base sin el fine-tune uncensored |

La comparativa se limita a familiares directos del mismo modelo base; no se dispone de datos de modelos competidores de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El fine-tune es uncensored/abliterated: reduce los guardrails de rechazo del Qwen4 original. La propia model card incluye un aviso de contenido y pide uso responsable y conforme a la legislacion aplicable. Para produccion con usuarios finales conviene anadir filtros propios.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad; al estar cuantizado a ~3,50 bpw (`IQ3_S`), la perdida de precision puede degradar tareas delicadas frente al modelo sin cuantizar.
- La cuantizacion GSQ-RCO `IQ3_S` es de mezcla de precision y puede afectar de forma no uniforme a algunos dominios; no se publica comparativa frente a `Q8` o BF16.
- Contexto muy largo (132K–256K): aunque el autor verifica 132K+ activos, la calidad con 262K en un modelo MoE cuantizado a 3,5 bpw no esta evaluada con benchmarks en la informacion disponible.
- Compatibilidad de hardware: optimizado para NVIDIA Ampere (`sm_86`); en otras arquitecturas de GPU o en CPU el rendimiento y el soporte no estan garantizados por la informacion disponible.
- Formato propietario: solo ejecuta en el motor Basalt; no es portable a vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructuras existentes.
- Idiomas: ingles, aleman y chino etiquetados; el resto de idiomas (incluido el espanol) no cuentan con garantia de calidad.
- Licencia Apache-2.0 del modelo base y de las derivaciones, pero el uso del contenedor `.basalt` depende de la licencia y soporte del motor Basalt; conviene revisar sus terminos antes de desplegar en produccion.
- Salida de texto multimodal: la modalidad es image-text-to-text (entrada de imagen, salida de texto); no se documenta generacion de imagen ni de audio.
- El repositorio tiene 437 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ubm/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift en GGUF (autor ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Perfil del autor en Hugging Face: https://huggingface.co/ubm
- Perfil del autor del fine-tune: https://huggingface.co/ukisai
