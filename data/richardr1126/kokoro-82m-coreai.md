# richardr1126/Kokoro-82M-CoreAI

## Resumen

Kokoro-82M-CoreAI es una conversión del modelo de síntesis de voz Kokoro-82M (desarrollado originalmente por hexgrad) al formato Core AI de Apple y a ONNX, realizada por el usuario richardr1126 para su integración en las aplicaciones OpenReader. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación del checkpoint original (fijado en la revisión `f3ff3571791e39611d31c381e3a41a3af07b4987`) en artefactos ejecutables sobre el stack de inferencia de Apple y sobre un worker de cómputo basado en ONNX.

El modelo resuelve el problema de desplegar un TTS ligero (82 millones de parámetros) en entornos Apple, tanto en iOS mediante bundles `.aimodel` como en un worker de cómputo independiente mediante `model.onnx`. La relevancia actual radica en que permite ejecutar síntesis de voz local de baja latencia sin depender de servicios en la nube, con licencia Apache-2.0 y soporte de voces preentrenadas en formato `.npy`.

La información disponible es limitada: la model card se centra en el proceso de exportación y verificación, no en las características arquitectónicas internas del modelo base. Los datos sobre arquitectura, entrenamiento y benchmarks del Kokoro-82M original no se detallan en esta ficha más allá de lo que la model card menciona explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de TTS; la model card no describe la arquitectura interna) |
| Parametros totales | 82M (según el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de texto y 2048 frames de audio (límites de exportación dinámica) |
| Tipos de cuantizacion | no disponible (la model card menciona "quantized" en los tags de base_model, sin detallar el esquema) |
| Idiomas soportados | en (inglés); el repositorio incluye tablas G2P para español, hindi, italiano y portugués brasileño, pero el pipeline declarado es solo inglés |
| Licencia | apache-2.0 |
| Formato de pesos | Core AI bundles (`.aimodel`), ONNX (`model.onnx`), voces en `.npy` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Kokoro-82M. Lo que sí detalla es la estructura de la conversión: tres bundles Core AI separados (predictor, prosody y vocoder), un `runtime.json`, un `config.json` fijado y paquetes de voz en formato `.npy`. Para el worker de cómputo se proporciona un único `model.onnx` que emite duraciones por token junto con los paquetes de voz en bruto.

El proceso de exportación se reproduce con Python 3.11 sobre macOS 27, usando el índice de paquetes de Apple y `en_core_web_sm` 3.8.0 como frontend de referencia para inglés (Misaki). La verificación compara la salida contra una referencia PyTorch (nunca contra la propia salida de Core AI) exigiendo una correlación de espectro de magnitud mayor o igual a 0.99, y reporta la correlación de forma de onda. Las longitudes son dinámicas hasta 512 tokens y 2048 frames, configurables con `--max-tokens` y `--max-frames`. No se aportan datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Generación de duraciones por token en la variante ONNX, lo que permite control temporal fino del audio.
- Soporte de paquetes de voz preentrenados en formato `.npy` (`af_heart` se usa como voz de referencia en los ejemplos de verificación).
- Conversión de grafemas a fonemas (G2P) para inglés mediante reglas aprendidas de los diccionarios de Misaki (Apache-2.0).
- Tablas G2P adicionales para español, hindi, italiano y portugués brasileño, aprendidas de las propias lecturas de Kokoro (CC BY 2.0 FR), aunque el pipeline declarado sigue siendo solo inglés.
- Ejecución local en iOS mediante Core AI y en un worker de cómputo mediante ONNX.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones iOS: los bundles `.aimodel` se copian al contenedor de la app en `Library/Application Support/KokoroModel/` y permiten sintetizar texto en el dispositivo sin conexión, aprovechando el stack Core AI de Apple.
- Síntesis de voz en un worker de cómputo: el `model.onnx` con duraciones por token se integra en el worker `kokoro-local` de OpenReader para generar audio en servidores o entornos sin Core AI.
- Accesibilidad en dispositivos Apple: integración de lectura de contenido textual para usuarios con discapacidad visual, con latencia baja al ejecutarse localmente y sin enviar texto a terceros.
- Generación de audiolibros o contenido narrado: el control de duraciones por token y los paquetes de voz permiten producir narraciones con cadencia ajustable y voces consistentes.
- Pruebas de regresión de TTS en CI: el script de exportación con `--verify` compara espectro y forma de onda contra PyTorch, lo que sirve para validar que una nueva conversión no degrada la calidad del audio.
- Investigación en TTS ligero: con 82M de parámetros y licencia Apache-2.0, el modelo es adecuado como base para experimentos de síntesis de voz en hardware modesto y para estudiar el pipeline G2P multilingüe incluido.
- Localización fonética: las tablas G2P para español, hindi, italiano y portugués brasileño permiten experimentar con la conversión de texto a fonemas en esos idiomas, aunque la síntesis declarada sea solo en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta criterios de verificación de la exportación (correlación de espectro de magnitud mayor o igual a 0.99 y correlación de forma de onda), no métricas de calidad de síntesis como MOS ni comparaciones con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 82M de parámetros, el modelo es muy ligero, pero la model card no proporciona cifras de memoria.
- GPU recomendadas: no disponible. La conversión Core AI está pensada para hardware Apple; la variante ONNX puede ejecutarse en CPU o GPU según el runtime, sin especificación en la documentación.
- Compatibilidad con GPU de consumo: no disponible de forma explícita, aunque el tamaño del modelo (82M) sugiere que cabría en GPUs de consumo; no se confirma en la información proporcionada.
- Opciones de despliegue: Core AI en iOS (bundles `.aimodel`), ONNX Runtime para el worker `kokoro-local`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que las longitudes son dinámicas hasta 512 tokens y 2048 frames, sin cifras de rendimiento.
- Nota de validación: el simulador de iOS no incluye Core AI, por lo que los bundles deben validarse en hardware real copiándolos al contenedor de la app y ejecutando `Scripts/check-iphone-tts.py --engine kokoro --case muted`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M-CoreAI | 82M | 512 tokens / 2048 frames | en (G2P adicional para es, hi, it, pt-BR) | apache-2.0 | Core AI, ONNX |
| hexgrad/Kokoro-82M (base) | 82M | no disponible | en | apache-2.0 | PyTorch (checkpoint original) |
| Otros TTS ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base hexgrad/Kokoro-82M, del que esta conversión deriva y con el que comparte checkpoint.

## Limitaciones y advertencias

- El pipeline declarado solo soporta inglés; las tablas G2P para otros idiomas no implican síntesis funcional en ellos.
- La model card no documenta sesgos del modelo base ni riesgos de alucinación específicos; al ser un TTS, el riesgo principal es una pronunciación incorrecta o una prosodia defectuosa, no la generación de contenido falso.
- La validación de los bundles Core AI no puede hacerse en el simulador de iOS; requiere hardware real y el script `Scripts/check-iphone-tts.py`.
- El repositorio fija revisiones concretas y cada app ancla una revisión, por lo que actualizar el modelo exige revisar la compatibilidad con la app.
- Los checkpoints, entornos y audio deben mantenerse en `Models/` (ignorado); solo se publican los tres bundles, `runtime.json`, `config.json`, la receta y los avisos.
- La licencia Apache-2.0 permite uso comercial, pero las tablas G2P adicionales derivadas de las lecturas de Kokoro se declaran bajo CC BY 2.0 FR, lo que conviene verificar antes de redistribuirlas.
- No hay datos publicados de calidad de síntesis (MOS), latencia ni throughput, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- El tamaño del repositorio es de 1.4 GB, relevante para el almacenamiento en dispositivos móviles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardr1126/Kokoro-82M-CoreAI
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Documentación ONNX del repositorio: `onnx/README.md` (referenciada en la model card)
- Documentación G2P del repositorio: `g2p/README.md` (referenciada en la model card)
- Procedencia y licencias de exportación: `PROVENANCE.md` (referenciado en la model card)
- Script de verificación en iPhone: `Scripts/check-iphone-tts.py` (referenciado en la model card)
