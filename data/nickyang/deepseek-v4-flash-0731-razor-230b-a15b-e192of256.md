# Nickyang/DeepSeek-V4-Flash-0731-Razor-230B-A15B-E192of256

## Resumen

DeepSeek-V4-Flash-0731-Razor-230B-A15B-E192of256 es una variante podada del modelo DeepSeek-V4-Flash-0731, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por DeepSeek. La poda la ha realizado Nickyang aplicando RAZOR, un metodo de poda de expertos sin entrenamiento (training-free) descrito en el paper arXiv:2609.30465 de Mingyang Song y Mao Zheng. El resultado conserva 192 de los 256 expertos enrutados originales en cada una de las 43 capas MoE, reduciendo los parametros totales de aproximadamente 304B a 230B sin modificar el numero de parametros activos por token, que se mantiene en unos 13B.

El modelo resuelve un problema practico: desplegar un MoE de gran tamano implica costes de memoria y almacenamiento elevados, mientras que eliminar expertos redundantes puede reducir ese coste sin reentrenar. RAZOR selecciona que expertos eliminar midiendo si la computacion restante puede sustituir la funcion del experto eliminado, en lugar de basarse en la frecuencia de activacion. Los pesos retenidos son exactamente los del modelo base, empaquetados en MXFP4 para los expertos enrutados y FP8 para los expertos compartidos.

Es relevante para quienes necesitan ejecutar un modelo de la familia DeepSeek-V4 con menor huella de almacenamiento (127,5 GB de repositorio) manteniendo el mismo coste de computo por token que el original. La licencia MIT facilita su uso comercial, aunque la poda es lossy y requiere evaluacion propia antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con router aprendido y capas de prediccion multi-token (MTP) |
| Parametros totales | 230.080.171.262 (215B excluyendo el modulo MTP) |
| Parametros activos | ~13B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados, FP8 en expertos compartidos, escalas UE8M0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 43 capas MoE, cada una con 256 expertos enrutados y un router aprendido que activa los 6 mejores por token (top-k = 6). Tres de esas capas son capas hash de token-ID fijo (`num_hash_layers: 3`), sin puntuaciones de router aprendidas. La atencion, los expertos compartidos, el embedding y la LM head no se han modificado respecto al modelo base. Los expertos enrutados se almacenan en MXFP4 y los compartidos en FP8, igual que el original.

No hubo entrenamiento ni ajuste fino: RAZOR es un metodo de poda sin gradientes ni recuperacion. La seleccion de expertos se basa en el residual de consenso: para un token enrutado al conjunto S con pesos normalizados, se calcula el cambio exacto en la salida local al eliminar un experto y promover el siguiente candidato no seleccionado, y se agrega por raiz cuadrada media condicional sobre los tokens de calibracion enrutados a cada experto. La calibracion uso filas de 32.768 tokens del corpus RazorCal (2.048 muestras multi-dominio). El checkpoint incluye `kept_expert_indices.json` con el manifiesto de expertos conservados, verificable con `razor verify`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base DeepSeek-V4-Flash-0731, incluyendo formatos de razonamiento descritos en `encoding/README.md`.
- Codigo y matematicas: no se documentan explicitamente en la informacion disponible, pero se asumen heredadas del base.
- Tool calling y function calling: soportado mediante el codigo de codificacion de prompts incluido (`encoding/encoding_dsv4.py`), que documenta formatos de multi-turno, tool calling y razonamiento.
- Razonamiento multi-paso y agentes: no documentado de forma especifica en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: el modelo base incluye modulo de prediccion multi-token (MTP), conservado en esta variante; no se documentan vision ni audio.

## Casos de uso

