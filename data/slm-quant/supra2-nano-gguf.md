# SLM-Quant/Supra2-Nano-GGUF

## Resumen

Supra2-Nano-GGUF es la version cuantizada en formato GGUF del modelo SupraLabs/Supra2-Nano, publicada por SLM-Quant. Se trata de un modelo conversacional de un solo archivo en tres variantes de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) que ocupa menos de 1 MB en disco, lo que situa su numero de parametros en el rango de los ~800 mil parametros segun los metadatos del Hub (799.776). El problema que resuelve es la distribucion de una copia ligera del modelo base para su ejecucion con llama.cpp y entornos compatibles con GGUF, sin necesidad de cargar los pesos originales en safetensors.

La relevancia actual es limitada pero destacable como artefacto experimental: se trata de un modelo de escala muy reducida (sub-millon de parametros) que permite inferencia en CPU, microcontroladores o entornos embebidos, y la model card detalla el proceso de conversion del tokenizer con el pre-tokenizer `smollm` mediante un conversor parcheado. No se dispone de informacion sobre arquitectura, contexto, idiomas ni datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 799.776 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Detalle de los ficheros publicados:

| Fichero | Tamano | Tipos de tensor |
|---|---|---|
| Supra2-Nano-Q4_K_M.gguf | 818.81 KB | F32: 17, Q8_0: 3, Q5_0: 22, Q4_K: 2, Q6_K: 2 |
| Supra2-Nano-Q5_K_M.gguf | 843.00 KB | F32: 17, Q8_0: 3, Q5_1: 22, Q5_K: 2, Q6_K: 2 |
| Supra2-Nano-Q8_0.gguf | 963.56 KB | F32: 17, Q8_0: 29 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base en la documentacion disponible. Los metadatos del Hub indican un total de 799.776 parametros, lo que corresponde a un modelo de escala muy pequena; no se especifica si la arquitectura es un transformer, SSM o hibrida, ni el numero de capas, dimensiones o cabezas de atencion.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La unica innovacion tecnica documentada en la model card es el proceso de conversion a GGUF: el tokenizer se convirtio con el pre-tokenizer `smollm` de llama.cpp usando una copia parcheada del conversor, y se verifico que los IDs de tokens coinciden con Hugging Face en los inputs de prueba, con la advertencia explicita del autor de que esto no constituye una prueba para cualquier entrada posible.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` figura en los metadatos del Hub).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No hay informacion disponible sobre razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Pruebas de pipeline de cuantizacion: el modelo sirve como caso de test para validar conversores GGUF y la paridad de tokenizacion con Hugging Face, dado que el autor documenta explicitamente las comprobaciones realizadas.
- Prototipado de chat en entornos embebidos: con menos de 1 MB de fichero, puede cargarse y ejecutarse en CPU sin GPU y servir para validar integraciones con llama.cpp en dispositivos con memoria muy limitada.
- Evaluacion de latencia en pipelines de CI: su tamano permite incluirlo como smoke test de integracion de llama.cpp, Ollama u otros runners GGUF en cada build.
- Docencia y demostraciones de tokenizacion: permite ilustrar el efecto del pre-tokenizer `smollm` y de las distintas cuantizaciones (Q4_K_M, Q5_K_M, Q8_0) sobre un modelo manejable.
- Benchmarking de infraestructura de inferencia: util para medir sobrecarga de carga de ficheros GGUF y overhead de arranque en servidores de inferencia sin sesgar por tamano de modelo.
- Almacenamiento y distribucion ligeros: su reducido tamano facilita su inclusion en contenedores o paquetes de prueba sin impacto en el tamano de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menor de 1 MB para cualquiera de las tres cuantizaciones (ficheros entre 818.81 KB y 963.56 KB), mas el overhead de la libreria de inferencia.
- GPU recomendadas: no se requiere GPU; al tratarse de un modelo de aproximadamente 800 mil parametros, la inferencia en CPU es viable en un solo hilo.
- Cabe en cualquier GPU consumer (RTX 4090 y gamas inferiores) y tambien en CPU, Raspberry Pi y entornos embebidos.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); Ollama y otros runners compatibles con GGUF como opcion; vLLM y TGI no estan confirmados para este artefacto en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente en la model card para comparar con alternativas concretas de la misma categoria (sub-millon de parametros) con datos verificables de parametros, contexto y rendimiento.

| Aspecto | Supra2-Nano-GGUF | Alternativas |
|---|---|---|
| Parametros | 799.776 | no disponible |
| Contexto | no disponible | no disponible |
| Licencia | apache-2.0 | no disponible |
| Formato | GGUF | no disponible |

## Limitaciones y advertencias

- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos.
- Riesgo de alucinacion: no cuantificado; con ~800 mil parametros, la capacidad de generar contenido fiable es muy limitada.
- El propio autor advierte que la paridad de IDs de tokens con Hugging Face solo se comprobo en los inputs de prueba y no es una prueba universal.
- No se especifican idiomas soportados.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base SupraLabs/Supra2-Nano es el que determina las condiciones finales y no se aportan mas detalles al respecto.
- Parametro critico no documentado: la longitud de contexto, indispensable para evaluar su uso en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub, y los ficheros se publicaron el mismo dia (2027-01-01), por lo que no existe validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Quant/Supra2-Nano-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra2-Nano
