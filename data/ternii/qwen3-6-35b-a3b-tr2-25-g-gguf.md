# Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF

## Resumen

Qwen3.6-35B-A3B-TR2.25-G-GGUF es una cuantizacion ternaria extrema del modelo Qwen3.6-35B-A3B desarrollado por el equipo Qwen, publicada por el usuario Ternii bajo licencia Apache-2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.660.610.688 parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado para generacion de texto, razonamiento, codigo y matematicas. Esta version concreta aplica una tecnica propia denominada TR Quantisation, que traduce los pesos a una media de 2,25 trits por peso sin reentrenamiento, empaquetando todo en un unico archivo GGUF de 19 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de casi 35.000 millones de parametros en equipos Apple Silicon con tan solo 16 GB de memoria unificada, algo inviable con cuantizaciones convencionales de 4 o 8 bits. Para ello, el autor distribuye un fork parcheado de llama.cpp que introduce tipos de tensor propios (TQ9_128, TQ27_128, TQ81_128) inexistentes en el llama.cpp upstream, por lo que ni LM Studio ni Ollama pueden cargarlo tal cual.

El modelo es exclusivamente de texto (sin codificador de vision) y declara soporte unicamente para ingles. Incluye un cabezal opcional de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa, y ofrece una variante de mayor fidelidad (TR2.27-GK) con la mitad de deriva respecto al modelo original a cambio de 0,15 GB adicionales y una decodificacion ligeramente mas lenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | aproximadamente 3.000 millones (A3B) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | TR2.25 (media de 2,25 trits por peso); tipos de tensor TQ9_128, TQ27_128, TQ81_128; cabezal MTP opcional en Q8_0 |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo de 19 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer con arquitectura de mezcla de expertos: 34.660 millones de parametros totales de los que solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de la inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset del modelo base; los datasets listados en la ficha (nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k) corresponden a las evaluaciones y datos de referencia empleados en el proceso de cuantizacion y validacion, no necesariamente al preentrenamiento.

La innovacion principal de esta publicacion es la TR Quantisation: una traduccion de los pesos a una representacion ternaria de 2,25 trits por termino medio, aplicada sin reentrenamiento y con codigos y escalas identicos a los de la variante no-GGUF del mismo autor. El empaquetado incluye un cabezal MTP separado que sirve como modelo borrador para decodificacion especulativa, combinado con drafting por n-gramas. El runtime es un fork de llama.cpp sobre la base ff5a233 con soporte Metal (Apple Silicon) y, desde la revision r4, tambien CUDA (probado solo en DGX Spark GB10). Las revisiones r7 a r12 anaden optimizaciones de decodificacion en Metal, un bucle de decodificacion opcional y mejoras en la ruta de prompt para CUDA, manteniendo en la mayoria de casos salidas identicas o equivalentes.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y resolucion de problemas matematicos (evaluado sobre GSM8K y hendrycks_math).
- Generacion de codigo (evaluado sobre HumanEval+ y MBPP+, con datos de OpenCodeInstruct).
- Decodificacion especulativa mediante cabezal MTP opcional mas drafting por n-gramas.
- Ejecucion en Apple Silicon con Metal, incluyendo modo de cache de expertos en SSD para equipos de 16 GB.
- Soporte CUDA en DGX Spark (GB10) con rutas de prompt optimizadas.
- No dispone de capacidades de vision, audio ni tool calling documentadas en la informacion disponible.

## Casos de uso

- Asistente de codigo local en MacBook: con 16 GB de memoria unificada y el modo de cache de expertos en SSD, el modelo permite autocompletar y explicar codigo sin conexion, aprovechando sus aproximadamente 3.000 millones de parametros activos para mantener una latencia de decodificacion aceptable (unos 160 tokens/s en M5 Max con drafting).
- Razonamiento matematico en el portatil: los resultados en GSM8K (90,83) y la naturaleza MoE del modelo lo hacen adecuado para resolver problemas aritmeticos paso a paso en local, sin depender de APIs externas.
- Prototipado de agentes conversacionales en ingles: la ventana de contexto configurable (los ejemplos usan 4.096 tokens) permite mantener dialogos multi-turno con historial, adecuado para pruebas de concepto antes de migrar a infraestructura mayor.
- Inferencia en DGX Spark para experimentacion: con CUDA y las rutas de prompt optimizadas de r12 (hasta 3.699 tokens/s en pp2048), sirve para validar pipelines de evaluacion sobre HumanEval+, MBPP+ y GSM8K en hardware de sobremesa.
- Despliegue educativo y de investigacion: al ser Apache-2.0 y ejecutable en hardware de consumo, es util para estudiar el efecto de la cuantizacion ternaria extrema en la calidad de un MoE, comparando con la variante TR2.27-GK de mayor fidelidad.
- Servidor local de un solo usuario: mediante `llama-server` con `--jinja` y `-np 1`, se puede exponer una API compatible con OpenAI en la red local para herramientas de desarrollo que requieran un modelo de chat privado.
- Evaluacion comparativa de tecnicas de cuantizacion: la publicacion incluye metricas de KLD, perplejidad y coincidencia de token top-1, lo que la convierte en un banco de pruebas para investigadores que estudien compresion de pesos.

