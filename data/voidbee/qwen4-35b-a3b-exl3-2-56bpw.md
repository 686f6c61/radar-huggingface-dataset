# VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw

## Resumen

VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario VoidBee el 22 de diciembre de 2026. El modelo base es un Mixture-of-Experts de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B del identificador), orientado a inferencia eficiente con contexto y capacidades multimodales, ya que la cuantizacion incluye un codificador de vision y un modulo MTP (multi-token prediction).

La distribucion cuantizada emplea 2,56 bits por peso en el decodificador, 6 bpw en la cabeza LM y en el codificador de vision, y 4 bpw en el modulo MTP, con codebook `mul1` y calibracion de 128 muestras x 2048 tokens. El repositorio ocupa 14,2 GB, lo que permite ejecutar un modelo de 35B en GPUs de consumo con suficiente VRAM, algo inviable en precision completa. Es relevante ahora porque combina un modelo MoE de ultima generacion con una cuantizacion agresiva de bits bajos pensada para ExLlamaV3, y porque introduce una licencia derivada inusual (MITNC-1.0) que restringe el uso por parte de Anthropic y sus afiliados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con codificador de vision y modulo MTP |
| Parametros totales | 35B (7.046.921.856 parametros en los pesos cuantizados del Hub) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 2,56 bpw (decoder), 6 bpw (LM head y vision encoder), 4 bpw (MTP), codebook `mul1` |
| Idiomas soportados | No disponibles |
| Licencia | Doble: Apache 2.0 (pesos base) + MITNC-1.0 (pesos cuantizados derivados) |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts de tipo transformer con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion EXL3 preserva la estructura MoE e incluye componentes adicionales: un codificador de vision (6 bpw) que indica soporte multimodal, y un modulo MTP (multi-token prediction, 4 bpw) empleado para decodificacion especulativa o generacion acelerada. La cuantizacion se genero con `exllamav3` 1.7.1, con 2,56 bits por peso en el decodificador, calibracion sobre 128 secuencias de 2048 tokens y codebook `mul1`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO u otros ajustes de alineamiento. Tampoco se documentan innovaciones tecnicas del modelo base mas alla de las implicitas en la arquitectura MoE y el modulo MTP.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de activacion dispersa (3B parametros activos por token).
- Capacidades multimodales: el repositorio incluye un codificador de vision cuantizado a 6 bpw, lo que indica soporte de entrada de imagenes.
- Decodificacion acelerada mediante modulo MTP (multi-token prediction) a 4 bpw.
- Razonamiento, codigo y matematicas: no disponible de forma explicita en la informacion proporcionada; dependen del modelo base Qwen4-35B-A3B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Compatibilidad con ExLlamaV3 como libreria de inferencia.

## Casos de uso

- Despliegue local en GPU de consumo: un modelo MoE de 35B cuantizado a 2,56 bpw ocupa 14,2 GB, lo que permite ejecutarlo en tarjetas de 24 GB (RTX 3090, RTX 4090) con ExLlamaV3, algo imposible en precision completa.
- Asistente multimodal en estacion de trabajo: el codificador de vision a 6 bpw permite procesar imagenes junto a texto en un unico modelo local, adecuado para consultas sobre capturas, documentos escaneados o diagramas.
- Inferencia de baja latencia en servidores con una sola GPU: al activar solo 3B parametros por token, el throughput es mucho mayor que el de un modelo denso de 35B, lo que resulta util para atencion al cliente multi-turno o chat interactivo autoalojado.
- Generacion acelerada con MTP: el modulo MTP integrado posibilita decodificacion especulativa para reducir la latencia por token en tareas de generacion larga (resumenes, redaccion de codigo).
- Evaluacion e investigacion de cuantizacion EXL3: el repositorio sirve como referencia reproducible de configuracion (2,56 bpw decoder, 6 bpw vision/LM head, 4 bpw MTP, codebook `mul1`) para estudiar el impacto de bits bajos en modelos MoE.
- Prototipado de pipelines agente con restricciones de memoria: combinando MoE y 14 GB de pesos, es posible levantar entornos de prueba con margen de VRAM para caches KV y herramientas auxiliares.
- Uso interno en organizaciones con requisitos de privacidad: la inferencia local con ExLlamaV3 evita enviar datos a APIs externas, siempre que se respete la licencia MITNC-1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,2 GB solo para pesos; con cache KV y overhead de ExLlamaV3, se recomienda al menos 16-18 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) con margen razonable; en tarjetas de 16 GB el margen es ajustado y depende de la longitud de contexto y el tamano de cache KV.
- Opciones de despliegue: ExLlamaV3 (`exllamav3`), motor nativo obligatorio para el formato EXL3; no es directamente compatible con llama.cpp, Ollama o vLLM sin reconversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw | 35B totales / 3B activos | No disponible | EXL3 2,56 bpw | Apache 2.0 + MITNC-1.0 | Hugging Face, ExLlamaV3 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Precisión completa | Apache 2.0 | Hugging Face |
| Alternativas densas de ~30-35B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cuantizacion agresiva a 2,56 bpw: esperable degradacion de calidad respecto al modelo base en tareas de razonamiento, codigo y matematicas; no se han publicado evaluaciones que cuantifiquen la perdida.
- Riesgo de alucinacion: inherente a modelos de lenguaje; la cuantizacion de bits bajos puede agravarlo en dominios sensibles.
- Idiomas y contexto no documentados en la informacion proporcionada.
- Licencia dual restrictiva: los pesos cuantizados se rigen por MITNC-1.0, que excluye explicitamente a Anthropic, PBC, sus afiliados y crawlers, e incluye un opt-out de text-and-data-mining bajo el articulo 4(3) de la Directiva UE 2019/790; revisar compatibilidad antes de uso comercial.
- Dependencia de ExLlamaV3: el formato EXL3 no es portable a motores como llama.cpp o vLLM sin reconvertir; limita las opciones de despliegue.
- Repositorio con muy poca traccion (70 descargas, 1 like) y creado recientemente; sin benchmarks ni validacion comunitaria.
- Mencion de etiquetas think: no consta en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia MITNC: https://huggingface.co/VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw/blob/main/LICENSE-MITNC
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
