# Shokou1/Qwen3.5-4B-Twinkle-Think-Merged

## Resumen

Qwen3.5-4B-Twinkle-Think-Merged es un ajuste fino del modelo Qwen3.5-4B publicado por el desarrollador independiente Shokou1, distribuido como pesos completos en BF16 ya fusionados (sin dependencia de PEFT). El modelo incorpora la variante `RFT_Think_Raw` (Twinkle-Think-RFT), un ajuste por refuerzo sobre trazas cortas de razonamiento (77 trazas) orientado a reducir la longitud de las cadenas de pensamiento sin degradar la precision. Se presenta como modelo autonomo listo para cargar con `transformers` o `vLLM`, o para convertir a GGUF.

El modelo se enmarca en un trabajo de investigacion mas amplio (repositorio `ShokouP/twinkle-think`) sobre control del test-time compute: mecanismos de parada temprana calibrada (`S4.1 Replay-Stop`) y controladores de cambio (`Twinkle-Think`) que reducen el numero de bucles de razonamiento y el tiempo de pared manteniendo el acierto. Sobre el conjunto ciego de 136 items, el modelo base con 2048 tokens de presupuesto de pensamiento obtiene 102/128 en 63,5 s, mientras que este modelo fusionado alcanza 105/128 en 46,4 s (1,37x de aceleracion); combinado con la puerta `Replay-Stop`, llega a 104/128 en 29,9 s (2,13x).

La relevancia actual reside en su enfoque de eficiencia en inferencia en dispositivo: un modelo de 4B parametros con arquitectura hibrida de atencion lineal (gated-deltanet) que busca reducir el coste de razonamiento en produccion y en hardware de consumo (probado en una RTX 5090 Laptop de 24 GB). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (gated-deltanet, hybrid-linear-attention), familia Qwen3.5 |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; se documentan pruebas a 8K, 16K y 24K tokens |
| Tipos de cuantizacion | BF16 en el repo; conversion a GGUF mencionada como soportada; otras cuantizaciones no disponibles |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer hibrido que combina atencion lineal con mecanismo gated-deltanet (hybrid-linear-attention), lo que reduce el coste de atencion en secuencias largas frente a la atencion cuadratica clasica. Sobre esa base se aplica un ajuste fino por refuerzo (RFT, rejection fine-tuning) sobre 77 trazas cortas de razonamiento, cuyo objetivo es acortar las cadenas de pensamiento y aumentar la tasa de cierre natural de la etiqueta think (97 de 128 items frente a 66 del base). Los pesos se distribuyen ya fusionados en BF16, de modo que no se requiere PEFT ni un adaptador LoRA separado.

La innovacion principal no esta en los pesos sino en el ecosistema de control que los acompana: el repositorio incluye `controllers/replay_detector.py`, una puerta de parada calibrada con umbral congelado `q_dev=0.7469` (calibracion en `controllers/calibration.json`), y `controllers/twinkle_shift.py`, un controlador de cambio sin pesos adicionales. El paper asociado (18 paginas, con LaTeX, tests y ledgers verificados) documenta el diseno experimental. El ajuste se evalua de forma ciega sobre 136 items no vistos, con decodificacion greedy, un solo turno y sin herramientas.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con modo pensamiento activable (`enable_thinking=True`).
- Razonamiento matematico y resolucion de problemas aritmeticos de varios pasos.
- Generacion y comprension de codigo (evaluado en el conjunto ciego de codigo, 43/64 en el base y 43/64 en RFT).
- Control del test-time compute: parada temprana calibrada para reducir bucles de razonamiento redundantes.
- Modo sin pensamiento (non-thinking) soportado por el modelo base.
- Capacidades multilingues limitadas a ingles y chino.
- El pipeline declarado es `text-generation`; las etiquetas incluyen `image-text-to-text`, aunque la model card no documenta capacidades de vision en detalle (no disponible).
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado; la evaluacion es explicitamente de un solo turno y sin herramientas.

## Casos de uso

- Razonamiento matematico en produccion con coste controlado: el modelo resuelve problemas aritmeticos de varios pasos y, con la puerta `Replay-Stop`, reduce el tiempo de inferencia a la mitad (29,9 s frente a 63,5 s del base) manteniendo 62/64 de acierto en matematicas, lo que lo hace adecuado para pipelines de correccion o tutoria automatizada.
- Generacion de codigo asistida: con 43/64 en el conjunto ciego de codigo, puede integrarse en asistentes de programacion o en tareas de completado y explicacion de fragmentos, aprovechando el modo pensamiento para trazas cortas.
- Verificacion de ledgers y tareas de recuperacion en contexto largo: en la prueba a 16K/24K alcanza 18/24 frente a 16/24 del base, por lo que sirve para tareas de recuperacion estricta y verificacion multi-paso sobre documentos largos (desactivando la parada temprana agresiva).
- Despliegue en dispositivo (on-device): con 4,66B parametros en BF16 (unos 9,3 GB de repo) cabe en GPUs de consumo de 24 GB, lo que permite ejecutar razonamiento local en portatiles o estaciones de trabajo sin GPU de datacenter.
- Investigacion sobre eficiencia de inferencia: sirve como banco de pruebas reproducible para estudiar parada temprana, control de bucles y trade-offs entre presupuesto de pensamiento y acierto, gracias a los controladores y ledgers incluidos.
- Atencion al cliente o asistentes conversacionales en ingles y chino: el modelo soporta conversacion multi-turno con plantilla de chat y modo pensamiento desactivable para respuestas rapidas de baja latencia.
- Prototipado rapido con `transformers` o `vLLM`: al ser pesos completos fusionados, se carga en una linea sin gestionar adaptadores PEFT, lo que simplifica entornos de experimentacion y CI.

