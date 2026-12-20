# NikitHamal/sakhiya-laya

## Resumen

Sakhiya Laya es un modelo compacto de síntesis de voz (text-to-speech) para nepalí, desarrollado por Nikit Hamal dentro del proyecto Sakhiya. Emplea una arquitectura de encoder-decoder neuronal acoplada a un sintetizador acústico ligero de tipo source-filter denominado LayaSF, con un total de 4,5 millones de parámetros y un peso agregado de 5,10 MB en formato ONNX cuantizado a INT8.

Su relevancia radica en la eficiencia: obtiene un WER en bucle cerrado del 9,78 % y un CER del 2,44 % sobre un benchmark de 32 prompts en nepalí, a 24 kHz mono, con un factor de tiempo real de 0,025x en CPU. Esto lo sitúa como una opción viable para síntesis de voz en entornos con recursos muy limitados, como navegadores web o dispositivos embebidos, donde modelos TTS convencionales de decenas o cientos de millones de parámetros no son desplegables.

El modelo se distribuye bajo la Sakhiya Preview Model License v1.0, que permite uso personal, educativo, de investigación y comercial con atribución, pero prohíbe la redistribución de pesos modificados y el entrenamiento de otros modelos de voz con sus salidas o pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acústico source-filter (LayaSF) |
| Parametros totales | 4,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Nepalí (ne) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (laya_enc.int8.onnx, laya_dec.int8.onnx) + config.json |

## Arquitectura y entrenamiento

El modelo combina un encoder neuronal de fonemas y prosodia (`laya_enc.int8.onnx`, 1,92 MB) con un decoder de parámetros acústicos (`laya_dec.int8.onnx`, 3,17 MB). La salida del decoder alimenta un sintetizador source-filter ligero (LayaSF) que genera la forma de onda final a 24 kHz mono. El archivo `config.json` contiene la tabla de símbolos fonéticos y los parámetros DSP del sintetizador source-filter, lo que permite reproducir la síntesis sin depender de un vocoder neuronal pesado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente reporta métricas de evaluación en bucle cerrado (WER 9,78 % / CER 2,44 % sobre 32 prompts) y el factor de tiempo real en CPU (0,025x) con ONNX Runtime.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí a 24 kHz mono.
- Conversión de texto a fonemas y generación de prosodia mediante el encoder neuronal.
- Generación de parámetros acústicos y síntesis de forma de onda mediante el sintetizador source-filter LayaSF.
- Inferencia en CPU con ONNX Runtime, con un factor de tiempo real de 0,025x.
- Ejecución en navegador mediante el SDK JavaScript `sakhiya.js`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de contenido en navegador: el SDK `sakhiya.js` permite cargar el modelo y reproducir texto nepalí directamente en el cliente, sin servidor, gracias a los 5,10 MB de pesos ONNX INT8.
- Accesibilidad para usuarios con discapacidad visual: integración en aplicaciones web en nepalí para leer artículos, menús o formularios en voz alta con latencia baja en CPU.
- Asistentes de voz embebidos: despliegue en dispositivos con recursos limitados (Raspberry Pi, móviles de gama baja) donde el factor de tiempo real de 0,025x en CPU deja margen para otras tareas.
- Sistemas de anuncios y megafonía: generación de avisos pregrabados o dinámicos en nepalí para transporte, comercio o administración pública.
- Educación y aprendizaje de idiomas: reproducción de frases nepalíes para materiales didácticos o aplicaciones de práctica de pronunciación.
- Investigación en TTS de bajos recursos: base ligera para experimentar con síntesis source-filter y cuantización INT8 en lenguas con pocos recursos, respetando la prohibición de entrenar otros modelos de voz con sus salidas o pesos.
- Integración en pipelines de accesibilidad web: conversión de texto dinámico (notificaciones, alertas) a voz en aplicaciones centradas en el mercado nepalí.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER en bucle cerrado | 9,78 % | Benchmark de 32 prompts en nepalí |
| CER en bucle cerrado | 2,44 % | Benchmark de 32 prompts en nepalí |
| Factor de tiempo real (CPU, ONNX) | 0,025x | Inferencia en CPU con ONNX Runtime |
| Frecuencia de muestreo | 24.000 Hz mono | Salida de audio |

No se han publicado resultados comparativos frente a otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU con ONNX Runtime (5,10 MB de pesos INT8).
- GPU recomendadas: no disponibles ni necesarias; el modelo no requiere GPU.
- Cabe en cualquier GPU consumer y en CPU de gama baja, así como en navegador.
- Opciones de despliegue: ONNX Runtime (servidor o embebido), SDK JavaScript `sakhiya.js` en navegador, y la implementación de referencia del sintetizador `docs/laya_sf.js` del repositorio Sakhiya.
- Latencia y throughput: factor de tiempo real de 0,025x en CPU, lo que implica que la síntesis es aproximadamente 40 veces más rápida que el tiempo real en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos TTS multilingües habituales (por ejemplo, familias basadas en VITS o FastSpeech) no aparecen referenciados en la model card, por lo que no se ofrece comparativa numérica.

## Limitaciones y advertencias

- El modelo solo soporta nepalí (`ne`); no hay soporte multilingüe documentado.
- No se documentan sesgos específicos, pero al tratarse de un modelo entrenado con datos limitados de una sola lengua, es esperable variabilidad en la calidad según el dominio del texto.
- Riesgo de alucinación o pronunciación incorrecta en palabras fuera del vocabulario fonético cubierto por `config.json`.
- La licencia Sakhiya Preview Model License v1.0 permite uso comercial con atribución obligatoria ("Voice by Sakhiya" + enlace al repositorio), pero prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con sus salidas o pesos, y suplantar identidad.
- El modelo se encuentra en estado "preview"; no hay garantías de soporte ni de estabilidad de la API.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No se dispone de información sobre el dataset de entrenamiento, lo que dificulta evaluar cobertura y posibles sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-laya
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
