# webmp3/Sakura-Flint-v1.1-GGUF

## Resumen

Sakura-Flint-v1.1-GGUF es una cuantización comunitaria en formato GGUF del modelo RecursiveSI/flint-v1.1, publicada por el usuario webmp3. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos existentes (BF16 GGUF) a los presets de cuantización de llama.cpp (Q4_K_M, Q5_K_M, Q6_K y Q8_0), pensada para reducir el peso en disco y facilitar la inferencia en hardware con memoria limitada. El modelo base declara una arquitectura denominada `flint` y un total de 39.785.287.456 parámetros (aproximadamente 39,8 mil millones).

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 40B parámetros en entornos locales mediante llama.cpp, con ficheros que van de 24,2 GB (Q4_K_M) a 42,4 GB (Q8_0). La model card es transparente sobre el proceso: se realizó una recuantización de un GGUF BF16 ya existente, sin calibración con matriz de importancia, y se verificó que cada fichero carga y genera texto en llama.cpp. No se aportan métricas de calidad, perplejidad ni benchmarks.

El modelo está etiquetado para inglés y chino, con licencia Apache 2.0, lo que permite redistribución con atribución. Es una opción a considerar cuando se necesita un modelo conversacional de gran tamaño con contexto y licencia permisiva, aceptando que la información técnica publicada es limitada y que el rendimiento real no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `flint` (según model card; no se detalla si es transformer, MoE o híbrida) |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (origen BF16 GGUF) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `flint`, sin aportar detalles sobre si se trata de un transformer denso, un modelo de mezcla de expertos (MoE) o una arquitectura híbrida. El recuento de parámetros (39,8B) y el tamaño del checkpoint BF16 (79,6 GB) son coherentes con un modelo denso de esa magnitud, pero no se confirma en la documentación disponible. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO u otro ajuste por preferencias.

El proceso documentado corresponde exclusivamente a la cuantización: se partió del fichero `Flint-v1.1-BF16.gguf` del repositorio ggml-org/Flint-v1.1-GGUF (commit `1b02bc87634fcb7d93250afdd9f4303f7aa118c8`, SHA-256 `7ea762d094786dd822bb331e3904a487cdb09f850f70b5a7358e300ee9a8fec3`) y se recuantizó con llama.cpp. No se ejecutó calibración con matriz de importancia. Los ficheros conservan 293 tensores en F32 (normalizaciones y similares) y el resto en el tipo nominal de cada preset: Q4_K_M contiene 412 tensores Q4_K y 74 Q6_K; Q5_K_M contiene 412 Q5_K y 74 Q6_K; Q6_K contiene 486 Q6_K; Q8_0 contiene 486 Q8_0. La verificación incluyó carga real de cada fichero en llama.cpp (build `b12926-a14280f11`) y una generación de texto.

## Capacidades

- Generación de texto conversacional en inglés y chino, según las etiquetas de la model card.
- No se documentan capacidades específicas de razonamiento, código o matemáticas; la model card no reclama benchmarks ni puntuaciones de calidad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a en y zh según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.

## Casos de uso

- Despliegue local de un modelo de ~40B en estaciones de trabajo con GPU de 24 GB o más: usando Q4_K_M (24,2 GB) se puede cargar en una RTX 4090 o A6000, permitiendo prototipado sin depender de la nube.
- Asistente conversacional bilingüe inglés-chino: el modelo está etiquetado para ambos idiomas y puede emplearse en atención al cliente o soporte interno donde se requiera alternar entre esas lenguas.
- Evaluación comparativa de cuantizaciones: al ofrecer cuatro presets con hashes verificados, sirve para medir la degradación de calidad entre Q4_K_M, Q5_K_M, Q6_K y Q8_0 en tareas propias.
- Investigación sobre recuantización GGUF: la model card documenta el proceso exacto (sin calibración de importancia, tensores por tipo), lo que lo hace útil como caso de estudio reproducible.
- Generación de texto por lotes en servidores con CPU y mucha RAM: con llama.cpp y Q4_K_M (24,2 GB) se puede ejecutar en un servidor sin GPU dedicada, a costa de latencia mayor.
- Integración en pipelines con llama.cpp: la CLI documentada (`llama-cli -m <file>.gguf -p "Hello" -n 32`) permite incorporarlo a scripts de generación o pruebas automatizadas.
- Fine-tuning o experimentación sobre el modelo base: al ser Apache 2.0 y disponer del GGUF, se puede usar como punto de partida para tareas específicas en inglés o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark de código, perplejidad o calidad salvo que se liste un valor medido, y no se lista ninguno.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos y overhead aproximado):
  - Q4_K_M: ~24,2 GB de pesos; se recomienda 26-28 GB de VRAM para contexto moderado.
  - Q5_K_M: ~28,3 GB de pesos; se recomienda 30-32 GB de VRAM.
  - Q6_K: ~32,7 GB de pesos; se recomienda 34-36 GB de VRAM.
  - Q8_0: ~42,4 GB de pesos; se recomienda 44-46 GB de VRAM.
- GPU recomendadas: A100 40 GB o 80 GB, H100, A6000 48 GB, L40S 48 GB. Para Q4_K_M y Q5_K_M, una RTX 4090 de 24 GB queda justa; Q4_K_M puede requerir offloading parcial a RAM.
- ¿Cabe en GPU de consumo? Q4_K_M (24,2 GB) no cabe íntegro en una RTX 4090 de 24 GB sin offloading; en una RTX 3090/4090 habría que descargar capas a RAM del sistema. En GPUs de 48 GB (A6000, RTX 6000 Ada) caben Q4_K_M, Q5_K_M y Q6_K.
- Opciones de despliegue: llama.cpp (build que soporte la arquitectura `flint`), llama-cli, y servidores compatibles con GGUF. No se confirma soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento. El propio modelo base (RecursiveSI/flint-v1.1) es la referencia directa, pero no se dispone de sus especificaciones completas ni de benchmarks para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es una release oficial del autor upstream: es una cuantización comunitaria de webmp3; los autores originales conservan licencia y atribución.
- No se aportan benchmarks, perplejidad ni puntuaciones de calidad; el rendimiento real del modelo es desconocido más allá de que genera texto.
- La cuantización se realizó sin calibración con matriz de importancia, lo que puede implicar mayor degradación en Q4_K_M y Q5_K_M frente a cuantizaciones calibradas.
- Idiomas limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificarlo empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; debe conservarse el aviso de licencia y la atribución a los autores originales.
- Requiere una build de llama.cpp que soporte la arquitectura `flint`; versiones antiguas pueden fallar al cargar.
- Si algún fichero se distribuye en partes numeradas, deben mantenerse juntas y cargar la primera.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio GGUF de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Model card del commit de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF/blob/1b02bc87634fcb7d93250afdd9f4303f7aa118c8/README.md
