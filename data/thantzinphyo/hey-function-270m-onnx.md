# thantzinphyo/Hey-Function-270M-ONNX

## Resumen

Hey-Function-270M-ONNX es la exportacion a ONNX del modelo Hey-Function-270M v2, un agente de function calling de 270 millones de parametros desarrollado por thantzinphyo a partir de `google/functiongemma-270m-it`. El modelo esta especializado en generar llamadas a funciones (tool calling) en birmano (escritura Unicode), ingles y code-switching entre ambos idiomas, pensado para ejecutarse en el dispositivo (on-device) y en navegador mediante Transformers.js con WebGPU o WASM.

Su relevancia radica en dos factores: por un lado, cubre un nicho poco atendido como es el function calling en birmano, un idioma de bajos recursos; por otro, su tamano de 270M parametros y sus variantes cuantizadas (q4f16 de 425,7 MB, fp16 de 569,9 MB y q4 de 801,1 MB) permiten desplegarlo integramente en navegador sin servidor, con una demo publica en Hugging Face Spaces.

El modelo fue ajustado sobre el dataset Hey-Function-Burmese (100.705 filas, 96 herramientas) y la exportacion ONNX ha sido verificada frente a los logits de PyTorch FP32 con una diferencia maxima absoluta de 0,00007 y una similitud coseno de 1,000000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3 text, segun tag `gemma3_text`) |
| Parametros totales | 270M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16, fp16, q4 (variantes ONNX incluidas en el repo) |
| Idiomas soportados | Birmano (my, Unicode), ingles (en) y code-switching my-en |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | ONNX (model_q4f16.onnx, model_fp16.onnx, model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo base es `google/functiongemma-270m-it`, un transformer decoder-only de la familia Gemma 3 orientado a generacion de texto y function calling. Sobre el se ha realizado un fine-tuning supervisado con el dataset `thantzinphyo/Hey-Function-Burmese`, compuesto por 100.705 filas y 96 herramientas definidas, orientado a que el modelo emita llamadas a funciones correctas en birmano, ingles y mezcla de ambos.

La exportacion a ONNX se ha validado numericamente contra la implementacion PyTorch FP32 del modelo v2: la diferencia maxima absoluta entre logits es de 0,00007 y la similitud coseno es 1,000000. Para la variante fp16 la similitud coseno reportada es 0,9967. Las tres variantes cuantizadas superan 3/3 pruebas de exactitud en sondas en birmano. El autor publica ademas un estudio de ablacion en el repositorio de GitHub asociado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y function calling estructurado: emite llamadas a funciones en formato JSON segun el esquema de herramientas proporcionado en el prompt.
- Soporte de tool calling con 96 herramientas definidas en el dataset de entrenamiento.
- Capacidad de agente en un solo paso: el modelo recibe la definicion de herramientas y el mensaje del usuario y devuelve la llamada a funcion correspondiente.
- Multilingue: birmano en escritura Unicode, ingles y code-switching entre ambos.
- Ejecucion on-device en navegador mediante Transformers.js con backend WebGPU (q4f16, fp16) o WASM CPU (q4).
- Plantilla de chat con roles `developer` y `user`, con inyeccion de fecha/hora y definicion de herramientas en el mensaje de sistema.
- Generacion determinista recomendada (`do_sample: false`) con tokens EOS especificos (1, 50, 106) para el formato de function calling.

## Casos de uso

- Asistentes de voz o chat en birmano en el navegador: el modelo puede interpretar ordenes en birmano y traducirlas a llamadas a funciones (enviar mensajes, crear recordatorios, consultar datos) sin necesidad de backend, gracias a sus 270M parametros y a las variantes ONNX de 425,7 MB (q4f16) o 801,1 MB (q4).
- Automatizacion de mensajeria multiplataforma: con herramientas como `send_chat_message` (Viber, Messenger, Telegram, WhatsApp), el modelo extrae plataforma, destinatario y mensaje de una frase en birmano o code-switching y genera la llamada JSON lista para ejecutar.
- Aplicaciones web progresivas (PWA) sin servidor: la variante q4 con backend WASM permite function calling en navegadores sin WebGPU, util para entornos corporativos con restricciones de red o privacidad.
- Prototipado rapido de agentes para idiomas de bajos recursos: investigadores pueden evaluar el comportamiento de function calling en birmano con un modelo pequeno antes de escalar a modelos mayores, usando el estudio de ablacion publicado en GitHub.
- Educacion y demos interactivas: la demo publica en Hugging Face Spaces (WebGPU/WASM) sirve como ejemplo reproducible de inferencia en navegador para talleres y cursos sobre IA on-device.
- Filtrado y enrutado de intenciones en aplicaciones locales: el modelo puede clasificar una peticion del usuario y seleccionar la herramienta adecuada entre un conjunto definido, con latencia baja al ejecutarse en GPU integrada o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de verificacion reportados por el autor son:

| Prueba | Resultado |
|---|---|
| Diferencia maxima absoluta de logits ONNX FP32 vs PyTorch FP32 | 0,00007 |
| Similitud coseno ONNX FP32 vs PyTorch FP32 | 1,000000 |
| Similitud coseno ONNX fp16 vs PyTorch FP32 | 0,9967 |
| Sondas en birmano (q4f16, fp16, q4) | 3/3 Exact Match en cada variante |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para q4f16 (425,7 MB de pesos mas overhead), 0,6-0,7 GB para fp16 (569,9 MB) y 0,8-1,0 GB para q4 (801,1 MB).
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integrada o dedicada); en servidor no se especifican requisitos, pero por tamano cabe en cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU moderna, e incluso en CPU via WASM con la variante q4.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con `device: "webgpu"` y `dtype: "q4f16"` o `"fp16"`, o `device: "wasm"` con `dtype: "q4"`; tambien es desplegable con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hey-Function-270M-ONNX | 270M | No disponible | Function calling my/en, on-device | Gemma | Hugging Face (ONNX) |
| google/functiongemma-270m-it (base) | 270M | No disponible | Function calling general | Gemma | Hugging Face |
| Hey-Function-270M (v2, PyTorch) | 270M | No disponible | Function calling my/en | Gemma | Hugging Face |

