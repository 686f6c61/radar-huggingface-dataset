# Superpapotas1/brujula-biblia-es

## Resumen

Brújula Bíblica ES es una familia de modelos de búsqueda semántica en castellano, ultracompactos y offline, desarrollada por el usuario Superpapotas1. No se trata de un modelo generativo ni de un transformer convencional: es un motor de recuperación (retrieval) asimétrico de doble codificador que destila un ensemble de profesores de gran tamano (unos 71 GB en total) en representaciones INT8 de apenas 10,4 MB a 18,5 MB. Su objetivo es ejecutar búsqueda semántica sobre el texto bíblico en castellano dentro de lectores de tinta electrónica con recursos muy limitados (por ejemplo, dispositivos ARMv7 con 512 MB de RAM y 1 GHz), sin binarios externos ni runtime de transformer.

La relevancia del proyecto es su enfoque de ingeniería extrema: consigue tiempos de consulta de unos 10 ms por consulta en LuaJIT y, segun la model card, iguala en Top-1 recall a un profesor de 16 GB (Qwen3-Embedding-8B) en consultas dificiles no vistas (59,6 % R@1 sobre GOLD-250) y lo supera en consultas emocionales reales (48,0 % frente a 38,0 %). Existen dos variantes principales: P1-v7 Leyenda y P1-v8 Soberano, cada una en versiones de aproximadamente 10 MB y 18 MB.

El modelo se distribuye con licencia MIT, esta etiquetado solo para castellano y se acompana de un plugin para KOReader, una demo web en WASM y un dataset de entrenamiento y evaluacion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador asimetrico (XMC) con pooling dual (Hopfield + Peak-Max), rama de saliencia de caracteres y proyeccion residual SwiGLU; recuperacion hibrida con BM25, clasificador de topicos y grafo de referencias cruzadas |
| Parametros totales | No disponible (modelo de retrieval con prototipos INT8; no se publica recuento de parametros en el sentido clasico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los pasajes son ventanas deslizantes de 4 versiculos; 14.061 pasajes pre-codificados) |
| Tipos de cuantizacion | INT8 (cuantizacion QAT con STE sobre embeddings y prototipos); formatos V01, V02, V03 y V04 |
| Idiomas soportados | Castellano (es) |
| Licencia | MIT |
| Formato de pesos | Pesos propios binarios versionados (V01-V04) consumidos por LuaJIT FFI; no safetensors ni GGUF |

## Arquitectura y entrenamiento

Brújula P1 no es un transformer denso: es un motor de recuperacion asimetrico. Los pasajes (14.061 ventanas deslizantes de 4 versiculos sobre la Biblia en castellano) se pre-codifican como prototipos INT8 de norma unitaria, con anti-hubness CSLS incorporado en las normas de los prototipos y multi-prototipo selectivo ("Aspect-Split", con E hasta 2.000, podado empiricamente en v8). Las consultas pasan por un hash de caracteristicas particionado sin colisiones (buckets lexicos separados de los 3-5-gramas de caracteres), pooling dual (atencion contextual Hopfield de 1 paso y Peak-Max lexico), fusion con una rama de saliencia de caracteres aprendida y proyeccion SwiGLU residual. Una compuerta adaptativa de 4 canales (lexico, topico, grupo y query expansion) se calibra sobre un split de desarrollo no visto con suelo 0,00, de modo que cualquier canal puede desactivarse cuando es ruidoso.

El entrenamiento emplea un pipeline de destilacion multietapa sobre un "Triple Super-Ensemble" de unos 71 GB: Harrier-OSS-27B (peso 0,40), Qwen3-Embedding-8B (0,25) y Harrier-OSS-0.6B afinado con supervision XMC, dual-view y cross-encoder (0,35). Se aplican dos rondas de mineria ANCE de negativos duros (la segunda en linea en la epoca 15), con 21.897 consultas de entrenamiento etiquetadas, 1.602 de desarrollo no vistas, 837 pares contrafactuales de preferencia invertida, 17.365 consultas sinteticas de transferencia sin fuga y 84.300 fragmentos BES/RV1909 con curriculum de dos fases. Se usa QAT INT8 dual con STE y un Model Soup con EMA. Las senales hibridas incluyen BM25 con filtrado de stopwords, un clasificador de 271 topicos, un grafo de referencias cruzadas de OpenBible.info (138 KB) y query expansion gated sobre el Top-64.

