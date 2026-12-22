# riteshdevbackup/gemma-4-e4b-cherry

## Resumen

Cherry · Gemma 4 E4B IT es una modificación experimental e independiente del modelo Google Gemma 4 E4B IT, publicada por el usuario riteshdevbackup en Hugging Face. El autor ha alterado 56 matrices de pesos del decodificador de texto del modelo base y distribuye el resultado en dos formatos: un checkpoint en BF16 con cuatro shards de safetensors para su uso con Transformers, y una conversión cuantizada Q8_0 en GGUF pensada para LM Studio y llama.cpp.

La relevancia de esta ficha radica en su naturaleza de experimento de investigación: el propio autor advierte de que la modificación reduce el comportamiento de rechazo del modelo original, de modo que Cherry puede responder a peticiones inseguras que Gemma 4 E4B IT rechazaría. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste de pesos sobre un modelo existente, con licencia Apache 2.0 y sin validación independiente de calidad o seguridad.

Al no existir información pública sobre arquitectura interna, número de parámetros, contexto o idiomas del modelo base en la documentación proporcionada, la ficha marca estos datos como no disponibles y se centra en lo que sí está documentado: el proceso de modificación, los formatos de distribución y las advertencias de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); BF16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards + index), GGUF (Q8_0) |
| Tamano del repositorio | 23.9 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E4B-it |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base Gemma 4 E4B IT en la documentación proporcionada. La model card indica únicamente que Cherry es una modificación experimental del checkpoint BF16 de Gemma 4 E4B IT en la que se han cambiado 56 matrices de pesos del decodificador de texto. No se especifica qué tipo de transformación se aplicó (fine-tuning, ablación, edición de pesos o similar), ni se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO.

La conversión a GGUF Q8_0 se realizó con llama.cpp (commit 7ccfbb8c0393097afe9a23c853d21d49446c2fc7). El autor advierte de que la cuantización puede alterar las salidas y de que la versión Q8_0 no cuenta con benchmark conductual independiente. El GGUF es solo de texto y no incluye el proyector multimodal, pese a que el pipeline declarado del repositorio es image-text-to-text.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Gemma 4 E4B IT.
- Capacidad multimodal declarada en el pipeline (image-text-to-text), aunque el GGUF Q8_0 distribuido es solo de texto y carece de proyector multimodal.
- Uso con Transformers mediante los cuatro shards de safetensors, el índice, el tokenizer y los ficheros de configuración exportados junto al checkpoint.
- Uso local con LM Studio y llama.cpp a través del fichero GGUF Q8_0.
- Comportamiento de rechazo reducido: el autor documenta que el modelo puede responder a peticiones inseguras que el original rechazaría.
- No se documentan capacidades específicas de tool calling, agentes, razonamiento multi-paso, matemáticas o código en la información disponible.

## Casos de uso

- Investigación sobre comportamiento de rechazo: el modelo permite estudiar cómo la edición de 56 matrices de pesos afecta a la tasa de rechazo frente a peticiones sensibles, comparando con el modelo base Gemma 4 E4B IT.
- Evaluación de robustez y alineación: útil en entornos de laboratorio para medir la degradación de salvaguardas tras modificaciones de pesos, siempre en condiciones controladas y sin exposición a usuarios finales.
- Pruebas de cuantización: la pareja BF16 (safetensors) y Q8_0 (GGUF) permite comparar el efecto de la cuantización en las salidas del modelo modificado frente al checkpoint de referencia.
- Despliegue local en LM Studio: el GGUF Q8_0 se puede importar directamente en LM Studio para experimentación en estación de trabajo, sin necesidad de infraestructura de servidor.
- Integración en pipelines de Transformers: los shards de safetensors con su índice, tokenizer y configuración permiten cargar el modelo en scripts de investigación con la librería transformers.
- Verificación de integridad de artefactos: el repositorio incluye SHA256SUMS, lo que facilita auditar la integridad de los ficheros descargados en entornos de investigación reproducibles.
- Estudio de casos de uso multimodal (limitado): el pipeline declarado es image-text-to-text, por lo que el checkpoint BF16 podría emplearse en experimentos de visión-lenguaje, aunque el GGUF distribuido no soporta multimodalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que una evaluación interna limitada encontró un comportamiento de rechazo reducido, pero que esas comprobaciones no establecen calidad general de tareas, precisión factual ni seguridad. La conversión Q8_0 no tiene benchmark conductual independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 23.9 GB, pero incluye safetensors BF16 y GGUF Q8_0, por lo que no permite inferir de forma fiable la VRAM necesaria para una sola variante.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el autor sugiere LM Studio y llama.cpp para uso local, lo que indica que el GGUF Q8_0 está pensado para ejecutarse en equipos de consumo, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: Transformers (safetensors BF16), LM Studio y llama.cpp (GGUF Q8_0). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cherry · Gemma 4 E4B IT (este modelo) | no disponible | no disponible | Apache 2.0 | Hugging Face (riteshdevbackup) | Modificación experimental de Gemma 4 E4B IT; rechazo reducido |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (google) | Modelo original de Google; referencia para comparar el efecto de la modificación |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El autor advierte explícitamente de que Cherry puede responder a peticiones inseguras que el modelo original rechazaría; la evaluación interna limitada no establece calidad general, precisión factual ni seguridad.
- No debe usarse con herramientas desatendidas ni en decisiones críticas de seguridad; se recomienda revisar las salidas antes de su uso.
- La cuantización Q8_0 puede cambiar las salidas respecto al checkpoint BF16, y no cuenta con benchmark conductual independiente.
- El GGUF Q8_0 es solo de texto y no incluye proyector multimodal, pese a que el pipeline declarado es image-text-to-text.
- Google no produjo ni respalda esta modificación; es un trabajo independiente del usuario riteshdevbackup.
- No se documentan sesgos conocidos, riesgos de alucinación específicos, limitaciones de contexto o idioma, ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter experimental y sin validación comunitaria.
- No se dispone de información sobre parámetros, contexto o idiomas del modelo base en la documentación proporcionada, lo que impide caracterizar su rendimiento y limitaciones técnicas con precisión.

## Enlaces

- Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-cherry
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- llama.cpp (commit usado para la conversión): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
