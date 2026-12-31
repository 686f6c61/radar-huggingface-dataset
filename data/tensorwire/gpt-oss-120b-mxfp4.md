# tensorwire/gpt-oss-120b-mxfp4

## Resumen

`tensorwire/gpt-oss-120b-mxfp4` es una redistribución en formato propietario del modelo `openai/gpt-oss-120b`, publicada por el usuario Tensorwire. El modelo original es un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenAI, con cuantización MXFP4 aplicada por OpenAI sobre los pesos de los expertos. Esta variante no reentrena ni recuantiza el modelo: reorganiza los tensores en un fichero por capa (36 capas) y convierte a FP16 las matrices que el original almacena en BF16.

La relevancia de esta ficha es limitada y conviene ser explícito: el repositorio está diseñado exclusivamente para el motor Tensorwire, no es un GGUF para llama.cpp y transformers o vLLM no pueden cargarlo como modelo. Para cualquier uso práctico con herramientas estándar, debe utilizarse el repositorio original de OpenAI. Los datos de arquitectura, entrenamiento y benchmarks que aparecen a continuación corresponden al modelo base `openai/gpt-oss-120b`, no a esta reformulación.

El conjunto de ficheros ocupa 65,67 GB, con 144 tensores MXFP4 (60,91 GB), 435 tensores FP16 (4,26 GB) y 108 tensores FP32 (0,16 GB). La licencia es Apache-2.0, heredada del original, e incluye el fichero `USAGE_POLICY` del autor original sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 36 capas según el layout de ficheros de esta variante |
| Parametros totales | No disponible en la información proporcionada (el recuento del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | MXFP4 en los expertos (códigos y escalas copiados byte a byte del original); FP16 en matrices de atención, router, embedding, cabeza de salida y normas; FP32 en sesgos de expertos y attention sinks |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout propietario de Tensorwire (`L00000.safetensors` a `L00035.safetensors`, `skeleton.safetensors`, `chain-freeze.json`, `model.safetensors.index.json`, `MANIFEST.md5`) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-120b` es un transformer de mezcla de expertos con 36 capas, según se deduce del layout de ficheros de esta variante (un fichero por capa, de `L00000` a `L00035`). Los expertos están cuantizados en MXFP4 por OpenAI, con códigos y escalas que Tensorwire ha copiado sin modificación. El resto de matrices (atención, router, embedding, cabeza de salida y normas) se almacenan en FP16 tras una conversión desde BF16 realizada por Tensorwire; los sesgos de expertos y los attention sinks permanecen en FP32.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización MXFP4 de los expertos. La conversión BF16 a FP16 introduce pérdida de bits en valores muy pequeños, lo que puede provocar diferencias en las respuestas respecto al modelo original.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidades propias del modelo base `openai/gpt-oss-120b`, no verificadas en esta variante.
- Generación de código: capacidad esperable del modelo base, no verificada en esta variante.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Restricción clave: estas capacidades solo son accesibles a través del motor Tensorwire; transformers y vLLM no pueden cargar este layout.

## Casos de uso

- Evaluación del motor Tensorwire: el caso de uso natural de este repositorio es probar el motor Tensorwire con un modelo de gran tamaño en formato MXFP4, verificando la integridad de los ficheros con `md5sum -c MANIFEST.md5`.
- Investigación sobre cuantización MXFP4: permite estudiar el impacto de la conversión BF16 a FP16 en matrices no expertas comparando salidas con el modelo original de OpenAI.
- Despliegue en producción con el motor Tensorwire: si la organización ya utiliza ese motor, este repositorio ofrece el modelo en el layout nativo con un único fichero por capa, lo que facilita la carga por capas.
- Verificación de integridad y auditoría de pesos: el fichero `MANIFEST.md5` y `chain-freeze.json` permiten auditar la procedencia y la forma de cada tensor, útil en entornos con requisitos de trazabilidad.
- Referencia para conversión de formatos: el layout documentado (36 ficheros de capa más `skeleton.safetensors`) sirve como plantilla para convertir otros modelos MoE a este formato.
- No se recomienda su uso para aplicaciones finales de generación de texto, atención al cliente o generación de código en producción, ya que para esos escenarios debe utilizarse el repositorio original `openai/gpt-oss-120b` con transformers, vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmarks de la tarjeta original pertenecen a los pesos originales con el software del autor, no a esta variante.

## Requisitos de hardware

- VRAM estimada: el conjunto de ficheros ocupa 65,67 GB, por lo que se necesita al menos esa cantidad de memoria para cargar todos los pesos, más el espacio de activaciones y KV cache.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del conjunto de pesos, se requiere hardware de gama alta (varias GPU o GPU con 80 GB o más).
- GPU de consumo: no cabe en GPU de consumo convencionales (24 GB o menos) sin técnicas de descarga a CPU o particionado, no documentadas para este layout.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp (no es GGUF), ni con transformers ni con vLLM, según advierte la propia model card.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| `tensorwire/gpt-oss-120b-mxfp4` | No disponible | No disponible | Safetensors con layout Tensorwire | Apache-2.0 | Solo motor Tensorwire |
| `openai/gpt-oss-120b` | No disponible en la información proporcionada | No disponible | Safetensors estándar (BF16/MXFP4) | Apache-2.0 | transformers, vLLM, llama.cpp y otros |
| Otras alternativas MoE de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación relevante y documentada es con el modelo original `openai/gpt-oss-120b`: misma licencia, mismos pesos de expertos MXFP4, pero distinto layout de ficheros y matrices no expertas convertidas a FP16. No se dispone de información sobre otros modelos comparables.

## Limitaciones y advertencias

- Incompatibilidad de herramientas: el layout solo lo carga el motor Tensorwire; transformers y vLLM no pueden usarlo como modelo y no es un GGUF para llama.cpp.
- Pérdida de precisión: la conversión de BF16 a FP16 en matrices de atención, router, embedding, cabeza de salida y normas puede alterar las respuestas respecto al modelo original.
- Benchmarks no transferibles: las puntuaciones de la tarjeta original no aplican a esta variante.
- Sesgos y alucinaciones: se heredan los del modelo original; la model card remite a las limitaciones y riesgos de la tarjeta de `openai/gpt-oss-120b`.
- Idiomas: no se documenta el soporte multilingüe en esta ficha.
- Licencia: Apache-2.0 permite uso comercial, pero debe respetarse el `USAGE_POLICY` del autor original incluido en el repositorio.
- Revisión: la model card indica que OpenAI no ha revisado esta reformulación; es trabajo de Tensorwire.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.
- Fecha de creación anómala (2026-12-31) y actualización anterior a la creación (2026-12-28): conviene verificar la procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tensorwire/gpt-oss-120b-mxfp4
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Fichero de licencia: LICENSE (incluido en el repositorio)
- Política de uso: USAGE_POLICY (incluido en el repositorio)
