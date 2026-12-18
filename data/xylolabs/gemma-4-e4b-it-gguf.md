# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Xylolabs/gemma-4-E4B-it-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo google/gemma-4-E4B-it, preparada por Xylolabs para su uso con llama.cpp y derivados. El paquete elimina las torres de vision y audio del modelo original, de modo que el resultado es un modelo puramente de texto, con un total de 7.518.069.290 parametros en los metadatos del Hub y una licencia Apache 2.0 heredada del modelo base.

La relevancia de esta publicacion reside en que ofrece un abanico amplio de cuantizaciones (desde IQ2_M de 3,545 GB hasta Q6_K de 7,073 GB) acompanadas de mediciones de divergencia KL frente a BF16 en WikiText-2, en conversaciones de chat retenidas y en un conjunto de evaluacion independiente. Esto permite elegir el compromiso entre tamano y fidelidad con datos objetivos, algo poco habitual en repositorios de cuantizacion.

El modelo esta orientado a generacion de texto conversacional en ingles y coreano, con soporte de modo de razonamiento mediante etiquetas think, y se distribuye con ficheros auxiliares imatrix y mmproj (este ultimo para entrada multimodal a traves de llama-mtmd-cli).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it; pesos en formato GGUF) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa -c 8192 |
| Tipos de cuantizacion | IQ2_M, Q2_K, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix y mmproj BF16 / Q8_0 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos indican que se trata de un modelo de la familia Gemma 4 en su variante E4B instruct (it), del que Xylolabs ha convertido los pesos a GGUF y los ha cuantizado. La model card senala explicitamente que las torres de vision y audio del modelo original han sido omitidas en estos ficheros, por lo que el resultado es un modelo de texto; para entrada multimodal se ofrece un fichero mmproj separado que debe pasarse a llama-mtmd-cli.

El proceso de cuantizacion emplea un fichero imatrix (gemma-4-E4B-it.imatrix, 8,89 MB) como ayuda de calibracion. La model card advierte de un sesgo metodologico relevante: el texto de calibracion de algunos ficheros comparte formulaciones con el texto de prueba de chat (aproximadamente el 2 % de sus ventanas de 48 caracteres), por lo que las cifras de KL en chat de esos ficheros resultan artificialmente bajas y conviene compararlos usando WikiText-2 y el conjunto retenido. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, ni tecnicas de alineacion como RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Modo de razonamiento activable o desactivable mediante etiquetas think; la model card indica que se puede desactivar pasando --chat-template-kwargs '{"enable_thinking":false}' para responder directamente.
- Plantilla de chat compatible con la opcion --jinja de llama.cpp.
- Entrada multimodal (vision y audio) disponible unicamente si se anade el fichero mmproj y se usa llama-mtmd-cli; los pesos GGUF principales no incluyen esas torres.
- Compatible con endpoints (tag endpoints_compatible) y con el pipeline text-generation.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede ejecutarse con llama-cli o llama-server en equipos sin GPU dedicada de gran capacidad, usando cuantizaciones de 3,5 a 5 GB, lo que lo hace adecuado para prototipos de chatbot en portatiles.
- Evaluacion de compromiso precision/tamano en pipelines de cuantizacion: las tablas de KL y top-1 frente a BF16 permiten seleccionar la cuantizacion optima para un presupuesto de memoria concreto sin tener que repetir las mediciones.
- Despliegue en servidores con llama-server: el repositorio incluye instrucciones y flags compatibles con el servidor, de modo que puede exponerse una API HTTP de generacion de texto con contexto de 8192 tokens.
- Modo razonamiento controlable en produccion: para tareas donde se quiere una respuesta directa sin cadena de pensamiento, se desactiva el modo think por parametro de plantilla, reduciendo latencia y tokens generados.
- Procesamiento multimodal ligero con llama-mtmd-cli: anadiendo el mmproj BF16 o Q8_0 se puede pasar imagen o audio al modelo en entornos donde no se quiere cargar el modelo completo en BF16.
- Integracion en aplicaciones de escritorio o embebidas basadas en llama.cpp: el formato GGUF y el rango de cuantizaciones desde IQ2_M (3,545 GB) permiten encajar el modelo en dispositivos con memoria limitada.
- Generacion de texto en coreano para mercados locales: el soporte declarado de ko permite usarlo en tareas de redaccion o traduccion asistida en ese idioma, aunque no hay datos de calidad por idioma.

