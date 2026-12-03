# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B-GGUF es la distribución en formato GGUF del modelo Tess-4.5-26B-A3B, desarrollado por Continuity Research (publicado por migtissera) y cuantizado por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Mixture-of-Experts con bucles (looped MoE), pensado específicamente para tareas de coding agéntico y razonamiento de largo contexto. El repositorio ofrece los pesos listos para `llama.cpp`, lo que permite ejecutar el modelo en hardware de consumo.

El modelo totaliza 26.070.390.272 parámetros (26,07B) con 3,4B parámetros activos únicos por token (5,4B efectivos a lo largo de tres pasadas de bucle), y mantiene la ventana de contexto completa de 1.048.576 tokens del modelo base. Su relevancia actual radica en que traslada la receta de coding agéntico de la familia Tess-4.5 a un checkpoint de aproximadamente 20 GB que cabe en una sola GPU de 24-32 GB o en un Mac con memoria unificada.

Esta ficha describe la cuantización GGUF de Xylolabs, que parte de los pesos NVFP4 originales del modelo, incluye la torre de visión en un fichero `mmproj` separado y no incluye el draft de predicción multi-token. La licencia es Apache-2.0 y el único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucles (looped MoE), transformer; 24 capas con las 12 centrales ejecutadas 3 veces por token (48 visitas de capa) |
| Parámetros totales | 26.070.390.272 (26,07B) |
| Parámetros activos | 3,4B únicos por token; 5,4B efectivos a lo largo de 3 pasadas de bucle; enrutamiento a 8 de 128 expertos |
| Longitud de contexto | 1.048.576 tokens (1M), verificado en LongBench v2 |
| Tipos de cuantización | NVFP4 (22,92 GB), NVFP4-XL (17,61 GB), IQ4_XS (15,73 GB), Q2_K (9,14 GB); mmproj Q8_0 (0,35 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); matriz de importancia `.imatrix` incluida |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts con bucles: de sus 24 capas, las 12 centrales se ejecutan tres veces por token, lo que resulta en 48 visitas de capa y un total de 5,4B parámetros efectivos por token pese a los 3,4B activos únicos. Cada token enruta hacia 8 de 128 expertos. El modelo incorpora una torre de visión (pipeline image-text-to-text) distribuida en un fichero `mmproj` independiente en la cuantización GGUF.

El modelo base deriva de la receta Tess-4.5 de Continuity Research y se construye sobre thinkingmachines/Inkling-2-Mini, del que es un reemplazo directo con el mismo layout de checkpoint y las mismas recetas de servicio. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización de Xylolabs parte de los pesos NVFP4 propios del modelo y emplea una matriz de importancia (`Tess-4.5-26B-A3B.imatrix`, 90,77 MB) para los niveles cuantizados. El draft de predicción multi-token no está incluido en esta distribución.

## Capacidades

- Generación de texto y razonamiento previo a la acción (el modelo razona antes de actuar y conserva ese razonamiento entre turnos de un bucle agéntico).
- Coding agéntico: resolución de tareas de ingeniería de software reales, con lectura del directorio de trabajo y de las herramientas disponibles.
- Capacidad multimodal image-text-to-text mediante la torre de visión incluida en el `mmproj`.
- Contexto largo de hasta 1M tokens, con precisión verificada en LongBench v2.
- Modo conversacional cuando no se requieren herramientas.
- Soporte de plantillas de chat Jinja (`--jinja` en llama.cpp).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Resolución de issues en repositorios: el modelo lee el directorio de trabajo y las herramientas disponibles, razona y aplica cambios; su rendimiento de 82,4% en SWE-Bench Pro v2 Hard (42/51) lo hace adecuado para tareas de parcheo reales.
- Asistente de coding en estación de trabajo local: con el GGUF NVFP4-XL (17,6 GB) corre en una RTX 4090 o RTX 3090 de 24 GB con 32K de contexto, sin depender de APIs externas.
- Análisis de bases de código extensas: la ventana de 1M tokens permite cargar repositorios o documentación completa y mantener el contexto a lo largo de la sesión.
- Agentes multi-paso con herramientas: el modelo conserva el razonamiento entre turnos del bucle agéntico, lo que encaja en pipelines de automatización con llamadas a funciones y verificación de resultados.
- Procesamiento de documentos con imágenes: la torre de visión permite describir imágenes y extraer información de capturas o diagramas junto con texto.
- Despliegue en hardware unificado: en un Mac Studio con 128 GB o un DGX Spark con 128 GB de memoria unificada se puede servir el checkpoint NVFP4 con contexto de hasta 1M.
- Sustitución directa de Inkling 2 Mini: al compartir layout de checkpoint y recetas de servicio, se puede integrar en infraestructuras existentes sin cambios.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base:

