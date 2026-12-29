# Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo

## Resumen

Qwen3.5-9B-DOT-Cuckoo es una cuantizacion de 4 bits del modelo Qwen3.5-9B empaquetada en un unico contenedor esferico de formato propietario `.sph` (Cuckoo 4-8-6, 4,88 bpw) por el autor independiente Nondual-Observer (Igor M. Zhuk). El archivo de 5,61 GB integra pesos base esfericos de 4 bits, proyecciones criticas de 8 bits, embeddings y head de 6 bits, puertas recurrentes en FP32, 114 rotaciones exactas que preservan la norma y un modulo borrador de prediccion multi-token (MTP) de 15 tensores.

El modelo resuelve un problema concreto: reducir el checkpoint de 16 bits de Qwen3.5-9B al 29% de su tamano sin recalibracion externa ni fine-tuning, manteniendo una fidelidad logit muy alta respecto al BF16 (KLD 0,0166, 96,6% de acuerdo Top-1 en c4_beacon56) y habilitando una cache KV esferica de 4 bits de hasta 262.144 tokens. Requiere un runtime propio, Cuckoo Runtime v0.2.3, con soporte de CUDA, Metal y CPU, y su licencia es no comercial para investigacion.

Es relevante ahora porque demuestra un metodo de cuantizacion sin datos de calibracion aplicable a modelos hibridos con atencion DeltaNet y MTP, con ganancias medidas de velocidad frente a llama.cpp Q4_K_M (+16,4% en Tesla T4) y reduccion de memoria en contexto largo de 26,5 GB a 8,51 GB en Apple M1 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet y MTP (heredada de Qwen3.5-9B) |
| Parametros totales | 9B (modelo base Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (cache KV esferica de 4 bits) |
| Tipos de cuantizacion | Esquema Cuckoo 4-8-6: pesos base 4 bits, proyecciones criticas 8 bits, embeddings/head 6 bits, puertas recurrentes FP32; 4,88 bpw total |
| Idiomas soportados | en, ru, zh |
| Licencia | cuckoo-non-commercial-research-1.0 (no comercial, investigacion) |
| Formato de pesos | Contenedor propietario `.sph` (qwen35-9b-cuckoo-v2_1-sgne-s4.sph) + `tokenizer.json`; libreria `cuckoo-sph` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-9B, de tipo hibrido con Gated DeltaNet y un modulo de Multi-Token Prediction (MTP). Sobre esa base, Cuckoo aplica una cuantizacion de 4,88 bpw con distribucion por sensibilidad: pesos base esfericos en 4 bits, proyecciones criticas en 8 bits, embeddings y head en 6 bits, puertas recurrentes en FP32 y 114 rotaciones exactas que preservan la norma insertadas en las capas superiores. No se empleo corpus de calibracion externo ni fine-tuning: el proceso es "data-free".

El contenedor incluye un modulo borrador MTP de 15 tensores embebido para decodificacion especulativa, y el runtime Cuckoo v0.2.3 (ABI C11 v1.7, 213 simbolos exportados) implementa decodificacion con verificacion bit-exacta frente a FP32 estricto (128/128 coincidencias en M=1 B1, MTP K=1..K=3 y DeltaNet WY turbo de 4.195 tokens). Ademas, la cache KV esferica de 4 bits reduce los buffers de contexto largo de 8,59 GB a 3,09 GB (compresion 2,78x).

## Capacidades

- Generacion de texto conversacional y razonamiento hibrido, con modo de pensamiento (etiquetas think) segun la arquitectura Qwen3.5.
- Generacion de codigo en multiples lenguajes (evaluado en MultiPL-E) y resolucion de problemas matematicos (GSM8K).
- Contexto largo de hasta 262.144 tokens con cache KV comprimida en 4 bits.
- Tool calling y uso de agentes: supero 12/12 escenarios de tool-calling del agente Pi en Metal.
- Decodificacion especulativa mediante el modulo MTP embebido (K=1 a K=3).
- Multilingue limitado a ingles, ruso y chino.
- Ejecucion en CUDA (sin cuBLAS en la ruta caliente), Apple Metal y CPU (AVX-512 VNNI, ARM64 NEON).

## Casos de uso

- Atencion al cliente multi-turno: el contexto de 262.144 tokens permite mantener historiales extensos de conversacion y documentacion adjunta sin truncar, con una cache KV de 4 bits que reduce el coste de memoria en servidores modestos.
- Analisis de repositorios y refactorizacion de codigo: con 8K de ventana dedicada a generacion de codigo y 83,3% en 48 tareas MultiPL-E evaluadas con compilador en vivo, es adecuado para tareas de programacion de un solo archivo o modulo.
- Asistentes de agentes con function calling: los 12/12 escenarios superados del agente Pi indican que la cuantizacion no degrada la estabilidad de las llamadas a herramientas, lo que permite integrarlo en pipelines de orquestacion.
- Razonamiento matematico sobre enunciados largos: GSM8K-200 con tope de 32K evaluado en el release; util para tutorizacion o generacion de paso a paso con seguimiento de calculos.
- Despliegue en estaciones de trabajo Apple Silicon: en M1 Max alcanza 38,8-47,6 tok/s y 8,51 GB de memoria minima en contexto completo, viable para entornos de investigacion locales sin GPU dedicada.
- Investigacion en cuantizacion: sirve como referencia reproducible de cuantizacion data-free con fidelidad logit verificada (KLD 0,0166) para comparar metodos de compresion.
- Procesamiento de documentos largos en ingles, ruso o chino: summarizacion o extraccion sobre textos de decenas de miles de tokens gracias a la ventana de 262K.

## Benchmarks y rendimiento

| Benchmark | Cuckoo 4-8-6 | Qwen3.5-9B 16-bit | 4-bit estandar |
|---|---|---|---|
| KLD vs BF16 (c4_beacon56) | 0,0166 | referencia | no disponible |
| Acuerdo Top-1 | 96,6% | referencia | no disponible |
| Ratio de perplejidad | 1,010 | 1,000 | no disponible |
| Tareas combinadas 32K (530) | 88,9% (471/530) | no disponible | no disponible |
| Cutoffs totales 32K | 2,6% | 5,1% | 6,4% |
| MultiPL-E 8K (48 tareas) | 83,3% (40/48) | 77,1% | 60,4% |
| Cutoffs MultiPL-E | 0% | no disponible | 29,2% |

Rendimiento de inferencia medido en Cuckoo Runtime v0.2.3:

| Plataforma | Metrica | Valor |
|---|---|---|
| Tesla T4 (CUDA) | Decode M=1 | 33,31 tok/s (186,9 GB/s) |
| Tesla T4 | Decode MTP K=1 / K=2 | 52,09 / 53,38 tok/s |
| Tesla T4 | Prefill 475 tok / 4.195 tok WY | 699,9 / 717,2 tok/s |
| Tesla T4 | llama.cpp Q4_K_M (referencia) | 28,62 tok/s |
| Apple M1 Max (Metal) | Decode base / MTP K=1 | 38,8 / 41,1 tok/s |
| Apple M1 Max | Modo pensamiento / codigo | 46,7 / 47,6 tok/s |
| Apple M1 Max | Prefill 16K | 143,5 tok/s (3,01x vs FP32) |

## Requisitos de hardware

- VRAM minima en contexto completo (262K): 8,51 GB en Apple M1 Max con cache KV esferica de 4 bits; 14,2 GB con cache FP16 y 26,5 GB en 16 bits.
- Peso en disco: un unico archivo de 5,61 GB, frente a 17,5 GB del repositorio completo.
- GPU verificadas: NVIDIA Tesla T4 (CUDA 13.0); Apple M1 Max (Metal). No se han publicado datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para inferencia de contexto corto; el contexto de 262K exige mas memoria.
- Despliegue: requiere Cuckoo Runtime v0.2.3 (Linux/Windows/macOS segun build) con soporte CUDA, Metal, AVX-512 VNNI y ARM64 NEON. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al usar formato `.sph` propietario.
- Throughput y latencia: ver tabla de benchmarks; incluye decodificacion especulativa MTP y prefill a 699-717 tok/s en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-9B-DOT-Cuckoo | 9B (4,88 bpw) | 262.144 | 83,3% MultiPL-E 8K; 33,31 tok/s T4 | No comercial investigacion | `.sph` |
| Qwen/Qwen3.5-9B (16-bit) | 9B | no disponible en la info | 77,1% MultiPL-E 8K | Apache-2.0 | safetensors (inferido) |
| Qwen3.5-9B + llama.cpp Q4_K_M | 9B | no disponible | 28,62 tok/s T4 | segun base | GGUF |
| 4-bit estandar (referencia release) | 9B | no disponible | 60,4% MultiPL-E 8K, 29,2% cutoffs | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia cuckoo-non-commercial-research-1.0: prohibido uso comercial; no concede licencia de patentes para uso comercial (patentes pendientes RU 2026137954, 2026137952, 2026138012, 2026138010, 2026138007, 2026138397).
- Dependencia total de Cuckoo Runtime v0.2.3 y del formato `.sph`; no funciona en ecosistemas estandar como llama.cpp, vLLM u Ollama.
- Solo tres idiomas (en, ru, zh); sin soporte declarado de castellano.
- Riesgo de alucinacion inherente al modelo base y a la cuantizacion de 4 bits en dominios fuera de los evaluados.
- Divergencia frente a FP32 en M=1 auto1sl a partir del token 32 por orden de acumulacion FP16; los modos bit-exactos son los verificados con M=1 B1 y MTP.
- Perfil unico de generacion (temperatura 0,6, presence penalty 0,75) que puede no ser optimo para todas las tareas.
- Sin datos de benchmarks para contextos distintos de los publicados (32K, 8K MultiPL-E, GSM8K-200).
- Autor unico e independiente; soporte y mantenimiento sin garantia de proyecto corporativo.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del proyecto Cuckoo: https://github.com/Nondual-Observer/cuckoo-v1
- Cuckoo Runtime v0.2.3: https://github.com/Nondual-Observer/cuckoo-runtime/releases/tag/v0.2.3
- Articulo de release (EN): article/ARTICLE_EN.md (relativo al repositorio de Hugging Face)
- Articulo de release (RU): article/ARTICLE_RU.md
- README en ruso: README_RU.md (relativo al repositorio de Hugging Face)
- Teoria DOT Parte I: https://hexagonmath.org/2612.00140v1
- Teoria DOT Parte II: https://hexagonmath.org/2612.00141v1
- DOI Zenodo: https://doi.org/10.5281/zenodo.23481643
- Coleccion Cuckoo en Hugging Face: https://huggingface.co/collections/Nondual-Observer/dot-cuckoo-data-free-4-bit-models-6b1d06c171bfb89b06c3bdc4
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