## Benchmarks y rendimiento

La model card publica mediciones de divergencia KL y acuerdo top-1 frente a BF16 para cada cuantizacion:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL (retenido) | Chat top-1 | Retenido KL | Retenido top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,545 GB | 0,145291 | 85,123 % | 0,120633 | 88,990 % | 0,138921 | 87,559 % |
| Q2_K | 3,643 GB | 0,116908 | 86,627 % | 0,097999 | 90,284 % | 0,114853 | 88,618 % |
| IQ3_M | 3,717 GB | 0,101507 | 87,417 % | 0,086792 | 90,873 % | 0,104041 | 89,147 % |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745 % | 0,061062 | 91,863 % | 0,061970 | 91,382 % |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299 % | 0,027729 | 94,676 % | 0,026384 | 94,304 % |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275 % | 0,023422 | 95,078 % | 0,024669 | 94,627 % |
| Q4_K_M | 4,977 GB | 0,022757 | 94,020 % | 0,020117 | 95,412 % | 0,019967 | 95,020 % |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020 % | 0,011529 | 96,343 % | 0,012316 | 96,098 % |
| Q5_K_M | 5,482 GB | 0,013250 | 95,319 % | 0,010749 | 96,578 % | 0,011395 | 96,255 % |
| Q6_K | 7,073 GB | 0,005638 | 96,961 % | 0,004307 | 98,108 % | 0,004469 | 97,549 % |

Advertencia del autor: las cifras de chat KL marcadas en la model card comparten formulaciones entre el texto de calibracion y el de prueba (en torno al 2 % de ventanas de 48 caracteres), por lo que deben interpretarse con cautela. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 3,5 GB (IQ2_M) y 7,1 GB (Q6_K) solo para los pesos; hay que anadir el espacio de la cache KV, que depende del contexto configurado (el ejemplo usa 8192 tokens).
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas segun cuantizacion; Q4_K_M (4,977 GB) es un punto de partida razonable para GPUs de 8 GB con contexto moderado.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con al menos 8 GB de VRAM puede ejecutar cuantizaciones Q4 o inferiores, y modelos de datacenter como A100 o H100 no son necesarios.
- Opciones de despliegue: llama.cpp (requiere release b12531 o posterior), llama-cli, llama-server y llama-mtmd-cli para multimodal; el tag llama-cpp y el formato GGUF son compatibles con el ecosistema habitual de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-GGUF | 7.518.069.290 | no disponible (ejemplo con 8192) | apache-2.0 | GGUF | Cuantizaciones con metricas KL publicadas; sin torres de vision/audio en los pesos principales |
| google/gemma-4-E4B-it | no disponible | no disponible | apache-2.0 | no disponible | Modelo base original en BF16, con torres de vision y audio |
| Otras cuantizaciones GGUF de Gemma 4 E4B IT | no disponible | no disponible | apache-2.0 | GGUF | La model card menciona "rivals" en BENCHMARKS.md, pero no se detallan en la informacion disponible |

No se dispone de datos comparativos con modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un modelo derivado de Gemma 4, hereda los sesgos del modelo base, que no se detallan aqui.
- Riesgo de alucinacion: no se aportan evaluaciones especificas; como modelo generativo de 7,5 mil millones de parametros, presenta riesgo habitual de fabricar informacion.
- Limitaciones de contexto e idioma: solo se declaran ingles y coreano; no hay datos de calidad por idioma ni de longitud de contexto efectiva.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero conviene revisar el LICENSE incluido y las condiciones del modelo base google/gemma-4-E4B-it.
- Caveat de calibracion: las metricas de chat KL de algunos ficheros estan sesgadas por solapamiento entre calibracion y prueba; usar WikiText-2 y el conjunto retenido para comparar.
- Los pesos GGUF principales no incluyen vision ni audio; para multimodal hay que anadir el mmproj y usar llama-mtmd-cli.
- Requiere llama.cpp release b12531 o posterior; versiones anteriores pueden no cargar correctamente estos ficheros.
- El repositorio ocupa 84,7 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE dentro del repositorio de Hugging Face
