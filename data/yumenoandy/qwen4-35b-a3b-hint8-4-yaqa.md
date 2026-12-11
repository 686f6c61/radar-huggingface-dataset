# yumenoandy/Qwen4-35B-A3B-HINT8-4-YAQA

## Resumen

Qwen4-35B-A3B-HINT8-4-YAQA es una cuantizacion calibrada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. La version publicada por el usuario yumenoandy aplica un esquema de cuantizacion hibrido bautizado como HINT8/HINT4 con calibracion YAQA v3 (Yet Another Quantization Approach) sobre 524.288 tokens, pensado especificamente para inferencia en Apple Silicon mediante la libreria qwen4-mlx. El objetivo es reducir el peso del modelo (63,8 GB en el repositorio) manteniendo una divergencia KL baja frente a la referencia BF16, algo critico en modelos MoE donde los expertos enrutados son especialmente sensibles a la cuantizacion agresiva.

El modelo conserva el tronco denso en 8 bits (HINT8) junto con la torre de vision, la tabla de n-gramas PLE y la cabeza MTP nativa, mientras que los 40 niveles de expertos MoE enrutados (256 expertos por nivel) se cuantizan a 4,375 bits por peso mediante bloques Walsh-Hadamard de 256 puntos con micro-escalas int4 de 16 elementos. El resultado es un modelo de aproximadamente 41.860 millones de parametros totales (con unos 3.000 millones activos por token, segun la nomenclatura A3B del modelo base) que cabe en configuraciones de memoria unificada de gama alta de Apple.