- Despliegue con restricciones de almacenamiento: el checkpoint ocupa 127,5 GB frente a los aproximadamente 170 GB del base, lo que facilita alojarlo en infraestructuras con cuotas de disco o registros de modelos limitados, manteniendo el mismo coste de computo por token (~13B activos).
- Servicio de inferencia de alto rendimiento: al conservar 43 capas MoE con top-k = 6 y ~13B activos, el throughput por token es comparable al del modelo base, por lo que sirve para APIs de generacion de texto con latencia similar y menor presion de memoria.
- Pipelines de agentes con tool calling: el codigo de codificacion de mensajes permite construir prompts multi-turno con herramientas, adecuado para flujos de orquestacion donde el modelo decide llamadas a funciones.
- Razonamiento y generacion de codigo en entornos de desarrollo: integrable en asistentes de IDE o revision de codigo, siempre que se valide la retencion de calidad en la tarea concreta tras la poda.
- Investigacion sobre poda de MoE: el manifiesto `kept_expert_indices.json` y el pipeline reproducible (`razor saliency`, `razor prune`) permiten estudiar el efecto de distintos presupuestos de expertos sobre el rendimiento.
- Evaluacion comparativa de variantes podadas: junto con la variante de 156B-A13B-E128of256, sirve para medir el compromiso entre tamano y calidad en despliegues reales.
- Prototipado en hardware con soporte FP4/FP8: util para probar stacks de inferencia que soporten el layout cuantizado del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 127,5 GB en MXFP4/FP8, por lo que la inferencia requiere al menos esa cantidad de memoria si se cargan todos los pesos, o descarga por capas segun el runtime.
- GPU recomendadas: no disponible. Se requiere un runtime que soporte el layout cuantizado del modelo base (FP4 en expertos enrutados, FP8 en compartidos).
- GPU de consumo: no disponible; el tamano de 230B totales hace improbable que quepa en GPUs de consumo individuales.
- Opciones de despliegue: transformers (libreria declarada); el resto de stacks (vLLM, llama.cpp, Ollama, TGI) no se confirman en la informacion disponible. Se requiere el codigo de codificacion de prompts incluido, ya que el modelo no incluye plantilla Jinja de chat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Expertos por capa | Contexto | Licencia |
|---|---|---|---|---|---|
| Este modelo (RAZOR 230B-A13B) | 230B | ~13B | 192 de 256 | no disponible | MIT |
| DeepSeek-V4-Flash-0731 (base) | ~304B | ~13B | 256 | no disponible | MIT |
| DeepSeek-V4-Flash-0731-RAZOR-156B-A13B-E128of256 | 156B | ~13B | 128 de 256 | no disponible | MIT |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda es lossy: la retencion de accuracy en benchmarks no garantiza generacion estable. El paper reporta cambios en diversidad, formato y comportamiento de terminacion incluso cuando la precision en tareas se mantiene.
- La seleccion de expertos depende de la muestra de calibracion: una ejecucion independiente reproduce el procedimiento, no exactamente este conjunto de expertos.
- El corpus de calibracion es multi-dominio pero finito; el comportamiento en dominios alejados de el no esta caracterizado por las mediciones publicadas.
- La validacion se hizo mediante comprobaciones a nivel de tensor contra el plan de poda; no se aplico la puerta de equivalencia de logprobs usada en otros backbones porque esta familia no usa plantilla de chat.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico en la informacion disponible.
- No se documentan limitaciones de contexto o idioma.
- Licencia MIT: permite uso comercial, pero se debe mantener la atribucion al modelo base y al codigo redistribuido; `encoding/` se redistribuye sin modificar bajo su licencia, y los registros de RazorCal estan sujetos a sus terminos upstream.
- Antes de desplegar en produccion, es imprescindible evaluar en la carga de trabajo propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nickyang/DeepSeek-V4-Flash-0731-Razor-230B-A15B-E192of256
- Variante de 156B: https://huggingface.co/Nickyang/DeepSeek-V4-Flash-0731-RAZOR-156B-A13B-E128of256
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Paper RAZOR: https://arxiv.org/abs/2609.30465
- Codigo RAZOR: https://github.com/nick7nlp/Razor
- Documentacion de modelos del pipeline: https://github.com/nick7nlp/Razor/blob/main/docs/models.md
- Corpus RazorCal: https://github.com/nick7nlp/Razor/tree/main/data
- Licencia de datos: https://github.com/nick7nlp/Razor/blob/main/data/LICENSE-DATA