## Benchmarks y rendimiento

| Benchmark | TR2.25-G | TR2.27-GK (mayor fidelidad) |
|---|---|---|
| GSM8K | 90,83 | nivel similar |
| HumanEval+ | 92,07 | nivel similar |
| MBPP+ | 91,01 | nivel similar |
| KLD medio | 0,176 | 0,087 |
| Coincidencia token top-1 | 80 % | 88 % |
| Perplejidad | 8,12 | 7,38 |

Datos de rendimiento del runtime aportados por el autor: en M5 Max, decodificacion de 159,7 a 166,1 tokens/s con drafting y bucle de decodificacion (r10 frente a r9); en DGX Spark con CUDA, decodificacion de 85,5 a 91,7 tokens/s (r7) y pp2048 de 2.169 a 3.699 tokens/s con `-ub 2048` (r12). En MacBook Air M5 de 16 GB, la mejora de decodificacion con r7 es de ×1,05. No se han publicado resultados de MMLU ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 19 GB de archivo; por debajo de 24 GB los expertos se cachean en SSD, desde 24 GB cabe completamente en memoria.
- Apple Silicon: macOS 13.3 o superior, binarios arm64 con Metal; probado en M5 Max y MacBook Air M5 de 16 GB.
- CUDA: probado unicamente en DGX Spark (GB10); requiere el fork parcheado, no funciona con llama.cpp upstream, LM Studio ni Ollama.
- GPU consumer: no hay datos de ejecucion en RTX 4090 u otras GPU consumer en la informacion disponible; el soporte CUDA se limita al hardware citado.
- Despliegue: exclusivamente mediante el fork llama.cpp-tr del autor (binarios en GitHub Releases, revisiones r6 a r12); se usa `llama-server` con `-fa on --jinja -np 1`.
- Latencia y throughput: aproximadamente 160 tokens/s en M5 Max con drafting y bucle; 91,7 tokens/s en DGX Spark; el instalador de una linea descarga binarios y modelo, verifica SHA-256 y arranca un chat local en el navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-TR2.25-G | 34,66 B (3 B activos) | no disponible | 2,25 trits (GGUF) | Apache-2.0 | Hugging Face, runtime parcheado |
| Qwen3.6-35B-A3B-TR2.27-GK | 34,66 B (3 B activos) | no disponible | 2,27 trits (GGUF) | Apache-2.0 | Hugging Face, runtime parcheado |
| Qwen3.6-35B-A3B (base) | 34,66 B (3 B activos) | no disponible | safetensors originales | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere un fork parcheado de llama.cpp: los tipos de tensor TQ9_128, TQ27_128 y TQ81_128 no existen en upstream, por lo que LM Studio, Ollama y compilaciones estandar no pueden cargar el modelo.
- Solo ingles: la model card declara unicamente el idioma ingles, sin soporte multilingue documentado.
- Modelo exclusivamente de texto: no incluye codificador de vision ni capacidades multimodales.
- Deriva respecto al original: KLD medio de 0,176 y perplejidad de 8,12, con solo un 80 % de coincidencia en el token top-1; la variante TR2.27-GK reduce la deriva a la mitad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la informacion disponible.
- En CUDA, la ruta de prompt con tensor cores cambia las salidas (se puede desactivar con `GGML_CUDA_TQ_MM=0`); el soporte CUDA esta probado solo en DGX Spark GB10.
- El modo de cache de expertos en SSD para equipos de 16 GB limita el tamano de micro-lote y no admite el bucle de decodificacion.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado; el autor no ofrece garantias de calidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante de mayor fidelidad: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.27-GK-GGUF
- Repositorio del runtime: https://github.com/ternii-ai/tritq-vllm/tree/main/runtime/llama.cpp
- Binarios r11: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r11
- Binarios r12: https://github.com/ternii-ai/tritq-vllm/releases/tag/llama.cpp-tr-b11721-r12
- Instalador para Mac: https://raw.githubusercontent.com/ternii-ai/tritq-vllm/main/mac/qwen36-35b.sh
