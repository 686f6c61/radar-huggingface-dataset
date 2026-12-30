# RogueWeights/Noema-Riemann-27B-GeoQ4Mix

## Resumen
Noema-Riemann-27B-GeoQ4Mix es un modelo de generacion de texto en formato MLX para Apple Silicon, construido por RogueWeights mediante la fusion de un modelo especializado en demostracion de teoremas en Lean 4 (WaltonFuture/Qwen3.8-27B-Riemann-8K) dentro de sabicap/sabi-noema-1.5, cuyo tronco deriva de Qwen/Qwen3.8-27B. La fusion se realiza con una proyeccion ortogonal sin conflictos y con conciencia de signo en precision FP64 (conflict_free(k=64)), conservando el 99,991 % de la energia de rango completo del donante en 496 matrices lineales.

El resultado es un checkpoint cuantizado de forma mixta en 4 bits (esquema denominado GeoQ4Mix y Triple-Gauge) de 18,36 GB, con la arquitectura LoopRes R=2 que amplifica el tronco hasta 96 capas efectivas, y con una cabeza MTP de 303 MB transplantada sin reentrenamiento para decodificacion especulativa. Su relevancia actual radica en que demuestra que es posible comprimir un modelo de 27B de categoria matematico-formal en un peso compatible con estaciones de trabajo Mac de 64 GB, sirviendo como motor local de arquitectura de investigacion, auditoria adversarial de pruebas falsas y critica multi-eje.

El autor lo posiciona frente a su hermano Clean-5-27B-GeoQ4Mix: este modelo destaca en investigacion arquitectonica y auditoria, con 38/51 (74,5 %) en una bateria de tres suites y 17/21 en finales ciegas de nivel doctoral, mientras que Clean-5 rinde mejor en demostracion formal pura (12/20 pass@1 en Lean 4 y Mathlib) y en perplejidad de ingles neutro (11,201).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.8 con LoopRes R=2 (96 capas efectivas sobre L16..48) y cabeza MTP acoplada |
| Parametros totales | No disponible (etiqueta 27B en el identificador, no verificada por el autor) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion mixta en 4 bits (GeoQ4Mix), con cuantizacion de la cabeza MTP en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en base del bloqueo Hadamard H128 (BlockH128) y formato MLX |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B (tronco de 64 capas) al que se le superpone LoopRes R=2, un mecanismo que introduce dos bucles de adicion de estado sobre las capas L16 a L48 y elevando el computo efectivo a 96 capas. Sobre esa base se fusiona el donante especializado en Lean 4 WaltonFuture/Qwen3.8-27B-Riemann-8K mediante una proyeccion ortogonal sin conflictos con conciencia de signo en FP64, que actua sobre el espacio de Hadamard por bloques de 128 dimensiones (BlockH128). Los pesos quedan almacenados en la base Triple-Gauge que impone ese espacio rotado.

Ademas del tronco, se acopla una cabeza MTP de 303 MB absorbida del propio Qwen3.8-27B sin reentrenamiento, que actua como borrador especulativo de manera opcional (K=2 o K=3). El autor no publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO o entrenamiento preferencial; el modelo se distribuye como fusion de checkpoints ya preentrenados, no como un ajuste propio declarado. La unica evaluacion publicada consistente en NLL de SFT (0,3336 en R=2 frente a 0,3471 en R=1) y PPL en ingles neutro (11,692 frente a 12,028) se ha obtenido por comparacion entre variantes del propio autor.

## Capacidades
- Generacion de texto y razonamiento conversacional en modo multi-turno.
- Razonamiento con etiquetas think y presupuesto configurable (think_budget de 384, 900 o 1000 tokens) mediante un runner que controla el cierre de la etiqueta.
- Demostracion de teoremas en Lean 4 y Mathlib, con reparacion guiada por diagnosticos del compilador cuando se escala la temperatura.
- Razonamiento matematico avanzado, en particular en algebra, teoria de numeros y formalizacion.
- Capacidad de critica adversarial y deteccion de pruebas falsas, segun indica el autor.
- Generacion de codigo y de articulos tecnicos de investigacion sobre arquitecturas de redes.
- Decodificacion especulativa con cabeza MTP acoplada (K=2/3) o con borrador externo de 0,8B Q8.
- Soporte de servidor HTTP compatible con OpenAI en el runner loom para integracion local.
- Tool calling y function calling: no disponible.

## Casos de uso
- Auditoria adversarial de demostraciones matematicas: el autor lo emplea para revisar pruebas candidatas a prueba formal y detectar pasos logicos invalidos, aprovechando el ajuste especifico del donante en Lean 4 y el modo think con presupuesto.
- Demostracion formal en Lean 4 y Mathlib: con temperatura 0 y presupuesto think de 384 a 768 tokens, el modelo produce taticas completas que pueden integrarse en un pipeline de validacion con Lean compiler como oraculo de rechazo.
- Reparacion iterativa de pruebas rechazadas: al ascender la temperatura de 0 a 0,30 y luego 0,45 junto con los diagnosticos del compilador, el modelo corrige el codigo de prueba en rondas sucesivas.
- Analisis arquitectonico y redaccion tecnica de investigacion: su perfil de critica multi-eje encaja en la generacion de informes tecnicos sobre arquitecturas como SwiGLU, RMSNorm o atencion cuantizada, donde el autor lo usa a diario.
- Servidor local de chat e investigacion en Mac Studio de 64 GB: el driver loom expone un endpoint compatible con OpenAI con 27-34 tok/s, adecuado para equipos que no disponen de GPU NVIDIA.
- Aceleracion de generacion larga con MTP acoplado: el borrador de 303 MB reduce el coste por token en prosa sin modo think, con un +28,2 % de velocidad frente al borrador de 0,8B de NVIDIA.
- Analisis matematico asistido en un entorno local privado: al no requerir conexion a la nube ni GPU dedicada, es util para agrupaciones de investigacion que no pueden externalizar datos.

