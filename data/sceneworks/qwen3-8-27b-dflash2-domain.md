# SceneWorks/qwen3.8-27b-dflash2-domain

## Resumen

SceneWorks/qwen3.8-27b-dflash2-domain es un checkpoint de borrador (draft) para decodificacion especulativa de tipo DFlash2, adaptado por SceneWorks mediante LoRA a dos cargas de trabajo concretas: un describer de JSON estructurado (`describer_json`) y una expansion de prompts abliterated (`h3_expand`). No es un modelo generativo autonomo, sino un modelo auxiliar que propone bloques de tokens candidatos que un modelo objetivo de la familia `qwen35` verifica despues. Su utilidad, por tanto, se mide en tasa de aceptacion y longitud de prefijo aceptado, no en calidad de generacion directa.

El modelo parte del draft base `SceneWorks/qwen3.8-27b-dflash2` y se entrena por destilacion desde el profesor `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, con inicializacion en modo LoRA (rango 32, alpha 64, 47 modulos envueltos y fusionados). El resultado son 1.924.404.480 parametros en safetensors con un tamano de repositorio de 3,8 GB, coherente con pesos en BF16.

Es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca practica para reducir latencia en inferencia de modelos grandes, y este checkpoint ilustra el patron de especializar el draft a dominios muy acotados (JSON estructurado y expansion de prompts). Conviene senalar que el conjunto de validacion es muy pequeno (9 muestras) y que la perdida de validacion empeora respecto al baseline, por lo que su adopcion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia objetivo `qwen35`), checkpoint de borrador para decodificacion especulativa DFlash2 con adaptacion LoRA fusionada |
| Parametros totales | 1.924.404.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es un draft DFlash2 de prediccion por bloques: en lugar de generar un unico token candidato, propone un bloque de tokens que el modelo objetivo verifica en paralelo, con un mecanismo selector que decide que posiciones del bloque se aceptan. La adaptacion se realiza sobre el draft base `SceneWorks/qwen3.8-27b-dflash2` (revision `9030fabf...`) mediante LoRA de rango 32 y alpha 64, envolviendo y fusionando 47 modulos, con 18.931.712 parametros entrenables en float32 y sin autocast a BF16. Los pesos del modelo objetivo no se modifican: la LoRA se fusiona limpiamente en los pesos BF16 del draft.

El entrenamiento es una destilacion desde `huihui-ai/Huihui-Qwen3.8-27B-abliterated` (revision `739e3c5b...`), con 4 epocas sobre 87 muestras de entrenamiento y 9 de validacion, decaimiento posicional de 0,85 y peso de perdida del selector de 0,25. Los resultados de validacion muestran sobreajuste: la perdida de entropia cruzada baja de 2,59 en la epoca 1 a 3,08 en la epoca 4, frente a un baseline de 2,85; la perdida del selector pasa de 1,55 a 2,08 frente a un baseline de 1,81. Solo la precision en posicion 0 y el prefijo aceptado mejoran ligeramente (0,7402 frente a 0,7353 y 2,0637 frente a 2,0098 respectivamente). El autor declara que no se usaron pesos, prompts ni salidas de MiniMax-H3-Image-PE.

## Capacidades

- Prediccion de bloques de tokens candidatos para decodificacion especulativa sobre modelos objetivo de la familia `qwen35`.
- Selector de aceptacion por posicion dentro del bloque propuesto.
- Especializacion en generacion de JSON estructurado para la carga `describer_json`.
- Especializacion en expansion de prompts para la carga `h3_expand`.
- No es un modelo de chat ni de generacion autonoma: requiere un modelo objetivo que verifique sus propuestas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aceleracion de un describer JSON en produccion: el draft propone bloques de tokens para salidas JSON estructuradas y el modelo objetivo los verifica, reduciendo el numero de pasos de decodificacion en un pipeline que genera metadatos o descripciones serializadas.
- Expansion de prompts en un servicio de generacion de imagenes: la carga `h3_expand` se beneficia de un draft entrenado sobre ese dominio concreto, disminuyendo la latencia percibida por el usuario al ampliar prompts cortos.
- Servicio de inferencia con latencia ajustada: al ser un draft de 1,9 mil millones de parametros en BF16 (3,8 GB), puede alojarse junto al modelo objetivo en la misma GPU o en una GPU secundaria, liberando capacidad de computo para la verificacion.
- Evaluacion interna de decodificacion especulativa: sirve como referencia para medir tasa de aceptacion y prefijo aceptado de DFlash2 en dominios estructurados antes de invertir en drafts propios.
- Prototipado de pipelines con vLLM u otros motores que soporten decodificacion especulativa: permite experimentar con draft mas objetivo sin reentrenar desde cero, partiendo de un checkpoint ya adaptado.
- Base para una adaptacion adicional: al ser Apache-2.0 y estar construido sobre un draft publico, puede reentrenarse con LoRA sobre un corpus propio de JSON o de expansion de prompts, reutilizando la receta documentada (rango 32, alpha 64, 47 modulos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las metricas de validacion de la destilacion:

| Metrica | Baseline | Epoca 1 | Epoca 2 | Epoca 3 | Epoca 4 (final) |
|---|---|---|---|---|---|
| CE loss (val) | 2,8544 | 2,5397 | 2,5878 | 2,8307 | 3,0825 |
| Selector loss (val) | 1,8096 | 1,5521 | 1,6292 | 1,8768 | 2,0807 |
| Precision posicion 0 | 0,7353 | 0,7500 | 0,7549 | 0,7451 | 0,7402 |
| Prefijo aceptado | 2,0098 | 2,0441 | 2,1471 | 2,0931 | 2,0637 |
| Train loss | no disponible | 2,5893 | 2,0264 | 1,3473 | 0,9096 |

El mejor punto de validacion en prefijo aceptado es la epoca 2 (2,1471), no el checkpoint final.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,8 GB solo para los pesos del draft en BF16, mas overhead de activaciones y cache KV; el consumo real depende del modelo objetivo que se ejecute en paralelo.
- GPU recomendadas: el draft cabe en GPUs de consumo como RTX 3090, RTX 4070 Ti o RTX 4090; para produccion con el modelo objetivo de 27B en paralelo se recomienda A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, el draft por si solo en tarjetas con 8 GB o mas de VRAM; el conjunto draft mas objetivo de 27B no cabe en una unica GPU de consumo sin cuantizacion.
- Opciones de despliegue: motores con soporte de decodificacion especulativa (vLLM, TensorRT-LLM, TGI) que acepten un draft de la familia `qwen35`; llama.cpp y Ollama solo si se convierte a GGUF, algo no documentado por el autor.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de velocidad ni de tasa de aceptacion en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SceneWorks/qwen3.8-27b-dflash2-domain | 1,92 B | no disponible | Draft DFlash2 especializado en JSON y expansion de prompts | Apache-2.0 | Hugging Face |
| SceneWorks/qwen3.8-27b-dflash2 | no disponible | no disponible | Draft DFlash2 base sin adaptacion de dominio | Apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27 B (aproximado por el nombre) | no disponible | Modelo objetivo generativo abliterated | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: sin un modelo objetivo de la familia `qwen35` que verifique sus propuestas, el checkpoint no produce texto utilizable.
- Sobreajuste evidente: la perdida de validacion empeora en las epocas 3 y 4 respecto al baseline, y el conjunto de validacion es de solo 9 muestras, por lo que las metricas tienen alta varianza.
- El checkpoint final no es el mejor en prefijo aceptado; la epoca 2 obtiene 2,1471 frente a 2,0637 de la epoca 4, lo que sugiere revisar que revision se despliega.
- Dominio muy restringido: entrenado para `describer_json` y `h3_expand`; su rendimiento fuera de esas cargas no esta documentado y probablemente sea peor que el del draft base.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion, ya que el modelo no genera respuestas finales por si mismo.
- El profesor es un modelo abliterated; aunque la licencia es Apache-2.0, conviene revisar las implicaciones de uso comercial y de contenido derivadas de esa procedencia.
- El autor declara que no se usaron pesos, prompts ni salidas de MiniMax-H3-Image-PE, pero no se aportan detalles sobre la composicion del dataset de destilacion.
- Sin cuantizaciones publicadas ni soporte documentado en llama.cpp u Ollama; el despliegue queda limitado a motores que implementen decodificacion especulativa DFlash2.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SceneWorks/qwen3.8-27b-dflash2-domain
- Draft base: https://huggingface.co/SceneWorks/qwen3.8-27b-dflash2
- Profesor de destilacion: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Fichero de procedencia: `SOURCE_REVISION.json` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
