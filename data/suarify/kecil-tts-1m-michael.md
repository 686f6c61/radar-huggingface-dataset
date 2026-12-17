# Suarify/kecil-tts-1m-michael

## Resumen

kecil-tts-1m-michael es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) con voz masculina, desarrollado por Suarify. Se trata de un estudiante destilado de la voz "Michael" que combina un modelo acústico transformer diminuto (de arquitectura tipo Chotu) con un vocoder armónico source-filter, todo empaquetado en un único grafo ONNX cuantizado a int8 de menos de 1 MB. El modelo está diseñado para ejecutarse en un solo hilo de CPU mediante onnxruntime, sin salida de datos del dispositivo.

Con 690.342 parámetros totales (495.684 acústicos y 194.658 del vocoder) y una salida de audio mono a 24 kHz, el modelo prioriza el tamaño extremo sobre la naturalidad. Es relevante para escenarios de despliegue en dispositivos con recursos muy limitados (edge, móvil, navegador vía transformers.js) donde el tamaño del binario y la privacidad local son críticos. La licencia es CC BY 4.0 y el idioma soportado es exclusivamente malasio, con palabras comunes en inglés usadas en el habla malasia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer acústico diminuto (tipo Chotu) + vocoder armónico source-filter, en un único grafo ONNX |
| Parametros totales | 690.342 (495.684 acústicos + 194.658 vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en ONNX) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras comunes en inglés del habla malasia |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 983.073 bytes) |

## Arquitectura y entrenamiento

El modelo combina un modelo acústico transformer diminuto de arquitectura tipo Chotu con un vocoder armónico source-filter, exportados conjuntamente en un único grafo ONNX cuantizado a int8. La entrada consiste en `input_ids` (int64, forma `[1,T]`) y un parámetro `speed` (float32, forma `[1]`). La salida es audio mono a 24 kHz. El front-end de procesamiento de texto a fonemas es Kecil Malay G2P (Apache-2.0).

El entrenamiento parte de los pesos del estudiante kecil-tts-1m-yati y se afina sobre 1.201 filas alineadas del profesor Michael (conversión del shard sm06, con 60 filas estratificadas reservadas para validación) usando estadísticas de características de la voz Michael. El modelo acústico se afina completamente con condicionamiento de prosodia predicha durante 4.000 pasos (se publica el snapshot 4000). El vocoder se afina espectralmente a partir del vocoder Yati sobre características de Michael durante 6.000 pasos. La exportación emplea la misma receta de cuantización int8 conv-DFT que el estudiante Yati.

## Capacidades

- Síntesis de voz (text-to-speech) en bahasa melayu con voz masculina.
- Salida de audio mono a 24 kHz.
- Control de velocidad mediante el parámetro `speed`.
- Ejecución en CPU en un solo hilo mediante onnxruntime, sin salida de datos del dispositivo.
- Compatibilidad directa con los cargadores Python y JS de Kecil-TTS (`onnx/model_quantized.onnx`).
- Soporte de palabras comunes en inglés integradas en el habla malasia.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Asistentes de voz en dispositivos edge: el modelo cabe en menos de 1 MB y se ejecuta en un hilo de CPU, por lo que puede integrarse en dispositivos con memoria y cómputo muy limitados para leer respuestas en malasio sin conexión a la nube.
- Aplicaciones web en el navegador: al estar disponible en formato ONNX y con soporte de transformers.js, puede cargarse en el cliente para generar avisos o lecturas de texto en malasio sin enviar datos a un servidor.
- Lectura de notificaciones y accesibilidad: puede convertir mensajes cortos en audio para usuarios con discapacidad visual en aplicaciones malasias, manteniendo la privacidad al no salir del dispositivo.
- Kioscos y terminales de atención presencial: frases de bienvenida o instrucciones breves en puntos de servicio con hardware mínimo (Raspberry Pi o similar) donde no cabe un modelo TTS de mayor tamaño.
- Prototipado de interfaces conversacionales: permite validar flujos de voz en malasio con un coste de integración mínimo antes de migrar al profesor Michael de 8,5 MB si se requiere mayor naturalidad.
- Sistemas embebidos con requisitos de privacidad: al ejecutarse localmente en un único hilo de CPU, es adecuado para entornos donde no se permite enviar texto a servicios externos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Profesor Michael (v0.3.1) | kecil-tts-1m-michael (ONNX) |
|---|---|---|---|
| 50 conversacionales no vistas (nunca entrenadas) | CER mediana (Tiny Malaysian STT) | 0,024 | 0,1292 |

La frecuencia mediana de las síntesis del estudiante es de aproximadamente 119 Hz (rango masculino; las filas del profesor rondan los 123 Hz). El autor reconoce que el modelo queda muy por detrás del profesor Michael de 8,5 MB en puntuaciones de reconocimiento y suena algo robótico en frases largas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU y ocupa menos de 1 MB en disco (983.073 bytes).
- GPU recomendadas: no requiere GPU; se ejecuta en CPU mediante onnxruntime en un solo hilo.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (móvil, Raspberry Pi, navegador).
- Opciones de despliegue: onnxruntime (Python), transformers.js (JavaScript/navegador) y los cargadores Kecil-TTS Python/JS.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecil-tts-1m-michael | 690.342 | no disponible | 0,1292 | CC BY 4.0 | Hugging Face (ONNX) |
| Profesor Michael (v0.3.1) | no disponible (8,5 MB) | no disponible | 0,024 | no disponible | Referenciado en la model card |
| kecil-tts-1m-yati | no disponible | no disponible | no disponible | no disponible | Referenciado como base del estudiante |

No se dispone de datos de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce que el modelo queda muy por detrás del profesor Michael de 8,5 MB en puntuaciones de reconocimiento y suena algo robótico en frases largas.
- Es una voz experimental priorizada por tamaño, no un sustituto de naturalidad para el Michael de tamaño completo.
- El idioma está restringido a bahasa melayu (Malasia), con palabras comunes en inglés; no soporta otros idiomas.
- Es una voz sintética: el autor solicita divulgar el uso de habla sintética cuando se emplee.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige cumplir las condiciones de atribución.
- No hay datos públicos sobre sesgos, alucinación (no aplica directamente en TTS) ni latencia en la información disponible.
- El front-end Kecil Malay G2P tiene licencia Apache-2.0 y debe respetarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-michael
- Rueda de instalación Kecil-TTS: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/dist/kecil_tts-0.5.0-py3-none-any.whl
