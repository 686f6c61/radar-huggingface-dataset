# WaefreBeorn/WuBu-v0.01

## Resumen

WuBu v0.01 es un modelo base de lenguaje de escala muy reducida (657.284 parametros, aproximadamente 0,66 M) desarrollado por WaefreBeorn. Su interes no reside en su capacidad linguistica, sino en su enfoque de ingenieria: se entrena desde cero en C11 puro, sin dependencias de terceros, sobre CPU y con soporte de reanudacion de checkpoints a nivel de cluster.

La arquitectura combina un SSM (State Space Model) jerarquico definido sobre el producto anidado de bolas de Poincare del plano hiperbolico, con una elevacion tangente SO(d_h), un modulo de lectura radial conformal y un bloque FFN SwiGLU con Pre-RMSNorm. El tokenizador es byte-level UTF-8 con vocabulario de 256 simbolos y cero OOV, y el estado recurrente ocupa solo 2,0 KB en memoria con coste O(1) por paso.

Su relevancia actual es experimental: sirve como banco de pruebas reproducible para comparar geometrias de representacion hiperbolica frente a baselines euclideos con paridad exacta de parametros, y demuestra un flujo completo de preentrenamiento e inferencia sobre hardware domestico sin frameworks de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM Mobius sobre producto anidado de bolas de Poincare (16 x B_{c_l}^8 por capa, 4 capas) + elevacion tangente SO(d_h) + lectura radial conformal + SwiGLU FFN + Pre-RMSNorm |
| Parametros totales | 657.284 (~0,66 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo recurrente con estado O(1) de 2,0 KB; no se especifica ventana maxima) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | binario propio `wubu_v0.01.wubu` (formato atomico `WUBU0001` con checksum FNV-1a de 64 bits y estado AdamW completo m, v) |

## Arquitectura y entrenamiento

El modelo es un SSM de 4 capas cuyas transiciones se modelan como transformaciones de Mobius sobre un producto anidado de bolas de Poincare (16 bolas de dimension 8 por capa, con radios ajustables c_l). Sobre esa variedad se aplica una elevacion al espacio tangente mediante una accion de SO(d_h), seguida de un modulo de lectura radial conformal y un regularizador de interior que garantiza que los estados permanezcan estrictamente dentro de la bola: el autor reporta `max c*||h||^2 = 0,93498 < 1,0`. Cada capa incorpora un FFN SwiGLU con Pre-RMSNorm. La implementacion es C11 puro compilado con `-O3 -march=native` y sin dependencias externas, e incluye decodificacion especulativa y un REPL interactivo con adaptacion en vivo (los detalles de implementacion interna de ambos mecanismos no se documentan).

El entrenamiento se realizo sobre 4.915.200 tokens en 2.400 pasos, en 195,75 segundos (25.109,5 tok/s) sobre 4 nucleos Xeon con AVX2 y FMA. El corpus total consta de 3.951.681 bytes de textos de dominio publico ebo (TinyShakespeare, la Republica de Platon en Project Gutenberg, Alicia en el pais de las maravillas, Frankenstein) y archivos publicos de C11 y matematicas de los repositorios WuBuPreTrain y WuBuMath, con particion estratificada 95/5 y etiqueta de auditoria AUDIT_CLEAN. No se indica el uso de RLHF, DPO ni datos sinteticos.

## Capacidades

- Generacion de texto autoregresiva a nivel de byte con vocabulario cerrado de 256 entradas, lo que elimina los tokens desconocidos (zero OOV).
- Modelado de secuencias mediante estado recurrente discreto de 2,0 KB con coste O(1) por token, apto para inferencia en streaming sin almacenar un historial de contexto.
- Reanudacion exacta de entrenamiento a nivel de checkpoint, con estado AdamW (m, v) persistido y checksum de integridad.
- Streaming de datos Parquet desde Hugging Face para continuar el preentrenamiento sin descarga completa del dataset.
- Adaptacion en vivo en modo REPL (`--live --adapt-steps N`), no equivalente a un ajuste fino convencional pero util para experimentar con la superficie de pesos.
- No soporta tool calling, function calling, agentes, vision, audio, ni modo de razonamiento explicito (no hay etiquetas think).
- Capacidades multilingues no disponibles: solo ingles.

## Casos de uso

- Banco de pruebas de geometrias hiperbolicas: comparar el SSM de Mobius sobre bolas de Poincare con un baseline euclideo de 657.284 parametros en tareas de modelado de lenguaje a nivel de byte, con igualdad exacta de presupuesto parametrico.
- Investigacion sobre regularizacion de estados: reproducir la condicion de cierre de bola (`max c*||h||^2 < 1`) en linea y analizar su efecto en la estabilidad del entrenamiento recurrente.
- Entrenamiento reproducible en CPU: escenarios academicos o de docencia donde no hay GPU disponible y se necesita un pipeline completo de preentrenamiento en menos de 4 minutos.
- Prototipado de writing tools y benchmarks de perplexidad a nivel de byte sobre textos de dominio publico (Shakespeare, Platon), como referencia de BPC.
- Validacion de pipelines de streaming Parquet a gran escala: usar el modelo como consumidor de prueba de checkpoints reanudables mientras se alimentan datos de FineWeb-Edu en formato parquet.
- Estudio de formatos de checkpoint: auditar el formato binario WUBU0001 con FNV-1a de 64 bits frente a safetensors o GGUF en condiciones de recuperacion de errores.
- Experimentos de inferencia con estado constante: medir el coste de memoria y la latencia por token con el estado fijo de 2,0 KB como alternativa a la ventana de atencion.

