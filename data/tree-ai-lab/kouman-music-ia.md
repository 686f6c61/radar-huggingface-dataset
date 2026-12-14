# Tree-AI-lab/kouman-music-IA

## Resumen

Kouman Music IA es un modelo de generación musical especializado en coupé-décalé ivoriense, atalaku y breaks roukasskass, desarrollado por Tree AI Lab (Abiyán, Costa de Marfil). Se distribuye como un fine-tuning completo del decodificador DiT de 2B parámetros de ACE-Step 1.5 (`acestep-v15-base`), una arquitectura de difusión para text-to-audio, y está pensado para producir directamente percusión de club, líneas de bajo sincopadas, guitarras estilo sebene/soukous y voces atalaku en francés y argot ivoriense.

El modelo resuelve un problema de nicho: los modelos generalistas de generación musical no reproducen con fidelidad los patrones rítmicos ni el timbre vocal del coupé-décalé. Aquí el autor ha entrenado el 100 % de los pesos del DiT durante 60 épocas en `bfloat16`, sin LoRA ni post-procesado RVC, de modo que la estética queda integrada en los pesos y no depende de prompts de estilo genéricos.

Es relevante para investigadores y desarrolladores interesados en modelos de audio culturalmente anclados y en el fine-tuning completo de arquitecturas de difusión audio. El repositorio ocupa 68,4 GB, la licencia es Apache 2.0 y el idioma declarado es únicamente francés. No hay datos publicados de benchmarks ni de volumen del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACE-Step 1.5 (`acestep-v15-base`), DiT de difusión para text-to-audio |
| Parámetros totales | 2B (decodificador DiT) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en `bfloat16` en el repo) |
| Idiomas soportados | francés (`fr`), con argot ivoriense |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre ACE-Step 1.5, un sistema de generación musical basado en un transformer de difusión (DiT) de 2B parámetros que actúa como decodificador sobre representaciones latentes de audio. La inferencia es directa sobre el DiT, con `thinking` desactivado, y el autor recomienda 60 pasos de difusión con `guidance_scale` entre 6,0 y 7,0 (6,5 óptimo) y `dcw_enabled=False` para preservar el timbre de la versión v12.

El entrenamiento consistió en un full fine-tuning del 100 % de los pesos del decodificador DiT durante 60 épocas en `bfloat16`, sin LoRA ni post-procesado RVC. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. El autor declara haber enseñado al modelo un vocabulario de etiquetas específico (por ejemplo `coupe_decale_arafat`, `atalaku_brut`, `dj_arafat_yorobo`, `explosive roukasskass tom drum solo break`, `club_banger`) y marcas estructurales en las letras como `[Intro]`, `[Atalaku]`, `[Roukasskass]` y `[Chorus]`.

## Capacidades

- Generación de audio musical completo a partir de texto (text-to-audio) con voces e instrumental.
- Producción nativa de percusión coupé-décalé, redobles de toms roukasskass y percusión de club agresiva de Abiyán.
- Generación de líneas de bajo sincopadas y guitarras eléctricas estilo sebene/soukous.
- Voces atalaku y coros cantados en francés y argot ivoriense, incluyendo voces gritadas de hype.
- Control de tempo mediante el parámetro `bpm` (rango recomendado 128–136, ideal 134).
- Control de duración mediante el parámetro `duration` (el ejemplo de la model card usa 45 segundos).
- Generación instrumental sin voces mediante la etiqueta `instrumental only, no vocals`.
- Estructuración de la canción mediante secciones etiquetadas en el campo de letras.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte de visión ni de audio de entrada.

## Casos de uso