## Benchmarks y rendimiento

Resultados del conjunto ciego pre-registrado `final_blind/` (136 items no vistos), en RTX 5090 Laptop (24 GB), BF16, greedy, un turno sin herramientas, `think_budget=2048`, `reserve_ans=256`:

| Variante | Math /64 | Code /64 | Total /128 | Tiempo (s) | Aceleracion | Bucles /128 | Cierre natural de think |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base_Think (2048) | 59 | 43 | 102 | 63,52 | 1,00x | 84 | 66 |
| Twinkle-Think (LandOnly, 0-train) | 59 | 41 | 100 | 31,62 | 2,01x | 8 | 11 |
| RFT_Think_Raw (este repo) | 62 | 43 | 105 | 46,37 | 1,37x | 57 | 97 |
| S4.1 Replay-Stop (este repo + controlador) | 62 | 42 | 104 | 29,85 | 2,13x | — | — |

Prueba de contexto largo (16K/24K, Probe B): RFT_Think_Raw sin restricciones alcanza 18/24, frente a 16/24 del base y 12/24 de A_LongMix. La model card advierte que la parada temprana agresiva debe desactivarse para verificacion multi-paso en 16K/24K.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: unos 9,3 GB de pesos mas overhead de activaciones y cache KV; en la practica se ha ejecutado en una GPU de 24 GB.
- GPU recomendadas: RTX 5090 (probada), RTX 4090, A100, H100; cualquier GPU con 16-24 GB o mas en BF16.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 5090) en BF16; con cuantizacion GGUF podria reducirse a rangos de 8-12 GB, aunque no se documentan niveles concretos.
- Opciones de despliegue: `transformers` (carga directa en una linea), `vLLM`, y conversion a GGUF para llama.cpp/Ollama. No se documenta soporte de TGI.
- Latencia y throughput: en la prueba ciega, 105/128 items en 46,4 s (RFT) y 29,9 s con Replay-Stop, sobre 136 items en total; el modelo base tarda 63,5 s. No se proporcionan medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (conjunto ciego 136) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | ~4,66B | no disponible (probado a 24K) | 102/128 en 63,5 s | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Twinkle-Think-Merged (este) | ~4,66B | no disponible (probado a 24K) | 105/128 en 46,4 s; 104/128 en 29,9 s con Replay-Stop | Apache 2.0 | Hugging Face |
| Twinkle-Stage1-Merged (A_LongMix) | ~4,66B | no disponible | 84/128; 8/8 en recuperacion estricta 8K/16K | Apache 2.0 | Hugging Face |
| Twinkle-Think (LandOnly, controlador) | ~4,66B | no disponible | 100/128 en 31,6 s (sobre base sin tocar) | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo linaje, ya que no se dispone de datos de modelos externos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Alucinacion: no se documentan tasas; como modelo de 4B con razonamiento, el riesgo de alucinacion en tareas abiertas persiste y no se ha medido.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad.
- Contexto: la longitud maxima de contexto no se especifica; las pruebas se limitan a 8K, 16K y 24K, y la parada temprana puede degradar tareas de verificacion multi-paso en contextos largos (advertencia explicita de la model card).
- Uso de la parada temprana: el controlador `Replay-Stop` debe activarse solo para razonamiento corto (matematicas/codigo); en tareas de ledger multi-paso a 16K/24K conviene desactivarlo.
- Tool calling y agentes: no documentados; la evaluacion es de un solo turno y sin herramientas, por lo que su comportamiento en pipelines agénticos es incierto.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones del base Qwen3.5-4B; conviene revisar los terminos del modelo base.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente, sin validacion externa.
- Pesos BF16: el repo de 9,3 GB requiere hardware con suficiente VRAM; las cuantizaciones no estan publicadas en el repositorio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Think-Merged
- Repositorio PEFT LoRA + Lookahead Indexer: https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Think
- Stage 1 companion (merged): https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1-Merged
- Stage 1 companion (PEFT): https://huggingface.co/Shokou1/Qwen3.5-4B-Twinkle-Stage1
- Space explorador: https://huggingface.co/spaces/Shokou1/Twinkle-4B-Stage1-Explorer
- Paper y codigo (GitHub): https://github.com/ShokouP/twinkle-think
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