## Benchmarks y rendimiento
Los datos publicados provienen de las suites del autor, no de benchmarks de referencia publicos:

| Metrica | Resultado |
|---|---|
| Suite de tres pruebas (resumen) | 38/51 = 74,5 % |
| Finales doctorales a ciegas | 17/21 |
| Investigacion y desarrollo (bateria) | 10/12 |
| Trampas adversariales | 5/5 |
| Shootout | 7/10 |
| Shootout en entorno CUDA | 12/12 |
| NLL de SFT en R=2 (frente a R=1) | 0,3336 (frente a 0,3471) |
| PPL en ingles neutro en R=2 (frente a R=1) | 11,692 (frente a 12,028) |
| Lean 4 pass@1 | No disponible en este repo (12/20 en Clean-5) |

No se han publicado resultados en los benchmarks estandar (MMLU, HumanEval, GSM8K, MATH) en la informacion disponible.

## Requisitos de hardware
- Memoria: el autor reporta 19,5 GB de RAM en pico para Q&A con un Mac Studio de 64 GB, sin incluir el modo think.
- GPU recomendada: Apple Silicon con al menos 32 GB de memoria unificada; el autor lo ejecuta en Mac Studio de 64 GB.
- Cabe en GPU de consumo: si, en Mac con 32 GB o mas. En GPU dedicada NVIDIA no esta soportado de forma nativa porque el checkpoint esta en formato MLX, no en GGUF ni safetensors estandar.
- Opciones de despliegue: `rogueweights-loom` (driver chat, ask, serve con endpoint compatible con OpenAI), API de Python GeoDriverRuntime, servidor HTTP local. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Velocidad estimada: 27-34 tok/s en modo normal; 38,3 tok/s con borrador tipo draft en Lean 4 y 36-38 tok/s con el borrador 0,8B Q8 para modo think. Cabeza MTP de 303 MB con 0,00 GB de sobrecoste de memoria.
- Latencia adicional del borrador externo: +0,80 GB de RAM para el 0,8B Q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noema-Riemann-27B-GeoQ4Mix | 27B (no verificado) | No disponible | 38/51 suites propias; 17/21 finales ciegas | Apache 2.0 | MLX (Apple Silicon) |
| RogueWeights/Clean-5-27B-GeoQ4Mix | 27B (no verificado) | No disponible | 12/20 pass@1 en Lean 4; PPL 11,201 | No disponible | MLX |
| Qwen/Qwen3.8-27B | Etiqueta 27B | No disponible | No disponible | No disponible | Base de ambos modelos |
| WaltonFuture/Qwen3.8-27B-Riemann-8K | Etiqueta 27B | No disponible | Especialista Lean 4, sin datos publicos | No disponible | Base de la fusion |
| Qwen4-35B-A3B (stock 6 bits) | 35B (MoE, no verificado) | No disponible | 37/51 en las suites del autor segun su README | No disponible | No disponible |

## Limitaciones y advertencias
- El propio autor advierte que `mlx_lm.generate` sin el driver loom descarta el adaptador LoopRes R=2 y hace caer el modelo a 64 capas efectivas, con degradacion medible de calidad (NLL 0,3336 a 0,3471 y PPL 11,692 a 12,028).
- El checkpoint esta almacenado en la base Triple-Gauge BlockH128; cualquier componente que lea estados intermedios (bucles LoopRes y cabeza MTP) debe rotar correctamente la base o producira resultados incorrectos.
- La etiqueta "27B" no ha sido verificada por el autor segun la propia ficha; no se garantiza el numero real de parametros.
- No hay datos publicados sobre sesgos, idiomas soportados fuera del ingles neutro ni longitud de contexto efectiva.
- El modelo se ha evaluado en baterias propias del autor, no en benchmarks de referencia; los resultados no son directamente comparables con terceros.
- El riesgo de alucinacion en demostraciones formales es real: el propio autor recomienda reparacion con diagnosticos del compilador para pruebas que pasan ronda 0.
- El modo think puede descontrolarse si no se fija un `think_budget`; sin presupuesto, entrar en trazas de 2K tokens no es raro, segun la experiencia del autor.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse la atribucion a Qwen, WaltonFuture y sabicap, ademas de los terminos heredados de sus bases.
- Compatibilidad limitada a Apple Silicon; no hay pesos en GGUF, safetensors estandar ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- En el momento de redaccion, el repositorio presenta 0 descargas y 0 likes, por lo que no hay evidencia externa de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RogueWeights/Noema-Riemann-27B-GeoQ4Mix
- Repositorio del driver loom: https://github.com/rogueweights/loom
- Hermano Clean-5-27B-GeoQ4Mix: https://huggingface.co/RogueWeights/Clean-5-27B-GeoQ4Mix
- Donante Lean 4 (Riemann-8K): https://huggingface.co/WaltonFuture/Qwen3.8-27B-Riemann-8K
- Base Noema: https://huggingface.co/sabicap/sabi-noema-1.5
- Base de tronco: https://huggingface.co/Qwen/Qwen3.8-27B