- Producción de maquetas de coupé-décalé: un productor puede generar una base completa con percusión, bajo y coros atalaku a 134 bpm en menos de un minuto de audio, y usar el resultado como referencia para grabar instrumentos reales.
- Generación de breaks roukasskass para DJ sets: la etiqueta `[Roukasskass]` y el prompt de solo de toms permiten crear pasajes de percusión aislados para insertar en mezclas de club.
- Creación de jingles y sintonías para radios ivorienses: el modelo genera coros cantados en francés y argot local, adecuados para identificativos de emisora con una duración controlada.
- Bandas sonoras para contenido audiovisual africano: productoras que necesitan música de ambiente coupé-décalé para vídeos, series o publicidad pueden generar pistas instrumentales (`instrumental only, no vocals`) sin riesgo de derechos de samples.
- Investigación en generación musical culturalmente anclada: el modelo sirve como caso de estudio de full fine-tuning de un DiT de 2B sobre un género regional, permitiendo comparar con el modelo base ACE-Step 1.5.
- Educación y preservación cultural: escuelas de música y archivos pueden usar el modelo para ilustrar patrones rítmicos del coupé-décalé y del atalaku a partir de descripciones textuales.
- Prototipado rápido de letras y melodías: un compositor puede iterar sobre letras estructuradas por secciones (`[Intro]`, `[Chorus]`) y escuchar una versión cantada antes de llevar la canción a un estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el decodificador DiT es de 2B parámetros en `bfloat16`, lo que sitúa el peso de los pesos en torno a 4 GB, aunque el pipeline completo de ACE-Step 1.5 puede requerir más memoria para los módulos de audio asociados.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del DiT, una GPU con 16 GB o más de VRAM debería poder alojar los pesos en `bfloat16`, pero no se confirma en la model card.
- GPU de consumo: no confirmado. El tamaño del repositorio (68,4 GB) incluye artefactos adicionales y no refleja solo el peso del modelo.
- Opciones de despliegue: el autor documenta instalación desde el repositorio `ACE-Step-1.5` de GitHub (`pip install -e .`) y un script `inference.py` propio del repo, con dependencias `huggingface_hub`, `soundfile` y `scipy`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo especifica 60 pasos de inferencia como configuración de calidad studio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kouman Music IA | 2B (DiT) | no disponible | Coupé-décalé, atalaku, roukasskass | Apache 2.0 | Hugging Face |
| ACE-Step 1.5 (`acestep-v15-base`) | 2B (DiT) | no disponible | Generación musical generalista text-to-audio | no disponible en la información | Repositorio GitHub ACE-Music |
| MusicGen (Meta) | 0,3B–3,3B | no disponible | Generación musical generalista | no disponible en la información | no disponible en la información |
| Stable Audio Open | no disponible | no disponible | Generación de audio y efectos | no disponible en la información | no disponible en la información |

La comparación cuantitativa de rendimiento no está disponible: no se han publicado métricas de FAD, CLAP score ni evaluaciones subjetivas para Kouman Music IA en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un único género y una única región; fuera del coupé-décalé, el atalaku y el roukasskass su rendimiento es incierto.
- El idioma declarado es únicamente francés; no se garantiza la calidad de las voces en otros idiomas.
- No hay datos publicados sobre sesgos, composición del dataset ni procedencia de las grabaciones usadas en el fine-tuning, lo que impide evaluar riesgos de sesgo cultural o de estilo.
- Riesgo de alucinación en las letras: el modelo puede generar texto cantado incoherente o mezclar argot y francés de forma no natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se desconoce la licencia y las condiciones del modelo base ACE-Step 1.5 y del dataset de entrenamiento, lo que conviene verificar antes de un despliegue en producción.
- El repo ocupa 68,4 GB y las instrucciones de instalación dependen de un repositorio GitHub externo (`ACE-Step-1.5`), lo que añade una dependencia de terceros no versionada en la model card.
- No se documentan límites de longitud de audio generado, ni comportamiento con prompts fuera del vocabulario de etiquetas aprendido.
- El modelo no soporta tool calling, agentes ni entrada multimodal; es exclusivamente text-to-audio.

## Enlaces

- Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-music-IA
- Organización Tree AI Lab: https://huggingface.co/Tree-AI-lab
- Repositorio ACE-Step 1.5: https://github.com/ACE-Music/ACE-Step-1.5
