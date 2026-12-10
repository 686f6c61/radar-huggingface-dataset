# staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B (35.896.231.808 parametros totales, arquitectura MoE con aproximadamente 3B parametros activos por token, segun la nomenclatura A3B). La publica el usuario staccs dentro de la denominada "QwenCoin fleet", una coleccion de cuantizaciones orientadas a hardware concreto, y utiliza el motor TensorFold junto con los formatos de cuantizacion propietarios de llamAmpere.

El objetivo del artefacto es hacer viable un modelo MoE de 35B en tarjetas Ampere de 12 GB de VRAM (RTX 3060 12 GB, RTX 3080 12 GB, RTX 3080 Ti 12 GB) manteniendo una ventana de contexto declarada de 262.144 tokens (256K). Para lograrlo, los expertos enrutados del MoE permanecen en RAM del sistema y se gestionan mediante una cache automatica de expertos en VRAM, mientras que atencion, expertos compartidos y cabeza de salida se mantienen en GPU.

La relevancia es doble: por un lado demuestra tecnicas agresivas de cuantizacion mixta (3 bits en expertos, 6,5 bits en atencion) sobre un modelo grande; por otro, depende de un runtime no estandar (llamAmpere v0.8.1+, no compatible con llama.cpp de serie) y de una tabla de embeddings N-gram externa obligatoria, lo que limita su portabilidad. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con cabeza MTP integrada y tabla de embeddings N-gram por capa) |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | aproximadamente 3B (denominacion A3B; no se detalla en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256K) segun la model card; hasta 1M en tarjetas de 24 GB con todo en GPU |
| Tipos de cuantizacion | ATX-3.5bpw (mixta: `AI6.5NL` 6,5 bits en atencion/expertos compartidos/cabeza, `AmpInt+` 5 bits en esas mismas zonas, `AmpInt+` 3 bits ponderado por Hessian en los 120 tensores de expertos enrutados, `Q8_0` en embeddings e hyper-connections, `BF16` en normas y gates) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 15.506.420.096 bytes / 14,44 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35,9B parametros totales y del orden de 3B activos por token, segun indica el sufijo A3B. Incluye una cabeza MTP (multi-token prediction) integrada en el mismo archivo de pesos y una tabla de embeddings N-gram por capa de unos 20B parametros que el autor separa en un archivo externo ("External N-gram Embedding Table"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

La cuantizacion es el elemento tecnico diferencial. El autor aplica un esquema mixto por sensibilidad: mantiene en 6,5 bits (`AI6.5NL`) y 5 bits (`AmpInt+`) la atencion, los expertos compartidos y la cabeza de salida; baja a 3 bits (`AmpInt+` ponderado por Hessian) los 120 tensores de expertos enrutados; usa `Q8_0` para embeddings y hyper-connections y `BF16` para normas y gates. La KV cache emplea un formato propietario de 4 bits denominado SJ-KVaRN. El runtime necesario es llamAmpere v0.8.1 o superior (builds para Linux y Windows, con soporte HIP, Vulkan y Metal), que no es llama.cpp estandar: los archivos no cargan en llama.cpp de serie. Los loaders para ROCm, MLX y MPS estan en pull requests abiertas y, segun la propia model card, todavia no se ha generado ningun token desde esos checkpoints.

## Capacidades

- Generacion de texto conversacional y razonamiento en un pipeline declarado `image-text-to-text`, lo que sugiere soporte multimodal de imagen y texto (no se detalla la naturaleza exacta del modulo de vision en la informacion disponible).
- Capacidad MoE con enrutamiento por token: activa aproximadamente 3B parametros por token sobre un total de 35,9B, lo que reduce el coste computacional por paso.
- Cabeza MTP (multi-token prediction) integrada, que puede habilitar decodificacion especulativa o generacion de varios tokens por paso.
- Contexto largo de hasta 262.144 tokens en el tier de 12 GB y hasta 1M en configuraciones con todo el modelo en GPU de 24 GB.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en una estacion de trabajo con RTX 3060 12 GB: gracias a los 256K tokens de contexto, se puede cargar un contrato, un informe tecnico o un expediente completo y hacer preguntas sobre el sin trocear el texto, manteniendo los expertos en RAM del sistema.
- Asistente local de programacion con contexto de repositorio: el modelo puede recibir varios archivos y el historial de una sesion larga dentro de la ventana de 256K, lo que resulta util para refactorizaciones que abarcan multiples modulos en un equipo con GPU Ampere de 12 GB.
- Procesamiento por lotes de documentacion con imagen y texto: al declararse `image-text-to-text`, encaja en tareas de extraccion de datos de capturas, formularios escaneados o diagramas combinados con texto, siempre que se valide la calidad multimodal real.
- Despliegue en un servidor domestico o small office con una sola GPU de 12 GB: el modo `--cpu-moe` con cache automatica de expertos permite servir un modelo de 35B sin adquirir hardware de 80 GB, a costa de mayor latencia por token.
- Investigacion sobre cuantizacion extrema: util como banco de pruebas para medir la degradacion de un MoE de 35B a 3,5 bits por peso frente a BF16 (la model card reporta desviaciones KLD de la tabla N-gram, no del modelo completo).
- Prototipado de pipelines multimodales offline: al no requerir conexion a APIs externas, sirve para entornos con requisitos de privacidad donde los datos no pueden salir de la maquina.
- Evaluacion comparativa de runtimes: permite contrastar llamAmpere frente a llama.cpp estandar en terminos de throughput y calidad, dado que los archivos no son intercambiables entre ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta datos de ajuste de memoria y de impacto de cuantizacion de la tabla N-gram externa (desviacion KLD respecto a la tabla BF16: `0.0003` para 8 bits, `0.0002` para 5 bits y entre `+0.0004` y `+0.0008` para 4 bits), no metricas de calidad del modelo como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 14,44 GiB, pero el diseno del tier asume que los expertos enrutados residen en RAM del sistema. En una tarjeta de 12 GB se reservan aproximadamente 1,9 GiB para pesos no experto, unos 1,3 GiB para la KV cache de 256K en 4 bits (SJ-KVaRN) y buffers de computo, dejando unos 6,7 GB para la cache de expertos en VRAM.
- RAM del sistema: se recomienda al menos el tamano del archivo (15,51 GB) libre por encima del sistema operativo, ya que los expertos enrutados se alojan en RAM.
- Almacenamiento: la tabla N-gram externa se transmite bajo demanda desde SSD NVMe por defecto; ocupa 21,76 GB en 8 bits, 15,36 GB en 5 bits o 11,52 GB en 4 bits.
- GPU objetivo: RTX 3060 12 GB, RTX 3080 12 GB y RTX 3080 Ti 12 GB (arquitectura Ampere). En tarjetas de 24 GB se puede mantener todo el modelo en GPU y alcanzar hasta 1M de contexto.
- GPU no soportadas de forma nativa: el runtime declarado es llamAmpere con builds HIP, Vulkan y Metal, pero los loaders para ROCm, MLX y MPS siguen en pull requests abiertas y no se ha validado generacion de tokens.
- Opciones de despliegue: `llama-server` de llamAmpere v0.8.1 o superior con los flags `--ple`, `-c 262144`, `-fa on`, `-ctk sjkvarn4`, `-ctv sjkvarn4`, `--cpu-moe` y `--moe-cache auto`. No es compatible con llama.cpp estandar, Ollama, vLLM ni TGI en el momento de la publicacion.
- Latencia y throughput: no disponibles. La model card no aporta tokens por segundo ni tiempos de prefill medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-12GB-3.5bpw (este) | 35,9B totales, ~3B activos | 256K (1M en 24 GB) | Apache 2.0 | llamAmpere v0.8.1+ | Cuantizacion mixta 3,5 bpw, tabla N-gram externa obligatoria |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales, ~3B activos | no disponible en la informacion | Apache 2.0 | llama.cpp con soporte qwen4 nativo (segun la model card, >= b12971) | Pesos sin cuantizar; requiere mucha mas VRAM/RAM |
| Otras cuantizaciones GGUF del mismo base | 35,9B | depende del build | Apache 2.0 | llama.cpp estandar | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento comparado (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime no estandar: los archivos no cargan en llama.cpp de serie; requieren llamAmpere v0.8.1 o superior, lo que reduce la portabilidad y complica el mantenimiento a largo plazo.
- Tabla N-gram externa obligatoria: sin el archivo `qwen4_ple_*.gguf` de `jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF` el modelo no funciona correctamente; ademas, se transmite desde NVMe por defecto, lo que anade latencia y dependencia de almacenamiento rapido.
- Estado incompleto de los loaders alternativos: ROCm, MLX y MPS estan en pull requests abiertas y, segun la propia model card, no se ha generado ningun token desde esos checkpoints; no deben considerarse soportados en produccion.
- Cuantizacion agresiva: 3 bits en los 120 tensores de expertos enrutados implica una degradacion de calidad no cuantificada con benchmarks en la informacion disponible; conviene validar en la tarea concreta antes de desplegar.
- Requisito de RAM: los expertos residen en RAM del sistema, por lo que se necesita al menos 15,51 GB libres adicionales; en equipos con poca memoria el rendimiento puede degradarse por swapping.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingue.
- Capacidades multimodales: el pipeline se declara `image-text-to-text`, pero no se detalla el modulo de vision ni se aportan ejemplos de uso; debe validarse empiricamente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del runtime llamAmpere y del motor TensorFold, que son proyectos separados con sus propias licencias.
- Repositorio con 0 likes y 969 descargas en el momento de la consulta: comunidad pequena, lo que reduce la probabilidad de soporte y de correccion de errores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-12GB-3.5bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla N-gram externa (companions): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- Runtime llamAmpere (releases): https://github.com/JakeATX/llamAmpere/releases
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
