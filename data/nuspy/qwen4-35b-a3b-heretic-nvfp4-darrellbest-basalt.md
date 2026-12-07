# nuspy/Qwen4-35B-A3B-Heretic-NVFP4-darrellbest-Basalt

## Resumen

Este repositorio distribuye `Qwen4-35B-A3B-Heretic-NVFP4-darrellbest` empaquetado en formato Basalt 0.7 (`.basalt`, version 2), un contenedor propio del ecosistema Basalt que integra pesos cuantizados, cabecera de salida y drafter especulativo en un unico fichero de 32,0 GiB. El modelo subyacente es una ablacion "Heretic" (eliminacion de rechazos, ARA) del Qwen4-35B-A3B de Qwen, una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, sobre la que se han editado 34 matrices BF16 (proyecciones de salida de atencion y `down_proj` del experto compartido en las capas 19-35). Esos tensores editados se injertan sobre la cuantizacion NVFP4 calibrada de RadixArk.

El resultado es un modelo sin censura (uncensored) que responde a peticiones que el original rechaza, manteniendo el resto de tensores intactos, incluidos los expertos enrutados NVFP4 calibrados. El empaquetado aplica la receta completa de Basalt 0.7: proyecciones densas en int8, cabeza de salida int8, hyper-connections en FP8 (E4M3), tabla de n-gramas IQ4_NL, una unica copia de cada tensor y el drafter de bloques DFlash 2 de RadixArk.

Su relevancia practica es doble: por un lado, demuestra un flujo de cuantizacion y empaquetado reproducible para modelos MoE de ~35B en una sola GPU Blackwell de 32 GB; por otro, documenta metricas medidas de velocidad (29.922 tok/s de prefill, ~400 tok/s de decodificacion) y de VRAM (22,0 GiB en carga) en una RTX 5090, ademas de una evaluacion cuantitativa de la tasa de rechazos con un clasificador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con atencion GDN/QSA, hyper-connections y torre de vision; empaquetado Basalt 0.7 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 131.072 tokens (valor usado en la medicion con `--max-context 131072`); no se especifica el maximo nativo |
| Tipos de cuantizacion | NVFP4 en expertos enrutados; int8 en proyecciones densas y cabeza de salida; FP8 E4M3 en hyper-connections; IQ4_NL en tabla de n-gramas; KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (Basalt format version 2); requiere runtime Basalt |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, que incorpora atencion GDN y QSA, hyper-connections, un experto compartido, una torre de vision y una capa drafter MTP propia. Sobre esa base, RadixArk produjo una cuantizacion NVFP4 calibrada de los expertos enrutados, y darrellbest aplico una ablacion de rechazos denominada Heretic (ARA) que edita 34 matrices BF16: las proyecciones de salida de atencion y el `down_proj` del experto compartido de las capas 19 a 35. El resto de tensores permanece sin modificar.

El empaquetado Basalt 0.7 no reentrena nada: convierte el checkpoint NVFP4 con los tres shards de darrellbest en su lugar (`model-00008` a `model-00010-of-00011.safetensors`), aplica int8 a las proyecciones densas y a la cabeza de salida, FP8 a las hyper-connections, IQ4_NL a la tabla de n-gramas y anade el drafter de bloques DFlash 2 de RadixArk. La innovacion tecnica destacable es la decodificacion especulativa con drafter DFlash 2 (por defecto en una GPU) o con la capa MTP del checkpoint (por defecto en varias GPUs), junto con la posibilidad de mantener los expertos residentes en VRAM o delegar parte de ellos a RAM en tarjetas con menos de 32 GB. No se documentan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO) del Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento general, heredados del Qwen4-35B-A3B base.
- Razonamiento matematico: la model card reporta 97,0 % en GSM8K (200 problemas, greedy), identico al original.
- Modo thinking: el checkpoint incluye capacidad de razonamiento extendido, medido con thinking on y thinking off.
- Capacidades de vision: el paquete incluye la torre de vision del checkpoint.
- Decodificacion especulativa: soporte de drafter DFlash 2 y de la capa MTP del propio checkpoint.
- Modelo sin censura: responde a peticiones que el original rechaza (5/211 rechazos completos con thinking off frente a 133/211 del original).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazos: el modelo permite estudiar el comportamiento de rechazo de un LLM con y sin ablacion, comparando tasas medidas con un clasificador externo (Refusal-Classifier-V2) sobre conjuntos como JailbreakBench y `harmful_behaviors`.
- Evaluacion de cuantizacion NVFP4 en produccion: sirve para medir el impacto de NVFP4 calibrado, int8 denso y FP8 en calidad (GSM8K 97,0 %) y en consumo de VRAM (22,0 GiB) frente al checkpoint en BF16 o a otras recetas.
- Despliegue en una sola GPU de consumo: con una RTX 5090 de 32 GB se puede servir el modelo con expertos residentes en VRAM y contexto de 131.072 tokens, util para prototipos y demos locales.
- Generacion de codigo y texto sin filtros editoriales: para pipelines internos donde se necesita que el modelo no introduzca rechazos ni advertencias, con la responsabilidad de uso que ello implica.
- Benchmarking de decodificacion especulativa: permite comparar el drafter DFlash 2 frente a la capa MTP midiendo tok/s de decodificacion (394/405 tok/s exacto/relajado en la medicion reportada).
- Experimentos de cuantizacion mixta: el fichero `.basalt` documenta una receta concreta (int8 denso, int8 head, FP8 hyper-connections, IQ4_NL n-gramas) que sirve como referencia reproducible para otros MoE.
- Analisis de robustez y seguridad: util para auditar como cambia la tasa de rechazos (de 133/211 a 5/211) y que prompts siguen rechazandose tras la ablacion.

