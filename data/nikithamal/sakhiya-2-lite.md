# NikitHamal/sakhiya-2-lite

## Resumen

Sakhiya 2 Lite es un modelo ligero de conversión de texto a voz (TTS) para nepalí (`ne`), desarrollado por Nikit Hamal en el marco del proyecto Sakhiya. Combina un codificador-decodificador neuronal compacto con el sintetizador acústico de fuente-filtro `LayaSF`, y se distribuye en formatos ONNX (INT8) y GGUF (Q8_0) con un peso total inferior a 1,1 MB.

Su relevancia radica en la relación entre tamaño y prestaciones: con 991K parámetros genera audio a 24 kHz mono en CPU con un factor de tiempo real de 0,104x, lo que permite su uso en navegador mediante SDK web o en servidores modestos sin GPU. Está orientado a aplicaciones de accesibilidad, lectura de texto y asistentes de voz en nepalí, un idioma con escasa cobertura en el ecosistema TTS open source.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor. No hay información pública sobre conjuntos de datos de entrenamiento ni sobre resultados de benchmarks frente a otros sistemas TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acústico de fuente-filtro (`LayaSF`) |
| Parametros totales | 991K (metadatos del Hub: 997.838) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 (`license: other`) |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`) y GGUF (`model.q8_0.gguf`) |

## Arquitectura y entrenamiento

La arquitectura consta de dos componentes neuronales y una etapa DSP. El codificador (`laya_enc.int8.onnx`, 402 KB) convierte la secuencia de fonemas en representaciones de prosodia; el decodificador (`laya_dec.int8.onnx`, 698 KB) traduce esas representaciones en parámetros acústicos que alimenta el sintetizador de fuente-filtro `LayaSF`. La configuración de símbolos fonéticos y de parámetros DSP reside en `config.json`, y la implementación de referencia del sintetizador (`docs/laya_sf.js`) está en el repositorio GitHub del proyecto. La salida es audio mono a 24 000 Hz.

No se ha publicado información sobre el volumen de tokens o horas de audio de entrenamiento, la composición del dataset, ni sobre el uso de técnicas como RLHF o DPO. Tampoco hay detalles sobre decodificación especulativa u otras optimizaciones de inferencia. El entrenamiento y la evaluación se documentan únicamente mediante una métrica cerrada de inteligibilidad (WER/CER sobre un conjunto de 32 prompts en nepalí, 11,11 % y 2,36 % respectivamente).

## Capacidades

- Síntesis de voz en nepalí a partir de texto con entrada de fonemas y parámetros prosódicos.
- Control de prosodia a través de las representaciones del codificador y de los parámetros de fuente-filtro en `config.json`.
- Inferencia en CPU con factor de tiempo real de 0,104x en ONNX.
- Despliegue en navegador mediante el SDK web `sakhiya.js` (llamada `Sakhiya.load` y método `play`).
- Despliegue autoalojado con ONNX Runtime usando los dos ficheros `.onnx` y `config.json`.
- Empaquetado en GGUF Q8_0 para integración en entornos compatibles con llama.cpp u otros runtimes GGUF.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Lectura de noticias y artículos en nepalí para aplicaciones móviles o web: el modelo produce audio de 24 kHz en CPU, por lo que puede sintetizar párrafos en tiempo real (RTF 0,104x) sin requerir GPU en el dispositivo del usuario.
- Accesibilidad para personas con discapacidad visual: integración mediante el SDK web `sakhiya.js` permite añadir un botón "Speak" a páginas en nepalí con tres líneas de HTML, como muestra el ejemplo de la model card.
- Asistentes de voz para atención al ciudadano en nepalí: al ser un modelo pequeño (991K) se puede empaquetar dentro de servicios de backend ligeros y atender peticiones concurrentes en CPU.
- Señalética y avisos hablados en transporte público o comercios: el tamaño de 1,06 MB en GGUF permite su inclusión en firmware de dispositivos con recursos limitados y sin conectividad.
- Generación de audio para vídeos educativos o tutoriales de bajo coste: el despliegue autoalojado con ONNX Runtime en un servidor pequeño basta para producir lotes de locuciones en nepalí.
- Prototipado de productos TTS multilingües: útil como referencia de un pipeline completo (codificador neuronal + fuente-filtro DSP) para evaluar la calidad de síntesis antes de escalar a modelos mayores.
- Evaluación comparativa de inteligibilidad: el benchmark cerrado de 32 prompts con WER 11,11 % y CER 2,36 % sirve como métrica base en pruebas internas de ASR en nepalí.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| WER (closed-loop) | 11,11 % | 32 prompts en nepalí |
| CER (closed-loop) | 2,36 % | 32 prompts en nepalí |
| Factor de tiempo real (CPU) | 0,104x | Inferencia ONNX |
| Frecuencia de muestreo | 24 000 Hz mono | Salida |
| Tamaño de pesos | 1,10 MB ONNX / 1,06 MB GGUF | INT8 / Q8_0 |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas ni comparativas frente a otros modelos TTS.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo pesa 1,10 MB en ONNX INT8 y 1,06 MB en GGUF Q8_0, por lo que cabe en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no se requiere GPU; la model card reporta 0,104x de factor de tiempo real en CPU. Cualquier GPU moderna (RTX 4090, A100, H100) ejecutaría el modelo con margen amplio, pero los datos de latencia en GPU no están disponibles.
- GPU de consumo: cabe en cualquier GPU de consumo e incluso en Raspberry Pi o dispositivos embebidos, según el tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime para los ficheros `.onnx`, GGUF Q8_0 para runtimes compatibles con GGUF, y SDK web `sakhiya.js` para navegador. La model card no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: RTF 0,104x en CPU, equivalente a sintetizar un segundo de audio en aproximadamente 0,1 s de cómputo. No se publican cifras de throughput en servidor ni de latencia por petición.

## Comparativa con modelos similares

No se ha encontrado en la información proporcionada una comparativa con otros modelos TTS. Se indican a continuación los datos del modelo; los huecos de comparación quedan como "no disponible".

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakhiya 2 Lite | 991K | no disponible | ne | Sakhiya Preview Model License v1.0 | Hugging Face + GitHub + demo web |
| Alternativas TTS en nepalí | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos TTS multilingües pequeños | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingüística limitada a un único idioma (`ne`); no hay soporte documentado de otros idiomas ni de mezcla de códigos.
- La evaluación de inteligibilidad se basa en un conjunto de 32 prompts, lo que no permite garantizar el comportamiento en dominios abiertos ni en vocabulario fuera de ese conjunto.
- No se publican datos sobre sesgos de voz (género, acento, registro), datos de entrenamiento ni calidad subjetiva (MOS), por lo que no se puede evaluar la naturalidad percibida.
- Riesgo de artefactos en la síntesis debidos a la etapa de fuente-filtro DSP y a la cuantización INT8/Q8_0, no cuantificado en la model card.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" con enlace al repositorio), pero prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con sus pesos o salidas, y suplantar identidad.
- La licencia se denomina "preview", lo que sugiere que sus términos pueden cambiar en futuras versiones; conviene verificar el fichero `LICENSE-MODELS.md` antes de uso comercial.
- No hay información sobre el contexto de entrada máximo ni sobre cómo gestiona textos largos (puntuación, pausas, números).
- El modelo se publica con un solo empaquetado GGUF Q8_0 y dos ONNX INT8; no se ofrecen alternativas de precisión (FP16, FP32) para evaluar el impacto de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-lite
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- SDK web: https://nikithamal.github.io/Sakhiya/sakhiya.js
