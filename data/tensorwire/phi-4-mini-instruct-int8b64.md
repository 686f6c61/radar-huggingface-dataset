# tensorwire/Phi-4-mini-instruct-int8b64

## Resumen

Phi-4-mini-instruct-int8b64 es una cuantizacion a 8 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario tensorwire con la libreria propia "tensorwire". Convierte los pesos originales en un formato int8 con bloques de 64 elementos y una escala FP16 por bloque, y reorganiza los tensores en un fichero safetensors por capa (32 ficheros `L00000.safetensors` a `L00031.safetensors`) mas un `skeleton.safetensors` para embeddings y cabezal de salida. El modelo base es el Phi-4-mini-instruct de Microsoft, un transformer de 32 capas orientado a generacion de texto conversacional.

La relevancia de esta publicacion es acotada: el propio autor advierte que el formato solo se puede cargar con el motor Tensorwire, no con transformers ni vLLM, y que no es un GGUF para llama.cpp. Ademas, la ficha de Hugging Face no declara idiomas soportados ni resultados de benchmarks propios, por lo que cualquier evaluacion practica debe remitirse a la model card del modelo original. El repo ocupa 5.48 GB: 3.96 GB en 225 tensores int8b64 y 1.23 GB en 66 tensores F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Phi-3 (tag `phi3`), 32 capas, formato tensorial custom `tensorwire` |
| Parametros totales | no disponible (repo de 5.48 GB; desglose: 225 tensores int8b64 = 3.96 GB, 66 tensores F16 = 1.23 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos con escala FP16 por bloque); embeddings y normas en FP16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors por capa (32 ficheros), `skeleton.safetensors`, `chain-freeze.json`, `model.safetensors.index.json`, `MANIFEST.md5` |
| Modelo base | microsoft/Phi-4-mini-instruct (revision `cfbefacb99257ffa30c83adab238a50856ac3083`) |
| Libreria | tensorwire (custom_code) |
| Pipeline | text-generation |
| Tamano del repo | 5.5 GB (5.48 GB segun la model card) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de 32 capas de la familia Phi-3 (`architectures: phi3`), con atencion estandar y proyecciones QKV/gate-up fusionadas en el original. Tensorwire ha modificado la estructura de pesos: separa `qkv_proj` en `q_proj`, `k_proj` y `v_proj`, y `gate_up_proj` en `gate_proj` y `up_proj`; ademas, donde el original comparte una matriz entre embedding y cabezal de salida, aqui se almacenan como dos tensores distintos (embedding en FP16 y salida cuantizada int8b64).

En cuanto al entrenamiento, esta publicacion no ha entrenado el modelo: hereda los pesos de microsoft/Phi-4-mini-instruct y solo aplica cuantizacion y reempaquetado. El unico procesamiento adicional documentado es el truncado de BF16 a FP16 en los tensores FP16, que el autor advierte que hace perder bits en valores muy pequenos. No se documenta dataset de entrenamiento, numero de tokens, ni fases de RLHF/DPO en esta release, porque pertenecen al modelo base y no se reproducen aqui.

El detalle del formato int8b64: cada fila de una matriz de pesos se divide en bloques de 64 pesos; cada peso es un entero con signo de 8 bits y cada bloque lleva una escala FP16, de modo que el peso reconstruido es el entero multiplicado por la escala de su bloque. En cada fila, los enteros se almacenan primero y las escalas despues. Las capas lineales y el cabezal de salida usan este formato; embeddings y capas de normalizacion quedan en FP16.

## Capacidades

- Generacion de texto conversacional en ingles, en linea con el modelo base Phi-4-mini-instruct (la model card de esta release no detalla capacidades especificas).
- No se documenta en esta model card si se conserva el soporte de tool calling, function calling o uso agente del modelo original; debe asumirse que depende del motor de inferencia y del propio modelo base.
- No se documenta multilingue, vision ni audio en esta release.
- Integridad verificable: el repo incluye `MANIFEST.md5` con el md5 de cada fichero de modelo, comprobable con `md5sum -c MANIFEST.md5`.
- Trazabilidad de formato: `chain-freeze.json` describe el formato, el origen y la forma de cada tensor; `model.safetensors.index.json` indica en que fichero esta cada tensor.

