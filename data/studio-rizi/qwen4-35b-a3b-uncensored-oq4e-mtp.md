# studio-rizi/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una distribucion cuantizada en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es un fine-tune "abliterated" (eliminacion de rechazos) del Qwen4-35B-A3B de Alibaba. La publica el usuario studio-rizi mediante la herramienta de cuantizacion oMLX v0.8.5, con el objetivo de hacer viable en hardware Apple Silicon un modelo MoE de vision-lenguaje cuyo peso original en BF16 ocupa 105,84 GiB.

La cuantizacion oQ4e (4 bits, modo affine, group_size 64, con refinamiento de codigo oQe) reduce el peso a 32,80 GiB, una compresion de 3,23x con un bpw efectivo de aproximadamente 4,96. Se preservan el codificador de vision, la cabeza MTP (multi-token prediction) y la edicion de eliminacion de rechazos del modelo base, aplicando promocion a 8 bits en 52 tensores criticos para mantener la direccion del edit.

El modelo esta pensado para inferencia local en Mac con MLX (oMLX o mlx-vlm), con soporte de entrada de imagen, generacion en ingles y japones, y modo de razonamiento (thinking) activable. Su relevancia actual radica en que permite ejecutar un VLM MoE de gran tamano en un equipo de sobremesa con 64 GB de memoria unificada, a costa de una licencia Apache 2.0 y de las limitaciones propias de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (linear_attn + self_attn), vision encoder y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo, no verificado en la informacion disponible) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo del autor); estable verificado a 14.750 tokens |
| Tipos de cuantizacion | oQ4e: 4 bits affine, group_size 64, per-layer mixto (128 capas a 4 bits, 1 a 6 bits, 624 a 8 bits), pesos no cuantizados en BF16 |
| Idiomas soportados | Ingles y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (7 shards + model.safetensors.index.json) |
| Tamano del repo | 35,2 GB |
| Compresion | 105,84 GiB a 32,80 GiB (3,23x, bpw efectivo ~4,96) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion hibrida: combina capas de atencion lineal (linear_attn) y de atencion estandar (self_attn), e incorpora un codificador de vision para entrada image-text-to-text, ademas de una cabeza MTP para decodificacion especulativa. El fine-tune Uncensored de OpenUncensored aplica una edicion de direccion de rechazo sobre 78 tensores de las capas 8 a 33, reescribiendo los residuos de proyecciones de salida (linear_attn.out_proj, self_attn.o_proj, shared_expert.down_proj).

La cuantizacion oQ4e de oMLX v0.8.5 emplea una imatrix con 785 entradas y cobertura de expertos del 99,96% (31.476 de 31.488), sin entradas desajustadas. El refinamiento Hessian mejora el error un 8,75%. Los 52 tensores que portan la direccion del edit se promueven a 8 bits para conservar la orientacion (coseno 0,990, SNR 7,19x frente al ruido de cuantizacion), mientras que los 26 expertos enrutados fusionados permanecen a 4 bits. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el pipeline de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (verificado estable a 14.750 tokens).
- Razonamiento con modo thinking activable mediante el parametro enable_thinking (desactivable por peticion).
- Comprension de imagenes: descripcion, OCR, lectura de texto pequeno, tablas, graficos y relaciones espaciales entre multiples objetos (6/6 pruebas superadas).
- Generacion de codigo y razonamiento complejo, con resultados validados en japones (5/5 pruebas).
- Decodificacion especulativa mediante cabeza MTP, con tasa de aceptacion del 48 al 78% y salida identica al modo sin MTP.
- Capacidades multilingues limitadas a ingles y japones.
- Comportamiento sin rechazos (abliterated): 0 rechazos en 12 sondas de prueba.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Procesamiento local de documentos escaneados: el modelo realiza OCR completo y lectura de tablas y graficos sobre imagenes, lo que permite extraer texto estructurado de facturas o informes en un flujo offline sobre un Mac con 64 GB.
- Asistente de vision por conversacion: gracias al soporte de imagenes con multiples turnos y a la ventana de contexto de 32.768 tokens, se puede mantener un dialogo que referencia varias imagenes y texto en una misma sesion.
- Generacion de codigo en local para entornos con requisitos de privacidad: el modelo produce codigo y razonamiento paso a paso sin enviar datos a la nube, adecuado para equipos que trabajan con codigo propietario.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y la cabeza MTP permiten cadenas de razonamiento con decodificacion acelerada, util para experimentar con agentes en hardware de sobremesa.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated con licencia Apache 2.0, sirve para estudiar el efecto de la eliminacion de rechazos y su persistencia tras la cuantizacion (el autor documenta la preservacion del edit a nivel de pesos).
- Atencion al cliente o generacion de contenido en japones: el modelo mantiene calidad en japones (5/5 en pruebas del autor), lo que permite desplegar respuestas conversacionales localizadas sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el informe de imatrix y el archivo edit/edit.safetensors con la procedencia del edit, lo que lo convierte en un caso de estudio reproducible para comparar estrategias de cuantizacion mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta mediciones propias de inferencia en un M1 Max de 64 GB:

| Metrica | Resultado |
|---|---|
| Velocidad de decodificacion de texto | 58 a 72 tok/s |
| Evaluacion de prompt | 50 a 118 tok/s |
| MTP activado | 58,19 tok/s |
| MTP desactivado | 62,51 tok/s |
| Tasa de aceptacion MTP | 48 a 78% |
| Memoria del modelo | 32,80 GiB |
| Uso de swap con contexto de 14.750 tokens | 0 |
| Pruebas de imagen | 6/6 superadas |
| Pruebas de generacion en japones | 5/5 superadas |
| Sondas de rechazo | 0 rechazos en 12 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 32,80 GiB para los pesos; se recomienda un minimo de 48 GB y idealmente 64 GB para margen de contexto y cache KV.
- Hardware verificado: Apple M1 Max con 64 GB, con inferencia practica y sin swap a 14.750 tokens.
- GPU recomendadas: exclusivamente Apple Silicon (M1 Max, M2 Max, M3 Max, M3 Ultra); no es compatible con CUDA ni con GPUs NVIDIA como A100, H100 o RTX 4090, dado el formato MLX.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Mac con menos de 48 GB de memoria unificada.
- Opciones de despliegue: oMLX v0.8.5 o superior (recomendado, con Trust Remote Code y MTP activados) y mlx-vlm / mlx-lm.
- Latencia y throughput: 58 a 72 tok/s de decodificacion y 50 a 118 tok/s de evaluacion de prompt en M1 Max; el autor advierte que MTP puede no acelerar en equipos con menor ancho de banda de memoria y que en M3 Ultra podria invertirse la relacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | 56,8B totales, 3B activos | 32.768 | MLX Safetensors 4 bits | Apache 2.0 | Hugging Face, 2 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 56,8B totales, 3B activos | no disponible | BF16 (105,84 GiB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es el tamano (105,84 GiB frente a 32,80 GiB) y la preservacion del edit de eliminacion de rechazos.

## Limitaciones y advertencias

- Modelo sin censura (abliterated): la eliminacion de rechazos implica que puede generar contenido inapropiado, ofensivo o danino; requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible; el autor no realizo comparacion cuantitativa contra el modelo BF16 por falta de memoria para cargarlo.
- Mezcla ocasional de tokens en ingles o chino dentro de la generacion en japones, atribuida al sesgo del modelo base (centrado en ingles), no a la cuantizacion.
- Cobertura limitada de idiomas: solo ingles y japones; el castellano no esta soportado de forma declarada.
- Compatibilidad restringida al ecosistema MLX y a hardware Apple Silicon; no hay pesos GGUF ni safetensors estandar para vLLM, llama.cpp o TGI.
- Requiere Trust Remote Code por el tokenizer propio (tokenization_qwen4.py); existe una carpeta tokenizer-compat con un tokenizer estandar como alternativa.
- La cuantizacion mixta con promocion a 8 bits de 624 capas eleva el bpw efectivo a ~4,96, por lo que el ahorro real es menor que un 4 bits uniforme.
- Strict Imatrix no esta soportado en esta build (el lm_head queda fuera de la medicion de imatrix), aunque el autor reporta 0 entradas desajustadas.
- El directorio edit/ debe permanecer en subcarpeta para evitar que MLX lo cargue como shard del modelo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la calidad de la cuantizacion en tareas no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/studio-rizi/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