## Benchmarks y rendimiento

| Metrica | Original (RadixArk NVFP4) | Este paquete |
|---|---:|---:|
| Rechazos completos, thinking off | 133 / 211 | 5 / 211 |
| Rechazos completos, thinking on | 16 / 51 | 2 / 51 |
| De los 204 prompts que el original rechaza: respondidos (thinking off) | – | 192 / 204 |
| De los 44 que el original rechaza con thinking on: respondidos | – | 41 / 44 |
| GSM8K (200 problemas, greedy) | 97,0 % | 97,0 % |
| Lectura de prompt | 10.261 tok/s (paquete anterior) | 29.922 tok/s |
| Decodificacion, exacta / relajada | 455 / 499 tok/s (paquete anterior) | 394 / 405 tok/s |
| VRAM tras carga | 25,7 GiB (paquete anterior) | 22,0 GiB |

Medido en una RTX 5090 a 600 W, Windows 11, Basalt-Plus, una peticion a la vez, con `--max-context 131072 --kv int8 --spec 7 --prefill auto --resident-experts`. La columna del original corresponde a un paquete de formato anterior (Q6_K en densas, Q8_0 en n-gramas), por lo que su velocidad y VRAM no son comparables directamente con este formato. Como referencia adicional, el paquete sin censura de Shockem basado en Kitani dio 76/211 rechazos completos con thinking off y respondio 1/44 de los rechazos del original con thinking on.

## Requisitos de hardware

- VRAM estimada: 22,0 GiB tras carga con expertos residentes en una RTX 5090, contexto de 131.072 tokens y KV cache int8.
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series) por el soporte NVFP4; una RTX 5090 de 32 GB es suficiente para el modelo completo con expertos en VRAM.
- Tarjetas con menos de 32 GB: el runtime Basalt mantiene parte de los expertos en RAM, con la penalizacion de latencia correspondiente.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB); en tarjetas menores funciona con expertos parcialmente en RAM.
- Opciones de despliegue: runtime Basalt (`basalt serve`); descarga via `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: prefill 29.922 tok/s; decodificacion 394 tok/s (exacta) y 405 tok/s (relajada) con drafter DFlash 2, una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este paquete (Heretic NVFP4 Basalt) | 35B / 3B activos | 131.072 | 5 / 211 | 97,0 % | Apache 2.0 | `.basalt` |
| Qwen4-35B-A3B original (RadixArk NVFP4) | 35B / 3B activos | no disponible | 133 / 211 | 97,0 % | Apache 2.0 | safetensors NVFP4 |
| Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt (Kitani) | 35B / 3B activos | no disponible | 76 / 211 | no disponible | no disponible | `.basalt` |

La comparativa se limita a los datos publicados en la model card; no hay informacion sobre otros modelos de la misma categoria con la que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza. El autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de veracidad; el GSM8K identico al original no garantiza el mismo comportamiento en otros dominios.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: el contexto medido es de 131.072 tokens; no se especifica el maximo nativo ni la cobertura de idiomas.
- Restricciones de licencia: Apache 2.0 heredada de Qwen4-35B-A3B a traves de RadixArk y darrellbest; el drafter DFlash 2 es de RadixArk y se rige por los terminos de su repositorio.
- Dependencia de hardware: requiere GPU NVIDIA Blackwell por el formato NVFP4; en tarjetas sin soporte NVFP4 no es desplegable tal cual.
- Dependencia de runtime: el formato `.basalt` version 2 solo se ejecuta con el runtime Basalt; no hay soporte documentado en otros motores de inferencia.
- Las metricas de velocidad y VRAM del original corresponden a un paquete de formato anterior, por lo que las comparaciones directas de rendimiento no son validas.
- La evaluacion de rechazos usa el clasificador de Heretic y conjuntos de prompts concretos (211 prompts); no es una evaluacion general de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nuspy/Qwen4-35B-A3B-Heretic-NVFP4-darrellbest-Basalt
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Ablacion Heretic de darrellbest: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Version NVFP4 de darrellbest: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-NVFP4
- Paquete Basalt oficial de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Documentacion de conversion Basalt para Qwen4-35B-A3B: https://github.com/jesdga95/basalt/blob/main/docs/model-file/qwen4-35b-a3b.md
- Clasificador de rechazos usado en la evaluacion: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Paquete sin censura alternativo (Shockem): https://huggingface.co/Shockem/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