La relevancia de esta ficha radica en que documenta una de las primeras cuantizaciones publicas de la familia Qwen4 en formato MLX, con decodificacion especulativa MTP integrada y resultados de rendimiento medidos en un Apple M5 Ultra. Es un caso practico de como la calibracion consciente de la estructura MoE puede superar a las cuantizaciones afines de 4 bits en divergencia KL, a costa de un proceso de calibracion mas caro computacionalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tronco denso, torre de vision, tabla PLE y cabeza MTP nativa |
| Parametros totales | 41.861.883.539 |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B del modelo base; dato exacto no disponible) |
| Longitud de contexto | hasta 256K tokens (verificado en pruebas de prefill y NIAH) |
| Tipos de cuantizacion | HINT8 (tronco, vision, PLE, MTP) + I4-H256-G16 (expertos MoE, 4,375 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria qwen4-mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 40 niveles de expertos enrutados, cada uno con 256 expertos, y un tronco denso compartido. Incluye una cabeza de prediccion multi-token (MTP) nativa que permite decodificacion especulativa sin drafter externo, una torre de vision y una tabla de n-gramas PLE (probablemente un mecanismo de lookup de n-gramas para acelerar la generacion). Los detalles exactos de preentrenamiento, numero de tokens y composicion del dataset del modelo base no estan disponibles en la informacion proporcionada.

La innovacion principal de esta version es el esquema de cuantizacion. Los expertos MoE se cuantizan a I4-H256-G16: bloques de 256 puntos con rotacion Walsh-Hadamard, micro-escalas int4 de 16 elementos (m entre 1 y 16) y escala de bloque FP16. La calibracion YAQA v3 usa 524.288 tokens estratificados (67,2% general, 32,8% agente/codigo) y un solver LDLQ 2D-Kronecker en FP32 con shrinkage de correlacion alineado, busqueda dinamica de la rejilla (m, S) y cero pasadas de descenso por coordenadas para evitar sobreajuste en bocetos MoE dispersos. El autor justifica el uso de 524K tokens porque a 131K el decil frio de expertos (p10) caia por debajo del muro de rango de Marchenko-Pastur, haciendo que la factorizacion L_gu perjudicara; al cuadruplicar los tokens, p10 sube de 668 a 2.736 y la factorizacion completa pasa a mejorar la divergencia KL.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 256K tokens.
- Generacion de codigo, con soporte de decodificacion especulativa MTP que alcanza 156,8 tok/s en tareas de codigo.
- Razonamiento (reason) con 159,9 tok/s usando MTP K=2 nativo.
- Capacidades de vision heredadas de la torre de vision del modelo base (conservada en 8 bits).
- Recuperacion de informacion en contexto largo: 16/16 aciertos exactos en pruebas NIAH de passkey a 4K, 16K, 32K y 40K.
- Decodificacion especulativa nativa (MTP K=2) y compatible con drafter externo DFlash2 (RadixArk).
- Soporte de tool calling y agentes: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo incluye por su orientacion a agentes (dato no verificado en esta ficha).

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac de gama alta: el modelo logra 156,8 tok/s en generacion de codigo con MTP nativo y cabe en memoria unificada de un M5 Ultra, permitiendo autocompletado y refactorizacion sin conexion.
- Analisis de repositorios completos: con 256K tokens de contexto y 17,8K tok/s de prefill, se pueden procesar arboles de codigo extensos o documentacion tecnica completa en una sola pasada.
- Agentes autonomos multi-paso: la ventana de 256K y la cabeza MTP permiten mantener el estado de un agente largo con latencia baja (TTFT de 1,845 s a 32K).
- Recuperacion aumentada sobre corpus grandes: los 16/16 aciertos en NIAH a 40K validan su uso para busqueda semantica sobre documentos extensos o bases de conocimiento internas.
- Razonamiento matematico y analisis tecnico: 159,9 tok/s en tareas de razonamiento lo hacen viable para asistentes de investigacion en local.
- Procesamiento de documentos con vision: la torre de vision conservada en 8 bits permite extraer informacion de PDFs o imagenes escaneadas junto con texto.
- Prototipado de pipelines de IA en Apple Silicon: al ser formato MLX, se integra con el ecosistema mlx-lm y qwen4-mlx para experimentacion rapida sin GPU dedicada.

## Benchmarks y rendimiento

Resultados de calidad frente a la referencia BF16 Fast (divergencia KL forzada y libre, con bootstrap pareado de 2000 muestras):

| Modelo | Formato | 4-Dom KLD forzada (top-1) | Agent ALL KLD forzada | Agent ASST KLD forzada (top-1) | Agent ASST KLD libre |
|---|---|---:|---:|---:|---:|
| BF16 Fast | 16-bit referencia | 0,00000 (100%) | 0,00000 | 0,00000 (100%) | 0,00000 |
| HINT8 | 8-bit tronco + 8-bit expertos | 0,00214 (98,34%) | 0,00778 | 0,00263 (97,10%) | 0,02721 |
| oQ4e-mtp | Afin 4-bit RTN | 0,01708 | 0,04535 | 0,01941 (93,02%) | 0,05523 |
| HINT8-4 v1 | 65K YAQA legacy | 0,01352 (96,48%) | 0,04755 | 0,02021 (93,36%) | 0,05450 |
| HINT8-4 v2 | 131K YAQA legacy | 0,01281 (96,38%) | 0,03769 | 0,01508 (94,15%) | 0,04630 |
| HINT8-4 W1-H5 | 131K U_L=I + dyn(m,S) | 0,01074 (96,87%) | 0,03546 | 0,01337 (94,36%) | 0,04367 |
| HINT8-4-YAQA (este modelo) | 524K 2D L_gu + dyn(m,S) | 0,01097 (96,62%) | 0,03199 | 0,01306 (94,59%) | 0,04313 |

Rendimiento de prefill en Apple M5 Ultra (contextos de 1K a 256K, 256 tokens de decodificacion greedy):

| Contexto | oQ4e-mtp prefill (TTFT) | HINT8 prefill | HINT8-4-YAQA prefill (TTFT) | Mejora vs oQ4e-mtp |
|---|---:|---:|---:|---:|
| 1K | 9.343/s (0,110 s) | 8.320/s | 8.344/s (0,123 s) | -10,7% |
| 8K | 11.179/s (0,733 s) | 16.634/s | 16.883/s (0,485 s) | +51,0% |
| 32K | 11.190/s (2,929 s) | 17.724/s | 17.763/s (1,845 s) | +58,7% |
| 64K | 11.071/s (5,920 s) | 17.534/s | 17.499/s (3,745 s) | +58,1% |
| 128K | 10.785/s (12,154 s) | 16.965/s | 16.999/s (7,711 s) | +57,6% |
| 256K | 10.392/s (25,226 s) | 15.917/s | 15.990/s (16,394 s) | +53,9% |

Decodificacion con MTP nativo K=2: 156,8 tok/s (codigo, tau=2,27), 159,9 tok/s (razonamiento, tau=2,31), 129,3 tok/s (prosa, K=1). Con drafter externo DFlash2 Q8: 173,8 tok/s (codigo) y 193,7 tok/s (razonamiento).

## Requisitos de hardware

- Memoria: el repositorio ocupa 63,8 GB en safetensors; se recomienda al menos 64 GB de memoria unificada en Apple Silicon para cargar el modelo completo con overhead del runtime.
- GPU recomendada: Apple M5 Ultra (unica plataforma medida en los benchmarks). No hay datos de rendimiento en GPUs NVIDIA, AMD o Intel.
- Cabe en consumer GPU: no aplica en el sentido tradicional; esta disenado para Apple Silicon con memoria unificada. En un Mac con 64 GB o mas de memoria unificada es viable.
- Opciones de despliegue: qwen4-mlx (libreria nativa), con flags `--ple-backend mmap` y `--mtp-draft-tokens 2`. Compatible con drafter externo RadixArk/Qwen4-35B-A3B-Dflash2.
- Latencia y throughput: TTFT de 0,485 s a 8K, 1,845 s a 32K, 7,711 s a 128K y 16,394 s a 256K. Throughput de prefill entre 15.990 y 17.763 tok/s. Decodificacion entre 129 y 194 tok/s segun tarea y drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT8-4-YAQA (este) | 41,86B totales / ~3B activos | 256K | MLX safetensors | apache-2.0 | Hugging Face (0 descargas) |
| oQ4e-mtp (cuantizacion 4-bit afin del mismo base) | 41,86B totales / ~3B activos | 256K | MLX | apache-2.0 | Hugging Face |
| HINT8 (cuantizacion 8-bit del mismo base) | 41,86B totales / ~3B activos | 256K | MLX | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 41,86B totales / ~3B activos | 256K | safetensors BF16 | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon mediante qwen4-mlx; no es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion adicional.
- La cuantizacion a 4,375 bits introduce divergencia respecto a BF16: 0,01097 de KLD en 4-Dom y 0,03199 en Agent ALL, con top-1 de 96,62% y 94,59% respectivamente. No es equivalente al modelo original.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- Los benchmarks de rendimiento se midieron solo en un Apple M5 Ultra; el rendimiento en otros chips Apple (M1, M2, M3, M4) no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Idiomas soportados no especificados; se desconoce el rendimiento en castellano u otros idiomas distintos del ingles.
- La calibracion se realizo con 67,2% de datos generales y 32,8% de agente/codigo; dominios muy alejados de esa distribucion pueden degradarse mas.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El proceso de calibracion YAQA v3 es costoso y especifico; reproducirlo requiere infraestructura FP32 considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yumenoandy/Qwen4-35B-A3B-HINT8-4-YAQA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter externo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Libreria qwen4-mlx: no disponible
- Paper o blog de YAQA: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