## Benchmarks y rendimiento

Los datos disponibles son de Bits Per Character (BPC) y perplexidad sobre splits de validacion, con paridad exacta de 657.284 parametros frente a un baseline euclideo:

| Split de validacion | WuBu v0.01 (Nested Poincare Mobius SSM) | Baseline euclideo emparejado | Diferencia |
|---|---:|---:|---:|
| Overall (32.768 tokens) | 1,9478 BPC (PPL 3,86) | 1,9865 BPC (PPL 3,96) | -0,0387 BPC |
| Shakespeare (16.384 tokens) | 2,2733 BPC (PPL 4,83) | 2,3167 BPC (PPL 4,98) | -0,0434 BPC |
| Republica de Platon (16.384 tokens) | 1,8009 BPC (PPL 3,48) | 1,8330 BPC (PPL 3,56) | -0,0321 BPC |
| Literatura clasica (16.384 tokens) | 1,9566 BPC (PPL 3,88) | 1,9707 BPC (PPL 3,92) | -0,0141 BPC |
| C11 y WuBu Math (16.384 tokens) | 1,7047 BPC (PPL 3,26) | 1,7322 BPC (PPL 3,32) | -0,0275 BPC |

No se han publicado resultados sobre MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La latencia reportada es de 10.102 tok/s en un solo nucleo CPU con AVX2 y FMA, y 25.109,5 tok/s de entrenamiento en 4 nucleos Xeon.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica. El checkpoint completo pesa 7.887.504 bytes (~7,9 MB) y el estado recurrente ocupa 2,0 KB; la inferencia cabe en memoria RAM convencional.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. No hay soporte declarado para CUDA.
- Compatibilidad con GPU de consumo: se ejecuta sin GPU en cualquier CPU x86-64 reciente con AVX2 y FMA. En procesadores mas antiguos, la latencia aumentara y podria requerir recompilacion con un conjunto de instrucciones distinto.
- Opciones de despliegue: binario propio `wubu_v001_fast` compilado con `make v001-fast`, con modos `--load`, `--live`, `--adapt-steps`, `--resume`, `--stream-stdin` y `--save`. No hay integracion con vLLM, llama.cpp, Ollama ni TGI; no se publican pesos en safetensors ni GGUF.
- Latencia y throughput: ~10.102 tok/s en un nucleo CPU (AVX2+FMA); ~25.109,5 tok/s de entrenamiento en 4 nucleos Xeon AVX2+FMA.
- Streaming de datos: consumo via `scripts/stream_parquet.py` con buffer en anillo configurable (`--ring-kb 256`).

## Comparativa con modelos similares

No hay modelos publicos comparables en la misma categoria (SSM hiperbolico de ~0,66 M de parametros en C11 puro) dentro de la informacion proporcionada. Las referencias que si se documentan son el baseline euclideo con paridad exacta de parametros descrito en la seccion anterior y los modelos de lenguaje de byte-level mas usuales, cuyos datos no aparecen en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WuBu v0.01 | 657.284 | no disponible | 1,9478 BPC (overall, 32.768 tokens) | MIT | Hugging Face y GitHub |
| Baseline euclideo emparejado | 657.284 | no disponible | 1,9865 BPC (overall, 32.768 tokens) | no disponible | no disponible |
| Otros SSM hiperbolicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala minima: con 657.284 parametros el modelo apenas produce texto coherente a nivel de fragmento. El propio autor lo presenta como un "base model" de primera version experimental.
- Sesgos conocidos: el corpus es reducido y de dominio publico (literatura clasica y codigo C11), por lo que el modelo puede reproducir vocabulario y estructuras de esos textos y carece de cobertura de otros dominios y registros.
- Riesgo de alucinacion: alto en cualquier uso generativo; no hay datos de evaluacion de fidelidad factual.
- Limitaciones de idioma: solo ingles y solo a nivel de byte; no hay garantia de cobertura de caracteres fuera de UTF-8 en ingles.
- Longitud de contexto no documentada: la arquitectura recurrente plantea un uso a nivel de token con estado fijo, pero no se especifica la ventana efectiva en tokens ni el desvanecimiento de informacion.
- Restricciones de licencia: MIT permite uso comercial y modificacion con atribucion; no es un problema en ese sentido. Sin embargo, el modelo no esta pensado para producción: su valor es experimental.
- Advertencia de despliegue: el formato de pesos es propietario (`WUBU0001`) y el runtime es un binario C11 propio, lo que limita la interoperabilidad con herramientas de la industria y con cuantizacion estandar.
- Advertencia de reproducibilidad: no se publican hiperparametros completos de entrenamiento ni versiones de compilador en la model card; el dato `-march=native` implica que los binarios no son portables entre microarquitecturas.
- Fecha de publicacion: la model card esta creada el 25 de diciembre de 2026 y el modelo se actualizo en esa misma fecha; su ecosistema de soporte es practicamente inexistente por ahora.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/WaefreBeorn/WuBu-v0.01
- Codigo de entrenamiento y runtime: https://github.com/waefrebeorn/WuBuPreTrain
- Datos de referencia citados en la model card: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu (configuracion `sample-10BT`, para continuar preentrenamiento en streaming)
- No se proporcionan enlaces a papers, blogs, demos ni fichas de modelos comparables en la informacion disponible.
