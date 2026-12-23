# stealth-model/GLM-5.3-Flash-GGUF

## Resumen

GLM-5.3-Flash-GGUF es la distribucion en formato GGUF del modelo GLM-5.3-Flash de Z.ai, publicada por Stealth Models bajo el alias de seguimiento "Ox Alpha". El modelo original fue revelado por Z.ai como pesos abiertos bajo licencia MIT, y esta variante lo empaqueta en cuantizaciones optimizadas para llama.cpp, incluyendo un proyector multimodal (mmproj) que habilita entrada de imagenes.

El repositorio contiene 320.759.404.382 parametros en pesos completos y un tamano total de 344,7 GB, con dos variantes principales de cuantizacion: Q5_K_XL (240 GB en 6 partes, calidad casi completa) e IQ2_XXS (102 GB en 4 partes, la mas pequena recomendada). La arquitectura exacta no se detalla en la informacion disponible, aunque el uso de `--n-cpu-moe` en las instrucciones de ejecucion sugiere una arquitectura de mezcla de expertos (MoE).

Su relevancia actual radica en que permite ejecutar un modelo de gran escala en equipos con 128 GB de memoria combinada (Mac de 128 GB, DGX Spark, Strix Halo) o en GPUs de 32 GB con 96 GB de RAM del sistema, manteniendo capacidades multimodales gracias al proyector de vision incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el uso de `--n-cpu-moe` sugiere MoE) |
| Parametros totales | 320.759.404.382 (320,8 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_XL, IQ2_XXS; mmproj en F16, Q8_0, Q6_K, Q4_K |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base GLM-5.3-Flash de Z.ai. La presencia de la opcion `--n-cpu-moe` en las instrucciones de llama-server indica que se trata de un modelo con capas de expertos (MoE), lo que permite descargar las capas de expertos a RAM del sistema cuando el modelo excede la VRAM disponible. El proyector multimodal (mmproj) confirma que el modelo acepta entrada de imagenes ademas de texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco hay informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El repositorio es una cuantizacion del modelo base zai-org/GLM-5.3-Flash, no un entrenamiento nuevo.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, tag: conversational).
- Entrada de imagenes mediante el proyector mmproj incluido en el repositorio.
- Razonamiento visual destacado: segun el autor, el modelo obtiene 55,4 en Visual Intelligence frente a 39,1 en General Intelligence en StealthMark.
- Generacion creativa de personajes: 76,6 en la prueba "Selfie" de StealthMark.
- Capacidades de razonamiento general y resolucion de problemas (puntuacion 43,8 global en StealthMark 1.10.3).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan listados.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en local: el modelo puede procesar imagenes junto con texto gracias al proyector mmproj (0,34-1,1 GB segun cuantizacion), lo que permite tareas de descripcion, interpretacion y respuesta visual sin depender de APIs externas.
- Generacion creativa de personajes y contenido visual: con una puntuacion de 76,6 en la prueba Selfie de StealthMark, el modelo es adecuado para generar descripciones detalladas de personajes, briefs creativos y contenido visual estructurado.
- Despliegue en estaciones de trabajo con memoria unificada: en equipos como Mac de 128 GB, DGX Spark o Strix Halo, la cuantizacion IQ2_XXS (102 GB) permite ejecutar el modelo completo en local con llama.cpp.
- Inferencia hibrida GPU+CPU: en configuraciones con GPU de 32 GB y 96 GB de RAM del sistema, el flag `--n-cpu-moe` descarga las capas de expertos a RAM, permitiendo servir el modelo aunque no quepa integramente en VRAM.
- Prototipado y evaluacion de modelos multimodales: investigadores pueden comparar el rendimiento del modelo frente a alternativas como Qwen3.8-27B usando los resultados publicados en StealthMark y reproducir las pruebas localmente.
- Servicio de generacion de texto via llama-server: el repositorio incluye instrucciones para levantar un servidor HTTP con `llama-server --jinja`, adecuado para integrar el modelo en aplicaciones conversacionales internas.
- Experimentacion con cuantizaciones de gran escala: el repositorio ofrece dos niveles de cuantizacion (Q5_K_XL e IQ2_XXS) que permiten estudiar el compromiso entre calidad y requisitos de memoria en modelos de mas de 300 mil millones de parametros.

