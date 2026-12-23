# zhaochenyang20/voxt-ios-models

## Resumen

Voxt iOS Models es un repositorio de modelos convertidos a Core ML y Core AI para la app Voxt de iOS, orientada al reconocimiento de voz en dispositivo y a la limpieza de texto. El autor, zhaochenyang20, parte de tres modelos Qwen: Qwen3-ASR-0.6B para reconocimiento de voz, Qwen3.5-0.8B-Base y Qwen3-4B-Instruct-2507 para limpieza y postprocesado de texto. No se ha reentrenado ningún peso: el trabajo consiste en conversión de formato y cuantización a 4-8 bits.

El repositorio se distribuye en piezas de como máximo 32 MiB, nombradas por su SHA-256, y un `catalog.json` que describe cada archivo y el orden de concatenación. El tamaño total del repo es de 5,0 GB. La licencia es Apache-2.0, heredada de los modelos fuente. Es relevante para desarrolladores que necesiten inferencia local en iOS con modelos Qwen pequeños y medianos, sin depender de servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base Qwen3-ASR, Qwen3.5 y Qwen3), convertidos a Core ML / Core AI |
| Parametros totales | 0,6B (ASR), 0,8B (limpieza de texto) y 4B (limpieza de texto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 a 8 bits (cuantizacion post-entrenamiento, sin reentrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML, Core AI y GGUF (solo vocabulario del tokenizer del modelo 4B, sin pesos) |

## Arquitectura y entrenamiento

Los modelos subyacentes son transformers de la familia Qwen: Qwen3-ASR-0.6B para reconocimiento automático de voz, Qwen3.5-0.8B-Base y Qwen3-4B-Instruct-2507 para limpieza de texto. El repositorio no aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en los modelos base.

La contribución técnica del repositorio es la conversión a los runtimes de Apple (Core ML y Core AI) y la cuantización a 4-8 bits, manteniendo los pesos originales sin reentrenamiento. La distribución en piezas de hasta 32 MiB con verificación por SHA-256 está pensada para la descarga incremental desde la app iOS.

## Capacidades

- Reconocimiento automático de voz en dispositivo (modelo Qwen3-ASR 0.6B, runtime Core ML, 0,86 GB).
- Limpieza y postprocesado de texto con Qwen3.5 0.8B (runtime Core AI, 0,90 GB).
- Limpieza y postprocesado de texto con Qwen3 4B (runtime Core ML, 3,25 GB).
- Inferencia local en iOS sin conexión a servidores externos.
- Descarga incremental por piezas con verificación de integridad SHA-256.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información del repositorio.
- Capacidades multilingües: no disponible.

## Casos de uso

- Dictado por voz en iOS: el modelo Qwen3-ASR 0.6B convierte audio en texto en el dispositivo, con 0,86 GB de huella y sin enviar datos a la nube.
- Limpieza de transcripciones: el modelo Qwen3.5 0.8B (0,90 GB) corrige puntuación, muletillas y formato sobre el texto generado por el ASR antes de mostrarlo al usuario.
- Postprocesado de mayor calidad en dispositivos con más recursos: el modelo Qwen3 4B (3,25 GB) aplica reescritura y normalización más elaborada cuando el espacio y la memoria lo permiten.
- Apps de notas y productividad offline: integración de dictado y limpieza de texto sin conexión, útil en entornos sin red o con requisitos de privacidad.
- Privacidad y cumplimiento: al ejecutarse en dispositivo, el audio y el texto no salen del terminal, lo que facilita el cumplimiento de normativas de protección de datos.
- Distribución controlada en producción: el uso de `catalog.json` con SHA-256 y piezas de 32 MiB permite fijar revisiones exactas y verificar la integridad de cada descarga en la app.
- Prototipado de pipelines ASR + LLM en iOS: combinación de los tres modelos para construir un flujo completo de voz a texto limpio dentro de una app nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0,86 GB (ASR 0,6B), 0,90 GB (0,8B) y 3,25 GB (4B) según los tamaños de archivo del repositorio.
- Hardware objetivo: dispositivos iOS con Core ML y Core AI; el repositorio no especifica modelos de iPhone o iPad concretos.
- GPU de escritorio: no aplica; los pesos están en formato Core ML/Core AI, no en safetensors ni GGUF con pesos.
- Opciones de despliegue: app iOS con Core ML y Core AI; el único archivo GGUF del repositorio contiene solo el vocabulario del tokenizer del modelo 4B, sin pesos, por lo que no permite inferencia con llama.cpp u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voxt iOS Models (este repo) | 0,6B / 0,8B / 4B | no disponible | Core ML, Core AI | Apache-2.0 | Hugging Face (repo zhaochenyang20/voxt-ios-models) |
| Qwen3-ASR-0.6B | 0,6B | no disponible | Transformers | Apache-2.0 | Hugging Face (Qwen/Qwen3-ASR-0.6B) |
| Qwen3.5-0.8B-Base | 0,8B | no disponible | Transformers | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-0.8B-Base) |
| Qwen3-4B-Instruct-2507 | 4B | no disponible | Transformers | Apache-2.0 | Hugging Face (Qwen/Qwen3-4B-Instruct-2507) |

Los tres modelos fuente son la referencia directa; este repositorio aporta la conversión a runtimes de Apple y la cuantización a 4-8 bits. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- La cuantización a 4-8 bits modifica los pesos y puede degradar la calidad respecto a los modelos originales en precisión completa.
- El repositorio no documenta idiomas soportados, longitud de contexto ni datos de entrenamiento de los modelos base.
- No hay benchmarks publicados que permitan estimar la calidad tras la conversión y cuantización.
- El archivo GGUF incluido contiene solo el vocabulario del tokenizer del modelo 4B, sin pesos; no sirve para inferencia con llama.cpp u Ollama.
- La app espera el `catalog.json` exacto con el que fue compilada: es necesario fijar una revisión al descargar para evitar incompatibilidades.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base Qwen.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhaochenyang20/voxt-ios-models
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base Qwen3.5-0.8B-Base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
