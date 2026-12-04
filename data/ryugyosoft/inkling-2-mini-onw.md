# ryugyosoft/Inkling-2-Mini-onw

## Resumen

Inkling 2 Mini onw es una conversión del modelo Inkling 2 Mini de Thinking Machines, adaptada por ryugyosoft para ejecutarse en las unidades de procesamiento neuronal (NPU) de Intel mediante la aplicación onw. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 26 000 millones de parámetros totales, de los cuales se activan 8 de sus 128 expertos por token. Su rasgo arquitectónico más distintivo es una estructura en bucle: las 12 capas centrales se repiten 3 veces, de modo que cada token atraviesa el equivalente a 48 capas de cómputo.

La conversión parte del cuantizado UD-Q4_K_M publicado por Unsloth en formato GGUF y reorganiza los pesos para el motor onw: los expertos, que suponen la mayor parte del modelo, se cuantizan a INT4 y se ejecutan en la NPU, mientras que la atención, el enrutador y el control del bucle permanecen en CPU con cuantización Q8. El resultado ocupa 14,1 GB y funciona en cualquier NPU Intel desde la generación Meteor Lake (NPU 3720), con un rendimiento de referencia de unos 5,5 tokens por segundo en un Core Ultra 9 285HX de Arrow Lake.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un MoE de 26 000 millones de parámetros en hardware de PC con NPU integrada, sin GPU dedicada, manteniendo un contexto de hasta 65 536 tokens y soporte de modo de razonamiento y llamada a herramientas. Está pensado para desarrolladores que quieran desplegar inferencia local en equipos Intel con Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con estructura en bucle (12 capas centrales repetidas 3 veces; 48 capas efectivas por token) |
| Parametros totales | 26 000 millones (26B) |
| Parametros activos | 8 de 128 expertos por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | Hasta 65 536 tokens |
| Tipos de cuantizacion | INT4 para expertos (escala y mínimo por fila, tras rotación de Hadamard de 128 dimensiones); Q8 para proyecciones de atención en CPU; existe variante NF4 para Lunar Lake en otro repositorio |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de onw: `experts.bin` + `experts.bin.json`, `cpu.bin` + `cpu.json`, `kv.json`, `engine.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 128 expertos por capa y 8 activos por token. La innovación estructural es el bucle: las 12 capas intermedias se ejecutan tres veces, lo que da 48 capas de cómputo efectivas por token con solo 24 capas de pesos distintos (de ahí que el repositorio contenga 24 capas × 128 expertos). Los pesos originales están en formato NVFP4 con escalas fp8 cada 16 valores; la conversión aplica una rotación de Hadamard por bloques de 128 dimensiones antes de cuantizar a INT4 con escala y mínimo por fila, forma que la NPU de Intel lee de manera más eficiente en tiempo de ejecución.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La conversión conserva las proyecciones de atención en Q8 sin pérdida adicional y mide la fidelidad frente al GGUF de origen con una divergencia KL de 0,020 en la distribución de salida con un prompt de 600 tokens y de aproximadamente 0,004 durante la generación. El motor incorpora decodificación especulativa mediante coincidencia de n-gramas sobre el propio contexto de la conversación, con retroceso exacto cuando la predicción falla.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés.
- Razonamiento con modo de pensamiento configurable en cinco niveles de profundidad (none a high).
- Llamada a herramientas y funciones (tool calling), con integración mediante API compatible con OpenAI.
- Razonamiento multi-paso orientado a flujos de agente.
- Contexto largo de hasta 65 536 tokens para documentos extensos o historiales de conversación amplios.
- Ejecución local en NPU Intel sin GPU dedicada, con streaming de expertos desde SSD cuando la memoria es insuficiente.
- Sin capacidad de visión: el modelo no procesa imágenes.

## Casos de uso

- Asistente de escritorio local en portátiles Intel: el modelo se ejecuta íntegramente en la NPU y la CPU del equipo, sin GPU, lo que permite un asistente conversacional privado en un Core Ultra con 16 GB de RAM o más, con contexto configurado entre 8K y 16K tokens para maximizar los expertos residentes en memoria.
- Atención al cliente en japonés e inglés: la ventana de 65 536 tokens permite mantener historiales largos de conversación y documentación de producto en contexto, con respuestas en ambos idiomas sin cambiar de modelo.
- Automatización de agentes con herramientas: el soporte de tool calling y el modo de razonamiento por niveles permiten encadenar llamadas a APIs internas, consultas a bases de datos o ejecución de scripts, ajustando la profundidad de razonamiento según la complejidad de la tarea.
- Procesamiento de documentación técnica en local: resumen, extracción de datos y respuesta a preguntas sobre manuales extensos en japonés o inglés, aprovechando el contexto largo y la ejecución sin conexión para material confidencial.
- Generación de código asistida en entornos con restricciones de red: al exponerse como API compatible con OpenAI, puede conectarse a editores e IDE que ya soportan ese protocolo, manteniendo el código dentro de la máquina.
- Prototipado y evaluación de modelos MoE en hardware de consumo: investigadores que necesiten medir el comportamiento de un MoE de 26B con estructura en bucle pueden desplegarlo en un PC Intel estándar con la aplicación onw, sin aprovisionar GPU.
- Despliegue en flotas de equipos corporativos Intel: al requerir solo NPU y CPU, el modelo se puede distribuir en parques de portátiles empresariales con Meteor Lake o Arrow Lake sin adquirir hardware adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento medidos son de inferencia en hardware concreto:

| Métrica | Valor (Arrow Lake, Core Ultra 9 285HX, NPU 3720, Windows) |
|---|---|
| Generación de texto | Aproximadamente 5,5 tok/s (expertos en memoria) |
| Carga de prompt | Aproximadamente 15 s para 600 tokens |
| Descarga | 14,1 GB |
| Memoria utilizada | Aproximadamente 15 GB con todos los expertos en RAM |
| Generación en Lunar Lake 16 GB (variante NF4) | Aproximadamente 10 tok/s |

## Requisitos de hardware

- Memoria: aproximadamente 15 GB de RAM para mantener todos los expertos en memoria; con menos memoria, el motor lee los expertos desde SSD bajo demanda.
- NPU: cualquier NPU Intel desde Meteor Lake y Arrow Lake (NPU 3720) en adelante; en Lunar Lake y posteriores se recomienda la variante NF4 por mayor fidelidad con velocidad similar.
- GPU: no se requiere GPU dedicada; el cómputo se reparte entre NPU (expertos) y CPU (atención, enrutador y control del bucle).
- Almacenamiento: 14,1 GB de descarga; se recomienda SSD para el modo de streaming de expertos.
- Despliegue: aplicación onw versión 3.7.0 o superior, con servidor integrado y API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Ajuste de contexto: en equipos de 16 GB se recomienda fijar el contexto entre 8K y 16K tokens para que quepan más expertos en memoria y aumente la velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini onw (esta ficha) | 26B totales, 8/128 expertos activos | 65 536 | INT4 (expertos) + Q8 (CPU) | Apache-2.0 | Hugging Face, formato onw para NPU Intel |
| Inkling 2 Mini (original, Thinking Machines) | 26B totales, 8/128 expertos activos | No disponible en la información proporcionada | No disponible | Apache-2.0 | Hugging Face |
| Inkling 2 Mini GGUF (Unsloth) | 26B totales, 8/128 expertos activos | No disponible en la información proporcionada | UD-Q4_K_M y otras variantes GGUF | Apache-2.0 | Hugging Face, para llama.cpp y derivados |
| Inkling 2 Mini nf4-onw (ryugyosoft) | 26B totales, 8/128 expertos activos | No disponible en la información proporcionada | NF4 | Apache-2.0 | Hugging Face, orientado a Lunar Lake y posteriores |

## Limitaciones y advertencias

- Solo soporta japonés e inglés; el rendimiento en castellano no está validado y previsiblemente será inferior.
- No procesa imágenes ni audio: únicamente texto.
- La cuantización INT4 de los expertos introduce una divergencia medible frente al modelo original (KL de 0,020 en prompt y 0,004 en generación); para tareas sensibles a la fidelidad exacta conviene valorar la variante NF4.
- El formato de pesos es propietario de onw y no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue a la aplicación onw en Windows sobre NPU Intel.
- Con menos de 15 GB de RAM, el streaming de expertos desde SSD puede degradar la latencia de forma notable.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez para este modelo ni para su base; deben asumirse los riesgos habituales de un modelo generativo.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la ficha no incluye garantías del autor sobre el comportamiento en producción; se recomienda evaluar con datos propios antes de desplegar.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Inkling-2-Mini-onw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Aplicación onw: https://huggingface.co/ryugyosoft/onw
- Variante NF4 para Lunar Lake: https://huggingface.co/ryugyosoft/Inkling-2-Mini-nf4-onw
