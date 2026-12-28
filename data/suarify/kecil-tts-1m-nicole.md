# Suarify/kecil-tts-1m-nicole

## Resumen

kecil-tts-1m-nicole es un modelo de texto a voz (TTS) en malayo de Malasia desarrollado por Suarify, distribuido como una red convolucional compacta cuantizada a INT8 en formato ONNX. Forma parte de la familia Kecil, orientada a síntesis de voz de un solo hablante femenino sintético (voz "Nicole") con un presupuesto de pesos inferior a 1 MB: el fichero `onnx/model_quantized.onnx` ocupa 993.584 bytes.

El modelo no acepta texto directamente: trabaja a nivel de fonemas. La entrada consiste en una secuencia de identificadores de fonemas (`input_ids`, int64) con un cero en cada extremo y un valor escalar de velocidad (`speed`, float32). La salida es una forma de onda mono de 24 kHz en float32. El frontend fonético (el "Malay Kecil frontend") y el runtime quedan fuera del presupuesto del modelo y deben aportarse por separado.

Su relevancia radica en el despliegue extremo: al ocupar menos de 1 MB y ejecutarse en `transformers.js` sobre ONNX, puede correr íntegramente en el navegador y sin conexión tras la descarga, lo que lo hace adecuado para interfaces web ligeras, dispositivos embebidos y escenarios con presupuesto de memoria y ancho de banda muy reducido. Está licenciado bajo CC BY 4.0 y deriva del modelo base Suarify/kecil-tts-nicole-v0.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional compacta con cuatro bloques acústicos sustituidos por una red convolucional INT8 (según model card); parámetros exactos no disponibles |
| Parametros totales | No disponible (presupuesto de ~1 M; fichero ONNX de 993.584 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; longitud de secuencia de fonemas no especificada) |
| Tipos de cuantizacion | INT8 (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo de Malasia (ms) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), ejecutable con transformers.js |
| Frecuencia de salida | 24 kHz, mono, float32 |
| Entradas | `input_ids` (int64, [1, tokens]) y `speed` (float32, [1]) |
| SHA-256 del fichero | 3c79a78976cbd0012b30e4935ff3d7e755039ea07d91ee6ca7c0d4db237da30b |
| Modelo base | Suarify/kecil-tts-nicole-v0.2 |

## Arquitectura y entrenamiento

La model card describe una red convolucional compacta en la que una red convolucional INT8 reemplaza cuatro bloques acústicos. El modelo incorpora de forma directa en el grafo de inferencia el ajuste de temporización, tono y énfasis consonántico (ajuste "C" de 1,6), de modo que en tiempo de inferencia solo se necesitan los identificadores de fonemas y el valor de velocidad. El presupuesto de ~1 M de parámetros excluye el frontend compartido y el runtime.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, horas de audio, hablantes de origen), ni si se emplearon técnicas como RLHF, DPO o fine-tuning supervisado sobre la voz base. La versión v2 se construye sobre `Suarify/kecil-tts-nicole-v0.2`; la versión anterior de este mismo repositorio (revisión `6b403311d1bfdf3f5b77c9f1a7cdf88b7692a17e`) se mantiene accesible para reproducibilidad. No se mencionan innovaciones como decodificación especulativa ni atención lineal, que no aplican a este tipo de arquitectura convolucional de TTS.

## Capacidades

- Síntesis de voz femenina sintética en malayo de Malasia ("bahasa Melayu") a 24 kHz.
- Generación de forma de onda mono float32 a partir de una secuencia de identificadores de fonemas.
- Control de velocidad de habla mediante el parámetro escalar `speed`.
- Tono, temporización y énfasis consonántico (C 1,6) preintegrados en el grafo, sin parámetros adicionales de estilo.
- Ejecución en navegador y offline mediante `transformers.js` sobre ONNX, y en Python mediante el loader `kecil_tts`.
- Distribución como paquete npm (`@suarify/kecil-tts-1m`) con función `speak(texto, { voice: 'nicole' })` que incluye el frontend de texto a fonemas.
- No soporta tool calling, razonamiento multi-paso, visión, audio de entrada ni capacidades de agente: es un modelo estrictamente TTS.
- No es multilingüe: el único idioma declarado es `ms`.

## Casos de uso

