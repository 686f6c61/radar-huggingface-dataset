# Xylolabs/KORMo-Web-11B-GGUF

## Resumen
KORMo-Web-11B-GGUF es la distribucion cuantizada en formato GGUF de KORMo-Web-11B, un modelo multimodal de vision y lenguaje orientado a agentes web y de interfaz grafica (GUI-agent / web-agent). Lo publica Xylolabs a partir del modelo base KORMo-VL/KORMo-Web-11B, con 10.756.624.384 parametros (aproximadamente 10,8 mil millones) y soporte para las entidades ko y en.

El modelo resuelve el problema de ejecutar un modelo vision-lenguaje de 11B en infraestructura modesta mediante 18 cuantizaciones distintas en GGUF, desde Q8_0 (11,44 GB) hasta IQ1_S (2,58 GB), con metricas publicadas de divergencia KL y coincidencia top-1 frente al BF16 de referencia. La relevancia actual radica en que incluye un parche (llava-onevision.patch) y un proyector multimodal (mmproj) que habilitan la entrada de imagenes en llama.cpp, ademas de una matriz de importancia (imatrix) para cuantizacion.

La ficha se centra en los datos disponibles de esta distribucion GGUF: cuantizaciones, precision medida y requisitos de despliegue; no hay informacion publicada sobre la arquitectura interna, el proceso de entrenamiento ni benchmarks de tareas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; la distribucion GGUF usa llama.cpp) |
| Parametros totales | 10.756.624.384 (aprox. 10,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyector mmproj en Q8_0; imatrix propia |
| Idiomas soportados | ko, en |
| Licencia | apache-2.0 (el parche `llava-onevision.patch` es MIT) |
| Formato de pesos | GGUF (safetensors no disponible en esta distribucion) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base KORMo-Web-11B ni su proceso de entrenamiento: no se indican tipo de transformer, numero de capas, dimensiones de atencion, volumen de tokens de entrenamiento ni si hubo RLHF o DPO. Lo que si se documenta es que la distribucion esta pensada para llama.cpp y que la entrada de imagenes requiere `llava-onevision.patch`, con un proyector multimodal separado `mmproj-KORMo-Web-11B-Q8_0.gguf`, lo que sugiere una arquitectura de tipo vision-language con adaptador/proyector al estilo LLaVA-OneVision.

La cuantizacion se ha realizado con una matriz de importancia propia (`KORMo-Web-11B.imatrix.gguf`, 13,23 MB), practica habitual en llama.cpp para preservar la precision en capas sensibles. El repositorio pesa 97,2 GB porque agrupa las 18 variantes en un unico repo, y las mediciones de fidelidad se realizan frente al GGUF en BF16 sobre WikiText-2 (80 chunks), un split de chat (40) y texto held-out (12) con `-c 2048`.

## Capacidades
- Entrada de imagen y texto (pipeline `image-text-to-text`), con descripcion de imagenes y de paginas web mediante el proyector multimodal.
- Orientacion a agentes web y GUI: etiquetas `gui-agent` y `web-agent` indican uso para interpretar capturas de pantalla y elementos de interfaz.
- Conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantilla de chat via `--jinja` en llama.cpp.
- Multilingue limitado a coreano e ingles (ko, en).
- Integracion con agentes de codigo mediante instrucciones de arranque rapido ("Slowstart").
- No se documentan capacidades de tool calling, razonamiento extendido ni audio en la informacion disponible.

## Casos de uso
- Automatizacion de navegacion web: el modelo puede recibir capturas de pagina y generar descripciones o decisiones de siguiente paso para un agente GUI, aprovechando sus etiquetas de web-agent.
- Descripcion y extraccion de informacion de paginas: con el ejemplo oficial (`--image accuracy-mean-kl-dark.png` y prompt "Describe this page.") se valida el flujo de image-to-text para documentos o pantallas.
- Despliegue local en estaciones de trabajo: la variante Q4_K_M (6,56 GB, KL 0,0169 y 94,06% top-1) permite ejecutar un modelo vision-lenguaje de 11B en GPU de consumo sin infraestructura de servidor.
- Prototipado de agentes de escritorio: el modelo puede consumir capturas de pantalla en un bucle de control de aplicaciones, con la variante IQ4_XS (5,90 GB) o Q3_K_M (5,31 GB) para hardware limitado.
- Evaluacion comparativa de cuantizaciones: el repo publica KL y top-1 por tamano, lo que permite elegir el punto de equilibrio precision/memoria para un entorno concreto antes de integrar.
- Investigacion sobre la fidelidad de cuantizaciones extremas: las variantes IQ2 e IQ1 (de 3,85 GB a 2,58 GB) con metricas documentadas sirven para estudiar el limite practico de compresion en modelos multimodales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican metricas de fidelidad de cuantizacion frente al BF16 de referencia:

| Quant | Tamano | Wiki KL | top-1 | Chat KL | Held KL |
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

Advertencia del autor: en el split de chat, el texto de calibracion comparte aproximadamente un 1% de ventanas de 48 caracteres con dicho split, por lo que las comparaciones fiables son sobre WikiText-2 y el conjunto held-out.

## Requisitos de hardware
- VRAM estimada de inferencia: desde unos 2,6 GB de pesos efectivos hasta 11,44 GB segun cuantizacion, mas el proyector multimodal Q8_0 y la cache KV (que depende del contexto; el ejemplo usa `-c 4096`).
- GPU recomendadas: no disponibles en la informacion proporcionada; no se documentan throughput ni latencia de referencia.
- Encaje en GPU de consumo: si, las variantes de Q4_K_M (6,56 GB) hacia abajo caben en tarjetas de consumo de 8-16 GB; las variantes IQ3 e IQ2 (3,11-5,31 GB) caben incluso en GPUs de 8 GB con contexto moderado; las IQ1 (2,58-2,78 GB) sacrifican precision de forma notable.
- Opciones de despliegue: llama.cpp con `llama-mtmd-cli` y el parche `llava-onevision.patch` aplicado sobre el commit indicado (e4b620af19f02960dea7a3a81de7c5805aa3a333); el modelo esta etiquetado como `endpoints_compatible`; se sugiere `-ngl 99` para descargar todas las capas en GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No hay disponibles modelos comparables en la informacion proporcionada (no se listan alternativas de la misma categoria ni sus metricas). Se pueden comparar internamente las cuantizaciones del propio repo:

| Variante | Parametros | Contexto | Precision (top-1 Wiki) | Licencia |
|---|---|---|---|---|
| KORMo-Web-11B-GGUF Q4_K_M | 10,8B | no disponible | 94,06% | apache-2.0 |
| KORMo-Web-11B-GGUF Q3_K_M | 10,8B | no disponible | 89,69% | apache-2.0 |
| KORMo-Web-11B-GGUF IQ2_M | 10,8B | no disponible | 77,64% | apache-2.0 |

## Limitaciones y advertencias
- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado principalmente para web y GUI, existe riesgo de sobreajuste a dominios de interfaz y de sesgo en contenido web.
- Riesgo de alucinacion no cuantificado: no hay evaluacion de alucinacion en la informacion disponible.
- Idiomas limitados a coreano e ingles; no se garantiza comportamiento en castellano.
- La longitud de contexto no esta especificada en la model card; solo consta un ejemplo con `-c 4096`.
- Las cuantizaciones IQ2 e IQ1 presentan divergencia KL elevada (hasta 1,2335 en IQ1_S) y top-1 por debajo del 70%, lo que las hace poco recomendables para produccion.
- El soporte de imagenes en llama.cpp requiere aplicar `llava-onevision.patch` sobre un commit concreto, lo que incrementa la fragilidad de la integracion y exige fijar la version de llama.cpp.
- Las comparaciones del split de chat estan sesgadas por el solapamiento del 1% del texto de calibracion.
- Licencia Apache 2.0 con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; el parche asociado es MIT. Usar el modelo requiere conservar el aviso de licencia.
- No hay datos de benchmarks de tareas ni de rendimiento en produccion, por lo que la idoneidad del modelo debe validarse en cada caso de uso.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kormo-web-11b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio de Hugging Face)
