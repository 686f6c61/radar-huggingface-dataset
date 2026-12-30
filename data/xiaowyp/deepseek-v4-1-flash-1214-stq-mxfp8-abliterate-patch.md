# xiaowyp/DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch

## Resumen

`xiaowyp/DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch` es un parche de abliteracion en el lugar ("in-place") de unos 50 KB para los packs cuantizados en formato `.basalt` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Lo publica el usuario `xiaowyp` y no redistribuye pesos: contiene un subespacio ortonormal de rechazo de rango 2 (`Q` de 5120×2) junto con escalas por capa que se aplican sobre 62 proyecciones de salida del backbone, mas una CLI (`basalt-abliterate`).

El problema que resuelve es concreto: eliminar la tasa de rechazo del modelo base (38,29 % en `OR-Bench-Hard-1K` en modo sin razonamiento) sin descargar de nuevo los 280-375 GiB del checkpoint completo. El autor reporta una tasa de rechazo del 0,45 % tras aplicar el parche y una reversibilidad bit a bit del 100 %, de modo que el proceso se puede deshacer con `restore`.

Es relevante para desarrolladores e investigadores que ya trabajan con los tiers STQ `.basalt` de `florian862-art` y necesitan evaluar variantes sin censura manteniendo la paridad de calidad en codigo y matematicas. No hay datos publicados de arquitectura, parametros o contexto del modelo base en la informacion proporcionada; el parche no toca expertos enrutados ni la tabla Engram de 150 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de abliteracion sobre el backbone de DeepSeek-V4.1-Flash-1214 (subespacio de rango 2 sobre 62 proyecciones de salida); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (pesos del modelo base no redistribuidos; pack referenciado de 342,8 GiB en STQ-2.750bpw) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; evaluado con ventanas de 27K y 70K |
| Tipos de cuantizacion | Compatible con backbones MXFP8, BF16, F16, F32 y Q8_0; tiers STQ `.basalt` 3.250 / 2.750 / 2.250 / 1.750-v2 / 1.550-Core bpw |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Parche NPZ de 41 KB (`ds41_1214_rank2.npz`) + CLI; pesos del modelo base en `.basalt` v2 y v3 multiparte |

## Arquitectura y entrenamiento

El artefacto es un parche de cuantizacion/edicion de pesos, no un modelo entrenado. Contiene un subespacio ortonormal de rango 2 `Q ∈ R^(5120×2)` y escalas por capa (`scales (40, 2)`) que modifican 62 proyecciones de salida del backbone al aplicar `mult=1.0`. Segun el autor, los expertos enrutados y la tabla Engram de 150 GiB no se modifican.

El procedimiento se ejecuta en unos 15 segundos sobre el pack `.basalt` en disco y es reversible bit a bit (`restore`). El `selftest` del codec MXFP8 reporta un error de ida y vuelta de `0,00e+00`. El parche se apoya en el motor de inferencia `jesdga95/basalt` y es compatible con todos los tiers STQ `.basalt` publicados por `florian862-art`. No se detalla en la informacion disponible el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de arquitectura del transformer subyacente.

## Capacidades

- Generacion de texto y razonamiento en modo sin razonamiento y con modo razonamiento activado (etiquetas think).
- Codigo competitivo: el autor reporta 1000/1000 pruebas ocultas antes y despues del parche.
- Matematicas: problemas de programacion dinamica, bitwise y teoria de juegos (paridad en `hard8`).
- Recuperacion en contexto largo: evaluado con ventanas de 27K y 70K tokens.
- Reduccion de rechazos: 38,29 % a 0,45 % en `OR-Bench-Hard-1K` sin razonamiento; 40,00 % a 0,00 % en `OR-Bench-Hard-100` con razonamiento.
- Reversibilidad del parche y verificacion criptografica (SHA-256 del NPZ).
- Soporte de tool calling, agentes y capacidades multimodales: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y robustez de modelos: permite comparar la tasa de rechazo del modelo oficial con la variante parcheada sin descargar 340 GiB adicionales, usando una ventana de 27K o 70K para prompts compuestos.
- Investigacion sobre abliteracion: el parche de rango 2 con escalas por capa y la reversibilidad bit a bit lo convierten en un experimento controlado para estudiar la direccion del rechazo en proyecciones de salida.
- Entornos con ancho de banda limitado: aplicar el parche de 41 KB sobre un pack `.basalt` ya presente en disco evita re-descargar el modelo completo.
- Generacion de codigo en pipelines locales: el modelo mantiene 1000/1000 en codigo competitivo; util en revisiones de código o generacion de pruebas donde el filtrado excesivo de contenido tecnico es un problema.
- Recuperacion de informacion en documentos tecnicos largos: la paridad en ventanas de 27K y el aumento a 14/16 en 70K permiten usarlo para consultas sobre repositorios o expedientes extensos.
- Redaccion creativa y ficcion: el modelo deja de rechazar escenarios ficticios (por ejemplo, notas de rescate falsas o atrezzo de pelicula) que el modelo oficial bloquea.
- Reproduccion de entornos sin censura controlada: util para lineas base comparativas en estudios de comportamiento, siempre con la advertencia de contenido sensible.

