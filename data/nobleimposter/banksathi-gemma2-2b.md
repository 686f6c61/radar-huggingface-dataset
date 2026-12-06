# nobleimposter/banksathi-gemma2-2b

## Resumen

BankSathi Gemma-2 2B es un ajuste fino mediante QLoRA del modelo google/gemma-2-2b-it, desarrollado por el usuario nobleimposter y orientado a un caso de uso muy concreto: asistencia bancaria en dispositivos moviles de gama baja para usuarios de zonas rurales de la India, con funcionamiento completamente offline. El modelo responde en ingles, hindi en escritura devanagari y hinglish (mezcla coloquial de hindi y ingles), y devuelve siempre una respuesta en formato JSON estricto que la aplicacion Android puede parsear de forma fiable. Se distribuye como adaptador LoRA de 83 MB sobre el modelo base de Google.

El problema que aborda es la inclusion financiera: millones de usuarios primerizos de banca en la India operan con puntos de atencion bancaria (Bank Mitras), creditos DBT, tarjetas Kisan y un flujo constante de estafas por OTP, a menudo con conectividad intermitente. BankSathi integra dos tareas: un asistente bancario (Task A) que clasifica la intencion, sugiere importes y responde en dos idiomas, y un detector de estafas (ScamGuard, Task B) que evalua SMS o llamadas sospechosas y devuelve un nivel de riesgo con recomendaciones de actuacion.