## Capacidades

- Busqueda semantica de pasajes biblicos en castellano a partir de consultas en lenguaje natural.
- Recuperacion hibrida que combina coincidencia lexica (BM25), topicos, grafo de referencias cruzadas y expansion de consulta.
- Manejo de consultas emocionales y coloquiales, con ajuste dinamico de los canales de recuperacion.
- Tratamiento especifico de negaciones en castellano (por ejemplo, "no" y "sin") mediante buckets lexicos dedicados.
- Inferencia 100 % offline en LuaJIT FFI, sin binarios externos ni runtime de transformer.
- Ejecucion en navegador mediante demo WASM SIMD128 completamente en cliente.
- Integracion con KOReader en dispositivos de tinta electronica de recursos limitados.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un motor de retrieval.

## Casos de uso

- Busqueda de pasajes en lectores de tinta electronica: el modelo se ejecuta en LuaJIT sobre dispositivos ARMv7 con 512 MB de RAM, permitiendo buscar por significado dentro de la Biblia sin conexion y con latencias de unos 10 ms por consulta.
- Plugin de KOReader para estudio biblico: integrado en el plugin kindle-biblia, permite al lector introducir una frase o tema y recibir los versiculos mas relevantes al instante.
- Demo web sin servidor: la version WASM SIMD128 permite probar la busqueda semantica directamente en el navegador, util para validacion y demostraciones.
- Recuperacion por temas emocionales: consultas del tipo "me siento solo" recuperan pasajes relevantes con mejor Top-1 que profesores de 16 GB y 54 GB segun la model card, adecuado para aplicaciones de acompanamiento espiritual.
- Busqueda con negaciones: consultas como "versiculos sobre fe sin miedo" se resuelven gracias a los buckets lexicos dedicados a negaciones en castellano.
- Exploracion tematica con grafo de referencias: el grafo de OpenBible.info permite sugerir pasajes relacionados a partir de un versiculo semilla, util en herramientas de estudio.
- Integracion en pipelines de recuperacion hibrida: al ser un motor de retrieval puro, puede combinarse con generadores externos en arquitecturas RAG sobre textos biblicos en castellano.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 515 consultas unicas retenidas con 0 % de fuga (v1-147, CF-59 y GOLD-250):

| Modelo | Tamano | Formato | v1-147 R@1 / R@5 / R@10 | CF-59 Both / R@5 | GOLD-250 R@1 / R@5 / R@10 / MRR@10 / nDCG@10 | Latencia |
|---|---:|---:|---:|---:|---:|---:|
| P1-v4 (baseline) | 5,37 MB | V01 | 51,0 / 78,9 / 86,4 | 49,2 / 38,1 | 40,0 / 64,0 / 74,0 / 50,30 / 34,53 | ~4 ms |
| P1-v6-10MB | 9,93 MB | V02 | 48,3 / 79,6 / 89,8 | 59,3 / 48,3 | 53,2 / 81,2 / 88,0 / 64,87 / 49,98 | 11,4 ms |
| P1-v6-17MB | 17,48 MB | V02 | 48,3 / 80,3 / 87,8 | 61,0 / 50,0 | 56,8 / 80,8 / 88,8 / 67,55 / 51,90 | 12,2 ms |
| P1-v7-Leyenda-11MB | 10,54 MB | V03 | 53,1 / 79,6 / 89,1 | 66,1 / 55,9 | 55,6 / 80,0 / 87,6 / 65,91 / 51,72 | 13,1 ms |
| P1-v7-Leyenda-19MB | 18,48 MB | V03 | 48,3 / 81,0 / 89,1 | 62,7 / 52,5 | 58,8 / 82,4 / 88,4 / 68,56 / 52,86 | 15,0 ms |
| P1-v8-Soberano-11MB | 10,39 MB | V04 | 48,3 / 76,9 / 86,4 | 62,7 / 58,5 | 56,0 / 79,2 / 88,0 / 66,88 / 49,69 | 13,2 ms |
| P1-v8-Soberano-19MB | 18,34 MB | V04 | 46,9 / 80,3 / 89,1 | 64,4 / 54,2 | 59,6 / 80,8 / 88,4 / 69,12 / 51,27 | 10,0 ms (LuaJIT) |
| Qwen3-Embedding-8B (referencia) | 16.000 MB | FP16 | 42,9 / 68,7 / 80,3 | 62,7 / 57,6 | 59,6 / 88,0 / 92,4 / 72,32 / 57,41 | GPU |
| Harrier-OSS-27B (referencia) | 54.000 MB | no disponible | no disponible | no disponible | no disponible | GPU |