| Benchmark | Tess-4.5-26B-A3B | Modelo base (referencia) |
|---|---|---|
| SWE-Bench Pro v2 Hard | 82,4% (42/51) | 77,9% |
| LongBench v2 a 1M de contexto | 67,2% (338/503) | 66,9% |

Fidelidad de las cuantizaciones GGUF frente a los pesos F32 (llama.cpp, chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0024 | 98,00% | 0,0085 | 97,83% | 0,0022 | 98,12% |
| migtissera NVFP4 | 17,63 GB | 0,0031 | 97,65% | 0,0128 | 97,40% | 0,0027 | 98,02% |
| NVFP4-XL | 17,61 GB | 0,0027 | 97,78% | 0,0105 | 97,72% | 0,0025 | 98,01% |
| IQ4_XS | 15,73 GB | 0,0040 | 97,36% | 0,0107 | 97,28% | 0,0035 | 97,68% |
| Q2_K | 9,14 GB | 0,0842 | 87,87% | 0,1081 | 89,47% | 0,0706 | 88,95% |

## Requisitos de hardware

- VRAM estimada: 22,9 GB para NVFP4, 17,6 GB para NVFP4-XL, 15,7 GB para IQ4_XS y 9,1 GB para Q2_K, más 0,35 GB del `mmproj` Q8_0 para visión.
- RTX 4090 / RTX 3090 (24 GB): NVFP4-XL con contexto de 32K.
- RTX 5090 (32 GB): NVFP4 con contexto de 64K.
- RTX 6000 Ada o 2 x 24 GB (48 GB): NVFP4 con contexto de 512K.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada) y B300 (288 GB): NVFP4 con contexto de 1M.
- Cabe en GPU de consumo: sí, desde una RTX 3090/4090 de 24 GB con NVFP4-XL, o una RTX 5090 con NVFP4.
- Opciones de despliegue: `llama.cpp` (release b12611 o superior) mediante `llama-server` y `llama-mtmd-cli` para visión; el checkpoint original se sirve con vLLM o SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | SWE-Bench Pro v2 Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tess-4.5-26B-A3B (este) | 26,07B | 3,4B (5,4B efectivos) | 1M | 82,4% | Apache-2.0 | GGUF, NVFP4/MXFP8 |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tess-4.5-27B | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Tess-4.5-594B-A17B | 594B | 17B | no disponible | no disponible | no disponible | Hugging Face |

Los datos de las variantes 27B y 594B-A17B no están detallados en la información proporcionada; solo se enlazan desde la model card.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación en la model card.
- Sesgos: no se detallan sesgos conocidos en la información proporcionada.
- La cuantización Q2_K degrada notablemente la fidelidad (KL de 0,0842 en WikiText-2 y 87,87% de top-1 frente a F32), por lo que no es recomendable para producción sensible a la precisión.
- Esta distribución no incluye el draft de predicción multi-token, por lo que no se puede usar decodificación especulativa con estos ficheros.
- Requiere `llama.cpp` release b12611 o superior.
- El contexto máximo práctico depende del hardware: 32K en 24 GB, 64K en 32 GB, 512K en 48 GB y 1M solo con 80 GB o más.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar la atribución correspondiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del autor original: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Variante 594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Variante 27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Modelo de origen de la receta: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Página del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Perfil del autor en X: https://x.com/migtissera
