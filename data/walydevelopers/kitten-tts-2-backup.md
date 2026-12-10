# walydevelopers/kitten-tts-2-Backup

## Resumen

KittenTTS 2 es un modelo de lenguaje del habla (speech language model) de 1.733.487.616 parámetros que convierte texto en tokens del códec S3, los cuales un vocodificador transforma en audio a 24 kHz. Lo publica el usuario walydevelopers en Hugging Face bajo el identificador `walydevelopers/kitten-tts-2-Backup`, y la model card lo atribuye al proyecto KittenML. Su rasgo diferencial es el clonado de voz en contexto a partir de 5-30 segundos de audio de un único hablante, junto con un catálogo de 115 voces predefinidas que cubren dieciséis idiomas.

El modelo combina un transformer con pesos lineales ternarios (valores restringidos a {-scale, 0, +scale} en grupos de 128) y un decodificador de audio en dos etapas. La innovación práctica más destacable es el empaquetado ternario: los mismos pesos ocupan 0,95 GB en lugar de 3,47 GB en bf16, con salida de audio bit a bit idéntica. Además, ofrece variantes de pesos (packed, emb4, full) y un decodificador estudiante destilado de 39 MB cuantizado a 4 bits.

Es relevante ahora porque demuestra que es posible un TTS multilingüe con clonado de voz y control de expresión (etiquetas de emoción, eventos vocales y énfasis) en un paquete que cabe en hardware modesto, con pesos GGUF para un fork de llama.cpp orientado a CPU. La licencia es la stellon-labs-community-license, de tipo "other", lo que exige revisión legal antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech language model (transformer con pesos lineales ternarios) + decodificador de audio en dos etapas + vocodificador; códec S3 |
| Parametros totales | 1.733.487.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternario 1,58 bits (packed), TL2 con embedding 4 bits (emb4), bf16 (full); decodificador estudiante a 4 y 8 bits |
| Idiomas soportados | 16 idiomas con voz nombrada: árabe, chino, neerlandés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, turco e inglés |
| Licencia | stellon-labs-community-license (license: other) |
| Formato de pesos | safetensors (bf16 y ternario empaquetado) y GGUF para fork de llama.cpp |

## Arquitectura y entrenamiento

El modelo se estructura como un speech language model que lee texto y escribe tokens del códec S3, que después pasa por un decodificador en dos etapas y un vocodificador para producir audio a 24 kHz. Los pesos lineales del transformer son ternarios: dentro de cada grupo de 128 valores, cada peso es exactamente uno de {-scale, 0, +scale}, y el empaquetado almacena cinco trits por byte (1,6 bits por peso) manteniendo la escala de cada grupo a precisión completa. El repositorio incluye además una cabeza de hablante (`spk_proj`), un modelo de embedding de hablante para el clonado y clips de referencia con transcripciones y embeddings precalculados.

En cuanto al entrenamiento, la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Sí se menciona que las veinte etiquetas de expresión reconocidas son las más comunes entre las muchas presentes en los datos de entrenamiento, lo que indica que el corpus incluyó marcado de emoción y eventos vocales. La innovación técnica destacable es el empaquetado ternario exacto (no aproximado), que produce audio bit a bit idéntico al bf16, y la variante emb4, que reduce el embedding de 324M parámetros a 4,21 bits por peso en tres niveles de frecuencia con un error relativo L2 de 0,118 frente al export bf16.

## Capacidades

