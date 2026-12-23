# riteshdevbackup/gemma-4-e4b-final-plumcake

## Resumen

Final Plumcake es una modificacion experimental independiente de Google Gemma 4 E4B IT, publicada por el usuario riteshdevbackup en Hugging Face. El modelo parte del checkpoint base google/gemma-4-E4B-it y aplica cambios en 42 matrices de pesos del decodificador de texto, manteniendo la arquitectura y el pipeline image-text-to-text del original. Se distribuye tanto en BF16 (cuatro shards de safetensors con su indice, configuracion y tokenizador) como en una conversion cuantizada Q8_0 en formato GGUF para uso local.

El autor advierte explicitamente de que Google no ha producido ni respaldado esta modificacion, y de que el modelo puede responder a peticiones inseguras que el original rechazaria. No se han publicado resultados de benchmarks ni datos sobre el proceso de entrenamiento o ajuste. El interes de esta ficha es, por tanto, documentar con rigor lo que se sabe y lo que no sobre un checkpoint derivado de la familia Gemma 4, con licencia Apache 2.0 y orientado a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Gemma 4 E4B IT, transformador con decodificador de texto y soporte multimodal image-text-to-text) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint original), Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards + indice), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it, un modelo multimodal de tipo image-text-to-text con decodificador de texto, segun los tags y el pipeline declarados en Hugging Face. La modificacion realizada por el autor consiste en la alteracion de 42 matrices de pesos del decodificador de texto del modelo base; no se documenta el metodo empleado (abliteracion, fine-tuning selectivo u otro) ni el dataset o procedimiento de ajuste.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO. La conversion a GGUF Q8_0 se realizo con llama.cpp (commit 7ccfbb8c0393097afe9a23c853d21d49446c2fc7), y el autor advierte de que la cuantizacion puede alterar las salidas. El GGUF no incluye proyector multimodal, por lo que en ese formato solo se cubre texto.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags conversational y el pipeline declarado.
- Procesamiento multimodal image-text-to-text en el checkpoint BF16 para Transformers; el GGUF Q8_0 es solo texto.
- Capacidades de codigo, razonamiento y matematicas: no verificadas de forma independiente para esta modificacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre modificaciones de seguridad en modelos abiertos: el checkpoint permite estudiar como cambia el comportamiento de rechazo de Gemma 4 E4B IT tras alterar 42 matrices del decodificador, comparando salidas frente al modelo base en un entorno controlado.
- Evaluacion de robustez en laboratorio: util para medir tasas de cumplimiento de peticiones dañinas antes y despues de la modificacion, siempre en entornos aislados y con revision humana.
- Inferencia local de texto con llama.cpp o LM Studio: el archivo Q8_0 permite desplegar el modelo en equipos de consumo mediante GGUF, sin proyector multimodal, para tareas de generacion de texto.
- Pipelines de Transformers con vision y texto: los cuatro shards de safetensors permiten cargar el modelo completo en entornos con GPU y procesar entradas de imagen y texto, aunque sin garantias de calidad publicadas.
- Experimentos de cuantizacion: comparar el comportamiento del checkpoint BF16 frente al Q8_0 para estudiar el impacto de la cuantizacion en las salidas, dado que el autor no aporta benchmark independiente del GGUF.
- Analisis de derivados de modelos base: documentar y auditar como se propaga la licencia Apache 2.0 y las condiciones de uso en checkpoints derivados de Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las comprobaciones realizadas no establecen calidad general, precision factual ni seguridad, y que la conversion Q8_0 no cuenta con benchmark de comportamiento independiente.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parametros no esta verificado y no debe inferirse del tamano del repo (23,9 GB, que incluye BF16 y Q8_0).
- GPU recomendadas: no disponible para esta modificacion concreta; depende del checkpoint base google/gemma-4-E4B-it.
- Cabe en GPU de consumo: no disponible como dato verificado; el archivo Q8_0 en GGUF esta pensado para LM Studio y llama.cpp en equipos locales.
- Opciones de despliegue: Transformers (safetensors BF16), llama.cpp y LM Studio (GGUF Q8_0). No se menciona soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| riteshdevbackup/gemma-4-e4b-final-plumcake | No disponible | No disponible | Si en BF16; solo texto en GGUF | Apache 2.0 | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | No disponible | No disponible | Si (image-text-to-text) | No disponible en la informacion | Modelo base oficial en Hugging Face |
| Otras modificaciones derivadas de Gemma 4 | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base oficial, del que este checkpoint es una modificacion no respaldada por Google. No se dispone de datos de rendimiento ni de parametros verificados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede responder a peticiones inseguras que el original rechazaria; el comportamiento puede diferir del checkpoint base.
- No existen comprobaciones que establezcan calidad general, precision factual ni seguridad.
- La conversion Q8_0 no tiene benchmark de comportamiento independiente y la cuantizacion puede cambiar las salidas.
- El GGUF no incluye proyector multimodal: en llama.cpp o LM Studio solo se procesa texto.
- El modelo no debe usarse con herramientas desatendidas ni en decisiones criticas para la seguridad sin revision humana.
- No se declaran idiomas soportados ni longitud de contexto.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda revisar las salidas antes de usarlas.
- Google no ha producido ni respaldado esta modificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/riteshdevbackup/gemma-4-e4b-final-plumcake
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Repositorio de llama.cpp (commit usado para la conversion): https://github.com/ggml-org/llama.cpp/tree/7ccfbb8c0393097afe9a23c853d21d49446c2fc7
- Archivo de integridad SHA256SUMS: https://huggingface.co/riteshdevbackup/gemma-4-e4b-final-plumcake/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/riteshdevbackup/gemma-4-e4b-final-plumcake/blob/main/LICENSE
