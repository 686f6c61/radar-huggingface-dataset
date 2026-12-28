# uezo/maid-k2-3481-tiny-voca

## Resumen
AI Maid K2-3481 · Tiny Voca es un modelo de síntesis de voz (text-to-speech) de código abierto desarrollado por el usuario uezo. Implementa una voz sintética diseñada originalmente a partir de una descripción textual, disponible en dos variantes entrenadas de forma independiente: inglés estadounidense (`en`) y mandarín (`zh`). El modelo resuelve la generación de voz offline sin necesidad de grabaciones de referencia, produciendo audio mono a 24 kHz.

Su relevancia actual radica en el tamaño extremadamente reducido: el repositorio pesa 0,1 GB y los pesos cuantizados en ONNX INT4 ocupan tan solo 4,18 MB (inglés) y 4,30 MB (mandarín), lo que permite inferencia en CPU sin GPU dedicada. La librería propietaria utilizada es `tiny-voca`, que procesa el texto mediante código y diccionarios incluidos en el propio repositorio. Se publica bajo licencia Apache 2.0 y está pensado para aplicaciones de voz en las que el espacio de almacenamiento y el cómputo son recursos críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS de tamaño tiny; la model card no detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (modelo de síntesis de voz, no de lenguaje) |
| Tipos de cuantización | ONNX INT4, ONNX INT8, ONNX FP32, PyTorch FP32 |
| Idiomas soportados | en (inglés estadounidense), zh (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int4, int8, fp32) y PyTorch (`.pt`) |

Tamaños de los pesos por formato y variante:

| Formato | Inglés (en) | Mandarín (zh) |
|---|---:|---:|
| ONNX INT4 | 4,18 MB | 4,30 MB |
| ONNX INT8 | 6,34 MB | 6,46 MB |
| ONNX FP32 | 18,77 MB | 18,89 MB |
| PyTorch FP32 | 18,21 MB | 18,32 MB |

## Arquitectura y entrenamiento
La model card no proporciona detalles sobre la arquitectura interna del modelo (número de capas, mecanismo de atención, componentes de vocoder o tipo de red). Se indica que se implementa sobre la librería `tiny-voca`, con una variante específica para chino (`tiny-voca-zh`), y que tanto el inglés como el mandarín corresponden a dos modelos entrenados de forma independiente. La inferencia se distribuye en formato ONNX y en PyTorch.

El modelo se entrenó con datos sintéticos y se menciona que la voz fue diseñada a partir de una descripción textual. La model card remite al archivo `training/README.md` como fuente principal de información sobre los datos de entrenamiento y al repositorio `uezo/maid-k2-3481-multilingual` para el dataset original y el modelo Style-Bert-VITS2 de referencia. No se indican en la información disponible el número de tokens de audio, la composición del dataset, técnicas de alineamiento o procesos de refinamiento (RLHF, DPO), por lo que esos datos se consideran no disponibles.

## Capacidades
- Síntesis de voz en inglés estadounidense y en mandarín mediante dos modelos separados.
- Generación de audio mono a 24 kHz y de 16 bits PCM en formato WAV.
- Ejecución completamente offline sobre CPU, sin necesidad de grabación de referencia (zero-shot no requerido).
- Control de velocidad de habla en un rango de 0.5 a 2.0 veces.
- Control determinista mediante semilla de ruido (`--seed`), lo que permite reproducir exactamente la misma secuencia de síntesis.
- Cuantización seleccionable entre INT4, INT8 y FP32 para ajustar el equilibrio entre tamaño y calidad.
- En mandarín, manejo de palabras latinas intercaladas: lee `Beethoven` como 贝多芬, deletrea `XYZ` y aplica una pronunciación personalizada para `USB`.
- No soporta tool calling, function calling, capacidades de agente ni razonamiento multi-paso, al ser un modelo exclusivamente de TTS.
- No se mencionan capacidades de clonación de voz, emoción controlable, visión ni audio de entrada.