## Benchmarks y rendimiento

Resultados publicados por Stealth Models en StealthMark 1.10.3:

| Prueba | Puntuacion |
|---|---|
| StealthMark global | 43,8 |
| General Intelligence | 39,1 |
| Visual Intelligence | 55,4 |
| Selfie | 76,6 |
| Beach | 76,3 |
| Ground Truth | 63,8 |
| Raccoon | 55,1 |
| Mona Lisa | 49,5 |
| Foresight | 47,0 |
| Last Hour | 38,0 |
| Stitchlight | 32,0 |
| Newton's Mirror | 27,6 |
| Latch | 3,6 (ejecucion parcial, 4 de 5 niveles) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor enlaza una comparativa por prueba frente a Qwen3.8-27B.

## Requisitos de hardware

- VRAM/RAM para Q5_K_XL: 240 GB en 6 partes; recomendado para equipos con 256 GB o mas de memoria combinada.
- VRAM/RAM para IQ2_XXS: 102 GB en 4 partes; recomendado como minimo para equipos de 128 GB (Mac de 128 GB, DGX Spark, Strix Halo) o GPU de 32 GB con 96 GB de RAM del sistema.
- Proyector multimodal: 1,1 GB (F16), 0,62 GB (Q8_0), 0,49 GB (Q6_K) o 0,34 GB (Q4_K).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona configuraciones de 32 GB de VRAM con 96 GB de RAM y equipos de memoria unificada de 128 GB o 256 GB.
- Cabe en GPU de consumo: no en su totalidad; requiere descarga de capas de expertos a RAM del sistema mediante `--n-cpu-moe`.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja` y `--mmproj`; descarga via `hf download`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLM-5.3-Flash-GGUF (este) | 320,8 mil millones | No disponible | MIT | GGUF | Cuantizado por Stealth Models; multimodal con mmproj |
| GLM-5.3-Flash (zai-org) | No disponible | No disponible | MIT | No disponible | Modelo base original de Z.ai |
| Qwen3.8-27B | 27 mil millones (segun nombre) | No disponible | No disponible | No disponible | Comparado por el autor en StealthMark; mucho menor tamano |

El autor enlaza una comparativa detallada por prueba frente a Qwen3.8-27B. No se dispone de datos suficientes para una comparativa tecnica completa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo es una cuantizacion del modelo base; la calidad puede degradarse respecto a los pesos originales, especialmente en IQ2_XXS.
- El resultado en la prueba Latch (3,6) es una ejecucion parcial (4 de 5 niveles), por lo que no es directamente comparable con el resto de puntuaciones.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La arquitectura MoE y el tamano de 320,8 mil millones de parametros implican requisitos de memoria muy elevados; el despliegue en produccion requiere infraestructura especializada.
- La licencia MIT del modelo base se mantiene en este repositorio; el uso comercial esta permitido segun la licencia, pero conviene verificar el archivo de licencia incluido.
- El contenido de texto e imagenes de la model card es CC BY 4.0 de stealthmodels.com, distinto de la licencia del modelo.
- No hay informacion sobre soporte de tool calling, agentes ni modo de razonamiento, lo que limita la evaluacion para casos de uso agenticos.
- La fecha de creacion (2026-10-28) y actualizacion (2026-12-22) indican un modelo reciente; puede haber cambios en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/GLM-5.3-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pagina de Ox Alpha: https://stealthmodels.com/ox-alpha
- Resultados de benchmarks: https://stealthmodels.com/benchmarks/models/glm-5.3-flash
- Comparativa con Qwen3.8-27B: https://stealthmodels.com/compare/glm-5.3-flash-vs-qwen3.8-27b
- StealthMark: https://stealthmark.ai/
- Modelo en StealthMark: https://stealthmark.ai/models/glm-5.3-flash
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Card de Ox Alpha: https://huggingface.co/stealth-model/ox-alpha
