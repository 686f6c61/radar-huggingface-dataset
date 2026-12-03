# oldcard-lab/granite-4.0-h-1b-Kepler-GGUF

## Resumen

Granite-4.0-h-1b-Kepler-GGUF es una cuantizacion GGUF del modelo base ibm-granite/granite-4.0-h-1b, publicada por el usuario oldcard-lab. Se trata de una distribucion orientada a hardware legacy: el autor ha generado el fichero con el objetivo de ejecutar el modelo en tarjetas graficas antiguas mediante una build propia de llama.cpp compilada contra CUDA 10.2, lo que permite su uso en GPUs como la GTX 650 Ti (1 GB) o la GTX 680 (2 GB), fuera del soporte habitual de las toolchains modernas.

El modelo subyacente es un transformer de 1.461.538.368 parametros (aproximadamente 1,46 mil millones) desarrollado por IBM dentro de la familia Granite 4.0. La cuantizacion aplicada es Q3_K_S con importance matrix (imatrix) para la mayor parte de los tensores, manteniendo Q4_K para los embeddings de entrada y la cabeza de salida, una estrategia que busca preservar calidad en las capas mas sensibles al ruido de cuantizacion.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de inferencia para entornos con GPUs antiguas donde las builds actuales de llama.cpp no funcionan; por otro, sirve como referencia del modelo Granite 4.0 de 1B en su variante hibrida, un modelo pequeno pensado para generacion de texto y despliegue en el borde. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion disponible sobre el modelo base es limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.0; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 1.461.538.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_S con imatrix para la mayoria de tensores; Q4_K para embeddings de entrada y cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `granite-4.0-h-1b-Q3_K_S-hq4.gguf`, 655.049.856 bytes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer y su pertenencia a la familia Granite 4.0 de IBM. El identificador "h" en el nombre sugiere una variante hibrida dentro de la familia, pero la model card consultada no especifica si combina atencion con capas de estado recurrente (SSM) u otro esquema. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

En cuanto al proceso de cuantizacion, el autor aplica Q3_K_S con importance matrix, una tecnica que ajusta la perdida de precision segun la importancia de cada tensor para la salida, y reserva Q4_K para los embeddings y la cabeza de salida, que son especialmente sensibles. El autor indica que todos los payloads de tensores y metadatos fueron verificados contra el fichero de prueba original, cuyo SHA-256 era `8b7f6897b009d46727955a0421b6ff6febcd0eac2479cd42e9430d16bcd79038`. El fichero publicado tiene SHA-256 `4af28fa5278c68aab6454e489f159a2faaafedbcb28f2b22b7dfea3f53edfbf8`.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y `text-generation` en Hugging Face.
- Inferencia en hardware legacy: la build de llama.cpp del autor permite ejecutar el modelo en GPUs con CUDA 10.2, incluyendo GTX 650 Ti (1 GB) y GTX 680 (2 GB).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el GGUF puede servirse a traves de endpoints compatibles con llama.cpp.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se documentan idiomas soportados.

## Casos de uso

- Prototipado en equipos antiguos: un desarrollador con una GTX 650 Ti o GTX 680 puede ejecutar un modelo de 1,46B en local usando la build de llama.cpp enlazada, sin necesidad de actualizar hardware. El tamano del GGUF (655 MB) encaja en los 1-2 GB de VRAM de estas tarjetas.
- Pruebas de humo de pipelines de cuantizacion: el autor documenta un comando de smoke test con temperatura 0 y 32 tokens, util para validar que una build de llama.cpp funciona antes de desplegar modelos mayores.
- Generacion de texto offline en entornos con restricciones de red: al ser un fichero GGUF autocontenido y con licencia Apache 2.0, puede distribuirse en entornos aislados.
- Educacion y experimentacion: el tamano reducido y la licencia permisiva lo hacen adecuado para cursos o talleres donde se ensena inferencia local con llama.cpp.
- Benchmarking de cuantizaciones: el autor publica resultados comparativos en su repositorio, lo que permite usar este modelo como referencia para evaluar el impacto de Q3_K_S + imatrix frente a otras cuantizaciones.
- Despliegue en el borde con recursos limitados: un modelo de 1,46B cuantizado a ~655 MB puede integrarse en dispositivos con poca memoria para tareas de generacion de texto simple, siempre que se acepte la perdida de calidad asociada a Q3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor enlaza a un documento de resultados de su repositorio (`docs/RESULTS.md`) que contiene pruebas de rendimiento de la build de llama.cpp en GTX 650 Ti y GTX 680, pero esos datos corresponden a velocidad de inferencia, no a calidad del modelo, y no se reproducen en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 655 MB para los pesos cuantizados, mas overhead de contexto y buffers de llama.cpp; el autor lo ejecuta en GPUs de 1 GB y 2 GB.
- GPU recomendadas por el autor: NVIDIA GTX 650 Ti (1 GB) y GTX 680 (2 GB), ambas con CUDA 10.2.
- Cabe en GPU consumer: si, en tarjetas antiguas de 1-2 GB; tambien en GPUs modernas con llama.cpp estandar.
- Opciones de despliegue: llama.cpp con la build especifica de oldcard-lab para CUDA 10.2; llama.cpp estandar para GPUs modernas; teoricamente compatible con otros runners que acepten GGUF, aunque no se documenta.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor remite a su documento de resultados para cifras concretas.
- Comando de referencia del autor: `llama-cli -m granite-4.0-h-1b-Q3_K_S-hq4.gguf -ngl 99 -fa off -c 512 -ub 64 -p "Explain why the sky looks blue." -n 32 --temp 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.0-h-1b-Kepler-GGUF (esta ficha) | 1,46B | no disponible | Apache 2.0 | GGUF, build CUDA 10.2 |
| ibm-granite/granite-4.0-h-1b (base) | 1,46B | no disponible | Apache 2.0 | safetensors en Hugging Face |
| ibm-granite/granite-4.0-h-1b-GGUF (oficial) | 1,46B | no disponible | Apache 2.0 | GGUF bf16 y otras cuantizaciones |

La comparativa se limita al ecosistema Granite 4.0 porque la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. No se dispone de cifras de rendimiento para comparar calidad entre estas variantes.

## Limitaciones y advertencias

- La cuantizacion Q3_K_S implica una perdida de calidad notable frente al modelo en bf16; el uso de Q4_K en embeddings y cabeza de salida mitiga parte del impacto, pero no lo elimina.
- El modelo base es de 1,46B parametros, por lo que su capacidad de razonamiento, codigo y matematicas es limitada en comparacion con modelos mayores.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma en la informacion proporcionada; se recomienda evaluar el modelo base antes de usarlo en produccion.
- La build de llama.cpp enlazada es especifica para CUDA 10.2 y hardware antiguo; no es una distribucion oficial y su soporte depende del autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de IBM por si existieran condiciones adicionales no reflejadas en esta ficha.
- El autor advierte de que el GGUF publico omite la ruta de calibracion local; la reproducibilidad exacta de la cuantizacion no esta garantizada a partir del fichero publicado.
- No se dispone de informacion sobre el contexto maximo soportado, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/oldcard-lab/granite-4.0-h-1b-Kepler-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- GGUF oficial del modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b-GGUF
- Repositorio de build y pruebas: https://github.com/oldcard-lab/llama-cuda102
- Resultados de benchmarks del autor: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/RESULTS.md
- Perfiles de memoria para Windows: https://github.com/oldcard-lab/llama-cuda102/blob/main/docs/WINDOWS-PROFILES.md