La model card indica ademas que en consultas emocionales reales el modelo alcanza 48,0 % R@1 frente a 38,0 % de Qwen3-Embedding-8B y 34,0 % de Harrier-OSS-27B.

## Requisitos de hardware

- Inferencia en CPU ARMv7 de un solo nucleo a ~1 GHz: valido para el objetivo de diseno (lectores de tinta electronica con 512 MB de RAM).
- RAM: muy inferior a los ~80 MB que requeriria un transformer denso en ese hardware, segun la model card.
- GPU: no necesaria para inferencia; el entrenamiento y la destilacion usaron H100 de 80 GB para los profesores.
- Cabe en cualquier GPU de consumo, e incluso prescinde de GPU; el interes es ejecutar sin GPU en dispositivos empotrados.
- Despliegue: LuaJIT FFI (motor principal), WASM SIMD128 (demo en navegador) y plugin KOReader.
- Latencia: ~10 ms por consulta en LuaJIT para P1-v8 Soberano 19MB; entre 4 y 15 ms para el resto de variantes.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (GOLD-250 R@1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Brújula P1-v8 Soberano 19MB | 18,34 MB | No disponible | 59,6 | MIT | Hugging Face |
| Brújula P1-v7 Leyenda 19MB | 18,48 MB | No disponible | 58,8 | MIT | Hugging Face |
| Qwen3-Embedding-8B | 16.000 MB | No disponible | 59,6 | No disponible en la informacion | Hugging Face |
| Harrier-OSS-27B | 54.000 MB | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La comparativa muestra que Brújula iguala en Top-1 a Qwen3-Embedding-8B con tres ordenes de magnitud menos de tamano, aunque queda por detras en R@5, R@10, MRR y nDCG en GOLD-250. No se dispone de datos de Harrier-OSS-27B en las metricas detalladas.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta entrenado y evaluado exclusivamente sobre texto biblico en castellano; no es un buscador general.
- Solo castellano: no se declara soporte para otros idiomas.
- No es generativo: no produce respuestas, solo recupera pasajes; no sirve para tareas de generacion, agentes ni tool calling.
- Riesgo de sesgo: el corpus y las consultas de entrenamiento pueden reflejar sesgos del texto biblico y del dataset propio; no se documentan analisis de sesgo.
- Alucinacion: al ser retrieval, el riesgo se traslada a falsos positivos en la recuperacion; no hay garantia de relevancia teologica.
- Cobertura: los pasajes se limitan a ventanas de 4 versiculos sobre las versiones BES y RV1909; consultas fuera de ese ambito pueden degradarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto muy reciente y de un unico autor, sin validacion externa independiente.
- Licencia MIT permite uso comercial, pero conviene verificar las licencias de las versiones biblicas subyacentes (BES y RV1909) para redistribucion.
- Los benchmarks son autoinformados por el autor; no se ha verificado su reproducibilidad de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superpapotas1/brujula-biblia-es
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Superpapotas1/brujula-biblia-es-dataset
- Demo web (WASM SIMD128): https://bible-brujula.vercel.app
- Plugin KOReader: https://github.com/Superpapotas/kindle-biblia
- Paper: no disponible
- Blog del autor: no disponible
