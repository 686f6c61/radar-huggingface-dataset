# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la version cuantizada en formato GGUF de KORMo-Web-11B, un modelo multimodal de tipo image-text-to-text orientado a tareas de agente web y automatizacion de interfaces graficas (gui-agent, web-agent). Lo publica Xylolabs a partir del modelo base KORMo-VL/KORMo-Web-11B, y esta pensado para ejecutarse con llama.cpp, incluyendo un proyector de vision en un fichero sidecar `mmproj` y un parche especifico para el soporte multimodal.

El modelo cuenta con 10.756.624.384 parametros (aproximadamente 10,76 mil millones) y soporta coreano e ingles. Su relevancia practica reside en que ofrece un rango muy amplio de cuantizaciones (desde Q8_0 de 11,44 GB hasta IQ1_S de 2,58 GB) con tablas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite desplegar un modelo multimodal de 11B en hardware de consumo y en entornos de inferencia local sin GPU de datacenter.

La licencia es Apache 2.0, lo que facilita el uso comercial, y el repositorio incluye artefactos auxiliares (imatrix, mmproj, parche de llama.cpp) que simplifican la puesta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el repositorio indica que el modelo de texto se ejecuta con llama.cpp y el proyector de vision usa `llava-onevision.patch`) |
| Parametros totales | 10.756.624.384 (~10,76B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones de precision se hicieron con `-c 2048`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 (`llava-onevision.patch` es MIT) |
| Formato de pesos | GGUF (llama.cpp), con sidecar `mmproj-KORMo-Web-11B-Q8_0.gguf` (592,85 MB) e `KORMo-Web-11B.imatrix.gguf` (13,23 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KORMo-Web-11B en la informacion proporcionada. El repositorio GGUF indica que se trata de un modelo multimodal de entrada imagen-texto y salida texto (pipeline `image-text-to-text`), que el modelo de texto se ejecuta con llama.cpp estandar y que el proyector de vision requiere aplicar `llava-onevision.patch` del propio repositorio. El nombre del parche sugiere un componente de proyeccion de vision basado en la familia LLaVA-OneVision, aunque no se detalla la arquitectura del encoder visual ni del backbone de lenguaje.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La presencia de un fichero `imatrix` indica que las cuantizaciones se generaron con importance matrix, una tecnica de calibracion que reduce la perdida de precision en cuantizaciones bajas. El modelo esta etiquetado como `conversational` y `endpoints_compatible`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension de imagenes y texto combinados (image-text-to-text), orientada a interpretar capturas de paginas web.
- Capacidades de agente web y GUI: el modelo esta etiquetado como `web-agent` y `gui-agent`, lo que indica soporte para tareas de navegacion e interaccion con interfaces.
- Ejecucion local mediante llama.cpp (`llama-mtmd-cli`), con soporte de plantillas de chat via `--jinja`.
- Cuantizacion flexible con amplio rango de tamanos para ajustar memoria y precision.
- No se menciona soporte explicito de tool calling, function calling, modo thinking, audio ni otras modalidades adicionales en la informacion disponible.

## Casos de uso

- Automatizacion de navegacion web: el modelo puede recibir capturas de paginas (`--image page.png`) y describir o interpretar su contenido, lo que permite construir agentes que localicen elementos y ejecuten acciones sobre interfaz web.
- Descripcion y extraccion de contenido de paginas: dado que el pipeline es image-text-to-text, puede usarse para transcribir o resumir informacion visible en capturas, util para pipelines de scraping asistido por vision.
- Agentes GUI en escritorio o entorno controlado: las etiquetas `gui-agent` y `web-agent` lo orientan a tareas de interaccion con interfaces, como rellenar formularios o seguir flujos de varios pasos.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (6,56 GB) e IQ4_XS (5,90 GB) permiten ejecutar un modelo multimodal de 11B en GPUs de consumo, util para pruebas y prototipado sin coste de API.
- Asistente bilingue coreano-ingles: para aplicaciones que requieran atencion en coreano y ingles con entrada de imagen, como soporte documental o asistencia visual.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tablas de KL y acuerdo top-1, lo que permite seleccionar el compromiso precision/memoria adecuado para cada despliegue en produccion.
- Integracion en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere su uso en servidores de inferencia compatibles con la API de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si publica metricas de fidelidad de cuantizacion frente a la referencia BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2, chat y texto largo retenido:

| Quant | Tamano | Wiki KL | Top-1 | Chat KL | Held KL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,0014 | 98,30% | 0,0047 | 0,0010 |
| Q6_K | 8,83 GB | 0,0028 | 97,58% | 0,0064 | 0,0021 |
| Q5_K_M | 7,66 GB | 0,0070 | 95,99% | 0,0103 | 0,0049 |
| Q4_K_M | 6,56 GB | 0,0169 | 94,06% | 0,0282 | 0,0133 |
| Q4_K_S | 6,23 GB | 0,0223 | 93,11% | 0,0345 | 0,0171 |
| IQ4_NL | 6,21 GB | 0,0313 | 91,83% | 0,0460 | 0,0235 |
| IQ4_XS | 5,90 GB | 0,0279 | 92,33% | 0,0427 | 0,0216 |
| Q3_K_M | 5,31 GB | 0,0513 | 89,69% | 0,0709 | 0,0380 |
| IQ3_M | 4,98 GB | 0,0859 | 87,25% | 0,1279 | 0,0672 |
| IQ3_S | 4,85 GB | 0,0971 | 86,44% | 0,1428 | 0,0773 |
| IQ3_XXS | 4,31 GB | 0,1632 | 82,31% | 0,2216 | 0,1341 |
| Q2_K | 4,17 GB | 0,2444 | 78,97% | 0,3141 | 0,2111 |
| IQ2_M | 3,85 GB | 0,2647 | 77,64% | 0,3396 | 0,2250 |
| IQ2_S | 3,58 GB | 0,3530 | 74,53% | 0,4372 | 0,3227 |
| IQ2_XS | 3,40 GB | 0,3971 | 72,94% | 0,4975 | 0,3671 |
| IQ2_XXS | 3,11 GB | 0,5401 | 68,84% | 0,6227 | 0,5029 |
| IQ1_M | 2,78 GB | 0,9511 | 59,86% | 1,0882 | 0,9585 |
| IQ1_S | 2,58 GB | 1,2335 | 54,13% | 1,5022 | 1,2425 |

Nota del autor: en la columna Chat KL, el texto de calibracion comparte aproximadamente un 1% de ventanas de 48 caracteres con el split de chat, por lo que recomienda comparar sobre WikiText-2 y el conjunto retenido.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead): desde ~2,58 GB en IQ1_S hasta 11,44 GB en Q8_0; Q4_K_M ocupa 6,56 GB e IQ4_XS 5,90 GB.
- A estos pesos hay que sumar el proyector de vision `mmproj-KORMo-Web-11B-Q8_0.gguf` (592,85 MB) y la memoria de la cache KV, cuyo tamano depende del contexto efectivo (las pruebas de precision usaron `-c 2048`).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano de pesos, cuantizaciones Q4 y Q5 encajan en GPUs de consumo con 8-12 GB de VRAM; Q8_0 requiere al menos 12 GB y margen adicional para cache y proyector.
- Cabe en GPU de consumo en cuantizaciones Q4, Q3 e IQ2/IQ1, siempre que se anada margen para el proyector y la cache KV.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--mmproj` y `--jinja`), aplicando `llava-onevision.patch` para el soporte de vision. La etiqueta `endpoints_compatible` indica compatibilidad con endpoints de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos en la informacion proporcionada. Como referencia estructural, puede compararse con otros modelos multimodales de ~11B cuantizados en GGUF, pero no se aportan cifras de rendimiento ni de contexto de esos modelos en esta busqueda, por lo que la comparativa queda como "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KORMo-Web-11B-GGUF | ~10,76B | no disponible | Apache 2.0 | GGUF | Orientado a web/gui-agent, ko/en |
| Alternativas de ~11B multimodales GGUF | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de lenguaje generativo, existe riesgo de descripciones incorrectas de imagenes o paginas, especialmente en cuantizaciones bajas (IQ2/IQ1 con acuerdo top-1 por debajo del 80%).
- Limitaciones de idioma: solo se declaran coreano e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada; las pruebas de precision se hicieron con `-c 2048`, por lo que no hay evidencia de buen comportamiento en contextos mas largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el parche `llava-onevision.patch` es MIT. Debe conservarse el aviso de copyright (Jiyong Youn / Xylolabs Inc.).
- Caveat de cuantizacion: las cuantizaciones IQ1 e IQ2 muestran divergencias KL elevadas (hasta 1,23 en IQ1_S), por lo que no son adecuadas para tareas que requieran fidelidad alta.
- Caveat de evaluacion: la metrica Chat KL esta parcialmente contaminada por solapamiento del texto de calibracion con el split de chat (~1% de ventanas), segun advierte el propio autor.
- Caveat de despliegue: el soporte de vision requiere aplicar un parche a llama.cpp (`llava-onevision.patch`); no funciona con llama.cpp estandar sin ese parche.
- No se documentan capacidades de tool calling ni de agentes multi-paso mas alla de las etiquetas `web-agent` y `gui-agent`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kormo-web-11b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets/parche: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/blob/main/accuracy-by-size.csv
- Parche de vision: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/resolve/main/llava-onevision.patch
