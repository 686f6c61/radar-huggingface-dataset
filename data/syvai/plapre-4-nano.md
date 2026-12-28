# syvai/plapre-4-nano

## Resumen

Plapre 4 nano es un modelo de síntesis de voz (text-to-speech) en danés desarrollado por el usuario syvai a partir de kyutai/pocket-tts. Con aproximadamente 109,5 millones de parámetros en sus pesos, convierte texto danés en audio expresivo con etiquetas de sonido y estilo incrustadas directamente en la entrada (por ejemplo, `[laughs]` o `[whispers]`). Su propuesta principal es la eficiencia: genera audio en streaming desde una CPU convencional, con 30 ms hasta el primer sonido y una velocidad aproximada de 9 veces el tiempo real.

El modelo ofrece dos voces, Sí¸ren y Freja, junto con 22 etiquetas de sonido y 91 etiquetas de estilo, lo que permite dirigir la interpretación sin necesidad de modelos adicionales. La lectura de números, fechas y horas en formato danés viene resuelta de serie, y el texto largo se divide automáticamente en fragmentos.

Es relevante porque demuestra que un TTS expresivo y de baja latencia puede funcionar sin GPU, con un repositorio de solo 0,4 GB y licencia CC BY 4.0. No obstante, su alcance está limitado a un único idioma (danés), por lo que fuera de ese mercado su utilidad es marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 109.502.146 (metadatos del Hub) |
| Parametros activos | no disponible (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el binario Rust admite `--quantize`) |
| Idiomas soportados | danés (`da`) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Lo que sí se sabe es que el modelo deriva de kyutai/pocket-tts mediante ajuste fino (tag `base_model:finetune:kyutai/pocket-tts`) y que expone una pipeline `text-to-speech` con la librería `pocket-tts`. El repositorio incluye ficheros auxiliares `plapre4.py`, `danish_numbers.py`, `style_tags.json`, un `config.yaml` y pesos de voz `voices/freja.safetensors` (y presumiblemente `soren`), lo que sugiere un pipeline de decodificación con normalización numérica y clasificación de etiquetas fuera del núcleo de red neuronal.

Las innovaciones técnicas destacadas en la documentación son operativas, no arquitectónicas: generación en streaming por fragmentos de audio, latencia de 30 ms hasta el primer sonido, velocidad ~9× tiempo real en CPU, determinismo al fijar `seed=1` y un rendimiento prácticamente independiente del número de hilos (`threads=1` es tan rápido como `threads=4`). También existe un binario en Rust (rama v4.0.2 del repositorio de Kyutai) que ejecuta el modelo hasta un cuarto más rápido que la implementación en Python, con la salvedad de que el sonido resultante es algo más apagado porque el script Python realza los agudos.

## Capacidades

- Síntesis de voz en danés con dos voces: `soren` y `freja`.
- Control expresivo mediante 22 etiquetas de sonido (`[laughs]`, `[chuckles]`, `[giggles]`, `[nervous laugh]`, `[whispers]`, `[sighs]`, `[yawns]`, entre otras) y 91 etiquetas de estilo (`[excited]`, `[sleepy]`, `[angry]`, entre otras).
- Etiquetas insertables dentro o después de una oración, lo que permite cambiar el registro a mitad de frase.
- Normalización de números, fechas y horas en formato danés (`kl. 14.30`, `249 kroner`).
- Troceado automático de texto largo para síntesis por partes.
- Streaming de audio por chunks: el audio llega mientras se sigue generando.
- Reproducibilidad determinista mediante semilla (`seed=1`).
- Ejecución en CPU sin GPU, y alternativa en Rust con mayor rendimiento.
- Sin soporte de otras lenguas, de tool calling, de agentes ni de visión, por tratarse de un modelo puramente TTS.

## Casos de uso