- Síntesis de voz a partir de texto con salida de audio a 24 kHz.
- Clonado de voz en contexto usando entre 5 y 30 segundos de audio de un único hablante.
- Catálogo de 115 voces predefinidas, incluidas las ocho de KittenTTS 0.8 (Bella, Jasper, Luna, Bruno, Rosie, Hugo, Kiki y Leo) para compatibilidad.
- Soporte multilingüe en dieciséis idiomas mediante voces nombradas por idioma (por ejemplo, `SpanishAbuela`, `JapaneseTrainConductor`, `RussianBabushka`).
- Control de expresión en versión beta: diez etiquetas de emoción (`[angry]`, `[contemplative]`, `[excited]`, `[joyful]`, `[mundane]`, `[nervous]`, `[sad]`, `[stern]`, `[surprised]`, `[tender]`).
- Diez eventos vocales en línea: `<gasp>`, `<giggle>`, `<growl>`, `<gulp>`, `<laugh>`, `<pause>`, `<scoff>`, `<sigh>`, `<sob>`, `<um>`.
- Énfasis mediante triple paréntesis sobre una palabra o frase corta.
- Presets de decodificación, como `expressive`.
- Ejecución en CPU mediante pesos GGUF y un fork de llama.cpp.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Audiolibros y narración: el modelo puede leer textos largos con una voz clonada del narrador a partir de una muestra de 5-30 segundos, manteniendo consistencia de timbre en toda la obra.
- Doblaje y localización de contenido: con dieciséis idiomas y voces por idioma, permite generar pistas de voz para vídeos o cursos sin contratar hablantes nativos para cada mercado.
- Asistentes de voz para atención al cliente: la clonación de voz permite mantener la identidad sonora de una marca en respuestas automatizadas, y las etiquetas de emoción ajustan el tono según el contexto de la conversación.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces para personas con discapacidad visual, con la posibilidad de clonar la voz del propio usuario.
- Producción de pódcasts y contenido: generación de locuciones con eventos vocales (`<laugh>`, `<sigh>`, `<um>`) que aportan naturalidad conversacional sin grabación.
- Prototipado de videojuegos y personajes: asignación de voces distintas a personajes mediante el catálogo de 115 voces y control de expresión por línea de diálogo.
- Despliegue en entornos con recursos limitados: la variante emb4 (469 MB) y el decodificador estudiante (39 MB) permiten ejecutar el modelo en CPU o en GPUs de consumo para aplicaciones embebidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia de almacenamiento, el modelo en `packed` ocupa 954 MB, en `emb4` 469 MB y en `full` 3469 MB, más el decodificador (459 MB el por defecto, 39 MB el estudiante a 4 bits).
- Los pesos totales cargados son 947 MiB: 910 MiB para el language model y 37 MiB para el decodificador.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero los tamaños de las variantes empaquetadas sugieren que puede caber en GPUs de consumo; no se especifican modelos concretos.
- Opciones de despliegue: paquete `kittenml` (Python), pesos GGUF para un fork de llama.cpp orientado a CPU, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, se puede señalar que KittenTTS 2 se distingue por el empaquetado ternario exacto (0,95 GB frente a 3,47 GB en bf16 con audio idéntico) y por un catálogo de 115 voces en dieciséis idiomas con clonado en contexto; otras alternativas de TTS con clonado de voz no aparecen documentadas en esta ficha.

## Limitaciones y advertencias

- El control de emoción está marcado como beta: orienta la interpretación en lugar de garantizarla, y el efecto varía según la voz y la frase.
- Solo se reconocen veinte etiquetas de expresión; otras etiquetas entre corchetes (por ejemplo, `[reverent]`) se leen como texto normal, igual que `section [3]` o `x < 5`.
- El normalizador de texto está ajustado para inglés y estropea números y fechas en otros idiomas; hay que pasar `normalize=False` para texto no inglés.
- La variante `emb4` es con pérdida: el embedding presenta un error relativo L2 de 0,118 frente al bf16, por lo que `packed` sigue siendo la opción por defecto.
- La licencia stellon-labs-community-license es de tipo "other"; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su nombre incluye "Backup", lo que sugiere que podría no ser la publicación canónica del modelo.
- La fecha de creación indicada (2026-12-10) es futura respecto a la redacción habitual de fichas, lo que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/walydevelopers/kitten-tts-2-Backup
- Repositorio referenciado en la model card: KittenML/kitten-tts-2 (no se proporciona URL directa)
- Paquete Python: `pip install kittenml`
- Licencia: LICENSE.md dentro del repositorio
