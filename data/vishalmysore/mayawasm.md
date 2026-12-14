# VishalMysore/mayaWasm

## Resumen

Maya v0.2 para navegador (mayaWasm) es una exportación ONNX del modelo VishalMysore/maya, un clasificador binario de tipo sí/no construido sobre un fine-tune de DeBERTa-v3-large con 435 millones de parámetros. El autor lo describe como una "puerta sí/no" (yes/no gate) orientada a tareas de guardrail: determinar si un enunciado dado es respondido afirmativamente por un texto de contexto. Esta versión está empaquetada específicamente para ONNX Runtime Web, con cuantización int8 weight-only, de modo que la inferencia se ejecuta íntegramente en el navegador mediante WebAssembly.

El interés de esta ficha está en su formato de despliegue más que en el modelo en sí: un grafo único de aproximadamente 600 MB, dividido en partes de 24 MiB con un manifiesto que incluye hashes SHA-256, tokenizador en JavaScript y una fórmula explícita para convertir los logits en probabilidad. Esto permite usar un clasificador de 435M parámetros sin backend, sin GPU y sin enviar datos a un servidor, algo relevante para aplicaciones de verificación de contenido en cliente.

La validación publicada es limitada pero concreta: 94,9 % de acierto frente al 95,3 % del modelo PyTorch original sobre 256 respuestas etiquetadas a mano, con una única respuesta que cambia de etiqueta. El autor advierte de que el modelo se equivoca aproximadamente en una de cada ocho respuestas de juicio, por lo que no debe usarse como único control de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large fine-tune), exportado como grafo ONNX único |
| Parámetros totales | 435 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada `[batch, seq]`; el límite concreto no se especifica) |
| Tipos de cuantización | int8 weight-only (MatMulNBits con bloque 128, embeddings int8) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data` dividido en 24 partes de 24 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de DeBERTa-v3-large, un transformer encoder con atención desacoplada, convertido en un clasificador de dos clases. La entrada es un par `(text, statement)` codificado con el tokenizador del modelo, y la salida son dos logits. La probabilidad de "sí" se calcula como `sigmoid((logits[:, 0] - logits[:, 1]) / temperature)` con temperatura 1,65, un detalle de calibración que el autor expone explícitamente en la model card.

La exportación a ONNX aplica cuantización int8 weight-only con MatMulNBits (bloque de 128) y embeddings en int8, lo que reduce el artefacto a unos 600 MB. El paquete se distribuye troceado en partes de 24 MiB más un `manifest.json` con el tamaño total y el SHA-256 de cada parte, pensado para servirse desde CDN o GitHub Pages. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; al ser un clasificador, lo habitual sería entrenamiento supervisado, pero no está confirmado.

## Capacidades

- Clasificación binaria sí/no: dado un texto de contexto y un enunciado, estima la probabilidad de que el enunciado quede respaldado por el texto.
- Función de guardrail: pensado como filtro previo o posterior en pipelines de generación, no como generador de texto.
- Inferencia en navegador: ejecutable con ONNX Runtime Web y WebAssembly, sin backend ni GPU.
- Tokenización en cliente: incluye `tokenizer.json` y una implementación JavaScript que reproduce los ids del tokenizador de Python.
- Verificación de integridad: manifiesto con SHA-256 por parte para validar la descarga.
- No soporta tool calling, agentes, visión, audio ni generación de texto.
- Multilingüe: no; solo inglés.

## Casos de uso

- Guardrail en aplicaciones web sin backend: el modelo se carga en el navegador del usuario y filtra afirmaciones antes de enviarlas a una API de generación, evitando coste de servidor y exposición de datos.
- Verificación de respuestas de un RAG en cliente: comprobar si la respuesta propuesta está respaldada por el fragmento recuperado, marcando discrepancias antes de mostrarla al usuario.
- Moderación de formularios y encuestas: clasificar respuestas abiertas como afirmativas o no respecto a una declaración canónica, con la ventaja de que el texto no sale del dispositivo.
- Filtro de preguntas frecuentes: decidir si la consulta del usuario coincide semánticamente con una entrada del FAQ y derivar solo los casos negativos a un modelo mayor.
- Evaluación de calidad de resúmenes: comprobar si cada frase del resumen está implicada por el documento original, como métrica automática ligera en CI.
- Demostraciones y prototipos offline: la demo pública en GitHub Pages sirve para validar el flujo completo de descarga, tokenización e inferencia en el navegador sin infraestructura.
- Etiquetado asistido en anotación: preetiquetar pares texto/enunciado para que un humano revise solo los casos de baja confianza.

## Benchmarks y rendimiento

| Métrica | mayaWasm (ONNX int8) | Maya v0.2 (PyTorch) |
|---|---|---|
| Acierto en 256 respuestas etiquetadas a mano | 94,9 % | 95,3 % |
| Respuestas que cambian de etiqueta | 1 | referencia |
| Cambio máximo de probabilidad | 0,06 | referencia |
| Coincidencia de ids de tokenizador JS vs. Python (33 ítems) | exacta | referencia |
| Diferencia máxima de probabilidad JS vs. PyTorch | 0,03 | referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM: no aplica en el escenario objetivo; la inferencia ocurre en CPU dentro del navegador vía WebAssembly.
- Memoria del cliente: el artefacto pesa unos 600 MB, por lo que el navegador necesita espacio y ancho de banda suficientes; conviene cachearlo con Service Worker.
- GPU: no se requiere GPU dedicada. Para servir el modelo desde un backend con ONNX Runtime sí sería recomendable una GPU de inferencia (T4, L4, A10), aunque no hay datos publicados de throughput.
- GPU de consumo: irrelevante para el caso de uso principal; en local se puede ejecutar con ONNX Runtime en CPU.
- Despliegue: ONNX Runtime Web (WASM), servidor estático o CDN para las partes; también ONNX Runtime en Python para validación.
- Latencia y throughput: no disponibles. La model card solo reporta precisión y diferencias de probabilidad, no tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Despliegue |
|---|---|---|---|---|---|
| mayaWasm (esta ficha) | 435 M | no disponible | Clasificación sí/no (guardrail) | Apache 2.0 | ONNX int8 en navegador |
| VishalMysore/maya v0.2 | 435 M | no disponible | Clasificación sí/no | Apache 2.0 (con caveat de datos) | PyTorch |
| VishalMysore/maya v0.1 | no disponible | no disponible | Clasificación sí/no | Apache 2.0 | Artefacto de 161 MB |
| DeBERTa-v3-large-zeroshot-v2.0-c | ~435 M | 512 tokens (arquitectura base) | Clasificación zero-shot NLI | MIT (según el autor de Maya) | PyTorch / ONNX |

La comparación con modelos generativos no es pertinente: mayaWasm no genera texto. Frente a la versión PyTorch, la diferencia medida es de 0,4 puntos de acierto en la muestra de 256 ejemplos.

## Limitaciones y advertencias

- Tasa de error declarada por el autor: aproximadamente una de cada ocho respuestas de juicio es incorrecta; no debe ser el único control de seguridad.
- Solo inglés; no hay soporte multilingüe documentado.
- Licencia Apache 2.0 en el artefacto, pero el modelo base incluye en sus versiones sin sufijo "-c" datos con licencia no comercial; el autor recomienda revisar la model card del base antes de un uso comercial y sugiere reentrenar sobre `deberta-v3-large-zeroshot-v2.0-c`.
- Tamaño de descarga elevado para un cliente web (unos 600 MB en 24 partes); requiere gestión de caché y validación de hashes.
- La calibración depende de la temperatura 1,65; alterarla cambia las probabilidades sin reentrenar.
- No hay datos publicados sobre sesgos, robustez ante dominios fuera de distribución ni comportamiento con entradas largas.
- El repositorio registra 0 descargas y 0 likes, y no hay información de terceros que valide los resultados más allá de la evaluación del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VishalMysore/mayaWasm
- Modelo base: https://huggingface.co/VishalMysore/maya
- Demo en navegador: https://vishalmysore.github.io/maya/
- Código, tests y evaluación: https://github.com/vishalmysore/maya
