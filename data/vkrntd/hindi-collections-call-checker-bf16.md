# VkrntD/hindi-collections-call-checker-bf16

## Resumen

El Hindi collections call checker es un ajuste fino (finetune) del modelo multimodal de audio Gemma 4 E2B de Google, desarrollado por Mnemio AI para un cliente del sector financiero indio y publicado en abierto bajo licencia Apache 2.0. Su funcion es escuchar grabaciones de llamadas de recuperacion de deuda en hindi o hinglish y emitir un informe JSON estructurado que detecta posibles incumplimientos de la normativa del Reserve Bank of India (RBI) sobre practicas de cobro. La version aqui descrita es la de precision completa en 16 bits (9,9 GB), pensada para convertir el modelo a otros formatos y desplegarlo en servidores Linux; existe una version cuantizada de 3,4 GB recomendada para Mac.

El modelo resuelve un problema operativo concreto: la normativa RBI/2026-27/223 y RBI/2026-27/230, que entra en vigor el 1 de enero de 2027, obliga a los prestamistas a grabar y conservar todas las llamadas de cobro, pero nadie puede escuchar miles de grabaciones al dia. Este modelo actua como filtro automatico, clasificando cada llamada segun siete tipos de metodos abusivos, la identidad de quien contesta, el aviso de grabacion y los compromisos de pago del deudor.

Tecnicamente se apoya en la arquitectura Gemma 4 E2B (4.935.753.283 parametros segun los pesos safetensors), con capacidades de audio-a-texto, y se distribuye en formato MLX safetensors para ejecucion local en Apple Silicon. El ajuste se realizo sobre 3.300 llamadas reales, segun indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (transformer multimodal audio-texto); no se detalla la variante interna |
| Parametros totales | 4.935.753.283 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (16 bits) en esta version; existe version cuantizada de 3,4 GB |
| Idiomas soportados | hindi (hi), ingles (en); entrenado para hindi y hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, un modelo multimodal de Google con capacidad de procesar audio y texto. El ajuste fino se realizo sobre 3.300 llamadas de recuperacion de deuda, segun la model card, y produce salidas JSON estructuradas con campos como `answered_by`, `recording_disclosed`, `violations`, `promise_to_pay`, `hardship`, `dispute` y `callback_time`. No se especifican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la especializacion en una tarea de compliance muy concreta: la deteccion de siete categorias de metodos abusivos (`threat_violence`, `shaming_threat`, `abusive_language`, `false_claim`, `third_party_disclosure`, `persistent_calling`, `insensitive_to_crisis`), cada una con la frase textual del agente como evidencia. El script `check_call.py` segmenta la grabacion en clips de 30 segundos o menos y aplica un prompt fijo de entrenamiento, anadiendo comprobaciones derivadas del registro de llamadas (horario, numero de llamadas del dia).

## Capacidades

- Transcripcion y comprension de audio en hindi e hinglish.
- Clasificacion de siete tipos de metodos abusivos con cita textual de evidencia.
- Deteccion de quien contesta la llamada (deudor u otra persona).
- Verificacion de si el agente aviso de que la llamada se grababa.
- Extraccion de compromisos de pago (importe y fecha).
- Deteccion de situaciones de dificultad (hardship) y disputas.
- Extraccion de solicitudes de rellamada (callback time).
- Generacion de salida JSON estructurada y procesable por maquina.
- Ejecucion local sin envio de audio a servidores externos.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Auditoria automatizada de llamadas de cobro: el modelo procesa cada grabacion diaria y marca las que contienen posibles infracciones, permitiendo que el equipo de compliance revise solo las llamadas relevantes en lugar de escuchar miles de grabaciones.
- Verificacion del aviso de grabacion: comprueba si el agente informo al deudor de que la conversacion se grababa, requisito explicito de la normativa RBI.
- Deteccion de revelacion de datos a terceros: identifica si el agente hablo de la deuda con alguien distinto del deudor o avalista, mediante los campos `answered_by` y `third_party_disclosure`.
- Seguimiento de compromisos de pago: extrae importes y fechas prometidos por el deudor para alimentar el sistema de gestion de cobros.
- Deteccion de insensibilidad ante crisis: identifica casos en que el agente presiona a un deudor que atraviesa una emergencia medica o un fallecimiento familiar, como el ejemplo de la model card en que el agente pide pagar la EMI antes que la factura del medico.
- Control de horarios y frecuencia de llamadas: combinado con el registro de llamadas (`--time`, `--calls-today`), verifica que las llamadas se realizan entre las 08:00 y las 19:00 y que no son excesivas.
- Generacion de informes de cumplimiento: la salida JSON puede agregarse para producir metricas de cumplimiento por agente o por agencia de cobro.
- Despliegue en servidores Linux: al ser la version de precision completa, permite convertir el modelo a otros formatos para infraestructura no Apple.

