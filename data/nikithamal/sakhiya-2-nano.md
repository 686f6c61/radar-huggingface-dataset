# NikitHamal/sakhiya-2-nano

## Resumen

Sakhiya 2 Nano es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, diseñado específicamente para entornos con recursos muy limitados: conexiones lentas y dispositivos de baja capacidad. Con tan solo 178 000 parámetros y un peso total de 237 KB en formato ONNX cuantizado a INT8, es un modelo orientado a la eficiencia extrema más que a la máxima calidad acústica.

El modelo emplea una arquitectura de encoder-decoder neuronal combinada con el sintetizador acústico fuente-filtro `LayaSF`, que genera audio mono a 24 kHz completamente en CPU. Esta combinación permite una tasa de tiempo real (RTF) de 0,100x en CPU, lo que significa que puede sintetizar diez segundos de audio por cada segundo de cómputo, sin necesidad de GPU.

Su relevancia radica en demostrar que es posible disponer de un sistema TTS funcional para un idioma de bajos recursos como el nepalí en un paquete inferior a 300 KB, apto para navegador (Web SDK) o inferencia autoalojada mediante ONNX Runtime. La licencia es personalizada (Sakhiya Preview Model License v1.0), con permiso de uso comercial bajo atribución y restricciones sobre redistribución de pesos modificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acustico fuente-filtro (LayaSF) |
| Parametros totales | 178K (180 854 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | INT8 (archivos `.int8.onnx`) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`); tambien etiquetado como GGUF en metadatos del Hub |

Especificaciones adicionales del modelo:

| Parametro | Valor |
|---|---|
| Frecuencia de muestreo | 24 000 Hz (mono) |
| Tamano total de pesos | 237 KB |
| Encoder | `laya_enc.int8.onnx`, 86 KB, INT8 |
| Decoder | `laya_dec.int8.onnx`, 151 KB, INT8 |
| RTF en CPU (ONNX) | 0,100x |
| WER / CER de bucle cerrado | 10,67 % / 2,66 % (banco de 32 prompts en nepalí) |

## Arquitectura y entrenamiento

Sakhiya 2 Nano sigue un esquema de dos etapas. La primera es un encoder-decoder neuronal de tamano ultrarreducido que recibe los fonemas y parámetros prosódicos del texto nepalí y produce parámetros acústicos. La segunda etapa es el sintetizador de fuente-filtro `LayaSF`, implementado como DSP con parámetros definidos en `config.json` (y con una implementación de referencia en JavaScript en `docs/laya_sf.js` del repositorio). El resultado es audio mono a 24 kHz generado íntegramente en CPU.

La cuantizacion INT8 de ambos módulos (encoder y decoder) reduce el tamano total a 237 KB, lo que encaja en el objetivo declarado de soportar conexiones lentas y dispositivos con recursos escasos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni el uso de tecnicas como RLHF o DPO. La evaluación reportada consiste en un banco de 32 prompts en nepalí con un WER del 10,67 % y un CER del 2,66 % en condiciones de bucle cerrado.

## Capacidades

- Síntesis de voz en nepalí (`ne`) a partir de texto, con salida de audio mono a 24 kHz.
- Ejecución en CPU con un RTF de 0,100x en ONNX Runtime, sin requerir GPU.
- Despliegue en navegador mediante el SDK JavaScript (`sakhiya.js`).
- Inferencia autoalojada en servidor usando los archivos ONNX y los parámetros DSP de `config.json`.
- Modelo ultracompacto (237 KB) apto para dispositivos embebidos y conexiones lentas.
- No se reportan capacidades de clonación de voz, control de emociones, tool calling ni razonamiento; al ser un modelo TTS, no está orientado a generación de texto.

## Casos de uso

- **Aplicaciones web de accesibilidad en nepalí**: integrar el SDK `sakhiya.js` en una página para leer contenido en voz alta a usuarios con discapacidad visual, con carga de menos de 300 KB que no penaliza conexiones lentas.
- **Lectura de notificaciones en dispositivos de baja gama**: sintetizar alertas o mensajes de sistema en nepalí dentro de aplicaciones móviles o IoT con CPU limitada, aprovechando el RTF de 0,100x en CPU.
- **Asistentes de voz offline en zonas rurales**: desplegar el modelo en un servidor local o en un dispositivo sin GPU para atender consultas telefónicas o guías habladas en nepalí donde la conectividad es intermitente.
- **Locución de contenidos educativos**: generar pistas de audio en nepalí para cursos, cuentos o lecciones en línea a partir de texto, con un coste de almacenamiento insignificante (237 KB).
- **Lectura de titulares o resúmenes en aplicaciones de noticias**: convertir en audio breves titulares en nepalí de forma dinámica, con una latencia baja en CPU.
- **Sistemas de megafonía o avisos en kioscos**: emitir avisos en nepalí en puntos de información (transporte, hospitales, ayuntamientos) con hardware sin GPU.
- **Pruebas y prototipado de investigación**: servir como línea base ligera para experimentos de TTS en idiomas de bajos recursos y para benchmarking de integración con ONNX Runtime.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER (bucle cerrado) | 10,67 % (banco de 32 prompts en nepalí) |
| CER (bucle cerrado) | 2,66 % (banco de 32 prompts en nepalí) |
| RTF en CPU (ONNX) | 0,100x |

No se han publicado comparativas con otros modelos TTS en la información disponible. Los valores anteriores son los reportados por el autor en la model card.

## Requisitos de hardware

- **VRAM estimada**: 0 GB; el modelo no requiere GPU y se ejecuta en CPU mediante ONNX Runtime.
- **GPU recomendadas**: no aplica (diseñado para CPU).
- **Cabe en GPU consumer**: no es necesario; el modelo ocupa 237 KB en disco y funciona en CPU.
- **Memoria RAM**: muy reducida; el tamaño de pesos es inferior a 0,5 MB.
- **Opciones de despliegue**: ONNX Runtime (servidor autoalojado), SDK JavaScript en navegador (`sakhiya.js`), y la implementación de referencia de `docs/laya_sf.js` en el repositorio.
- **Latencia y throughput estimados**: RTF de 0,100x en CPU, es decir, aproximadamente 10 segundos de audio por segundo de cómputo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos con otros modelos TTS para nepalí de tamano o propósito similar.

## Limitaciones y advertencias

- **Idioma único**: solo soporta nepalí (`ne`); no hay evidencia de soporte multilingüe.
- **Riesgo de alucinación y errores de pronunciación**: el WER del 10,67 % y el CER del 2,66 % en bucle cerrado indican errores notables en la transcripción; en texto fuera del dominio puede degradarse.
- **Banco de evaluación reducido**: el WER/CER se reporta sobre 32 prompts, una muestra pequena que puede no reflejar el rendimiento en producción.
- **Licencia**: Sakhiya Preview Model License v1.0 permite uso personal, educativo, investigación y comercial con atribución obligatoria ("Voice by Sakhiya" y enlace al repositorio). Prohíbe redistribuir pesos modificados, entrenar otros modelos de voz sobre las salidas o los pesos, y la suplantación de identidad.
- **No es un modelo de texto**: no soporta generación de texto, tool calling, agentes ni razonamiento; no debe usarse para esas tareas.
- **Estado "preview"**: la licencia y el nombre sugieren una versión preliminar; verificar la estabilidad en producción antes de desplegarlo.
- **Detalles de entrenamiento no disponibles**: no se publican el dataset, número de tokens ni proceso de entrenamiento, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-nano
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Sintetizador de referencia (`laya_sf.js`): https://github.com/NikitHamal/Sakhiya (ruta `docs/laya_sf.js`)