- Avisos y notificaciones en aplicaciones web en malayo: el paquete npm expone `speak()` con el frontend incluido, de modo que el navegador puede generar avisos locutados sin enviar texto a ningún servidor, gracias a que los pesos ocupan menos de 1 MB y la inferencia es offline.
- Sistemas de megafonía o kioscos en dispositivos embebidos: el tamaño reducido del fichero ONNX (993.584 bytes) y la cuantización INT8 permiten ejecutar la síntesis en hardware con memoria limitada, sin GPU.
- Atención al cliente con respuestas cortas y guiones predefinidos: frases como saludos, confirmaciones o avisos de grabación (los tres ejemplos de la model card: saludo, aviso de repartidor y aviso legal de grabación) se sintetizan directamente desde el grafo con el control de velocidad.
- Aplicaciones de accesibilidad para lectores de pantalla en malayo: el modelo convierte texto fonemizado en voz inteligible con un presupuesto de cómputo mínimo, adecuado para integrarse en lectores que priorizan el consumo de batería.
- Prototipado de interfaces conversacionales en malayo: los desarrolladores pueden validar flujos de voz multi-turno usando la voz Nicole como voz sintética de referencia antes de pasar a un modelo TTS mayor.
- Generación de avisos de logística y reparto: la model card incluye un ejemplo específico de este dominio ("Rider kami tak jumpa rumah puan"), lo que hace viable generar mensajes de estado de pedido locutados en aplicaciones de entrega.
- Demos y pruebas de concepto en el navegador: el modelo se puede cargar con `transformers.js` desde un CDN o mediante el paquete npm, sin infraestructura de servidor, para demos de voz en malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye métricas objetivas como MOS (Mean Opinion Score), WER, RTF ni comparaciones numéricas frente a otros modelos TTS. Solo aporta tres muestras de audio de referencia (`samples/sample1.wav`, `sample2.wav` y `sample3.wav`) para evaluación auditiva cualitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX cuantizado a INT8 ocupa 993.584 bytes, por lo que el modelo cabe en cualquier dispositivo con memoria en el orden de megabytes, incluyendo CPU y navegadores.
- GPU recomendadas: no aplica; el modelo está pensado para CPU y ejecución en navegador. No se documentan requisitos de GPU (A100, H100 o RTX 4090 no son necesarias).
- Cabe en GPU de consumo: sí, con enorme holgura; de hecho, no requiere GPU.
- Opciones de despliegue: `transformers.js` (librería declarada en el repositorio), paquete npm `@suarify/kecil-tts-1m`, loader Python `kecil_tts` (`KecilTTS.from_pretrained("Suarify/kecil-tts-1m-nicole")`), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS convolucional).
- Latencia y throughput: no disponibles. No se documentan RTF ni tiempos de generación.
- Requisito adicional: hace falta el frontend fonético de malayo ("Malay Kecil frontend") con el estrés desactivado, la "r" preservada, diptongos con glide y variante de "a" final, más un cero al principio y al final de la secuencia de identificadores de fonemas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kecil-tts-1m-nicole | ~1 M (red convolucional INT8, fichero de 993.584 bytes) | No aplica; secuencia de fonemas | CC BY 4.0 | ONNX | Hugging Face, npm, GitHub |
| Suarify/kecil-tts-nicole-v0.2 | No disponible | No disponible | No disponible en la información | No disponible | Hugging Face (modelo base) |
| suarify/kecil-tts-js (voces originales de 8 MB) | No disponible (repositorio de ~8 MB) | No disponible | No disponible en la información | No disponible | GitHub |
| Otros modelos TTS abiertos en malayo | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información proporcionada modelos TTS comparables en malayo de Malasia con datos verificables de parámetros, contexto o rendimiento. La única comparación documentada es con las versiones anteriores de la propia familia Kecil (v0.2 y el repositorio de voces originales de 8 MB).

## Limitaciones y advertencias

- Es una voz sintética de malayo de Malasia: usarla fuera del idioma `ms` producirá resultados no válidos, y no hay soporte para otros idiomas declarado.
- La model card advierte explícitamente de revisar "de oído" nombres propios, palabras en inglés y cantidades, lo que indica riesgo de errores de pronunciación en esos casos.
- No es un modelo de texto a voz de extremo a extremo: requiere el frontend fonético Malay Kecil con una configuración específica (estrés desactivado, "r" preservada, diptongos con glide, "a" final) y ceros en los extremos de la secuencia; un frontend distinto degradará la salida.
- El presupuesto de ~1 M de parámetros excluye el frontend y el runtime, por lo que el coste real de despliegue es mayor que los 993.584 bytes del fichero ONNX.
- Licencia CC BY 4.0: permite uso comercial siempre que se dé atribución adecuada; hay que consultar `NOTICE` y `LICENSE` del repositorio para los términos exactos.
- Sin garantía: la model card indica que el modelo y sus salidas se proporcionan "AS IS", sin garantía de ningún tipo, y que Suarify no asume responsabilidad por ningún uso.
- Obligación de transparencia: la model card exige divulgar que la voz es sintética cuando se utilice.
- Riesgo de alucinación acústica y artefactos: no hay métricas publicadas (MOS, WER, RTF), por lo que la calidad debe evaluarse con las muestras de audio antes de llevar el modelo a producción.
- No hay datos sobre sesgos de pronunciación, rango de entonación, comportamiento con números ni con puntuación; conviene validarlos con un conjunto de pruebas propio.
- Repositorio con muy poca tracción (88 descargas, 0 likes) y actualizado el 2026-12-28; el ecosistema de frontend y loader (`kecil_tts`, paquete npm) tiene soporte limitado y no se documentan versiones en producción de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-nicole
- Repositorio GitHub (JS): https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Demo en Hugging Face Spaces (cuatro voces): https://huggingface.co/spaces/Suarify/kecil-tts-1mb
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
- Versión anterior del modelo (revisión reproducible): https://huggingface.co/Suarify/kecil-tts-1m-nicole/tree/6b403311d1bfdf3f5b77c9f1a7cdf88b7692a17e
- Modelo base: https://huggingface.co/Suarify/kecil-tts-nicole-v0.2