- Síntesis de voz para lectores de noticias en danés: el modelo lee titulares y párrafos con marcados de estilo (`[excited]`, `[angry]`) para variar la entonación sin locutor humano, con velocidad ~9× tiempo real en CPU.
- Generación de audio para contenidos educativos en danés: la lectura correcta de horas y cantidades (`kl. 14.30`, `249 kroner`) elimina la necesidad de una capa de normalización manual.
- Desarrollo de asistentes de voz locales en danés: al no requerir GPU, el modelo cabe en portátiles y Raspberry Pi, y la latencia de 30 ms hasta el primer sonido es compatible con diálogo por turnos.
- Doblaje o audiodescripción de material textual en danés: la división automática de texto largo permite procesar artículos o capítulos completos sin segmentación artesanal.
- Testing automatizado de interfaces de voz en danés: el determinismo con `seed=1` permite generar regresiones de audio reproducibles en pipelines de CI.
- Locución prototipo de anuncios y podcasts daneses: las etiquetas de sonido (`[laughs]`, `[giggles]`) permiten dar naturalidad a guiones breves sin requerir actores de voz.
- Accesibilidad para usuarios daneses: lectura de correos, mensajes o documentos mediante la API de streaming, enviando ya los primeros fragmentos de audio mientras se procesa el resto del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos numéricos de rendimiento que aparecen en la model card son operativos: 30 ms hasta el primer sonido, aproximadamente 9× tiempo real en CPU, y hasta un cuarto más rápido usando el binario en Rust. No hay cifras de MOS, WER ni comparativas con otros TTS.

## Requisitos de hardware

- VRAM estimada: no disponible, pero el modelo está diseñado para ejecutarse en CPU, por lo que no requiere VRAM en uso normal.
- Almacenamiento: el repositorio ocupa ~0,4 GB, lo que incluye safetensors, scripts y muestras de audio; el modelo en sí cabe holgadamente en un SSD o incluso en tarjeta microSD para despliegues embebidos.
- GPU recomendadas: no aplica. No se documenta versión CUDA ni requisito de GPU. En todo caso, cualquier GPU compatible con PyTorch podría ejecutar la inferencia, pero la propuesta es CPU.
- Cabe en consumer GPU: irrelevante; funciona sin GPU y cabría en GPUs muy modestas si se deseara acelerar, aunque no se reportan datos.
- Opciones de despliegue: `pocket-tts` (Python, `pip install "pocket-tts==4.0.1"`) y el binario Rust de kyutai-labs/pocket-tts (rama v4.0.2), que requiere Rust, CMake y compilador de C++. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30 ms hasta el primer sonido y ~9× tiempo real en CPU; en Rust hasta un 25 % más rápido (palabras del autor).
- Hilos: `threads=1` rinde igual que `threads=4`, por lo que el despliegue en un único núcleo es viable.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | Licencia | Ejecución en CPU | Notas |
|---|---|---|---|---|---|---|
| syvai/plapre-4-nano | ~109,5 M | danés | no disponible | CC BY 4.0 | Sí, ~9× tiempo real | 2 voces, 22 etiquetas de sonido, 91 de estilo, streaming |
| kyutai/pocket-tts (modelo base) | no disponible | multilingüe según kyutai | no disponible | no disponible en los datos | Sí (base del anterior) | Modelo del que deriva este ajuste fino |
| Resto de alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de información suficiente en la búsqueda para comparar |

La comparativa fiable queda limitada al modelo base declarado en la tarjeta; el resto de alternativas no puede contrastarse con datos de la información proporcionada.

## Limitaciones y advertencias

- Cobertura idiomática: solo danés. Cualquier texto en otro idioma producirá probablemente una lectura defectuosa o no soportada.
- Sin datos de arquitectura, entrenamiento, dataset ni benchmarks: no es posible estimar sesgos de datos ni calidad objetiva más allá de las muestras de demo.
- Riesgo de alucinación de audio: no se documenta, pero el modelo no dispone de mecanismos de control más allá de las etiquetas; el texto de entrada debe revisarse antes de la síntesis.
- Las etiquetas `[laughs]`, `[whispers]`, etc. son literales y forman parte del texto; donde no se deseen, deben eliminarse para evitar artefactos.
- En el binario Rust, los números deben escribirse con letras (la normalización `danish_numbers.py` solo está operativa en Python) y el sonido resultante es más apagado.
- Al fijar `seed=1` se obtiene siempre el mismo audio; en producción conviene variar la semilla si se busca naturalidad.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene verificar cómo se cita correctamente y si el modelo base kyutai/pocket-tts impone restricciones adicionales no reflejadas en la tarjeta.
- No hay soporte para otras lenguas, para clonación de voz ni para control de prosodia más allá de las etiquetas predefinidas.
- El repositorio es muy reciente y sin actividad (0 descargas, 0 likes en el momento de la ficha), lo que añade incertidumbre sobre mantenimiento y soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syvai/plapre-4-nano
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Repositorio Kyutai Pocket TTS (Rust): https://github.com/kyutai-labs/pocket-tts
- Librería Python: paquete `pocket-tts` (versión 4.0.1 en PyPI, referenciada en la tarjeta)
- Muestras de audio: https://huggingface.co/syvai/plapre-4-nano/tree/main/samples