## Casos de uso
- Asistentes de voz embebidos en dispositivos de bajos recursos: el modelo INT4 ocupa menos de 5 MB y se ejecuta en CPU, lo que lo hace apto para Raspberry Pi, microcontroladores con Linux o dispositivos IoT que necesiten retroalimentación por voz sin GPU.
- Notificaciones y avisos de sistema en aplicaciones de escritorio: integración directa con ONNX Runtime para leer recordatorios, alertas o mensajes de estado con una voz consistente y sin dependencias en la nube.
- Aplicaciones de accesibilidad para usuarios con discapacidad visual: lectura de texto en inglés o mandarín offline, con velocidad ajustable (0.5–2.0) para adaptarse a las preferencias del usuario.
- Generación de avisos meteorológicos y resúmenes diarios: la model card incluye ejemplos de briefing matinal en ambos idiomas; el modelo es adecuado para locuciones cortas, informativas y repetitivas en las que prima la ligereza sobre la expresividad.
- Prototipado de videojuegos o personajes interactivos: la voz sintética con personalidad «AI maid» y la semilla de ruido fija permiten pre-renderizar o generar en tiempo real diálogos en inglés y mandarín para NPCs.
- Contenido multilingüe de bajo coste: generación de locuciones de muestra para cursos de idiomas, baritas publicitarias o demos de producto donde el mandarín y el inglés convivan en un mismo flujo (incluyendo palabras latinas dentro de frases chinas).
- Pruebas de regresión de audio en CI/CD: el control por semilla y la existencia de tres niveles de cuantización permiten tests deterministas que comparen la salida entre versiones de INT4, INT8 y FP32.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente ofrece muestras de audio comparativas por precisión (INT4, INT8 y FP32) en inglés y mandarín, pero sin métricas objetivas de calidad como MOS, WER o latencia medida.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo no requiere GPU; al ejecutarse sobre CPU mediante ONNX Runtime, la memoria VRAM es de 0 MB. El consumo de RAM dependerá del formato: en torno a unos pocos cientos de MB para el modelo INT4 y algo más para FP32, aunque la model card no publica cifras exactas.
- GPU recomendadas: no aplica; el diseño está orientado a CPU. Cualquier GPU es compatible si se usa ONNX Runtime con aceleración, pero no es necesaria.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; es una de sus principales ventajas.
- Opciones de despliegue: ONNX Runtime (mediante `examples/speak.py`) y PyTorch (mediante `examples/speak_torch.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo de TTS de este tipo.
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de síntesis ni mediciones de velocidad.

## Comparativa con modelos similares
La model card menciona un modelo hermano del mismo autor, `uezo/maid-k2-3481-chibi-tts`, para japonés y basado en GGUF, que utiliza un runtime distinto al de Tiny Voca. También referencia el modelo original `uezo/maid-k2-3481-multilingual`, basado en Style-Bert-VITS2. No se ofrecen en la información proporcionada comparativas de rendimiento ni especificaciones de terceros.

| Modelo | Licencia | Idiomas | Tamaño de pesos | Formato | Runtime |
|---|---|---|---|---|---|
| maid-k2-3481-tiny-voca (en) | Apache 2.0 | Inglés estadounidense | 4,18–18,77 MB | ONNX, PyTorch | tiny-voca / ONNX Runtime |
| maid-k2-3481-tiny-voca (zh) | Apache 2.0 | Mandarín | 4,30–18,89 MB | ONNX, PyTorch | tiny-voca / ONNX Runtime |
| maid-k2-3481-chibi-tts | no disponible | Japonés | no disponible | GGUF | Runtime distinto (no especificado) |
| maid-k2-3481-multilingual | no disponible | Multilingüe | no disponible | no disponible | Style-Bert-VITS2 |

No se dispone de datos comparativos de benchmarks con modelos de terceros como Piper, Coqui TTS o Kokoro en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos conocidos, pero al ser una voz sintética entrenada con datos sintéticos, la model card no informa sobre la distribución de los datos de entrenamiento ni su posible sesgo.
- Riesgo de alucinación: en un modelo TTS, el riesgo se traduce en mala pronunciación, prosodia artificial o errores en la lectura de palabras poco frecuentes. La propia model card advierte de que los nombres de letras en mandarín son aproximaciones y que, para frases completas en inglés, debe usarse el modelo inglés.
- Limitaciones idiomáticas: el modelo no alterna automáticamente entre inglés y mandarín; el usuario debe seleccionar el modelo adecuado según el texto. En mandarín, las palabras latinas se procesan con reglas específicas (`Beethoven` → 贝多芬, deletreo de `XYZ`), lo que puede no ser óptimo para cualquier caso.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y sin garantías; no hay restricciones adicionales documentadas.
- Caveats para producción: aunque el modelo es ligero, el hecho de que la inferencia dependa de la librería `tiny-voca` (código y diccionarios incluidos en el repositorio) implica revisar el mantenimiento de esas dependencias. No hay benchmarks ni mediciones de latencia públicas, por lo que conviene validar la calidad en el caso de uso concreto antes de desplegarlo.
- El repositorio se creó el 2026-12-28 y no tiene descargas ni likes registrados, de modo que su estabilidad y soporte comunitario no están contrastados.

## Enlaces
- Hugging Face: https://huggingface.co/uezo/maid-k2-3481-tiny-voca
- Modelo hermano en japonés: https://huggingface.co/uezo/maid-k2-3481-chibi-tts
- Modelo original y dataset: https://huggingface.co/uezo/maid-k2-3481-multilingual
- Documentación de datos de entrenamiento: `training/README.md` dentro del repositorio
- Ejemplos de uso en ONNX: `examples/speak.py`
- Ejemplos de uso en PyTorch: `examples/speak_torch.py`
- Muestras de audio: carpeta `samples/` del repositorio (textos en `samples/texts.json`)
