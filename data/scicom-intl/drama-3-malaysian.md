# Scicom-intl/Drama-3-Malaysian

## Resumen

Drama-3-Malaysian es un modelo de síntesis de voz (text-to-speech) expresiva desarrollado por Scicom-intl mediante fine-tuning de fishaudio/drama-3. Resuelve la generación de voz natural en malayo, Manglish (mezcla de malayo e inglés) y malayo-inglés, idiomas con poca cobertura en modelos TTS de alta calidad. Su principal innovación es el control de estilo emocional mediante etiquetas entre corchetes: el usuario escribe la emoción (feliz, nervioso, susurro, etc.) y el modelo la interpreta en la locución.

El modelo incluye dos voces integradas (masculina y femenina) sin necesidad de audio de referencia, lo que simplifica su integración. Los tags de Hugging Face indican el uso de `bsgemm-moe`, sugiriendo una arquitectura MoE, aunque el tamaño exacto de parámetros no está publicado. Es relevante ahora por su especialización en un registro lingüístico real y cotidiano (code-switching malayo-inglés) y por su fecha reciente de publicación (diciembre de 2026). El repositorio ocupa 82,0 GB, lo que sugiere pesos en safetensors en múltiples precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | fish_omni (tag de Hugging Face, variante de drama-3); tag adicional `bsgemm-moe` sugiere componente MoE, detalles no disponibles |
| Parametros totales | no disponible (el recuento de parámetros sin verificar no debe usarse para inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malayo (ms), malayo-inglés y Manglish (en) |
| Licencia | fish-audio-community-license (uso no comercial y de investigación) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de fishaudio/drama-3, que cuenta con la etiqueta de pipeline `fish_omni` en Hugging Face. Los metadatos incluyen la etiqueta `bsgemm-moe`, que apunta a una arquitectura con capas de mezcla de expertos implementadas con GEMM por bloques; no obstante, no se publica el número de expertos, parámetros activos ni el detalle de las capas. El modelo base está orientado a generación de voz expresiva con control de emoción mediante etiquetas textuales entre corchetes.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el fine-tune se entrenó por Scicom-intl y que no es un modelo oficial de Fish Audio. Los ejemplos de la model card muestran prompts con etiquetas de voz (`<|speaker:0|>` para masculina y `<|speaker:1|>` para femenina), estilos en corchetes y sonidos no verbales como `[sighs]` o `[laughs softly]`.

## Capacidades

- Generación de voz expresiva en malayo, Manglish y malayo-inglés con control de emoción mediante etiquetas en corchetes (feliz, emocionado, susurro, nervioso, molesto, triste, sarcástico, enfadado, asustado, risa, cálido, sorprendido).
- Dos voces integradas (masculina y femenina) sin necesidad de clip de referencia.
- Inserción de sonidos no verbales en posiciones concretas del texto: `[sighs]`, `[laughs softly]`, `[clears throat]`.
- Control de acento malayo mediante la etiqueta `Malaysian accent` al inicio del prompt.
- Normalización de números mediante palabras (`dua puluh ringgit` en lugar de `RM20`); no hay expansión automática documentada.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada (clonación por referencia) ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente telefónica en Malasia: el modelo puede generar respuestas con tono cálido y mezcla natural de malayo e inglés, adecuado para líneas de soporte y IVR con audios pregenerados por guion.
- Doblaje y locución para vídeo y publicidad local: permite generar variantes emocionales (entusiasmo, sarcasmo, cercanía) de un mismo guion sin regrabar con actores.
- Audiolibros y narración de historias: las etiquetas de estilo y los sonidos no verbales permiten dar matices narrativos (suspiros, risas) en diálogos de personajes.
- Contenido para redes sociales: generación rápida de clips de voz en Manglish para creadores que producen contenido mixto malayo-inglés.
- Accesibilidad y lectura de pantalla para hablantes de malayo: conversión de texto a voz natural con los dos registros de voz integrados.
- Prototipado de asistentes conversacionales y chatbots de voz: los dos altavoces predefinidos y el control de estilo facilitan pruebas de UX de voz sin infraestructura de clonación.
- Generación de avisos y mensajes de voz para apps de mensajería: la emoción controlada permite tonos empáticos o urgentes según el escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye comparativas cualitativas mediante clips de audio (misma frase en Drama 3 y en Drama-3-Malaysian), pero sin métricas objetivas como MOS, WER o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (82,0 GB) sugiere pesos en varias precisiones y un modelo de gran tamaño, pero no permite derivar con fiabilidad la VRAM necesaria.
- GPU recomendadas: no disponibles. Un repositorio de este volumen apunta a GPU de clase servidor (A100, H100) para cargar los pesos en precisión alta, pero no hay datos oficiales.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del repositorio, improbable en GPU de consumo sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores; el pipeline de Hugging Face es `text-to-speech` y los formatos son safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama-3-Malaysian (Scicom-intl) | no disponible | no disponible | ms, en | fish-audio-community-license (no comercial) | Hugging Face |
| fishaudio/drama-3 (base) | no disponible | no disponible | no disponible en la informacion | fish-audio-community-license | Hugging Face |
| Alternativas TTS en malayo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables para realizar una comparativa cuantitativa. La única referencia directa es el modelo base fishaudio/drama-3, del que este modelo es un fine-tune.

## Limitaciones y advertencias

- Licencia fish-audio-community-license: uso restringido a investigación y no comercial; verificar términos antes de cualquier despliegue comercial.
- No es un modelo oficial de Fish Audio; el soporte y las actualizaciones dependen de Scicom-intl.
- Sesgos desconocidos: no hay documentación sobre sesgos dialectales o de género en las dos voces integradas.
- Riesgo de alucinación de audio: como todo TTS generativo, puede producir pronunciaciones anómalas o artefactos en texto fuera de dominio.
- Sesgo de registro: el modelo está afinado para malayo, Manglish y malayo-inglés; el comportamiento en otros idiomas no está documentado.
- No se especifican límites de longitud de texto ni de contexto, ni mecanismos de normalización de números; la model card indica escribir los números como palabras.
- El tamaño del repositorio (82,0 GB) implica requisitos de almacenamiento y despliegue elevados frente a modelos TTS ligeros.
- La información de arquitectura es escasa: la etiqueta `bsgemm-moe` no viene acompañada de especificaciones de número de parámetros ni de expertos.

## Enlaces

- https://huggingface.co/Scicom-intl/Drama-3-Malaysian
- https://huggingface.co/fishaudio/drama-3
- https://huggingface.co/Scicom-intl/Drama-3-Malaysian/blob/main/LICENSE
- Clips de audio de comparación en el repositorio: https://huggingface.co/Scicom-intl/Drama-3-Malaysian/resolve/main/samples/demo01_base.mp3 y https://huggingface.co/Scicom-intl/Drama-3-Malaysian/resolve/main/samples/demo01_finetuned.mp3 (y los correspondientes de demo02 a demo12)
