# stellars/velvet-voice-small-onnx

## Resumen

VelvetVoice Small ONNX es la conversión a ONNX de VelvetVoice Small, un modelo de síntesis de voz (text-to-speech) de 18 millones de parámetros desarrollado por GalaxaLabs y publicado en Hugging Face bajo el identificador `YatharthS/VelvetVoice`. Esta variante, subida por el usuario `stellars`, empaqueta el modelo en grafos ONNX para permitir inferencia en CPU sin dependencia de PyTorch, lo que reduce el coste de despliegue en entornos donde no hay GPU disponible.

El modelo emplea una arquitectura de flow matching de un solo paso con 8 capas, anchura 512, dimensión latente 32 y capacidad de caché KV de 512 frames latentes. Genera audio mono a 24 kHz mediante un códec Mimi (12,5 frames latentes por segundo) y puede elevar la salida a 48 kHz con un enhancer opcional LavaSR v2. Soporta tres modos de voz: 27 voces predefinidas, clonación a partir de un WAV de referencia y descripción en lenguaje natural mediante embeddings Granite de 384 dimensiones con un catálogo de 6063 voces descritas.

Su relevancia actual radica en que ofrece síntesis de voz con clonación y control por descripción en un paquete de 671,5 MB que funciona íntegramente en CPU con un factor de tiempo real cercano a 3x, lo que lo hace adecuado para dictado, accesibilidad y aplicaciones de TTS en producción sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching de un paso (drifting flow matching), 8 capas, anchura 512, dimensión latente 32; códec Mimi y enhancer LavaSR v2 |
| Parametros totales | 18 M (modelo base VelvetVoice Small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Capacidad de caché KV de 512 frames latentes; el decodificador procesa en bloques de 16 frames latentes con caché de 2048 frames de encoder |
| Tipos de cuantizacion | no disponible (los grafos se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (opset 17 para flow, mimi y enhancer; opset 18 para el embedding Granite), más presets en NPZ y tokenizers SentencePiece/Granite |

## Arquitectura y entrenamiento

El núcleo es un modelo de flow matching de un solo paso ("drifting flow matching") con 8 capas y anchura 512 que opera sobre un espacio latente de dimensión 32. Cada frame latente se genera con un único paso del flow LM, lo que evita la iteración típica de los modelos de difusión y reduce la latencia. El códec es Mimi a 24 kHz con 12,5 frames latentes por segundo; el decodificador trabaja en bloques de 16 frames latentes con una caché de 2048 frames de encoder, y el encoder convierte forma de onda de 24 kHz a latentes de forma [frames, 32]. El enhancer LavaSR v2, con backbone ConvNeXt, realiza extensión de ancho de banda de 24 kHz a 48 kHz y es opcional en tiempo de ejecución.

La selección de voz se resuelve por tres vías: 27 estados de voz predefinidos almacenados en `presets.npz`, clonación a partir de un WAV de referencia de cualquier frecuencia de muestreo, y descripción en lenguaje natural mediante un embedding Granite de 384 dimensiones (CLS-pooled y normalizado) que se compara contra un catálogo de 6063 entradas descritas en `library.npz`. La decodificación usa temperatura 0,3, umbral de EOS de -1,0, un mínimo de 6 frames antes de EOS y semilla 101 en las ejecuciones de verificación. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de voz a partir de texto con 27 voces predefinidas.
- Clonación de voz a partir de un fichero WAV de referencia de cualquier frecuencia de muestreo.
- Generación de voz descrita en lenguaje natural mediante embeddings Granite (catálogo de 6063 voces descritas).
- Salida de audio mono float32 a 24 kHz desde el decodificador y a 48 kHz tras el enhancer LavaSR v2 (activado por defecto en el runtime).
- Control de velocidad mediante factor de escala (verificado: factor 1,5 produce ratio de duración 0,666665).
- Inferencia en CPU sin PyTorch, con onnxruntime.
- Procesamiento de párrafos de varias frases mediante decodificación por bloques (verificado en un párrafo de dos bloques).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de clonación.

## Casos de uso

- Dictado y transcripción asistida: el modelo genera voz para confirmaciones y respuestas en aplicaciones de dictado, un uso que GalaxaLabs declara explícitamente para este modelo. Su factor de tiempo real de ~3x en CPU permite respuestas casi inmediatas sin GPU.
- Atención al cliente automatizada: con 27 voces predefinidas y clonación, se pueden asignar voces consistentes a distintos flujos de soporte; el procesamiento por bloques de 16 frames latentes permite frases largas con continuidad de timbre.
- Audiolibros y contenido narrado: la salida a 48 kHz con el enhancer LavaSR v2 mejora la fidelidad para reproducción en auriculares, y el control de velocidad (factor 1,5 verificado) ajusta el ritmo de narración.
- Accesibilidad y lectores de pantalla: la inferencia en CPU sin PyTorch facilita integrar TTS en aplicaciones de escritorio o dispositivos sin GPU, con un pico de memoria residente de 1127,5 MB en la tarea de clonación.
- Generación de voces personalizadas para prototipado: el modo `describe` permite obtener una voz a partir de una descripción textual ("A warm, friendly female voice.") sin necesidad de grabar una referencia, útil para maquetas y demos.
- Sistemas de megafonía y avisos dinámicos: el paquete ONNX de 671,5 MB se despliega en servidores CPU; el tiempo de carga del motor (construcción de `Engine` más primera llamada `generate`) es de 2,37 s de mediana, adecuado para servicios que generan avisos bajo demanda.
- Clonación de voz para doblaje y localización: el modo `clone` acepta un WAV de cualquier frecuencia de muestreo y devuelve audio a 48 kHz, lo que permite reutilizar una voz de referencia en distintos idiomas o guiones (los idiomas soportados no están documentados).

## Benchmarks y rendimiento

Verificación frente a la implementación en PyTorch de VelvetVoice (mismo texto y semilla):

| Test | Pearson | Max abs |
|---|---:|---:|
| Voz predefinida anna, 48 kHz | 0,9999981 | 3,0e-3 |
| Voz clonada, 48 kHz | 0,9999980 | 2,1e-3 |
| Voz descrita, peor de 5, 48 kHz | 0,9998713 | 1,1e-2 |
| Párrafo de dos bloques, 48 kHz | 0,9999354 | 5,4e-2 |
| Enhancer solo, peor de 3 clips | 0,9999999999996 | 2,5e-6 |

Rendimiento en CPU (AMD Ryzen Threadripper PRO 7975WX, 32 núcleos y 64 CPU lógicas, 503 GB RAM, onnxruntime 1.32.0, 4 hilos intra-op; medianas de tres ejecuciones tras un calentamiento):

| Tarea | Frecuencia de salida | Duración de salida | Segundos de generación | Factor de tiempo real |
|---|---:|---:|---:|---:|
| Voz predefinida anna, texto corto, enhancer on | 48 kHz | 4,07 s | 1,356 s | 3,01 |
| Voz predefinida anna, texto corto, enhancer off | 24 kHz | 4,08 s | 1,356 s | 3,01 |
| Clonación, texto corto, enhancer on | 48 kHz | 3,75 s | 1,381 s | 2,72 |
| Descripción, texto corto, enhancer on | 48 kHz | 3,68 s | 1,172 s | 3,14 |
| Voz predefinida anna, párrafo de tres frases, enhancer on | 48 kHz | 9,03 s | 3,075 s | 2,94 |

Otras métricas verificadas: paso del flow con max abs latente de 1,65e-5 y EOS exacto; decodificador con max abs de audio de 7,87e-6 entre bloques y estado de caché con max abs de 1,67e-4; encoder con max abs latente de 1,43e-5 y 0 frames desalineados; embedding Granite con coseno 1,0 en diez descripciones y 1,0000002 en un texto de 106 tokens; WER de Bark de 0,0 en la línea base predefinida y en las cinco descripciones de prueba. Carga del motor: 2,37 s de mediana; memoria residente pico: 1127,5 MB en la tarea de clonación.

## Requisitos de hardware

- Inferencia en CPU: el paquete está diseñado para onnxruntime en CPU; el rendimiento reportado se midió en un Threadripper PRO 7975WX con 4 hilos intra-op, con factor de tiempo real entre 2,72 y 3,14.
- VRAM estimada: no disponible (el runtime verificado es CPU; no se documenta ejecución en GPU).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el modelo está orientado a CPU sin PyTorch.
- Memoria RAM: pico residente de 1127,5 MB en la tarea de clonación; el repositorio ocupa 0,7 GB.
- Opciones de despliegue: onnxruntime con el runtime `voice_onnx` (Python 3.11 o superior, dependencias onnxruntime, numpy, sentencepiece, tokenizers y pedalboard). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempo de carga del motor de 2,37 s de mediana; generación de 3,68 a 4,08 s de audio en 1,17 a 1,38 s de cómputo para textos cortos; párrafo de tres frases (9,03 s de audio) en 3,075 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. A continuación se comparan únicamente los datos disponibles de este modelo frente a alternativas del mismo nicho, marcando como "no disponible" lo que no consta:

| Modelo | Parámetros | Contexto / capacidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VelvetVoice Small ONNX (este) | 18 M | 512 frames latentes de KV; 27 voces + clonación + 6063 descritas | CC BY 4.0 | ONNX | Hugging Face (`stellars/velvet-voice-small-onnx`) |
| VelvetVoice (base, PyTorch) | 18 M | Igual que este (es el modelo base) | no disponible en la información | PyTorch | Hugging Face (`YatharthS/VelvetVoice`) |
| Alternativas TTS de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas soportados no documentados: la model card no indica qué lenguas cubre el modelo, por lo que no se puede asumir multilingüismo.
- Sesgos: no se documentan sesgos conocidos, pero el catálogo de voces descritas incluye un campo `source_gender`, lo que sugiere una clasificación por género que puede reflejar desequilibrios en la librería.
- Alucinación y artefactos: no se reportan tasas de error en textos largos más allá del párrafo de dos bloques verificado (Pearson 0,9999354, max abs 5,4e-2); la calidad en entradas muy largas no está caracterizada.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar al autor y conservar el aviso de licencia.
- Dependencia del runtime: la inferencia requiere el paquete `voice_onnx`, que no se distribuye en este repositorio de pesos; el código de ejemplo de la model card aparece truncado en la información disponible.
- Verificación limitada: las pruebas de fidelidad se hicieron con semilla 101 y un conjunto reducido de textos y descripciones; no hay evaluación con hablantes reales diversos ni con ruido de fondo.
- El enhancer está activado por defecto en el runtime y añade coste de cómputo; para 24 kHz hay que desactivarlo explícitamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de mantenimiento continuado.
- No se documenta cuantización ni ejecución en GPU, por lo que el despliegue en entornos GPU no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/stellars/velvet-voice-small-onnx
- Modelo base: https://huggingface.co/YatharthS/VelvetVoice
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios de código o demos.
