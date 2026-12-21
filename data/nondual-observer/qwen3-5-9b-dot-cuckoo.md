# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Cuckoo v1 (Qwen3.5-9B-DOT-Cuckoo) es una cuantizacion a 4 bits del modelo Qwen3.5-9B (8,95B parametros, contexto nativo de 262K tokens) desarrollada por Nondual-Observer (Igor M. Zhuk) mediante una tecnica propia de cuantizacion sin datos ("data-free") y edicion esferica de pesos. El resultado ocupa 4,45 GB (27 % del peso en 16 bits) y se distribuye en un contenedor propietario `.sph` con un runtime nativo propio (`cuckoo-sph`), con soporte para Apple Silicon, CUDA y CPU.

El modelo resuelve un problema concreto: el Qwen3.5-9B original en 16 bits requiere dos perfiles de decodificacion incompatibles (presencia de penalizacion 1,5 para matematicas e instrucciones, y 0 para codigo). Cuckoo v1 aplica 114 rotaciones exactas que preservan la norma en las capas 28-31 para estabilizar el cierre del razonamiento dentro de los propios pesos, permitiendo un unico perfil fijo (temperatura 0,6, presencia 0,75, top-p 0,95, top-k 20) valido para codigo, matematicas, ciencia e instrucciones hasta 260K de contexto.

Es relevante porque demuestra que una cuantizacion agresiva a 4 bits sin calibracion puede igualar o superar al modelo 16-bit en varios benchmarks, con un runtime nativo que alcanza 61 tok/s con MTP en un Apple M1 Max. La licencia es estrictamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.5-9B (Gated DeltaNet, MTP opcional) |
| Parametros totales | 8,95B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262K nativo (256K en tags; evaluado hasta 194K en LongBench v2) |
| Tipos de cuantizacion | 4-bit data-free (normas y puertas de memoria recurrente en FP32) |
| Idiomas soportados | en, ru, zh |
| Licencia | cuckoo-non-commercial-research-1.0 (no comercial, sin licencia de patentes) |
| Formato de pesos | `.sph` (contenedor propietario `cuckoo-sph`); 6,97 GB, 442 tensores, MTP embebido de 15 tensores |

## Arquitectura y entrenamiento

Cuckoo v1 no entrena desde cero: parte de Qwen/Qwen3.5-9B (Apache-2.0) y aplica una cuantizacion a 4 bits sin textos de calibracion ("data-free") combinada con edicion esferica de pesos ("spherical weight editing"). Las capas de normalizacion y las puertas de memoria recurrente se mantienen en FP32. Se preserva un acelerador opcional de Multi-Token Prediction (MTP) de 123 MB, y se aplican 114 rotaciones exactas que preservan la norma en las capas 28-31 (las capas 0-27 quedan intactas) para reparar el "cierre del razonamiento" sin reentrenamiento ni listas de palabras prohibidas.

El contenedor Wave 1 incluye un "pasaporte de ejecucion" D-15 con ventana de penalizacion ilimitada, guardas Pure-BF16 Stage-3D y QK-CS, y alcanza un 98,35 % de acuerdo Top-1 frente a BF16. La libreria `cuckoo-sph` proporciona un CLI (`cuckoo_llm`), una biblioteca C11 compartida, cabeceras congeladas y `python/cuckoo_engine.py` para macOS Apple Silicon, Linux CUDA y Linux CPU. No se especifica el numero de tokens de entrenamiento del modelo base ni la composicion del dataset (no disponible en la informacion proporcionada).

## Capacidades

