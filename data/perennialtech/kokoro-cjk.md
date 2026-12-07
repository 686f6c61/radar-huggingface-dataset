# perennialtech/kokoro-cjk

## Resumen

kokoro-cjk es un checkpoint derivado de hexgrad/Kokoro-82M, un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario perennialtech mediante ajuste fino sobre el modelo base de Hexgrad. Su propósito es extender las capacidades del Kokoro original, centrado en inglés, para cubrir de forma nativa cuatro idiomas: inglés, chino mandarín, japonés y coreano, incluyendo la conmutación de código (code-switching) entre ellos dentro de una misma emisión y manteniendo una única voz consistente (`af_heart`).

El modelo conserva la arquitectura StyleTTS2 del Kokoro original, con 82 millones de parámetros y una frecuencia de muestreo de 24 kHz. La innovación principal reside en la ampliación del vocabulario de tokens fonéticos: mantiene los 114 identificadores originales y reasigna 12 identificadores no utilizados a etiquetas explícitas de idioma, tonos del mandarín, marcadores de acento tonal del japonés y marcadores laríngeos y de coda del coreano, alcanzando un total de 178 tokens.

Es relevante para desarrolladores que necesitan un sistema TTS ligero, multilingüe y con licencia Apache 2.0 que pueda desplegarse en entornos con recursos limitados y que ofrezca compatibilidad directa con TensorRT 11 en FP16. El repositorio ocupa 0,4 GB e incluye además un componente opcional de extensión de ancho de banda que eleva la salida de 24 kHz a 48 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (Kokoro) |
| Parámetros totales | 82 millones |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (compatible con TensorRT 11); otras no disponibles |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), `config.json`, voice pack `.pt` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura StyleTTS2 empleada por Kokoro-82M, un diseño de TTS neuronal con 82 millones de parámetros que genera audio a 24 kHz. El checkpoint es un ajuste fino (finetune) del modelo base hexgrad/Kokoro-82M, según los metadatos del repositorio. La modificación arquitectónica clave es la expansión del vocabulario de tokens de 114 a 178 identificadores: los 114 originales se preservan y 12 identificadores previamente no utilizados se asignan a etiquetas explícitas de idioma (Ⓐ Ⓩ Ⓙ Ⓚ), tonos del mandarín (→ ↗ ↓ ↘ ˧), marcador de descenso tonal del japonés (ꜜ) y marcadores laríngeos y de coda del coreano.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se distribuye como un reemplazo directo (drop-in) del checkpoint original, con un único pack de voz (`af_heart`) y compatibilidad nativa con TensorRT 11 en FP16. Incluye un componente opcional de extensión de ancho de banda (`bwe_24k_to_48k.pt`) basado en FIR dual que permite elevar la señal de 24 kHz a 48 kHz.

## Capacidades

- Síntesis de voz multilingüe en inglés, chino mandarín, japonés y coreano con una única voz consistente (`af_heart`).
- Conmutación de código (code-switching) entre los cuatro idiomas dentro de una misma emisión.
- Representación explícita de tonos del mandarín y del acento tonal (pitch accent) del japonés mediante tokens dedicados.
- Marcado de rasgos laríngeos y de coda del coreano.
- Generación de audio a 24 kHz, con extensión opcional a 48 kHz mediante el componente sidecar.
- Compatibilidad nativa con TensorRT 11 en FP16 para inferencia acelerada.
- Reemplazo directo del checkpoint hexgrad/Kokoro-82M sin cambios en el pipeline.

## Casos de uso

- Asistentes de voz multilingües: el modelo permite atender a usuarios que alternan inglés y chino, japonés o coreano en una misma conversación, manteniendo una voz coherente gracias a la conmutación de código nativa.
- Lectura de textos mixtos en aplicaciones de accesibilidad: artículos o interfaces que combinan términos en inglés con contenido en CJK pueden narrarse sin saltos de voz ni cambios de motor TTS.
- Doblaje y localización de contenido: para producir pistas de audio en varios idiomas asiáticos desde un único modelo ligero, reduciendo la complejidad del pipeline de producción.
- Sistemas embebidos y edge computing: con 82 millones de parámetros y 0,4 GB de repositorio, el modelo cabe en dispositivos con recursos limitados y puede ejecutarse en FP16 con TensorRT 11.
- Aprendizaje de idiomas: generación de pronunciación en mandarín con tonos explícitos, japonés con acento tonal y coreano con marcadores laríngeos, útil en aplicaciones de práctica auditiva.
- Prototipado rápido de interfaces de voz: al ser un reemplazo directo de Kokoro-82M con licencia Apache 2.0, permite integrarse en proyectos comerciales sin fricción legal ni cambios en el código existente.
- Generación de audio de alta fidelidad: el componente de extensión de ancho de banda permite obtener salidas a 48 kHz cuando la aplicación lo requiera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16, dado el tamaño de 82 millones de parámetros (aproximadamente 164 MB solo en pesos).
- GPU recomendadas: cualquier GPU con soporte para TensorRT 11 en FP16; se beneficia de GPUs NVIDIA modernas (A100, H100, RTX 4090, RTX 3090, entre otras).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM; también es viable en CPU para inferencia no acelerada.
- Opciones de despliegue: TensorRT 11 (compatible de forma nativa), PyTorch con los pesos `.pth`; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kokoro-cjk | 82 M | en, zh, ja, ko | no disponible | Apache 2.0 | Hugging Face |
| hexgrad/Kokoro-82M | 82 M | en (principalmente) | no disponible | Apache 2.0 | Hugging Face |
| StyleTTS2 | no disponible | en | no disponible | no disponible | Repositorio académico |

El modelo base Kokoro-82M comparte arquitectura y tamaño, pero no cubre de forma nativa los idiomas CJK ni la conmutación de código. StyleTTS2 es el diseño arquitectónico de referencia sobre el que se construye Kokoro, orientado principalmente al inglés.

## Limitaciones y advertencias

- Una única voz disponible (`af_heart`); no se ofrece variedad de hablantes en este checkpoint.
- No se han publicado datos sobre sesgos, calidad por idioma ni evaluación subjetiva (MOS) en la información disponible.
- Riesgo de alucinación o artefactos de pronunciación en textos con mezclas de idioma no contempladas o en dominios léxicos alejados del entrenamiento.
- La cobertura de los idiomas CJK depende de la correcta tokenización fonética; textos con caracteres poco frecuentes o préstamos pueden degradar la calidad.
- No se documenta el proceso de entrenamiento ni la composición del dataset, lo que dificulta evaluar sesgos lingüísticos o culturales.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías explícitas sobre el rendimiento en producción.
- El componente de extensión de ancho de banda es opcional y su calidad no está cuantificada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/kokoro-cjk
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