## Benchmarks y rendimiento

La model card reporta una tasa de clasificacion correcta del 96% para esta version de precision completa, identica a la de la version cuantizada. No se detallan las metricas de evaluacion empleadas ni el tamano del conjunto de prueba.

| Metrica | Version 16 bits | Version cuantizada |
|---|---|---|
| Llamadas clasificadas correctamente | 96% | 96% |
| Memoria requerida | ~13 GB | <5 GB |
| Tamano del archivo | 9,9 GB | 3,4 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: aproximadamente 13 GB para la version de 16 bits.
- GPU recomendadas: no se especifican; el modelo esta optimizado para Apple Silicon mediante MLX (probado en Apple M5 Pro).
- Cabe en GPU de consumo: si, en GPUs con al menos 13 GB de VRAM o memoria unificada; en Mac con Apple Silicon requiere unos 13 GB de memoria del sistema.
- Latencia: aproximadamente 2 segundos por llamada en un Apple M5 Pro, segun la model card.
- Opciones de despliegue: MLX (libreria mlx-vlm) en Apple Silicon; la version de precision completa permite convertir a otros formatos para servidores Linux, aunque no se documentan los pasos exactos.
- Dependencias: `mlx-vlm`, `soundfile`, `scipy`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (audio-texto especializados en compliance de cobros en hindi). Como referencia, se compara con el modelo base y la version cuantizada del mismo ajuste.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hindi collections call checker bf16 (este) | 4.935.753.283 | no disponible | 96% clasificacion correcta | Apache 2.0 | Hugging Face, MLX |
| Hindi collections call checker (cuantizado) | no disponible | no disponible | 96% clasificacion correcta | Apache 2.0 | Hugging Face, MLX |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en llamadas de cobro en hindi e hinglish; no se ha validado para otros dominios ni idiomas.
- La evaluacion del 96% se realizo sobre un conjunto no especificado; el rendimiento en produccion puede variar segun la calidad del audio y la variabilidad dialectal.
- Riesgo de alucinacion en la transcripcion y clasificacion: las citas de evidencia deben verificarse manualmente antes de tomar acciones disciplinarias o legales.
- La model card advierte explicitamente que no constituye asesoramiento legal; cada prestamista debe leer las directrices del RBI aplicables a su tipo de entidad.
- Requiere un registro de llamadas externo para las comprobaciones de horario y frecuencia (`--time`, `--calls-today`), que no forman parte del modelo.
- La version de 16 bits requiere unos 13 GB de memoria, lo que limita su despliegue en equipos modestos.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a acentos o ruido de fondo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener condiciones adicionales que el usuario debe verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VkrntD/hindi-collections-call-checker-bf16
- Version cuantizada: https://huggingface.co/VkrntD/hindi-collections-call-checker
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Blog del autor: https://mnemio.ai/blog/ai-loan-recovery-call-checker
- Sitio del autor: https://mnemio.ai
- Libreria MLX: https://github.com/ml-explore/mlx
- Directriz RBI para bancos comerciales: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13665&Mode=0
- Directriz RBI para NBFC: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13672&Mode=0