- Generacion de texto en ingles, ruso y chino.
- Razonamiento multi-paso con cierre de traza de razonamiento estabilizado dentro de los pesos (etiquetas think en la model card).
- Codigo: MultiPL-E Code 8K con 79 % (supera al 16-bit en 77 %).
- Matematicas: GSM8K-200 97,0 %, AIME 2026 66,7 % (32K) y 86,7 % (80K).
- Instrucciones complejas: AllenAI IFBench 67,0 % (32K, 100 prompts pareados); 63 % estricto / 65 % laxo en la suite completa de 300.
- Contexto largo: 262K nativo, evaluado en LongBench v2 con 65,0 % (65/100) sobre documentos de 24K a 194K tokens.
- Aceleracion por Multi-Token Prediction (MTP) opcional: 61 tok/s en Apple M1 Max frente a 41 tok/s sin MTP.
- Perfil de decodificacion unico valido para codigo, matematicas, ciencia e instrucciones.
- Tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes: no disponible explicitamente.
- Vision y audio: no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo mantiene identificadores y sintaxis repetidos sin necesidad de un perfil de decodificacion distinto (presencia 0,75) y supera al 16-bit en MultiPL-E (79 % vs. 77 %), lo que lo hace adecuado para pipelines de autocompletado y generacion asistida en IDE.
- Razonamiento matematico de contexto largo: con 262K de ventana y AIME 2026 al 86,7 % a 80K, puede resolver problemas que requieren arrastrar enunciados y derivaciones extensas sin truncar.
- Analisis de documentos extensos: LongBench v2 al 65,0 % (frente al 55 % del 16-bit) sobre documentos reales de 24K a 194K tokens permite resumen, extraccion y QA sobre contratos, informes o papers.
- Despliegue en portatiles Apple Silicon: el contenedor de 6,97 GB y el runtime nativo con MTP (61 tok/s en M1 Max) permiten inferencia local interactiva sin GPU dedicada.
- Servicio de inferencia en Linux CUDA: con el paquete binario nativo y el CLI `cuckoo_llm`, se puede desplegar en servidores con GPU para atender peticiones con contexto muy largo a coste de memoria reducido (4,45 GB de pesos).
- Cumplimiento de instrucciones en entornos multilingues (en/ru/zh): IFBench al 67,0 % con un perfil fijo lo hace util para asistentes que deben seguir formatos estrictos en los tres idiomas soportados.
- Investigacion reproducible: los ficheros `.sph` archivados bit a bit y el DOI de Zenodo permiten reproducir resultados de cuantizacion sin datos de calibracion en estudios academicos.

## Benchmarks y rendimiento

| Benchmark | 16-bit (17 GB) | 4-bit | Cuckoo v1 (4,45 GB) |
|---|---|---|---|
| MultiPL-E Code, 8K | 77 % | 60 % | 79 % |
| GSM8K-200, 32K | 92,5 % | 97,0 % | 97,0 % |
| ARC-Challenge-200, 32K | 98,0 % | 96,5 % | 96,5 % |
| AIME 2026, 32K | 66,0 % | 63,3 % | 66,7 % |
| AllenAI IFBench, 32K | 64,0 % | 65,0 % | 67,0 % |
| Combinado 32K | 87,7 % | 88,9 % | 89,4 % |
| AIME 2026, 80K | 88,3 % | 70,0 % | 86,7 % |

Datos adicionales: IFBench completo (300 prompts) con 63 % estricto y 65 % laxo; LongBench v2 completo (100 documentos, 24K-194K tokens, tope 32K) con 65,0 % (65/100) frente al 55 % del 16-bit, con 3,0 % de cortes (1 % bucle, 2 % limite de tope) y 4,3K tokens de salida completados de media. Los conteos de muestra son: MultiPL-E 48 tareas a 8K, GSM8K-200 200 tareas, ARC-Challenge-200 200 tareas, AIME 2026 30 tareas, IFBench 100 prompts pareados y 530 combinados a 32K. Las trazas sin cerrar se puntuan como 0.

## Requisitos de hardware

