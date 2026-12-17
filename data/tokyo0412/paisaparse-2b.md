# Tokyo0412/paisaparse-2b

## Resumen

PaisaParse 2B es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por Tokyo0412, disenado para convertir mensajes SMS de bancos, tarjetas y sistemas UPI de la India en JSON estructurado y senalar posibles fraudes. El modelo cubre ingles, hindi, tamil y hinglish, y esta pensado para aplicaciones de finanzas personales, seguimiento de gastos y herramientas de concienciacion sobre estafas que necesiten procesar mensajes en el propio dispositivo del usuario.

El adaptador se entrena con 18.677 mensajes sinteticos y utiliza LoRA de rango 32 durante 10 epocas con una tasa de aprendizaje de 3e-4. Su salida sigue un esquema fijo de once campos (tipo, direccion, importe, moneda, comercio, ultimos digitos de cuenta, saldo, fecha, referencia UPI, indicador de estafa y motivo), usando `null` para cualquier dato no presente en el mensaje.

La relevancia actual del modelo radica en que aborda una tarea muy concreta de extraccion de informacion en un dominio regulado y sensible (transacciones financieras y deteccion de fraude) con un modelo pequeno de 2B parametros, lo que permite despliegue local en movil o en hardware de consumo sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre Qwen/Qwen3.5-2B (transformer decoder-only) |
| Parametros totales | 2B (modelo base) mas adaptador LoRA; no disponible el numero exacto de parametros del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles, hindi, tamil (y hinglish segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 entrenado sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El entrenamiento se realizo con Adaption AutoScientist durante 10 epocas con tasa de aprendizaje 3e-4 sobre 18.677 mensajes sinteticos: 6.000 generados a partir de plantillas, 11.917 reescritos mediante Adaptive Data y verificados contra sus etiquetas, y 760 avisos de fraude y estafas que se hacen pasar por avisos.

La innovacion tecnica principal no esta en la arquitectura sino en el diseno del conjunto de datos y del esquema de salida: el modelo debe emitir JSON valido con once campos, distinguir entre transacciones, OTP, promociones, estafas y otros, y clasificar siete patrones de estafa. El entrenamiento incluye ejemplos especificos de avisos antifraude legitimos del propio banco para reducir falsos positivos.

## Capacidades

- Extraccion de informacion estructurada desde SMS bancarios, de tarjetas y UPI a JSON con once campos definidos.
- Clasificacion del tipo de mensaje: transaccion, OTP, promocion, estafa u otro.
- Deteccion de posibles estafas con indicador booleano y motivo, cubriendo siete patrones.
- Soporte multilingue: ingles, hindi, tamil y hinglish.
- Generacion de texto conversacional (pipeline text-generation) con plantilla de chat.
- Modo sin razonamiento explicito (la plantilla se invoca con `enable_thinking=False`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Seguimiento de gastos personales en aplicaciones moviles: el modelo convierte cada SMS bancario en un registro JSON con importe, comercio, fecha y referencia UPI, permitiendo categorizar gastos sin enviar mensajes a la nube.
- Deteccion de estafas en el dispositivo: el campo `scam_flag` y `scam_reason` permiten avisar al usuario de mensajes sospechosos antes de que interactue con enlaces o numeros, con precision del 100% en plantillas no vistas y 93,1% en el conjunto dificil.
- Conciliacion de transacciones para prestamistas y fintech: la extraccion de `account_last4`, `amount` y `upi_ref` facilita cuadrar movimientos con registros contables internos.
- Procesamiento de OTP y autorizaciones: el modelo distingue mensajes de OTP de transacciones reales y extrae el importe en autorizaciones pendientes, util para flujos de pago.
- Herramientas de concienciacion ciudadana: integrado en una app o bot que explique al usuario por que un SMS es sospechoso a partir de `scam_reason`.
- Analisis offline de bandejas de entrada: al ser un modelo de 2B con adaptador LoRA, puede ejecutarse en un portatil o en un dispositivo con GPU de consumo para auditar historicos de SMS sin conexion.
- Filtrado previo en pipelines de atencion al cliente bancaria: clasificar y estructurar mensajes entrantes antes de pasarlos a un sistema mayor.

## Benchmarks y rendimiento

| Conjunto de prueba | Metrica | Base + reglas + 5 ejemplos | PaisaParse |
|---|---|---|---|
| Plantillas no vistas (600) | Todos los campos correctos | 23,7% (20,2% a 27,3%) | 94,5% (92,5% a 96,3%) |
| Plantillas no vistas | Precision media por campo | 80,7% | 99,4% |
| Plantillas no vistas | Precision de estafa | 53,3% | 100,0% |
| Plantillas no vistas | Recall de estafa | 60,9% | 100,0% |
| Plantillas no vistas | Valores inventados en campos vacios | 8,4% | 0,1% |
| Plantillas no vistas | JSON invalido | 0,0% | 0,0% |
| Conjunto dificil (152) | Todos los campos correctos | 22,4% (16,4% a 28,9%) | 85,5% (79,6% a 90,8%) |
| Conjunto dificil | Precision media por campo | 82,4% | 97,6% |
| Conjunto dificil | Precision de estafa | 63,2% | 93,1% |
| Conjunto dificil | Recall de estafa | 44,4% | 100,0% |
| Conjunto dificil | Valores inventados en campos vacios | 7,7% | 1,8% |
| Conjunto dificil | JSON invalido | 0,0% | 0,0% |

Los intervalos entre parentesis son intervalos bootstrap del 95%. En el conjunto dificil, PaisaParse acerto en 97 mensajes frente a 1 del modelo base (prueba exacta de McNemar, p = 6,2e-28). Por idioma en el conjunto dificil (todos los campos correctos): ingles 84,2%, hindi 89,5%, hinglish 86,8%, tamil 81,6%. La puntuacion de plantillas no vistas no es limpia: ese test revelo un fallo (avisos antifraude del banco marcados como estafa) que se corrigio en la ejecucion final de entrenamiento; la version previa obtenia 85,7% en ese conjunto y 84,9% en el dificil. El baseline recibio las reglas completas de etiquetado y cinco ejemplos resueltos, no un prompt desnudo; el modelo ajustado recibe una instruccion corta. Ambos usan decodificacion greedy y el mismo parser JSON permisivo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser un adaptador sobre un modelo de 2B, la inferencia en fp16 requiere aproximadamente 4-5 GB y en cuantizacion de 4 bits alrededor de 1,5-2 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090 o superiores; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en fp16 y en tarjetas con 2 GB o mas si se cuantiza el modelo base.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card); el modelo base puede servirse con vLLM, llama.cpp, Ollama o TGI fusionando previamente el adaptador, aunque no se documenta el procedimiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaisaParse 2B | 2B (base) + LoRA | No disponible | 94,5% plantillas no vistas; 85,5% conjunto dificil | Apache-2.0 | Hugging Face (adaptador) |
| PaisaParse 4B | 4B (base) + LoRA | No disponible | 93,4% en el conjunto dificil segun la model card | No indicada en la informacion disponible | Hugging Face (adaptador) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 23,7% plantillas no vistas con reglas y 5 ejemplos | Apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores de extraccion de SMS financieros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los mensajes de entrenamiento y prueba son sinteticos; la precision en bandejas de entrada reales no se ha medido y puede ser inferior.
- Los mensajes del conjunto dificil se escribieron individualmente con ayuda de IA antes de ejecutar ningun modelo y no han sido revisados por hablantes nativos de hindi o tamil.
- El modelo conoce siete patrones de estafa; tipos nuevos pueden pasar desapercibidos, por lo que `scam_flag: false` no garantiza que un mensaje sea seguro.
- Puede marcar como estafa un aviso antifraude legitimo del propio banco ("Beware of fraud! We never ask for your OTP"): 3 de 40 en las pruebas.
- No es una garantia de prevencion de fraude; no bloquear pagos ni acusar a un remitente basandose solo en su salida.
- Verificar los valores extraidos contra el texto del mensaje antes de usarlos; la model card menciona `generator/verify.py` para esta tarea.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tokyo0412/paisaparse-2b
- PaisaParse 4B: https://huggingface.co/Tokyo0412/paisaparse-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/Tokyo0412/paisaparse-sms