La comparativa se limita al modelo base y a la version PyTorch del mismo proyecto, ya que no se han identificado en la informacion disponible otros modelos de function calling especializados en birmano con los que comparar. Frente al modelo base de Google, la diferencia principal es el fine-tuning especifico en birmano y code-switching con 96 herramientas, y la disponibilidad de exportaciones ONNX listas para navegador.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de un modelo Gemma y entrenarse con un dataset propio, puede heredar sesgos del modelo base y del dataset.
- Riesgo de alucinacion: al ser un modelo de 270M parametros especializado en function calling, puede generar llamadas a funciones con argumentos incorrectos o inventados, especialmente fuera de las 96 herramientas vistas en entrenamiento; se recomienda validar el JSON de salida antes de ejecutarlo.
- Limitaciones de contexto o idioma: solo se declaran birmano e ingles; no hay datos sobre la longitud de contexto soportada ni sobre el rendimiento en otros idiomas.
- Restricciones de licencia: la licencia Gemma Terms of Use impone condiciones especificas para uso comercial y redistribucion; es necesario revisar los terminos antes de integrar el modelo en productos.
- Caveats para produccion: el modelo esta pensado para function calling de un solo paso; no se documenta soporte multi-turno complejo ni razonamiento encadenado. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion. La generacion determinista con tokens EOS especificos (1, 50, 106) es un requisito del formato, no un comportamiento por defecto de todos los entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thantzinphyo/Hey-Function-270M-ONNX
- Dataset Hey-Function-Burmese: https://huggingface.co/datasets/thantzinphyo/Hey-Function-Burmese
- Demo en navegador (WebGPU/WASM): https://huggingface.co/spaces/thantzinphyo/Hey-Function-270M-Demo
- Codigo y estudio de ablacion: https://github.com/thantzinphyo-gg/Hey-Function-Burmese
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Version PyTorch del modelo: https://huggingface.co/thantzinphyo/Hey-Function-270M
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
