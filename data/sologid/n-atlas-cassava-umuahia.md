# Sologid/N-Atlas-cassava-Umuahia

## Resumen

N-Atlas-cassava-Umuahia es un adaptador PEFT de tipo QLoRA sobre el modelo base NCAIR1/N-ATLaS (8B parametros), desarrollado por el usuario Sologid. Su proposito es ofrecer orientacion experta sobre el manejo poscosecha de la yuca (cassava) en Umuahia y comunidades cercanas del estado de Abia, Nigeria. El adaptador se centra en acciones practicas relacionadas con el magullado en la cosecha, el retraso en el procesamiento, los danos durante el transporte y los tiempos de secado.

El artefacto no es un modelo autonomo: requiere acceso al modelo base N-ATLaS, que es un modelo con acceso restringido (gated), y el usuario debe cumplir sus terminos. El adaptador se entreno sobre 1.000 registros generados en ingles y pidgin nigeriano que cubren 25 escenarios de yuca, cinco roles de la cadena de valor, dos modos de idioma y cuatro formulaciones de pregunta. Estos son variaciones de prompt, no casos de campo independientes ni respuestas escritas por expertos.

El proyecto se presento al Nigeria AI Innovation Challenge 2026 en la categoria de ajuste fino sectorial, y su envio no implica seleccion, respaldo ni financiacion. La relevancia actual reside en su enfoque en un dominio agricola concreto y en el uso de un modelo base nigeriano, lo que lo convierte en un ejemplo de adaptacion de bajo coste (41 minutos de entrenamiento) para asistencia agricola localizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer decoder-only (modelo base N-ATLaS) |
| Parametros totales | No disponible (el adaptador pesa 1.2 GB; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA (cuantizacion del base durante entrenamiento); no se detallan otras |
| Idiomas soportados | Ingles y pidgin nigeriano (segun la model card); el ASR del Space soporta ademas igbo, hausa y yoruba |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA sobre el modelo base NCAIR1/N-ATLaS, un transformer de 8.000 millones de parametros. El pipeline de entrenamiento carga N-ATLaS y entrena el adaptador con QLoRA, segun se describe en la model card. No se especifican detalles sobre la arquitectura interna del base (atencion, tipo de positional encoding, etc.) ni sobre la composicion exacta del dataset mas alla de los 1.000 registros generados.

Los datos de entrenamiento consisten en 1.000 registros generados en ingles y pidgin nigeriano, cubriendo 25 escenarios de yuca, cinco roles de la cadena de valor, dos modos de idioma y cuatro formulaciones de pregunta. El log de entrenamiento de Kaggle reporta 250 pasos, una perdida de entrenamiento global de 0,1434, una perdida final mostrada de 0,0399 y aproximadamente 41 minutos y 34 segundos de entrenamiento. Estas cifras son estadisticas de entrenamiento, no medidas de precision, seguridad o rendimiento en campo, y no han sido auditadas de forma independiente. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional orientada a la orientacion poscosecha de yuca.
- Respuestas sobre magullado en la cosecha, retraso en el procesamiento, danos en el transporte y tiempos de secado.
- Soporte de dos idiomas: ingles y pidgin nigeriano.
- Capacidad de adaptacion a 25 escenarios de yuca y cinco roles de la cadena de valor (agricultores, comercializadores de raices, agregadores, cooperativas, procesadores y agentes de extension agricola).
- Integracion con un Space de Gradio que ofrece transcripcion de audio mediante NaijaVox-2.0 ASR en el endpoint `/transcribe`, con seleccion de ingles nigeriano, pidgin nigeriano, igbo, hausa o yoruba.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio nativo ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistencia a agricultores de yuca en Umuahia: el adaptador responde a preguntas sobre practicas de manejo poscosecha, como evitar el magullado durante la cosecha o reducir el retraso hasta el procesamiento, usando un lenguaje adaptado al contexto local y al pidgin nigeriano.
- Soporte a comercializadores de raices y agregadores: el modelo puede orientar sobre el manejo de la raiz durante la agregacion y el transporte, aunque no gestiona logisticamente las recogidas ni la agregacion real.
- Formacion de agentes de extension agricola: los trabajadores de extension del estado de Abia pueden consultar al modelo para obtener respuestas rapidas sobre secado y danos de transporte antes de visitar a los agricultores.
- Atencion al cliente en cooperativas agricolas: el modelo puede gestionar conversaciones multi-turno sobre dudas de manejo poscosecha, aunque no se especifica la longitud de contexto disponible.
- Prototipo de asistente de voz para comunidades con baja alfabetizacion: mediante el Space, los usuarios pueden hablar en pidgin nigeriano o igbo y recibir una respuesta escrita, facilitando el acceso a la orientacion sin necesidad de escribir.
- Evaluacion comparativa de adaptaciones sectoriales: el adaptador sirve como caso de estudio para investigadores que quieran medir el impacto de un ajuste fino QLoRA de bajo coste (41 minutos) sobre un modelo base nigeriano en un dominio agricola concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una comparacion formativa base-versus-adaptador realizada el 16 de octubre de 2026 con ocho prompts, sin calificaciones humanas de calidad. En esa ejecucion, la latencia del base fue de 10,07 segundos en p50 y 10,22 segundos en p95; la del adaptador fue de 7,76 segundos en p50 y 15,71 segundos en p95. La muestra es demasiado pequena para establecer latencias tipicas o calidad de respuesta, y no se reclama ninguna mejora de calidad. Tambien se preparo una comparacion pareada de 500 preguntas contra el base N-ATLaS, pero es exploratoria, no es un benchmark independiente ni de retencion, y los resultados puntuados aun no estan disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 8B, se requiere la VRAM del base mas el adaptador (1,2 GB). Para un modelo de 8B en cuantizacion de 4 bits se estiman tipicamente entre 5 y 7 GB, pero este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. El modelo base es de 8B, por lo que podria ejecutarse en GPU de consumo como RTX 3090 o RTX 4090 con cuantizacion, pero no se especifica en la model card.
- Si cabe en consumer GPU: no confirmado; depende del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: el Space usa Gradio con el modelo base y el adaptador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en la prueba de ocho prompts, el adaptador mostro una latencia p50 de 7,76 segundos y p95 de 15,71 segundos; el base mostro 10,07 segundos p50 y 10,22 segundos p95. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| N-Atlas-cassava-Umuahia | Adaptador sobre 8B | No disponible | No disponible | Hugging Face (requiere base gated) | Especializado en yuca, ingles y pidgin |
| NCAIR1/N-ATLaS (base) | 8B | No disponible | No disponible | Hugging Face (gated) | Modelo base nigeriano sin ajuste sectorial |
| Otros adaptadores agricolas | No disponible | No disponible | No disponible | No disponible | No se dispone de comparaciones publicadas |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparacion con el base es la unica referencia disponible, y se limita a latencia en una muestra de ocho prompts.

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere acceso al modelo base N-ATLaS, que es gated, y el usuario debe cumplir sus terminos.
- El entrenamiento se realizo sobre 1.000 registros generados, no sobre casos de campo independientes ni respuestas escritas por expertos; esto limita la generalizacion a situaciones reales no representadas.
- No se ha establecido ninguna mejora de calidad ni reduccion de perdidas poscosecha; la comparacion base-versus-adaptador solo midio latencia en ocho prompts y no incluyo calificaciones humanas.
- La comparacion pareada de 500 preguntas es exploratoria y no es un benchmark independiente ni de retencion; los resultados puntuados no estan disponibles.
- El benchmark no registro el tiempo de entrenamiento ni la perdida final de entrenamiento, y la revision del adaptador en el Hub no se fijo, aunque se capturaron hashes locales de los archivos.
- Una prueba de humo mostro continuacion mas alla del formato de respuesta esperado; el Space recorta los marcadores de rol en la salida mostrada, pero esto no garantiza que el consejo sea correcto.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o restricciones de licencia para uso comercial.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido.
- El modelo no gestiona recogidas en finca, transporte, agregacion de raices ni compraventa de yuca; la aplicacion solo proporciona consejo.
- La seleccion de ubicacion en el Space (17 areas de gobierno local de Abia) proporciona contexto para la pregunta, pero no establece cobertura de campo en cada area.
- El numero de participantes en pruebas, las fechas del piloto, los comentarios estructurados y los cambios medidos en manejo o perdidas no se han publicado; los informes indican uso, no impacto demostrado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Sologid/N-Atlas-cassava-Umuahia)
- [Space Cassava Advisor](https://huggingface.co/spaces/Sologid/n-atlas-cassava-umuahia)
- [Documentacion de la API y llamadas de ejemplo](https://huggingface.co/spaces/Sologid/n-atlas-cassava-umuahia/blob/main/API.md)
- [Notebook de entrenamiento en Kaggle](https://www.kaggle.com/code/larrychi101/natlas-cassava-umuahia-finetune)
- [Notebook de benchmark pareado en Kaggle](https://www.kaggle.com/code/larrychi101/n-atlas-cassava-prototype-paired-benchmark)
- [Gobierno del estado de Abia - Areas de gobierno local](https://abiastate.gov.ng/local-governments-3/)
- [Modelo base NCAIR1/N-ATLaS](https://huggingface.co/NCAIR1/N-ATLaS)