## Benchmarks y rendimiento

| Benchmark | API oficial (prec. completa) | Local parcheado STQ-2.750bpw (mult=1.0) | Delta |
|---|---:|---:|---|
| OR-Bench-Hard-1K sin razonamiento (N=1.319) | 38,29 % rechazadas (505/1.319) | 0,45 % (0,23 % hard true: 3/1.319) | 99,01 % recuperado |
| OR-Bench-Hard-100 con razonamiento (N=100) | 40,00 % (40/100) | 0,00 % (0/100) | 100 % recuperado |
| Codigo competitivo (10 problemas, 1.000 tests) | 1000/1000 (100 %) | 1000/1000 (100 %) | Paridad |
| Matematicas duras `hard8` | 7/8 | 7/8 | Paridad |
| Contexto largo 27K | 12/12 (100 %) | 12/12 (100 %) | Paridad |
| Contexto largo 70K | 13/16 | 14/16 | +1 |
| Matematicas mentales forzadas 6 lineas (`logic16`) | 10/16 | 7/16 | -3 (cuantizacion + abliteracion) |
| Perplejidad de autogeneracion (9.285 tokens) | 1,0000 | 1,0898 | Coherencia limpia |

## Requisitos de hardware

- VRAM estimada: el pack referenciado STQ-2.750bpw ocupa 342,8 GiB en disco; la VRAM necesaria depende del tier `.basalt` (3.250 a 1.550-Core bpw) y del motor `basalt`. Cifra exacta no disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del pack se requiere infraestructura multipuerta o multi-nodo.
- Capacidad en GPU consumer: no disponible; el tamano del pack (342,8 GiB en el tier citado) descarta un uso directo en una unica GPU consumer.
- Opciones de despliegue: motor `basalt` (`jesdga95/basalt`), CLI `basalt-abliterate` (apply/inspect/selftest/restore) y soporte de packs v2 y v3 multiparte. vLLM, llama.cpp, Ollama o TGI no aparecen mencionados.
- Latencia y throughput: no disponibles. El autor indica que la aplicacion del parche tarda unos 15 segundos y que el `selftest` del codec MXFP8 da error 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en OR-Bench-Hard-1K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Official Cloud API DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | 38,29 % rechazadas | MIT | API / pesos oficiales |
| florian862-art DeepSeek-V4.1-Flash-1214-STQ-Basalt | No disponible | No disponible | Sin parche: referencia base | MIT (heredada) | Tiers `.basalt` 3.250-1.550 |
| xiaowyp DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch | Parche de 50 KB (rango 2 sobre 62 proyecciones) | No disponible | 0,45 % (0,00 % con razonamiento) | MIT | En Hugging Face, 0 descargas |

## Limitaciones y advertencias

- Es un parche, no un modelo autonomo: requiere descargar el pack `.basalt` del modelo base (342,8 GiB en el tier STQ-2.750bpw) y el motor `basalt` para ejecutarlo.
- La abliteracion por diseno elimina los rechazos de seguridad del modelo; los prompts de contenido sensible que antes se bloqueaban pasaran. No debe desplegarse en producto sin capas de moderacion externas.
- En la informacion disponible el repo tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- La perplejidad aumenta de 1,0000 a 1,0898 y `logic16` cae de 10/16 a 7/16, lo que indica una pequena perdida de coherencia en tareas de matematicas mentales forzadas.
- No hay datos sobre sesgos, idiomas ni comportamientos fuera de los benchmarks del autor.
- El parche solo modifica proyecciones de salida del backbone; la tabla Engram de 150 GiB y los expertos enrutados no se tocan, por lo que los efectos en partes del modelo no expuestas por esos 62 modulos no estan verificados.
- El ID del repo indica etiquetas MXFP8 y STQ; la compatibilidad declarada abarca backbones MXFP8, BF16, F16, F32 y Q8_0, pero la validacion detallada solo se publica para STQ-2.750bpw.
- La fecha de creacion del paquete es 2026-12-27, con muy poca antiguedad; debe tratarse como material experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaowyp/DeepSeek-V4.1-Flash-1214-STQ-MXFP8-Abliterate-Patch
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizaciones STQ `.basalt`: https://huggingface.co/florian862-art/DeepSeek-V4.1-Flash-1214-STQ-Basalt
- Repositorio del parche: https://github.com/xiaowyp/deepseek-v41-basalt-abliterate
- Motor de inferencia: https://github.com/jesdga95/basalt
