# Richopera/phrolova-en-gpt-sovits-v2proplus

## Resumen

Phrolova (en inglés) es un modelo de síntesis de voz (text-to-speech) entrenado mediante fine-tuning de GPT-SoVITS v2ProPlus para reproducir la voz del personaje Phrolova (弗洛洛) del videojuego *Wuthering Waves*, en su doblaje inglés a cargo de la actriz Rae Lim. Lo publica el usuario Richopera en Hugging Face y resuelve un problema muy concreto: generar habla con un timbre y una cadencia determinados a partir de una muestra de referencia corta, sin necesidad de un corpus masivo ni de un entrenamiento desde cero.

Técnicamente no es un modelo de lenguaje generativo de gran escala, sino un sistema de dos componentes (un módulo GPT y un módulo SoVITS) que hereda la arquitectura de GPT-SoVITS, un proyecto de código abierto para clonación de voz few-shot. El entrenamiento se hizo sobre 733 fragmentos de audio (47 minutos y 50 segundos) recopilados por jugadores, con 15 épocas para el componente GPT y 8 épocas (1.472 pasos) para el SoVITS.

Su relevancia es acotada pero clara para quien trabaje con doblaje, modding o contenido derivado de videojuegos: ofrece un checkpoint ligero (unos 313 MiB en total) que se ejecuta en un portátil con GPU de 8 GB, con licencia propia que restringe el uso comercial y exige atribución. No es un modelo para producción a gran escala ni para fines comerciales sin permiso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2ProPlus (módulo GPT + módulo SoVITS) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la referencia de audio recomendada es de 3 a 10 segundos) |
| Tipos de cuantización | no disponible (checkpoints en precisión original) |
| Idiomas soportados | inglés (con capacidad nativa de síntesis cruzada de GPT-SoVITS) |
| Licencia | Richopera Voice Model License v2.0 (uso personal no comercial) |
| Formato de pesos | `.ckpt` (GPT, 148 MiB) y `.pth` (SoVITS, 165 MiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GPT-SoVITS, un sistema de dos etapas: un módulo GPT que modela la secuencia de tokens acústicos condicionada por el texto y una referencia de audio, y un módulo SoVITS (variante de VITS) que convierte esos tokens en forma de onda. La inferencia requiere siempre un clip de referencia limpio de 3 a 10 segundos junto con su transcripción exacta, que guía el timbre y la dicción de la salida. El checkpoint corresponde a la variante v2ProPlus y no es intercambiable con los de la versión china del personaje ni con los de otros personajes.

El entrenamiento usó la configuración por defecto de GPT-SoVITS v2ProPlus sobre un conjunto de 733 clips (47 min 50,408 s) de audio de alta calidad recopilado por jugadores. Se completaron 15 épocas en el componente GPT y 8 épocas (1.472 pasos) en el SoVITS, en una única ejecución de unos 21 minutos el 21 de septiembre de 2026 sobre una RTX 5070 Laptop GPU de 8 GB, con 32 GB de RAM y un Intel Core Ultra 9 275HX. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación; es un fine-tuning supervisado estándar.

## Capacidades

- Síntesis de voz en inglés a partir de texto, condicionada por un clip de referencia y su transcripción.
- Clonación de voz few-shot: reproduce el timbre y la dicción del clip de referencia proporcionado en cada inferencia.
- Síntesis cruzada de idiomas heredada de GPT-SoVITS (la referencia y el texto objetivo pueden estar en idiomas distintos, según la configuración del WebUI).
- Reproducción del registro del doblaje inglés del personaje, descrito por el autor como de tono más grave y contenido que el doblaje chino.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo exclusivamente de texto a voz.
- No incluye visión, audio de entrada más allá de la referencia ni modo de razonamiento.

## Casos de uso

- Doblaje de contenido derivado de *Wuthering Waves*: generar líneas en inglés con la voz del personaje para vídeos de fans, siempre que se respete la licencia no comercial y se atribuya a Rae Lim y a Richopera.
- Modding de audio en proyectos personales: sustituir o ampliar líneas de voz en mods no comerciales del juego, usando clips de referencia del propio doblaje para mantener coherencia tímbrica.
- Creación de audiolibros o relatos cortos no comerciales: el modelo permite narrar textos con una voz concreta y consistente si se fija un clip de referencia estable a lo largo de la sesión.
- Prototipado de pipelines TTS: sirve como banco de pruebas para evaluar la calidad de GPT-SoVITS v2ProPlus en inglés antes de invertir en un modelo propio o en un servicio comercial.
- Investigación sobre clonación de voz few-shot: su tamaño reducido (313 MiB de checkpoints) y su entrenamiento documentado lo hacen útil para reproducir experimentos de fine-tuning con pocos datos.
- Generación de avatares o NPC para demos técnicas: integrable en un WebUI de GPT-SoVITS para producir diálogos de un personaje concreto en prototipos de videojuego o experiencias interactivas no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el entrenamiento se completó con una GPU de 8 GB, por lo que la inferencia debería caber holgadamente en ese rango.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para trabajar con comodidad; el autor entrenó en una RTX 5070 Laptop GPU.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060/5070 y superiores con 8 GB o más.
- Opciones de despliegue: WebUI de GPT-SoVITS que soporte checkpoints v2ProPlus; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Tamaño | Disponibilidad |
|---|---|---|---|---|---|
| Phrolova EN (GPT-SoVITS v2ProPlus) | TTS few-shot con referencia | Inglés | Richopera Voice Model License v2.0 (no comercial) | ~313 MiB de checkpoints | Hugging Face |
| GPT-SoVITS base (lj1995/GPT-SoVITS-windows-package) | TTS few-shot con referencia | Multilingüe | Según proyecto GPT-SoVITS | no disponible | Hugging Face / GitHub |
| Modelos TTS comerciales (p. ej. ElevenLabs) | TTS cloud con clonación | Múltiples | Comercial | no aplica | API de pago |

La comparación con modelos comerciales es cualitativa: no hay datos de benchmarks públicos para este checkpoint que permitan una comparación numérica.

## Limitaciones y advertencias

- Licencia restrictiva: solo permite uso personal no comercial y publicación no comercial del audio generado con atribución; la redistribución de pesos originales o derivados requiere permiso escrito previo.
- No es un modelo oficial: no está afiliado a Kuro Games, a la actriz de doblaje ni a otros titulares de derechos, y la licencia no concede derechos sobre las grabaciones originales, la imagen del personaje ni la interpretación vocal.
- Riesgo de uso indebido: la clonación de voz permite suplantaciones; el autor exige mostrar los créditos "Character voice actor: Rae Lim" y "Voice model trained by: Richopera" en cualquier publicación.
- Dependencia de la referencia: la calidad y estabilidad de la salida dependen de la calidad del clip de referencia (sin música, sin reverberación, un solo hablante) y de que la transcripción coincida exactamente.
- Incompatibilidad de checkpoints: no se puede mezclar con los de la versión china del personaje ni con los de otros personajes, y requiere un WebUI que soporte v2ProPlus.
- Cobertura limitada: solo inglés; no hay datos publicados sobre sesgos, alucinaciones o robustez ante textos largos o dominios fuera del doblaje original.
- Sin ejemplos de audio publicados en la model card, lo que dificulta evaluar la calidad antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richopera/phrolova-en-gpt-sovits-v2proplus
- Dataset de voz: https://huggingface.co/datasets/Richopera/Phrolova-en-voice
- Proyecto GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
- Guía en chino de GPT-SoVITS: https://www.yuque.com/baicaigongchang1145haoyuangong/ib3g1e
- Modelo base: https://huggingface.co/lj1995/GPT-SoVITS-windows-package
- Wuthering Waves: https://wutheringwaves.kurogames.com/en/main/
- Actriz de doblaje Rae Lim: https://raelimofficial.wixsite.com/raelim
- Licencia (inglés): LICENSE_en.md en el repositorio del modelo
- Licencia (chino): LICENSE.md en el repositorio del modelo
- Contacto del autor: richopera@outlook.com
