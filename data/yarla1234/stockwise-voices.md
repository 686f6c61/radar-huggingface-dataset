# Yarla1234/stockwise-voices

## Resumen

StockWise voices es un repositorio de ficheros de voz para síntesis de habla (text-to-speech) en hebreo, distribuido por el usuario Yarla1234 y pensado para el consumo bajo demanda de la aplicación de escritorio StockWise, que realiza lectura en voz alta de forma local y sin conexión. No se trata de un modelo entrenado desde cero, sino de una exportación cuantizada del modelo Piper/VITS `thewh1teagle/piper-he-noa`, la voz hebrea "Noa", redistribuida bajo la misma licencia CC BY 4.0.

El artefacto principal es `noa-uint8sel-w16.onnx`, una exportación ONNX con cuantización dinámica de pesos a uint8 en capas seleccionadas, de aproximadamente 23 MB (23.096.246 bytes). El repo figura con un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados en el momento de la consulta o que el tamaño reportado no se ha actualizado.

Por su naturaleza (Piper/VITS, ONNX, licencia permisiva y ejecución offline en CPU), el interés práctico está en integrar TTS hebreo ligero en aplicaciones de escritorio o pipelines locales, no en investigación de modelos generativos de gran escala. La ficha se limita a lo documentado en la información disponible; muchos datos técnicos no están publicados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (modelo TTS extremo a extremo de Piper), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; entrada de texto, no ventana de contexto) |
| Tipos de cuantizacion | uint8 dinámica en capas seleccionadas (fichero `noa-uint8sel-w16.onnx`) |
| Idiomas soportados | hebreo (he) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (Piper); fichero de 23.096.246 bytes |

## Arquitectura y entrenamiento

La arquitectura subyacente es VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), el modelo que emplea Piper para síntesis neuronal rápida y ligera. VITS combina un codificador de texto, un prior variacional, un decodificador generativo y discriminadores adversariales en un único modelo extremo a extremo que predice formas de onda a partir de texto. Piper añade un front-end fonético (G2P) y empaqueta el modelo en ONNX para inferencia eficiente en CPU.

El modelo original es `thewh1teagle/piper-he-noa`. Este repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, horas de audio, si hubo ajuste fino o no), por lo que esos datos no están disponibles. La única transformación documentada es la exportación a ONNX con cuantización dinámica de pesos a uint8 en capas seleccionadas, que reduce el tamaño del fichero a unos 23 MB. La conversión grafema-fonema (G2P) para hebreo se delega al paquete `renikud`, descargado por separado desde su propio repositorio.

## Capacidades

- Síntesis de voz (text-to-speech) en hebreo a partir de texto escrito.
- Ejecución local y offline: el modelo está pensado para lectura en voz alta sin conexión en la aplicación StockWise.
- Inferencia ligera en CPU mediante ONNX Runtime y el runtime de Piper.
- Cuantización uint8 que reduce el peso del fichero para su descarga bajo demanda.
- Integración con G2P externo (`renikud`) para la fonetización del hebreo.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento; es exclusivamente un modelo de síntesis de habla.

## Casos de uso

- Lectura en voz alta en aplicaciones de escritorio: integrar el fichero ONNX en el runtime de Piper para que la app StockWise lea contenido en hebreo de forma local, sin enviar texto a servicios en la nube y sin coste por petición.
- Accesibilidad para usuarios con discapacidad visual o dificultades de lectura: convertir artículos, correos o documentos en hebreo a audio en el propio equipo, con baja latencia y sin dependencia de red.
- Asistentes de voz offline en entornos con conectividad limitada o requisitos de privacidad: al ejecutarse en local, el texto no abandona el dispositivo, lo que encaja en contextos con datos sensibles.
- Prelectura de contenidos en herramientas de productividad o de estudio: narrar notas, resúmenes o material didáctico en hebreo mientras el usuario realiza otras tareas.
- Prototipado de interfaces de voz en hebreo: usar el fichero cuantizado como base para validar un flujo TTS completo (texto → G2P con renikud → audio) antes de invertir en un modelo mayor.
- Generación de audio para pruebas automatizadas: producir locuciones hebreas de forma determinista y ligera en pipelines de CI o de test de aplicaciones, sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; VITS/Piper está diseñado para ejecutarse en CPU, y el fichero cuantizado ocupa unos 23 MB en disco.
- GPU recomendadas: no son necesarias; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte de ONNX Runtime (p. ej. RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja significativa frente a CPU para este tamaño.
- ¿Cabe en GPU de consumo? Sí, con enorme holgura; incluso cabe en dispositivos de gama baja y en sistemas embebidos.
- Opciones de despliegue: runtime de Piper con ONNX Runtime; el fichero ONNX puede cargarse directamente con ONNX Runtime en aplicaciones propias. No se documenta soporte específico para vLLM, TGI o llama.cpp, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamaño | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| StockWise voices (`noa-uint8sel-w16.onnx`) | VITS / Piper (ONNX, uint8) | hebreo | ~23 MB | CC BY 4.0 | ONNX | Hugging Face |
| `thewh1teagle/piper-he-noa` (modelo base) | VITS / Piper | hebreo | no disponible | CC BY 4.0 | Piper/ONNX | Hugging Face |
| Otras voces Piper para hebreo | VITS / Piper | hebreo | variable | variable | ONNX | Hugging Face / Piper |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER de síntesis) en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de un solo idioma (hebreo); no sintetiza otros idiomas.
- Depende de un G2P externo (`renikud`) para la fonetización correcta; sin él, la pronunciación puede degradarse.
- La cuantización uint8 en capas seleccionadas puede introducir una pérdida de calidad de audio respecto al modelo original; no se documenta una evaluación perceptual de esa pérdida.
- Es una versión modificada del modelo base; cualquier problema de calidad, sesgos o pronunciación hereda del original `thewh1teagle/piper-he-noa`.
- El repositorio reporta 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados; conviene verificar la disponibilidad del fichero antes de integrarlo.
- Licencia CC BY 4.0: permite uso comercial, pero exige atribución al autor original y conservar la licencia en las redistribuciones.
- No hay información sobre sesgos de voz (género, acento, registro) ni sobre el dataset de entrenamiento, por lo que no puede evaluarse su cobertura lingüística o sociolingüística.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yarla1234/stockwise-voices
- Modelo base: https://huggingface.co/thewh1teagle/piper-he-noa
- G2P para hebreo (renikud): https://huggingface.co/renikud/renikud
- Piper (proyecto de TTS): https://github.com/rhasspy/piper
