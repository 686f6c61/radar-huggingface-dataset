# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la version cuantizada en formato GGUF del modelo multimodal KORMo-Web-11B, publicado por Xylolabs y orientado a tareas de agente web y de interfaz grafica (gui-agent y web-agent). El modelo base, KORMo-VL/KORMo-Web-11B, es un modelo de imagen-texto a texto con aproximadamente 10.756 millones de parametros, que acepta una imagen (captura de pantalla de una pagina o de una UI) junto con texto y genera respuestas en coreano e ingles. Su licencia es Apache 2.0.

La relevancia de esta publicacion reside en que Xylolabs distribuye 18 cuantizaciones distintas (desde IQ1_S de 2,58 GB hasta Q8_0 de 11,44 GB) con metricas de fidelidad frente al GGUF en BF16, tablas de requisitos de memoria y un parche `llava-onevision.patch` para habilitar el procesamiento de imagenes en `llama.cpp`. Esto permite ejecutar un modelo multimodal de 11B en GPU de consumo de 12, 16 o 24 GB con contexto de 32K o 64K segun el presupuesto de memoria.

El repositorio acumula 33.414 descargas y fue actualizado el 28 de diciembre de 2026. El modelo esta pensado para flujos con `llama-mtmd-cli` de `llama.cpp`, con la posibilidad adicional de integrarse en entornos compatibles con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base presenta procesamiento de imagen y texto; la model card no detalla la arquitectura interna) |
| Parametros totales | 10.756.624.384 (aproximadamente 11B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64K con Q8_0; 32K con IQ3_M y Q6_K (recomendaciones de la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyector multimodal `mmproj-KORMo-Web-11B-Q8_0.gguf` |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 (el parche `llava-onevision.patch` es MIT) |
| Formato de pesos | GGUF (compatible con llama.cpp; requiere `llava-onevision.patch`) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no ofrece detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset, tokens de entrenamiento, uso de RLHF o DPO). Los metadatos del Hub indican que el pipeline es `image-text-to-text`, que el modelo procesa imagenes mediante un proyector multimodal (`mmproj-KORMo-Web-11B-Q8_0.gguf`) y que el soporte de vision en llama.cpp se activa aplicando `llava-onevision.patch`, lo que sugiere un esquema de fusion de caracteristicas visuales tipo LLaVA-OneVision sin que el autor lo confirme explicitamente.

La innovacion tecnica principal de esta publicacion es la metodologia de cuantizacion y evaluacion. Xylolabs aplica tecnicas con imatrix y publica, para cada cuantizacion, la divergencia KL media y el acuerdo top-1 frente al GGUF en BF16 sobre WikiText-2 (80 fragmentos), un conjunto de chat (38) y texto reservado (12), con `-c 2048`. Los datos muestran, por ejemplo, que Q8_0 queda en 0,0014 de KL media y 98,30% de acuerdo top-1, mientras que IQ1_S cae a 1,2335 de KL y 54,13% de top-1. Ademas se documenta una nota metodologica: la calibracion compartio aproximadamente el 1% de las ventanas de 48 caracteres del split original de chat.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`) con instrucciones en coreano e ingles.
- Comprension de imagenes y de capturas de pantalla (pipeline `image-text-to-text`), orientada a interpretar contenido de paginas web e interfaces graficas.
- Uso como agente de navegador y de escritorio (tags `web-agent` y `gui-agent`), es decir, razonamiento sobre el estado visual de una pagina o aplicacion para decidir la siguiente accion.
- Soporte de plantillas de chat con Jinja (`--jinja` en `llama-mtmd-cli`), necesario para el formato conversacional y las llamadas a herramientas.
- Capacidad de procesar contexto largo: 32K tokens en los perfiles de 12 y 16 GB de memoria, y 64K tokens en el perfil de 24 GB o mas con Q8_0.
- Ejecucion local con `llama-mtmd-cli` y otros clientes basados en llama.cpp; la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de endpoints.
- No se documentan en la informacion disponible capacidades de audio, modo de razonamiento extendido ni function calling nativo fuera del soporte de plantillas Jinja.

## Casos de uso

- Automatizacion de agente web: el modelo recibe capturas de pantalla sucesivas de una pagina y decide que elemento pulsar o que campo rellenar. Los 32K-64K tokens de contexto permiten mantener el historial de varias pantallas en la misma sesion, y la cuantizacion Q4_K_M o Q6_K encaja en una GPU de consumo.
- Agente de escritorio (gui-agent): interpretacion de ventanas de aplicaciones de escritorio para automatizar tareas repetitivas (gestion de ficheros, formularios locales, configuracion de aplicaciones), ejecutandose en local con `llama-mtmd-cli` sin enviar capturas a la nube.
- Pruebas de regresion visual de interfaces: dado un par de capturas antes/despues de un cambio en una web o aplicacion, el modelo describe las diferencias observadas y las resume en ingles o coreano, aprovechando el proyector multimodal y el contexto largo.
- Extraccion estructurada de informacion desde imagenes de paginas y documentos: envio de una captura y una instruccion para obtener elementos, precios, menus o etiquetas, util en scrapers donde el HTML no esta disponible.
- Asistente local multilingue coreano-ingles: atencion en un servicio bilingue o asistencia a usuarios coreanos con documentacion en ingles, con la ventaja de no requerir conexion externa ni cumplimiento de terceros para los datos.
- Despliegue en entornos con memoria limitada: con IQ3_M (5,0 GB) y 12 GB de memoria total se puede servir el modelo con contexto de 32K, adecuado para portatiles con GPU de gama media o para contenedores con limites estrictos de VRAM.
- Generacion de descripciones accesibles de paginas web: dado una captura, producir un texto alternativo detallado del contenido visual para un lector de pantalla o una auditoria de accesibilidad.
- Prototipado rapido de pipelines VLM en local: usar `Q8_0` (11,44 GB, KL 0,0014) como referencia casi fiel al BF16 en una GPU de 24 GB antes de decidir el coste de un despliegue en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card publica unicamente metricas de fidelidad de cuantizacion frente al GGUF en BF16: divergencia KL media y acuerdo top-1.

| Cuantizacion | Tamano | Wiki KL | Top-1 | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,0014 | 98,30% | 0,0048 | 0,0010 |
| Q6_K | 8,83 GB | 0,0028 | 97,58% | 0,0065 | 0,0021 |
| Q5_K_M | 7,66 GB | 0,0070 | 95,99% | 0,0102 | 0,0049 |
| Q4_K_M | 6,56 GB | 0,0169 | 94,06% | 0,0275 | 0,0133 |
| Q4_K_S | 6,23 GB | 0,0223 | 93,11% | 0,0336 | 0,0171 |
| IQ4_NL | 6,21 GB | 0,0313 | 91,83% | 0,0454 | 0,0235 |
| IQ4_XS | 5,90 GB | 0,0279 | 92,33% | 0,0415 | 0,0216 |
| Q3_K_M | 5,31 GB | 0,0513 | 89,69% | 0,0686 | 0,0380 |
| IQ3_M | 4,98 GB | 0,0859 | 87,25% | 0,1258 | 0,0672 |
| IQ3_S | 4,85 GB | 0,0971 | 86,44% | 0,1404 | 0,0773 |
| IQ3_XXS | 4,31 GB | 0,1632 | 82,31% | 0,2190 | 0,1341 |
| Q2_K | 4,17 GB | 0,2444 | 78,97% | 0,3132 | 0,2111 |
| IQ2_M | 3,85 GB | 0,2647 | 77,64% | 0,3344 | 0,2250 |
| IQ2_S | 3,58 GB | 0,3530 | 74,53% | 0,4341 | 0,3227 |
| IQ2_XS | 3,40 GB | 0,3971 | 72,94% | 0,4928 | 0,3671 |
| IQ2_XXS | 3,11 GB | 0,5401 | 68,84% | 0,6169 | 0,5029 |
| IQ1_M | 2,78 GB | 0,9511 | 59,86% | 1,0731 | 0,9585 |
| IQ1_S | 2,58 GB | 1,2335 | 54,13% | 1,4922 | 1,2425 |

Las metricas de chat marcadas con daga en la model card (Q6_K en adelante hasta IQ1_S) corresponden a una calibracion que compartio en torno al 1% de las ventanas de 48 caracteres del split original de chat. La evaluacion se realizo con `-c 2048`, sobre 80 fragmentos de WikiText-2, 38 de chat y 12 de texto reservado.

## Requisitos de hardware

- VRAM estimada solo para pesos: de 2,58 GB (IQ1_S) a 11,44 GB (Q8_0); el proyector multimodal Q8_0 y la cache KV se suman aparte.
- Perfiles recomendados por el autor, con cache KV, proyector de imagen y 1 GB de buffers incluidos: IQ3_M (5,0 GB) para 12 GB de memoria con 32K de contexto; Q6_K (8,8 GB) para 16 GB con 32K; Q8_0 (11,4 GB) para 24 GB o mas con 64K.
- GPU de consumo: cabe en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070 12 GB) con IQ3_M a 32K; en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) con Q6_K a 32K; en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q8_0 a 64K. Cuantizaciones por debajo de Q3_K_M permiten bajar de 6 GB de pesos, con perdida notable de fidelidad.
- GPU de centro de datos (A100, H100): no se documentan requisitos especificos, pero Q8_0 con 64K de contexto encaja sin problemas en cualquier GPU con 24 GB o mas.
- Opciones de despliegue: `llama-mtmd-cli` de llama.cpp, compilado a partir del commit `e4b620af19f02960dea7a3a81de7c5805aa3a333` y con el parche `llava-onevision.patch` aplicado. El repo incluye un flujo de inicio rapido con comandos concretos. No se mencionan vLLM, TGI, Ollama ni otros backends en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no publica tiempos de generacion ni tokens por segundo.
- Nota practica: las imagenes requieren obligatoriamente el parche `llava-onevision.patch` y el fichero `mmproj-KORMo-Web-11B-Q8_0.gguf`; con `-ngl 99` se descargan todas las capas a GPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de cuantizaciones de terceros en la informacion proporcionada, por lo que no es posible comparar metricas de tareas con alternativas. A continuacion se comparan los datos objetivos disponibles del propio repositorio y del modelo base.

| Modelo | Parametros | Contexto | Rendi. publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B-GGUF (Q8_0) | 10,76B | 64K (24 GB+) | KL 0,0014 / top-1 98,30% frente a BF16 | Apache 2.0 | GGUF en Hugging Face |
| KORMo-VL/KORMo-Web-11B (BF16) | 10,76B | no disponible | referencia | Apache 2.0 (heredada) | Pesos BF16 en Hugging Face |
| Alternativas de 11B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La cuantizacion Q4_K_M (6,56 GB, KL 0,0169, top-1 94,06%) se situa como el punto de equilibrio entre tamano y fidelidad; IQ4_XS (5,90 GB) ofrece un KL ligeramente menor que IQ4_NL (0,0279 frente a 0,0313) con menos bytes.

## Limitaciones y advertencias

- Idiomas: solo coreano e ingles segun los metadatos; se espera un rendimiento degradado en castellano y en el resto de idiomas no declarados.
- Fidelidad de cuantizacion: por debajo de Q3_K_M la degeneracion es apreciable (Q2_K cae a 78,97% de top-1 y 0,2444 de KL; IQ1_S a 54,13% y 1,2335). No se recomienda IQ1 ni IQ2 para tareas de agente donde un error de decision tiene coste.
- Riesgo de alucinacion: no se documentan evaluaciones de alucinacion visual ni de fidelidad al contenido de la captura; en tareas de agente web conviene validar las acciones propuestas antes de ejecutarlas.
- Licencia: Apache 2.0 permite uso comercial, pero el parche `llava-onevision.patch` tiene licencia MIT independiente; conviene conservar los avisos de copyright (Jiyong Youn / Xylolabs Inc., 2026) y revisar el `LICENSE` del repo.
- Compatibilidad: las imagenes no funcionan sin `llava-onevision.patch` aplicado sobre el commit indicado de llama.cpp; no se garantiza compatibilidad con versiones mas recientes sin revisar el parche.
- Metodologia de evaluacion: las metricas de chat marcadas con daga se obtuvieron con una calibracion que compartio alrededor del 1% de las ventanas del split original, por lo que son ligeramente optimistas; la evaluacion se hizo a `-c 2048`, no a 32K ni 64K.
- Contexto: los 64K solo estan recomendados con Q8_0 en 24 GB o mas; en 12 y 16 GB el limite practico baja a 32K.
- Sin benchmarks de tareas: no hay MMLU, HumanEval ni GSM8K en la informacion disponible, por lo que no se puede valorar su calidad como agente frente a alternativas sin pruebas propias.
- Tamano del repositorio: 97,2 GB en total por las 18 cuantizaciones; conviene descargar solo el fichero y el proyector necesarios para el hardware objetivo.
- Sin datos de latencia ni throughput publicados; el rendimiento en produccion debe medirse en el hardware concreto.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kormo-web-11b-gguf/
- Codigo de llama.cpp usado: https://github.com/ggml-org/llama.cpp (commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`)
- Ficheros asociados en el repo: `llava-onevision.patch`, `mmproj-KORMo-Web-11B-Q8_0.gguf`, `KORMo-Web-11B-Q4_K_M.gguf`, `accuracy-mean-kl-dark.png`, `accuracy-top1-dark.png`, `BENCHMARKS.md`, `accuracy-by-size.csv`
- Repositorio relacionado de Xylolabs citado en el README: https://github.com/XylolabsInc/tensix-bfp-gptq
