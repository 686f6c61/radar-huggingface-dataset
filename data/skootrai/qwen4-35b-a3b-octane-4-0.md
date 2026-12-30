# SkootrAI/Qwen4-35B-A3B-Octane-4.0

## Resumen

Qwen4-35B-A3B-Octane-4.0 es una cuantizacion no oficial del modelo Qwen/Qwen4-35B-A3B de Alibaba, producida por SkootrAI mediante su pipeline "Skootr Refinery" y empaquetada en el formato de pesos `.2sw` propietario del motor de inferencia 2stroke. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, disenado para generacion de texto y tareas multimodales de imagen a texto.

La relevancia de esta ficha radica en que reduce el peso del modelo de 113,65 GB en BF16 a 38,44 GB (35,80 GiB) aplicando cuantizacion mixta: 4 bits (`kOctane`) para los expertos dispersos, 8 bits (`Q8_0`) para atencion, atencion lineal, expertos compartidos y cabezal de salida, y 6 bits (`INT6`) para la tabla de embeddings por capa (PLE). Ademas, incluye la torre de vision en BF16 y un borrador especulativo MTP de una capa.

El punto critico para evaluar este artefacto es que **no es un checkpoint GGUF, Safetensors ni MLX**: solo se ejecuta en el motor 2stroke. Esto limita su portabilidad frente a otras cuantizaciones del mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, expertos compartidos, Hyper-Connections y tabla de embeddings por capa (PLE); torre de vision BF16 y borrador especulativo MTP de 1 capa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | No disponible de forma explicita; se reportan pruebas de prefill hasta `pp32768` con prefilling disperso QSA |
| Tipos de cuantizacion | Mixta: 4-bit `kOctane` (expertos MoE), 8-bit `Q8_0` (atencion, atencion lineal, expertos compartidos, cabezal de salida, Hyper-Connections, embeddings de token), 6-bit `INT6` (tabla PLE n-gram), BF16 (torre de vision) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (exclusivo del motor 2stroke; no compatible con GGUF, Safetensors ni MLX) |

Datos adicionales del artefacto: 1.683 tensores, 38,44 GB / 35,80 GiB totales, desglose de 17,86 GiB de pesos activos de texto en GPU, 15,50 GiB de tabla PLE n-gram y ~2,44 GiB entre torre de vision y borrador MTP. SHA-256 del fichero: `07d6f2990465836c025498be3ed9eabe3273cb42f72048535393aa5fccc990d4`.

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos por capa y enrutamiento top-8, lo que da 3B de parametros activos sobre 35B totales. La model card de esta cuantizacion indica ademas el uso de atencion lineal, expertos compartidos, Hyper-Connections y una tabla de embeddings por capa (Per-Layer Embedding, PLE) de tipo n-gram, que en esta build ocupa 15,50 GiB en precision INT6. La arquitectura incorpora tambien un mecanismo de prefilling disperso denominado QSA para contextos largos y un borrador especulativo MTP nativo de una capa.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base fue entrenado con RLHF o DPO. La model card de esta ficha solo documenta el proceso de cuantizacion y su fidelidad respecto al BF16: QuantMark del 96,17 % con una divergencia KL de 0,03903. No se detalla el procedimiento de calibracion empleado por Skootr Refinery.

## Capacidades

- Generacion de texto y procesamiento multimodal de imagen a texto (pipeline `image-text-to-text`).
- Razonamiento con modo de razonamiento activado por defecto en los benchmarks de rendimiento reportados.
- Codigo y matematicas: el autor etiqueta el modelo base como Qwen4, pero **no se documenta explicitamente** el rendimiento en generacion de codigo o matematicas en esta ficha.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion disponible.
- Agentes y razonamiento multi-paso: no documentado explicitamente.
- Capacidades multilingues: no documentadas; el campo de idiomas aparece como "no disponible".
- Decodificacion especulativa nativa mediante borrador MTP de una capa incluido en el paquete.
- Prefilling disperso QSA para contextos largos (hasta `pp32768` medido).
- Servidor compatible con la API de OpenAI (`/v1`) a traves de 2stroke, con interfaz web de chat integrada.

## Casos de uso

