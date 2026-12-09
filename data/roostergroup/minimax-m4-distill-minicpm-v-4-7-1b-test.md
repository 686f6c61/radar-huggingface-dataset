# RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test

## Resumen

MiniMax-M4-Distill-MiniCPM-V-4.7-1B es un modelo de lenguaje y vision de aproximadamente 1.554 millones de parametros, publicado por RoosterGroup como un experimento de destilacion del modelo MiniMax-M4 hacia la arquitectura MiniCPM-V-4.7-1B de OpenBMB. El proceso de destilacion se ha realizado exclusivamente sobre la torre de texto mediante LoRA SFT (r=16, alpha=32, 10,2 millones de parametros entrenables), dejando intacta la torre de vision. El resultado es un modelo compacto orientado a comportamiento de asistente con uso de herramientas, no a conocimiento enciclopedico.

El modelo parte de una ventana de contexto nativa de 262.144 tokens, una cifra notable para su tamano, y mantiene el vocabulario de 248.000 tokens del modelo base. Se distribuye en formato safetensors en fp16 con el layout completo de VLM, y existe una variante GGUF publicada en un repositorio separado. La licencia es la MiniCPM Model License, que restringe el uso comercial segun sus terminos.

La relevancia de esta ficha radica en su caracter de prueba de concepto: se trata de un "test build" que el propio autor etiqueta explicitamente como material de evaluacion y no para produccion. Aun asi, ilustra una tecnica reproducible de destilacion de bajo coste (201 registros, ~10 CNY de presupuesto de API, una RTX 2070 de 8 GB) y documenta con honestidad sus limitaciones, lo que lo convierte en un caso de estudio util para investigadores interesados en destilacion de modelos grandes a modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | minicpmv4_7 (transformer multimodal, torre de vision + backbone de texto) |
| Parametros totales | 1.554.476.272 (~1,55B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (max_position_embeddings=262144, sin YaRN) |
| Tipos de cuantizacion | fp16 en safetensors; variante GGUF disponible en repositorio separado |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | minicpm-model-license (license: other) |
| Formato de pesos | safetensors (model.safetensors, 3,1 GB), GGUF en repo aparte |
| Vocabulario | 248.000 tokens |
| Parametros entrenables (LoRA) | 10,2 millones (r=16, alpha=32) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal que hereda la arquitectura MiniCPM-V-4.7-1B: una torre de vision (no modificada en este proceso) acoplada a un backbone de texto de aproximadamente 1,55B parametros. La destilacion se aplico unicamente sobre el backbone de texto mediante LoRA SFT con rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP, lo que supone 10,2 millones de parametros entrenables. El entrenamiento se ejecuto en fp16 sobre una unica GPU RTX 2070 de 8 GB, durante 2 epocas para el adaptador base y 3 epocas (150 pasos) para la variante v2.

Los datos de destilacion proceden del modelo profesor MiniMax-M4, muestreado en su configuracion de pensamiento por defecto, con 201 registros utiles de 204 solicitados (unos 10 CNY de presupuesto de API). La mezcla de datos es aproximadamente 60% conversacion cotidiana y 40% prompts de codigo, agenticos y frontend-3D, lo que sesga el modelo hacia comportamiento de asistente con herramientas en lugar de pregunta-respuesta enciclopedica. La variante v2 incorpora el chain-of-thought del profesor dentro de las etiquetas think, con la mitad de muestras solo-respuesta para que el interruptor enable_thinking funcione en ambos sentidos; el CoT se limito a 1280 tokens durante el entrenamiento (mediana de ~280 tokens en inferencia) para caber en la GPU de 8 GB.

## Capacidades

- Generacion de texto conversacional multi-turno en chino e ingles.
- Razonamiento de cadena de pensamiento en la variante v2 mediante el interruptor enable_thinking (el adaptador base no soporta thinking).
- Llamada a herramientas en formato nativo MiniCPM: `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Comportamiento agentico y de asistente con herramientas, favorecido por la mezcla de datos de entrenamiento.
- Generacion de codigo y prompts de frontend-3D (sesgo explicito del dataset).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision heredada del modelo base.
- Capacidad de resumen y sintesis en contextos largos, aprovechando la ventana de 262.144 tokens.
- No soporta audio ni otras modalidades mas alla de imagen y texto.

## Casos de uso

- Agente local de bajo coste: el modelo cabe en una GPU de 8 GB y puede actuar como agente que decide cuando invocar herramientas, adecuado para prototipos y entornos con recursos limitados.
- Resumen de documentos largos: su ventana nativa de 262.144 tokens permite procesar contratos, informes o transcripciones extensas sin chunking, aunque la calidad de salida decae en respuestas muy largas.
- Asistente de codigo en editor: con 40% de datos de codigo y soporte de tool calling, puede integrarse en flujos de autocompletado o explicacion de fragmentos, siempre con un proxy que traduzca el formato nativo a OpenAI tool_calls.
- Generacion de prototipos de interfaz: el sesgo hacia prompts de frontend-3D lo hace util para generar esqueletos de UI o descripciones de componentes a partir de bocetos de imagen.
- Evaluacion de tecnicas de destilacion: sirve como banco de pruebas reproducible para investigadores que quieran replicar el pipeline LoRA SFT sobre un modelo base multimodal.
- Chatbot de atencion al cliente en chino o ingles: puede gestionar conversaciones multi-turno con contexto largo, aunque su escala de 1B limita la profundidad de las respuestas.
- Clasificacion y extraccion de informacion sobre imagenes: la torre de vision intacta permite tareas de image-text-to-text como descripcion de capturas o extraccion de datos de formularios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos mas overhead de activaciones y KV cache; en la practica, unos 4-6 GB para contextos moderados.
- El entrenamiento se realizo en una RTX 2070 de 8 GB, lo que confirma que la inferencia y el fine-tuning caben en GPUs consumer de gama media.
- GPU recomendadas: RTX 2070/3060/4060 (8 GB) como minimo; RTX 4090 o A100/H100 para contextos largos cercanos a los 262.144 tokens, donde el KV cache crece de forma significativa.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16; con cuantizacion GGUF puede reducirse aun mas.
- Opciones de despliegue: transformers (con trust_remote_code=True), llama.cpp/llama-server mediante los pesos GGUF del repositorio separado, y cualquier runtime compatible con safetensors. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor advierte que la salida larga se degrada mas alla de unos cientos de tokens, por lo que conviene limitar max_new_tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniMax-M4-Distill-MiniCPM-V-4.7-1B | ~1,55B | 262.144 | minicpm-model-license | Destilado de MiniMax-M4, LoRA SFT, solo texto destilado |
| MiniCPM-V-4.7-1B (base) | ~1B | 262.144 | minicpm-model-license | Modelo original de OpenBMB, sin destilacion |
| MiniMax-M4 (profesor) | no disponible | no disponible | no disponible | Modelo de referencia del que se destila; escala muy superior |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor etiqueta explicitamente el repositorio como "test build" y "for evaluation, not for production".
- El adaptador base no soporta chain-of-thought: enable_thinking=true produce un bloque think vacio o degenerado; solo la variante v2 lo soporta.
- Las llamadas a herramientas requieren un empujon explicito en el prompt; si no se nombra la herramienta, el modelo puede responder en prosa. Ademas, llama.cpp no tiene parser para el formato nativo, por lo que hace falta un proxy que lo convierta a OpenAI tool_calls.
- La escala de 1B degrada la salida de formato largo mas alla de unos cientos de tokens; debe tratarse como agente o resumidor local rapido, no como sustituto del profesor.
- El CoT de la variante v2 es corto (mediana ~280 tokens) porque el entrenamiento se limito a 1280 tokens por restricciones de hardware.
- Riesgo de alucinacion inherente a la escala y a la mezcla de datos orientada a agentes, no a conocimiento factual.
- Idiomas limitados a chino e ingles; no se garantiza comportamiento en castellano.
- La licencia minicpm-model-license impone restricciones al uso comercial; es necesario revisar sus terminos antes de cualquier despliegue productivo.
- El modelo se entreno con solo 201 registros, lo que limita la diversidad y cobertura de comportamientos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test
- Pesos GGUF: https://huggingface.co/RoosterGroup/MiniMax-M4-Distill-MiniCPM-V-4.7-1B-test-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
