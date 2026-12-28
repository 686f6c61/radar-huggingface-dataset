# Suarify/kucing-tts-elena-0.2

## Resumen

Kucing TTS: Elena es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, diseñado como voz femenina por defecto de la serie Kucing TTS. Se trata de un modelo muy compacto (unos 7,9 millones de parámetros en int8) distribuido como un único archivo ONNX de 8,46 MB, pensado para ejecutarse tanto en navegador (WebGPU o WASM) como en una sola hebra de CPU en Node.js y Python.

El modelo resuelve el problema de generar voz sintética en malayo con requisitos de recursos mínimos, lo que lo hace adecuado para despliegues en el borde (edge) y aplicaciones web sin infraestructura de GPU. Su relevancia actual radica en su tamaño extremadamente reducido y en su licencia Apache 2.0, que permite uso comercial, aunque su calidad es limitada y no está orientada a producción de alta fidelidad.

La arquitectura emplea un decodificador compacto de tipo source-filter para voz malaya, con un front end de texto basado en G2P (grafema a fonema) por reglas del propio proyecto y salida de audio a 24 kHz en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador compacto source-filter para voz malaya; front end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8, contados del archivo ONNX publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivo `onnx/model_quantized.onnx`, 8,46 MB / 8,06 MiB); repo completo de unos 8,7 MB con G2P, config y codigo de inferencia |

## Arquitectura y entrenamiento

El modelo utiliza un decodificador compacto de tipo source-filter para síntesis de voz en malayo. El front end de texto es un sistema G2P (grafema a fonema) basado en reglas desarrollado por el propio proyecto, que convierte el texto malayo en representaciones fonéticas antes de la síntesis. La salida de audio es float32 a 24 kHz.

No se dispone de información sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La versión 0.2 introduce un grafo seguro para WebGPU (sin operaciones float64 y con límites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la versión 0.1. No se han documentado innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida de audio float32 a 24 kHz.
- Voz femenina concreta ("Elena") como hablante por defecto de la serie Kucing TTS.
- Ejecución en navegador mediante WebGPU o WASM, y en Node.js o Python en una sola hebra de CPU.
- Inferencia mediante ONNX Runtime.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Lectura de texto en aplicaciones web: el modelo puede sintetizar frases en malayo directamente en el navegador mediante WebGPU o WASM, sin necesidad de servidor, gracias a su tamaño de 8,46 MB.
- Asistentes de voz en el borde (edge): puede integrarse en dispositivos con CPU limitada para generar respuestas habladas en malayo a velocidad de aproximadamente 24x tiempo real en una hebra de CPU con ONNX Runtime.
- Accesibilidad para contenido en malayo: conversión de artículos o avisos escritos en malayo a audio para usuarios con discapacidad visual, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado rápido de interfaces de voz: los desarrolladores pueden probar la síntesis en Node.js con el paquete `@suarify/kucing-tts` sin infraestructura de GPU, útil para validar flujos de conversación antes de escalar.
- Sistemas de anuncios o notificaciones locales: generación de avisos hablados en malayo en aplicaciones de escritorio o servidores ligeros donde el consumo de recursos es crítico.
- Educación y aprendizaje de idiomas: reproducción de frases de ejemplo en malayo con fines de práctica auditiva, siempre que se advierta de que la voz es sintética.

## Benchmarks y rendimiento

Medido con ASR large-v3 sobre 40 frases malayas reservadas (held-out), solo para la voz Elena:

| Metrica | Valor |
|---|---|
| CER medio | 8,43 % |
| CER mediana | 4,0 % |
| Velocidad (1 hebra de CPU, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad (navegador, WASM) | Aproximadamente 4,4x tiempo real |

Notas: se mide CER (no WER). La transcripción ASR es un proxy imperfecto de la escucha humana. No se ha medido UTMOS ni se ha realizado prueba de escucha con humanos. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo pesa 8,46 MB en int8 y está pensado para CPU y navegador.
- GPU recomendadas: no requiere GPU; puede ejecutarse en una sola hebra de CPU. En navegador admite WebGPU o WASM.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime en Python y Node.js; paquete JavaScript `@suarify/kucing-tts`; ejecución en navegador con WebGPU o WASM.
- Latencia y throughput estimados: aproximadamente 24x tiempo real en una hebra de CPU con ONNX Runtime y aproximadamente 4,4x en el navegador con WASM (medido en Elena).

## Comparativa con modelos similares

No se han publicado datos comparativos con modelos similares en la información disponible. Como referencia estructural, el modelo es de tipo TTS compacto en malayo, con un tamaño de 7,9 M de parámetros y licencia Apache 2.0; no se dispone de parámetros, contexto, rendimiento ni licencia de modelos alternativos para elaborar una tabla comparativa fiable.

## Limitaciones y advertencias

- Calidad no de nivel de estudio: el propio autor indica que el modelo no es de calidad profesional.
- Errores de pronunciación: nombres propios, acrónimos y préstamos del inglés pueden pronunciarse mal debido al G2P basado en reglas.
- Sin puntuación publicada de cambio de código (code-switching).
- El texto largo se divide en fragmentos (chunking), lo que puede alterar el ritmo de la locución.
- Riesgo de alucinación no aplica a TTS; el riesgo principal es la mala pronunciación.
- Sesgos conocidos: no documentados.
- Limitaciones de idioma: solo malayo (ms); no se documenta soporte de otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo y sus salidas se ofrecen "AS IS", sin garantía de ningún tipo ni responsabilidad por parte de Suarify.
- Caveat para producción: la voz es sintética y debe indicarse así cuando se utilice; no se ha realizado prueba de escucha humana ni medición UTMOS.
- La versión 0.2 cambia el grafo para compatibilidad con WebGPU sin modificar los pesos respecto a la 0.1.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-0.2
- Demo en navegador: https://huggingface.co/spaces/Suarify/kucing-tts-web
