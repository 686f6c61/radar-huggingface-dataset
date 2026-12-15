# yassinsolim/Qwen3.8-27B-Caldera

## Resumen

Qwen3.8-27B-Caldera es un paquete de pesos autocontenido en formato `.basalt` para Caldera, el port a AMD ROCm/HIP del runtime Basalt, orientado a GPUs RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior. Lo publica el usuario yassinsolim y deriva del modelo cuantizado QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4, un Qwen3 denso de 27.000 millones de parametros con cuantizacion consciente del entrenamiento (QAT) en NVFP4.

El pack integra en un unico archivo las proyecciones densas NVFP4, la cabeza de salida en FP8, el tokenizador, la torre de vision y dos drafters (MTP y DFlash 2) en Q8_0 para decodificacion especulativa. Su relevancia es practica: permite ejecutar un modelo de 27B con cuantizacion de 4 bits en GPUs AMD de consumo y gama profesional con 24 GB o mas de VRAM, sin depender de CUDA ni de convertidores externos.

El repositorio ocupa 21,1 GB, se publica bajo licencia Apache-2.0 y no registra descargas ni valoraciones en el momento de la consulta. No hay informacion sobre el pipeline ni sobre los idiomas soportados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), con torre de vision y drafters MTP + DFlash 2 |
| Parametros totales | 27B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el ejemplo de configuracion usa `max-context: 8192` |
| Tipos de cuantizacion | NVFP4 con QAT en proyecciones densas, FP8 en la cabeza de salida, Q8_0 en los drafters, KV cache en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (pack propietario de Basalt/Caldera); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3 denso de 27B. Sobre esa base, el pack aplica cuantizacion consciente del entrenamiento (QAT) en formato NVFP4 para las proyecciones densas, mantiene la cabeza de salida en FP8 y anade dos drafters cuantizados en Q8_0: uno basado en Multi-Token Prediction (MTP) y otro DFlash 2. Ambos se emplean para decodificacion especulativa, lo que reduce la latencia de generacion al proponer varios tokens por paso y verificarlos con el modelo principal. El pack incluye tambien una torre de vision, lo que indica soporte multimodal de entrada de imagen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documenta la metodologia concreta del proceso QAT ni el impacto medido de la cuantizacion NVFP4 en la calidad respecto al modelo en precision completa.

## Capacidades

- Generacion de texto y razonamiento en un modelo denso de 27B.
- Procesamiento de imagenes mediante la torre de vision incluida en el pack.
- Decodificacion especulativa con drafters MTP y DFlash 2 para acelerar la inferencia.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) a traves de `basalt serve`.
- KV cache cuantizada en int8, configurable en el archivo `basalt_config.json`.
- Ejecucion en GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 bajo ROCm 7.x o superior.
- No se documenta soporte de tool calling, function calling, modo agente ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en GPUs AMD de consumo: el pack de 21,1 GB cabe en tarjetas RDNA 3/RDNA 4 con 24 GB de VRAM, lo que permite ejecutar un modelo de 27B en un equipo de escritorio con ROCm 7.x sin depender de CUDA.
- Servicio de chat compatible con OpenAI: `basalt serve` expone `/v1/chat/completions`, de modo que se puede conectar un cliente existente (por ejemplo, una interfaz web o un SDK de OpenAI) cambiando solo la URL base y el nombre del modelo.
- Procesamiento de documentos con imagenes: la torre de vision incluida permite tareas de descripcion de imagenes o extraccion de informacion a partir de capturas y documentos escaneados en entornos donde no hay GPUs NVIDIA.
- Evaluacion y benchmarking de rendimiento en hardware AMD: `basalt-bench` mide throughput y latencia del pack, util para comparar configuraciones de KV cache (int8 frente a otras) y el efecto de los drafters especulativos.
- Despliegue en estaciones de trabajo con ROCm: al ser un unico archivo `.basalt` con tokenizador, torre de vision y drafters, simplifica la distribucion y el versionado del modelo en infraestructura AMD.
- Prototipado de aplicaciones multilingues o de razonamiento: al ser un Qwen3 de 27B, es adecuado para tareas de generacion y analisis de texto, aunque el soporte exacto de idiomas no esta documentado en la ficha.
- Integracion en pipelines de inferencia con contexto moderado: el ejemplo de configuracion fija 8192 tokens de contexto con KV en int8, un punto de partida razonable para chat multi-turno y resumen de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 24 GB o mas, segun la tabla de archivos de la model card (pack de 21,1 GB).
- GPUs soportadas: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior.
- No hay soporte documentado para GPUs NVIDIA ni para Apple Silicon en este pack.
- Despliegue: runtime Caldera (port ROCm/HIP de Basalt), compilado con CMake y Ninja (`-DBASALT_MODELS=all`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Servidor incluido: `basalt serve` con API compatible con OpenAI en el puerto configurado (8080 en el ejemplo).
- KV cache: configurable en int8 mediante la clave `kv` del archivo `basalt_config.json`.
- Latencia y throughput: no disponibles; la model card solo indica que existe `basalt-bench` para medirlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B-Caldera | 27B denso | No disponible (ejemplo: 8192) | NVFP4 QAT + FP8 + Q8_0 drafters, `.basalt` | Apache-2.0 | AMD ROCm (RDNA 2/3/3.5/4) |
| QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 | 27B denso | No disponible | NVFP4 QAT | Apache-2.0 | No especificado |
| jesdga/Qwen3.8-27B-Basalt | 27B denso | No disponible | Formato `.basalt` (Basalt original) | No disponible | No especificado (Basalt) |

No se dispone de datos de rendimiento de ninguno de los tres modelos para establecer comparaciones cuantitativas. La diferencia principal entre Caldera y el pack Basalt original es el backend: Caldera implementa ROCm/HIP para GPUs AMD, mientras que Basalt se asocia al ecosistema original del formato.

## Limitaciones y advertencias

- La cuantizacion NVFP4 con QAT puede introducir perdida de calidad frente al modelo en precision completa; no se publican evaluaciones que cuantifiquen esa degradacion.
- El formato `.basalt` solo es legible por Basalt/Caldera; no hay conversion documentada a GGUF ni a safetensors, lo que limita la portabilidad a otros runtimes.
- El pack esta restringido a GPUs AMD con ROCm 7.x o superior; no funciona en CUDA ni en otros aceleradores.
- La longitud de contexto real del modelo no se documenta; el ejemplo usa 8192 tokens, pero no se confirma el maximo soportado.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El repositorio tiene 0 descargas y 0 valoraciones, y fue creado y actualizado en el mismo minuto; no hay evidencia de uso en produccion ni de validacion por terceros.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4 y del formato Basalt antes de un uso comercial.
- No se documenta soporte de tool calling ni de modo agente, por lo que no es adecuado para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yassinsolim/Qwen3.8-27B-Caldera
- Modelo base: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Runtime Caldera (ROCm/HIP): https://github.com/yassinsolim/caldera
- Runtime Basalt: https://github.com/jesdga95/basalt
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