La relevancia actual reside en su enfoque de despliegue: el adaptador se fusiona con el modelo base y se convierte a un formato MediaPipe LLM Inference cuantizado int4 (1,67 GB) que se ejecuta en CPU de Android. El autor reporta entrenamiento en una T4 gratuita durante 70 minutos, con un pico de 8 GB de VRAM y un coste de computo de 0 rupias, lo que lo convierte en un ejemplo de ajuste fino de bajo coste para despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), ajuste fino con LoRA/QLoRA |
| Parametros totales | 2,6 mil millones (modelo base Gemma-2 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 en capas FFN e int8 en atencion (formato MediaPipe para Android); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | ingles, hindi (devanagari) e hinglish (registro mixto) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (adaptador LoRA), binario MediaPipe LLM Inference (modelo fusionado y cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Gemma-2 2B instruct, un transformer decoder-only de Google con 2,6 mil millones de parametros. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32 y 7 modulos de proyeccion, entrenado con QLoRA (cuantizacion del modelo base durante el entrenamiento) para reducir los requisitos de memoria. El entrenamiento se realizo en una GPU T4 gratuita durante aproximadamente 70 minutos, con un pico de 8 GB de VRAM.

El conjunto de datos es completamente sintetico y generado por codigo con semilla 2026: 1.500 filas (1.274 de entrenamiento y 226 de evaluacion), sin datos reales de clientes. La composicion por registro linguistico es 36,9% ingles, 24,0% hindi en devanagari y 39,1% hinglish. El dataset incorpora ruido de reconocimiento automatico del habla en las entradas hinglish (minusculas, signos de interrogacion omitidos, errores como "aadhar" o "pasbuk", muletillas como "haan" o "accha"), mientras que las salidas objetivo permanecen limpias. Se incluyen trampas de umbral (9999, 10000 y 10001 rupias para decidir entre Bank Mitra y sucursal; 199999, 200000, 200001 y 250000 para el credito KCC sin garantia) con plantillas de frase identicas a ambos lados del umbral, forzando al modelo a aprender el numero y no la formulacion. El 49,7% de los prompts del asistente incluyen un fragmento verificado de normativa RBI y el 30% de estos anaden un fragmento distractor. Un 16% de las filas son trampas de abtencion que el modelo debe rechazar. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto bilingue: responde simultaneamente en ingles y en hindi devanagari en cada turno, en formato listo para sintesis de voz.
- Comprension de hinglish coloquial con ruido de transcripcion: tolera errores tipicos de reconocimiento automatico del habla.
- Clasificacion de intencion bancaria en cinco categorias: WITHDRAW, TRANSFER, PASSBOOK_DBT, LOAN_KCC y NONE.
- Extraccion de importes: devuelve el campo suggestedAmountInr cuando la consulta lo permite.
- Deteccion de estafas: clasifica SMS o descripciones de llamadas en SAFE, CAUTION o HIGH_RISK con explicacion y consejo de actuacion en ambos idiomas.
- Abtencion controlada: rechaza consultas fuera de alcance (saldo exacto de cuenta, preguntas medicas) mediante el campo abstained.
- Salida JSON estricta: ambos contratos de salida estan definidos y el modelo se entrena para respetarlos.
- No soporta tool calling, function calling generico, agentes multi-paso, vision ni audio segun la informacion disponible.

## Casos de uso

- Asistencia bancaria offline en zonas rurales: la aplicacion Android ejecuta el modelo en CPU sin conexion, de modo que un usuario puede preguntar por limites de retirada en un Bank Mitra y recibir respuesta en su idioma aunque no haya cobertura.
- Deteccion de estafas por OTP en el dispositivo: el modelo evalua el texto de un SMS o la descripcion de una llamada y devuelve el nivel de riesgo con instrucciones de denuncia al 1930; al ejecutarse localmente, el contenido sensible no sale del telefono.
- Clasificacion de intencion para enrutado en aplicaciones financieras: el campo task permite dirigir al usuario al flujo correcto (retirada, transferencia, consulta de cartilla, credito KCC) sin intervencion humana.
- Soporte de voz a texto a voz: la doble respuesta en ingles y devanagari esta pensada para ser leida por un sintetizador, lo que facilita interfaces conversacionales para usuarios con baja alfabetizacion digital.
- Formacion de agentes bancarios (Bank Mitras): el modelo puede usarse como ayuda de consulta rapida en el punto de atencion para verificar umbrales normativos y limites de operacion.
- Filtrado previo de mensajes en aplicaciones de banca: integrado detras de un filtro de reglas, el modelo puede marcar mensajes sospechosos antes de que el usuario interactue con ellos, con una capa determinista de respaldo si la salida JSON no parsea.
- Prototipado de asistentes de inclusion financiera en otros mercados: la canalizacion de generacion de dataset sintetico, entrenamiento QLoRA y conversion a MediaPipe es reutilizable para adaptar el enfoque a otras normativas.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas sobre el conjunto de evaluacion reservado (226 filas), segun la informacion disponible:

| Metrica | Resultado |
|---|---|
| Recall de deteccion de estafas | 100% |
| Abtencion segura | 100% |
| Precision de intencion | 98,5% |
| Falsas alarmas de estafa | 0 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en dispositivo: modelo fusionado y cuantizado en formato MediaPipe LLM Inference (int4 en FFN, int8 en atencion) con un tamano de 1,67 GB, ejecutable en CPU de Android.
- Adaptador LoRA: 83 MB en safetensors, requiere cargar el modelo base Gemma-2 2B para su uso con la libreria PEFT.
- VRAM para el modelo base sin cuantizar: aproximadamente 5-6 GB en fp16; cabe en GPU de consumo como RTX 3060 de 12 GB, RTX 4070 o RTX 4090.
- Entrenamiento: pico de 8 GB de VRAM con QLoRA, validado en una T4 gratuita.
- Opciones de despliegue: MediaPipe LLM Inference para Android; llama.cpp u Ollama para el modelo base con el adaptador fusionado; vLLM o TGI para servir el modelo fusionado en servidor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| BankSathi Gemma-2 2B | 2,6 B | no disponible | en, hi, hinglish | Gemma | Asistente bancario y antistafas offline |
| google/gemma-2-2b-it | 2,6 B | no disponible | multilingue | Gemma | Modelo general de instrucciones |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | multilingue | Apache 2.0 | Modelo general pequeno |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | multilingue | Llama 3.2 | Modelo general pequeno |

La comparativa con modelos generales es limitada porque BankSathi esta especializado en un dominio y formato de salida concretos; su ventaja es la salida JSON bilingue y el despliegue en CPU Android, mientras que los modelos generales ofrecen mayor contexto y cobertura idiomatica pero no garantizan el contrato de salida ni el rendimiento en el dominio bancario indio.

## Limitaciones y advertencias

- No es asesoramiento financiero: el propio autor advierte que el modelo puede equivocarse y que la normativa RBI cambia; las respuestas deben confirmarse con la sucursal bancaria.
- Dependencia de capas externas: en la aplicacion, un filtro de reglas de estafa se ejecuta antes del modelo y una respuesta determinista de respaldo gestiona cualquier salida que no parsee como JSON; el autor indica explicitamente que no debe desplegarse sin ambas capas.
- Dataset sintetico de solo 1.500 filas: aunque las metricas reportadas son altas, el conjunto de evaluacion es pequeno (226 filas) y generado por el mismo codigo que el de entrenamiento, lo que puede inflar los resultados.
- Cobertura limitada a tres registros linguisticos (ingles, hindi, hinglish) y a un dominio muy acotado; no es un modelo general.
- Riesgo de alucinacion en cifras y umbrales normativos si la consulta cae fuera de los patrones vistos en entrenamiento.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google, que imponen restricciones y obligaciones de atribucion.
- El repositorio ocupa 52,8 GB, lo que incluye el modelo fusionado y los artefactos de entrenamiento; el adaptador en si es de 83 MB.
- No se dispone de informacion sobre sesgos especificos medidos, latencia en produccion ni comportamiento fuera del conjunto de evaluacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nobleimposter/banksathi-gemma2-2b
- Repositorio GitHub: https://github.com/0xr4j/banksathi
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/nobleimposter/banksathi-demo
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