- VRAM estimada: 4,45 GB de pesos en 4 bits (FP32 en normas y puertas de memoria); el contenedor `.sph` completo ocupa 6,97 GB con MTP embebido.
- GPU recomendadas: no se especifica una lista concreta; el runtime cubre macOS Apple Silicon, Linux CUDA y Linux CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 8 GB de VRAM; en Apple M1 Max alcanza 41 tok/s por flujo simple y 61 tok/s con MTP (hasta 570 tok/s con batch 6).
- Opciones de despliegue: runtime propietario `cuckoo-sph` (CLI `cuckoo_llm`, biblioteca C11 y `python/cuckoo_engine.py`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41 tok/s simple y 61 tok/s con MTP en Apple M1 Max (3,8x sobre 16-bit); hasta 570 tok/s con batch 6. No hay cifras para CUDA en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (16-bit) | 8,95B | 262K | 77 % MultiPL-E, 92,5 % GSM8K, 55 % LongBench v2 | Apache-2.0 | Hugging Face |
| Cuckoo v1 (4,45 GB) | 8,95B | 262K | 79 % MultiPL-E, 97,0 % GSM8K, 65,0 % LongBench v2 | No comercial (cuckoo-non-commercial-research-1.0) | Hugging Face + runtime propio |
| Cuantizacion 4-bit estandar | 8,95B | 262K | 60 % MultiPL-E, 97,0 % GSM8K, 70,0 % AIME 80K | segun base | segun runtime |

Frente al modelo base en 16 bits, Cuckoo v1 reduce el peso a un 27 % y mejora en MultiPL-E (+2 puntos), GSM8K (+4,5), AIME 32K (+0,7) y LongBench v2 (+10), aunque queda ligeramente por debajo en ARC-Challenge (-1,5) y AIME 80K (-1,6). Frente a una cuantizacion 4-bit convencional, la mejora es notable en codigo (+19 puntos) y en AIME 80K (+16,7), con un perfil de decodificacion unico que elimina la necesidad de cambiar parametros segun la tarea.

## Limitaciones y advertencias

- Licencia estrictamente no comercial (cuckoo-non-commercial-research-1.0); no se concede licencia de patentes para uso comercial y hay seis solicitudes de patente pendientes (FIPS, RU).
- El formato `.sph` y la libreria `cuckoo-sph` son propietarios; no hay integracion conocida con vLLM, llama.cpp, Ollama o TGI, lo que limita su adopcion en stacks estandar.
- Solo soporta en, ru y zh; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks publicados son de muestra reducida (30 tareas en AIME 2026, 48 en MultiPL-E).
- Las trazas de razonamiento sin cerrar se puntuan como 0, lo que penaliza respuestas truncadas por el tope de contexto o por bucles.
- El modelo base Qwen3.5-9B es Apache-2.0, pero la licencia derivada impone restricciones adicionales que pueden afectar a su redistribucion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La cuantizacion sin calibracion puede degradar tareas no evaluadas (por ejemplo, tool calling o agentes multi-paso, de los que no hay datos).

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub: https://github.com/Nondual-Observer/cuckoo-v1
- Notebook Colab T4: https://colab.research.google.com/github/Nondual-Observer/cuckoo-v1/blob/main/notebooks/Cuckoo_v1_Colab_T4.ipynb
- Paper 1 (EN): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_EN.md
- Paper 1 (RU): https://github.com/Nondual-Observer/cuckoo-v1/blob/main/article/ARTICLE_RU.md
- Teoria DOT (Parte I): https://hexagonmath.org/2612.00140v1
- Teoria DOT (Parte II): https://hexagonmath.org/2612.00141v1
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory
- DOI DOTheory: https://doi.org/10.5281/zenodo.23481643
- DOI Cuckoo v1: https://doi.org/10.5281/zenodo.24706353
- DOI SGNE-CC v1: https://doi.org/10.5281/zenodo.24235218
- DOI SGNE-CC v2: https://doi.org/10.5281/zenodo.24398165
- Coleccion Cuckoo: https://huggingface.co/collections/Nondual-Observer/dot-cuckoo-data-free-4-bit-models-6b1d06c171bfb89b06c3bdc4
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
