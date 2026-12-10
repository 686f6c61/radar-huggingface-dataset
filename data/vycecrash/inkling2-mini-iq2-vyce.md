# vycecrash/inkling2-mini-iq2-vyce

## Resumen

inkling2-mini-iq2-vyce es un snapshot no modificado del repositorio `unsloth/Inkling-2-Mini-GGUF`, publicado por el usuario vycecrash con el objetivo de preservar una copia estable de los pesos en formato GGUF. El modelo subyacente es `thinkingmachines/Inkling-2-Mini`, del que no se dispone de model card propia en la informacion proporcionada. El repositorio contiene unicamente dos ficheros: un proyector multimodal en F16 (`mmproj-F16.gguf`) y una cuantizacion IQ2_XXS del modelo principal.

El dato de parametros totales registrado en safetensors es de 26.070.390.272 (aproximadamente 26.000 millones), aunque se trata de una cifra asociada al repositorio base y no verificada contra los ficheros GGUF redistribuidos. La cuantizacion IQ2_XXS implica una compresion agresiva de unos 2 bits por peso, lo que explica que el repositorio ocupe solo 9,1 GB frente a los aproximadamente 52 GB que ocuparian los pesos en F16.

La relevancia de este repositorio es fundamentalmente de disponibilidad: al no haberse publicado informacion tecnica adicional (arquitectura, contexto, datos de entrenamiento, benchmarks), la ficha debe tratarse como una referencia de artefacto mas que como una evaluacion del modelo. La licencia apache-2.0 permite uso comercial y redistribucion sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.070.390.272 (dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (modelo principal) y F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base `thinkingmachines/Inkling-2-Mini` en los materiales disponibles. El repositorio incluye un fichero `mmproj-F16.gguf`, lo que indica que el modelo incorpora un proyector multimodal compatible con el ecosistema llama.cpp, es decir, que acepta entrada de imagen ademas de texto. La presencia de este proyector es el unico indicio arquitectonico verificable.

Respecto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. La cuantizacion IQ2_XXS ha sido generada por Unsloth a partir del modelo original, y el repositorio de vycecrash se limita a redistribuirla sin modificaciones, tal y como declara en su model card.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Procesamiento de entrada multimodal (imagenes) gracias al proyector `mmproj-F16.gguf` incluido.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Uso con imatrix, segun la etiqueta `imatrix`, lo que sugiere que la cuantizacion se genero con una matriz de importancia para preservar calidad en bits bajos.
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue en hardware con VRAM limitada: al ocupar 9,1 GB en IQ2_XXS, el modelo puede cargarse en GPUs de consumo de 12 GB o superiores, lo que permite ejecutar un modelo de ~26.000 millones de parametros en equipos de gama alta domestica.
- Inferencia local con llama.cpp u Ollama: el formato GGUF y la cuantizacion IQ2_XXS estan pensados para estos runners, de modo que se puede integrar en flujos de trabajo offline sin dependencia de APIs.
- Prototipado de aplicaciones multimodales: el proyector F16 permite experimentar con entrada de imagen y texto en local antes de escalar a un modelo mayor o a un servicio en la nube.
- Preservacion de artefactos en produccion: el snapshot garantiza que una version concreta de los pesos siga disponible aunque el repositorio original cambie, util para pipelines que requieren reproducibilidad.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de IQ2_XXS frente a cuantizaciones mayores del mismo modelo base.
- Entornos con requisitos de licencia permisiva: la licencia apache-2.0 facilita la incorporacion en productos comerciales sin obligaciones de atribucion adicionales mas alla de las estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para el modelo principal en IQ2_XXS, mas el espacio del proyector F16 y el contexto KV cache (dependiente de la longitud de contexto, no disponible).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), RTX 3090 (24 GB). Cabe en GPUs de 12 GB con contexto reducido.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runner compatible con GGUF e IQ2_XXS; el proyector multimodal requiere soporte de llama.cpp para `mmproj`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma categoria, mismo tamano o misma tarea en los materiales proporcionados.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS es extremadamente agresiva (aproximadamente 2 bits por peso) y puede degradar de forma notable la calidad respecto al modelo original en F16 o BF16.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especificos.
- Se desconoce la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.
- Se desconoce la cobertura de idiomas; no se puede asumir un buen rendimiento en castellano.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en un intervalo de menos de un minuto, lo que sugiere que no ha sido validado por la comunidad.
- La model card del redistribuidor no aporta informacion tecnica sobre el modelo base; cualquier evaluacion debe hacerse contra `thinkingmachines/Inkling-2-Mini` o `unsloth/Inkling-2-Mini-GGUF`.
- La licencia apache-2.0 se hereda del modelo original; conviene verificar el fichero `LICENSE` del repositorio base para confirmar terminos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vycecrash/inkling2-mini-iq2-vyce
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Modelo original (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
