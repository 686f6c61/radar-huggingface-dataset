# socrates73/superhealth-gemma-4-e2b

## Resumen

Super Health Gemma 4 E2B (round 2) es un ajuste fino mediante LoRA del modelo instructivo google/gemma-4-E2B-it de Google, publicado por el usuario socrates73 en Hugging Face. El modelo está orientado a responder preguntas sobre los registros de salud personales de un usuario dentro de la aplicación Super Health, con respuestas más precisas y más breves que el modelo base. Se distribuye como archivo LiteRT-LM (`.litertlm`) a precisión completa, pensado para ejecución en dispositivo (on-device).

El repositorio ocupa 3,0 GB y contiene un único archivo de 3.020.832.768 bytes (`superhealth-gemma-4-e2b-r2.litertlm`). El ajuste se realizó exclusivamente con personas sintéticas, sin datos reales de pacientes. La model card reporta una mejora en una prueba sintética sellada de 1.364 preguntas: del 88,7 % al 93,3 % de respuestas aprobadas, y una reducción de hechos erróneos declarados de 42 a 32.

Es relevante como ejemplo de especialización vertical de un modelo pequeño para un dominio sensible (salud) y para despliegue local en dispositivos, aunque el modelo no es un dispositivo médico ni ofrece diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E2B-it) |
| Parametros totales | no disponible (la denominacion E2B sugiere del orden de 2 mil millones, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el archivo se exporta a precision completa en LiteRT-LM) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | LiteRT-LM (`.litertlm`), 3.020.832.768 bytes |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El modelo deriva de google/gemma-4-E2B-it, un modelo instructivo de Google, y se ha ajustado con LoRA para responder preguntas sobre los registros de salud de una persona de forma mas precisa y mas breve. Posteriormente se exporto a LiteRT-LM en precision completa para ejecucion on-device.

El entrenamiento se realizo unicamente con personas sinteticas; no se emplearon datos reales de pacientes. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card incluye un hash SHA-256 del archivo (`0662265f5d88006442ee318f1790c957ff0e6e5b158d4219b2a337ff1df06fdc`) para verificacion de integridad.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre registros de salud personales, con respuestas mas breves que el modelo base.
- Razonamiento y comprension de lenguaje natural heredados del modelo base Gemma 4 E2B instruct.
- Ejecucion on-device mediante LiteRT-LM, orientada a entornos con recursos limitados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de salud personal en aplicacion movil: el modelo responde preguntas sobre el historial del propio usuario dentro de la app Super Health, ejecutandose en el dispositivo sin enviar datos a la nube.
- Resumen de registros clinicos sinteticos o anonimizados: util para generar resumenes breves de historiales en entornos de prueba con datos sinteticos.
- Chatbot informativo de bienestar: puede gestionar conversaciones sobre habitos y metricas personales, siempre con aviso de que no constituye consejo medico.
- Prototipado de aplicaciones de salud con privacidad por diseno: al ejecutarse on-device, sirve para validar flujos de producto sin exponer datos de pacientes.
- Evaluacion de ajuste fino con LoRA en dominios verticales: el repositorio documenta el proceso y los resultados en una prueba sellada, lo que lo hace util como referencia metodologica.
- Despliegue en dispositivos sin conectividad: el formato LiteRT-LM permite inferencia local en moviles o equipos embebidos con recursos moderados.
- Filtrado y clasificacion de preguntas frecuentes de salud: puede usarse para responder consultas repetitivas de forma concisa antes de escalar a un profesional.

## Benchmarks y rendimiento

La model card reporta resultados en una prueba sintetica sellada de 1.364 preguntas:

| Metrica | Stock Gemma 4 E2B | Este modelo |
|---|---|---|
| Preguntas aprobadas | 88,7 % | 93,3 % |
| Hechos erroneos declarados | 42 | 32 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamano del archivo: 3.020.832.768 bytes (aproximadamente 3 GB), exportado a precision completa en LiteRT-LM.
- VRAM/RAM estimada para inferencia: no disponible de forma explicita; el tamano del archivo sugiere un requisito del orden de 3 GB o superior en el dispositivo.
- GPU recomendadas: no disponible; el formato LiteRT-LM esta orientado a ejecucion on-device (moviles, equipos embebidos) mas que a GPU de centro de datos.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (prueba sintetica) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Super Health Gemma 4 E2B | no disponible | no disponible | 93,3 % aprobadas; 32 hechos erroneos | Gemma Terms of Use | Hugging Face (socrates73) |
| Stock Gemma 4 E2B | no disponible | no disponible | 88,7 % aprobadas; 42 hechos erroneos | Gemma Terms of Use | Google / Hugging Face |
| Otras alternativas on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al modelo base google/gemma-4-E2B-it. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es consejo medico ni dispositivo medico; el modelo no diagnostica. Cualquier uso en contexto clinico real requiere supervision profesional.
- Entrenado solo con personas sinteticas; su comportamiento con datos reales de pacientes no esta validado.
- Riesgo de alucinacion: la propia evaluacion registra 32 hechos erroneos declarados en 1.364 preguntas, por lo que persiste la posibilidad de afirmaciones incorrectas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy; es una modificacion de Gemma y su uso debe cumplir dichos terminos.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, y la model card no documenta validacion externa; conviene verificar el hash SHA-256 antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/socrates73/superhealth-gemma-4-e2b
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