- **Despliegue local multimodal en estacion de trabajo con GPU de 32-96 GB**: el modelo cabe en una GPU AMD Radeon AI PRO R9700 (32 GB) o NVIDIA RTX PRO 6000 Blackwell (96 GB) con el motor 2stroke, lo que permite ejecutar un MoE de 35B en hardware profesional de una sola tarjeta y procesar imagenes y texto en el mismo pipeline.
- **Procesamiento de documentos largos con imagenes**: el soporte de QSA con prefilling disperso mantiene el throughput de prefill casi plano entre 4K y 32K tokens (19.428 tok/s a `pp4096` y 19.416 tok/s a `pp32768` en RTX PRO 6000 Blackwell), lo que lo hace adecuado para extraer informacion de informes, facturas o capturas de pantalla con contexto extenso.
- **Asistente de chat autohospedado con API compatible con OpenAI**: el comando `2stroke serve` expone `http://127.0.0.1:8080/v1` con `"model": "qwen4-35b-a3b"`, de modo que cualquier cliente compatible puede integrarse sin cambios de codigo, lo que simplifica migraciones desde APIs en la nube.
- **Atencion al cliente con contexto multi-turno en entornos con hardware unificado**: en Apple M1 Ultra (64 GB) o AMD Strix Halo iGPU el modelo arranca con decodificacion de 64,6 y 51,5 tok/s respectivamente, suficiente para conversaciones interactivas sin depender de GPU dedicada.
- **Inferencia por lotes en agregado o servidor**: con configuracion `4s / 8s` el throughput agregado alcanza 467,6-533,7 tok/s en RTX PRO 6000 Blackwell y 286,4-319,7 tok/s en R9700, lo que permite servir varios usuarios concurrentes con el mismo modelo sobre una unica tarjeta.
- **Investigacion sobre cuantizacion e inferencia especulativa**: el paquete incluye borrador MTP y codigos de verificacion (`2stroke models verify`, `sha256sum`), util para reproducir experimentos de cuantizacion mixta y medir aceptacion del borrador especulativo frente a BF16.
- **Prototipado offline en DGX Spark o hardware unificado con 128 GB**: el modelo cabe completamente en memoria unificada y ofrece 65,9 tok/s en decodificacion simple y hasta 223,4 tok/s agregados, un escenario util para entornos sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Solo reporta una metrica de fidelidad de cuantizacion y mediciones de throughput del motor 2stroke.

| Metrica | Valor |
|---|---|
| QuantMark (vs BF16) | 96,17 % |
| Divergencia KL vs BF16 | 0,03903 |

Rendimiento medido con `2stroke serve` (`temperature = 0`, KV cache `turbo4` de 4 bits, razonamiento por defecto, `--prefix-cache=false`; valores en tok/s):

| Hardware | Prefill (512 / 2048 / 4096) | Decode 1s (plain) | Decode 1s (`--spec`) | Decode 4s / 8s (agg) |
|---|---:|---:|---:|---:|
| AMD Radeon AI PRO R9700 (`gfx1201`, 32 GB) | 4.649 / 7.794 / 8.245 | 125,3 | 162,4-172,0 | 286,4 / 319,7 |
| AMD Strix Halo iGPU (`gfx1151`, unificado) | 1.152 / 1.458 / 1.482 | 51,5 | 69,4-70,4 | 118,5 / 148,2 |
| Apple M1 Ultra (Metal, 64 GB unificados) | 487 / 604 / 566 | 64,6 | 59,5-63,7 | 102,4 / 106,2 |
| NVIDIA DGX Spark (`GB10`, `sm_121`, 128 GB unificados) | 3.596 / 4.805 / 5.210 | 65,9 | 80,8-96,0 | 160,6 / 223,4 |
| NVIDIA RTX PRO 6000 Blackwell (`sm_120`, 96 GB) | 10.724 / 18.748 / 19.428 | 229,8 | 253,8-327,0 | 467,6 / 533,7 |

Prefill con contexto largo (QSA):

| Hardware | `pp4096` | `pp16384` (QSA) | `pp32768` (QSA) |
|---|---:|---:|---:|
| NVIDIA DGX Spark (`GB10`, `sm_121`) | 5.210 | 5.214 | 5.228 |
| NVIDIA RTX PRO 6000 Blackwell (`sm_120`) | 19.428 | 19.523 | 19.416 |

Nota: el throughput de decodificacion especulativa varia segun la tarea y la tasa de aceptacion del borrador. Las cifras de RTX PRO 6000 Blackwell se midieron en una tarjeta Max-Q de 300 W.

## Requisitos de hardware