## Casos de uso

- Despliegue con el motor Tensorwire: el escenario previsto es servir el modelo mediante el motor propietario de Tensorwire, que es el unico software documentado capaz de cargar esta estructura de pesos.
- Verificacion de integridad de un modelo cuantizado: `MANIFEST.md5` y `chain-freeze.json` permiten auditar que los ficheros no se han alterado y que la forma de cada tensor coincide con la declarada, util en pipelines internos de distribucion de modelos.
- Investigacion sobre cuantizacion por bloques: el formato int8b64 (bloques de 64 con escala FP16 por bloque) sirve para estudiar el compromiso entre compresion y fidelidad respecto a los pesos BF16 originales.
- Escenarios de codigo, matematicas, razonamiento y conversacion multilingue: serian heredados del modelo base, pero no hay evidencia publicada en esta model card de que se conserven de forma fiable; cualquier uso de ese tipo debe validarse contra la model card del original.
- Generacion de texto con restricciones de tamano de almacenamiento: el repo ocupa 5.48 GB, frente a los pesos BF16 originales, lo que facilita la distribucion en entornos con cuota de disco, siempre que se disponga del motor compatible.
- Comparacion entre releases del mismo autor: `tensorwire/Phi-4-mini-instruct-int8b64` sirve como referencia base para comparar otras cuantizaciones del mismo autor sobre el mismo modelo, dado que comparten formato y metodologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card advierte explicitamente que las puntuaciones de la model card original pertenecen a los pesos originales en el software del fabricante, no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaÃ±o de los pesos en disco es de 5.48 GB (3.96 GB int8b64 + 1.23 GB F16), por lo que el pico de memoria en inferencia sera al menos ese orden de magnitud mas la cache KV y el overhead del motor.
- GPU recomendadas: no disponible; el motor Tensorwire no aparece en la documentacion disponible de esta ficha y no se declaran GPU verificadas.
- Cabida en GPU de consumo: no disponible; debe comprobarse directamente con el motor Tensorwire.
- Opciones de despliegue: unicamente el motor Tensorwire segun la model card. No es compatible con transformers, vLLM ni llama.cpp (no es GGUF).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| tensorwire/Phi-4-mini-instruct-int8b64 | no disponible (repo 5.5 GB) | no disponible | safetensors custom (int8b64) | MIT | Solo motor Tensorwire |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible | safetensors BF16 | MIT | transformers, vLLM, convertibles a GGUF |
| Otras cuantizaciones del mismo base (p. ej. GGUF) | no disponible | no disponible | GGUF | MIT | llama.cpp, Ollama |

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo se cargan con el motor Tensorwire; transformers y vLLM no pueden cargar esta estructura como modelo y no es un GGUF para llama.cpp. Para esos programas hay que usar el repositorio original.
- Perdida de precision: los pesos de 8 bits se aproximan a los originales pero no son iguales, y las respuestas pueden diferir. Ademas, el truncado de BF16 a FP16 hace perder bits en valores muy pequenos.
- Benchmarks: no hay puntuaciones verificadas para esta cuantizacion; las del modelo original no aplican.
- Idiomas y contexto: no declarados en esta release; cualquier afirmacion al respecto esta sin verificar.
- Licencia MIT: permite uso comercial, pero el autor indica que los ficheros `LICENSE` y `NOTICE.md` son los del fabricante original y que los cambios de Tensorwire no han sido revisados por Microsoft.
- Trazabilidad del autor: es un trabajo independiente (tensorwire) sobre un modelo de terceros; no hay revision por parte de Microsoft.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion comunitaria.

## Enlaces

- https://huggingface.co/tensorwire/Phi-4-mini-instruct-int8b64
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Revision del modelo base referenciada: `cfbefacb99257ffa30c83adab238a50856ac3083`
- Licencia: LICENSE y NOTICE.md incluidos en el repositorio