- **VRAM/residentes**: el paquete completo ocupa 38,44 GB (35,80 GiB), pero el motor 2stroke gestiona la tabla PLE n-gram (15,50 GiB) de forma dinamica: la coloca en VRAM si cabe, en memoria RAM del sistema si no, y recurre a disco como ultimo recurso. Los pesos activos de texto en GPU son 17,86 GiB y el resto (~2,44 GiB) corresponde a torre de vision y borrador MTP.
- **GPU probadas por el autor**: AMD Radeon AI PRO R9700 (32 GB), AMD Strix Halo iGPU, Apple M1 Ultra (64 GB unificados), NVIDIA DGX Spark (GB10, 128 GB unificados) y NVIDIA RTX PRO 6000 Blackwell (96 GB). No se reportan mediciones en RTX 4090, A100 ni H100.
- **Cabida en GPU de consumo**: el autor no incluye pruebas en GPU de consumo tipo RTX 4090 (24 GB). Con 17,86 GiB de pesos activos mas el borrador MTP y la torre de vision, un modelo de 24 GB podria alojar los pesos activos pero la tabla PLE de 15,50 GiB tendria que residir en RAM o disco, lo que reducira el rendimiento; no hay datos medidos para confirmarlo.
- **Opciones de despliegue**: exclusivamente el motor 2stroke (`2stroke pull`, `2stroke chat`, `2stroke serve`, `2stroke models verify`). Tambien se puede invocar `sha256sum` sobre el fichero. **No es compatible con vLLM, llama.cpp, Ollama, TGI, MLX ni transformers**, ya que el formato `.2sw` es propietario.
- **Latencia y throughput**: ver la tabla de la seccion de benchmarks. En resumen, hasta 533,7 tok/s agregados en RTX PRO 6000 Blackwell y 229,8 tok/s de decodificacion simple; 319,7 tok/s agregados en R9700; 223,4 tok/s agregados en DGX Spark; 106,2 tok/s agregados en M1 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B (3B activos) | No disponible | Apache 2.0 | Safetensors | Disponible en HF |
| Qwen4-35B-A3B-Octane-4.0 | 35B (3B activos) | No disponible | Apache 2.0 | `.2sw` (solo 2stroke) | Disponible en HF |
| Otras cuantizaciones GGUF/MLX de Qwen4-35B-A3B | 35B (3B activos) | No disponible | Apache 2.0 | GGUF, MLX | No verificadas en la informacion disponible |

La comparativa con otras cuantizaciones del mismo modelo base no puede completarse con datos verificados: la informacion disponible no incluye repositorios GGUF o MLX equivalentes, por lo que no se dispone de cifras de tamano, perplejidad ni throughput comparables. Respecto al modelo base en BF16, la ventaja de esta build es la reduccion de tamano de 113,65 GB a 38,44 GB (un 66,2 % menos) con una fidelidad QuantMark del 96,17 %; la desventaja es la dependencia de un motor propio.

## Limitaciones y advertencias

- **Dependencia total del motor 2stroke**: el fichero `.2sw` no es un GGUF, Safetensors ni MLX. No puede cargarse en vLLM, llama.cpp, Ollama, TGI, transformers ni MLX. Cualquier integracion en produccion exige instalar 2stroke, con el coste de mantenimiento y el riesgo de dependencia de un proveedor concreto.
- **Cuantizacion no oficial**: es un artefacto de terceros (SkootrAI), no publicado ni respaldado por Alibaba Cloud ni el equipo de Qwen. La model card indica explicitamente que no esta afiliado ni respaldado por Alibaba.
- **Divergencia respecto al BF16**: QuantMark del 96,17 % y KL de 0,03903 implican un 3,83 % de perdida de fidelidad en la metrica; en tareas sensibles (razonamiento enrutable, codigo de precision, matematicas) la degradacion puede ser mayor que la metrica global sugiere. No hay evaluaciones por tarea publicadas.
- **Riesgo de alucinacion**: no se documenta ningun control especifico de alucinacion ni evaluacion de veracidad; la cuantizacion de 4 bits en los expertos MoE puede amplificar errores en tareas de conocimiento factual.
- **Idiomas no documentados**: el campo de idiomas es "no disponible". No se garantiza un comportamiento multilingue equivalente al del modelo base, y no hay evaluaciones en castellano.
- **Contexto**: no se declara la longitud de contexto oficial del modelo. Las mediciones de `pp32768` con QSA sugieren soporte al menos hasta 32K, pero no hay confirmacion del maximo efectivo ni de la calidad de recuperacion en contextos largos.
- **Licencia**: Apache 2.0, la misma que el modelo base. No obstante, el uso comercial queda condicionado a los terminos del motor 2stroke, cuyo licenciamiento no se detalla en la informacion disponible; conviene revisar el repositorio del motor antes de uso comercial.
- **Hardware**: escasa cobertura de GPU de consumo (no hay datos en RTX 4090 ni en A100/H100). El rendimiento en tarjetas menores dependera criticamente de si la tabla PLE de 15,50 GiB entra en VRAM o se descarga a RAM.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, con creacion el 29 de diciembre de 2026. Es un artefacto muy reciente y con validacion comunitaria nula.

## Enlaces

- [SkootrAI/Qwen4-35B-A3B-Octane-4.0 en Hugging Face](https://huggingface.co/SkootrAI/Qwen4-35B-A3B-Octane-4.0)
- [Qwen/Qwen4-35B-A3B (modelo base)](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio de 2stroke en GitHub](https://github.com/SkootrAI/2stroke)
- [Sitio de Skootr](https://skootr.ai)
- [Script de instalacion de 2stroke](https://skootr.ai/2stroke.sh)
