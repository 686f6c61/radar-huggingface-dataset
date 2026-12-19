# vfdanil/RAQ

## Resumen

RAQ (Radon Acoustic Quantization) es un códec de audio neuronal desarrollado por el usuario vfdanil, publicado en Hugging Face bajo licencia MIT. El modelo implementa un método propio de cuantización vectorial inspirado en el transformada de Radon y en la tomografía computerizada: en lugar de redondear cada vector a la entrada más cercana de un codebook (cuantización vectorial clásica), almacena información geométrica de las proyecciones del vector y deja que el decodificador reconstruya los detalles a partir de los vecinos temporales.

El códec está orientado a voz en ruso y opera sobre representaciones de audio de 24 kHz en mono. Una sola instancia del modelo permite distintos bitrates (1,5, 6, 12 kbps) seleccionando el número de "cuerdas" (4, 8, 16 o 32), lo que supone entre 32x y 256x de compresión respecto a PCM mono de 24 kHz a 16 bits. El autor lo presenta como su primer códec de audio neuronal y lo compara cualitativamente con EnCodec de Meta.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB (lo que sugiere que los pesos no están alojados o son de tamaño despreciable) y la model card no incluye ficha de pipeline estándar de Hugging Face. Se trata, por tanto, de un proyecto experimental e incipiente, más interesante por su enfoque metodológico que por su madurez de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de audio neuronal con cuantización vectorial geométrica (inspirada en transformada de Radon); sin autoencoder intermedio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | Cuantización vectorial propia de 256 entradas por codebook; 4, 8, 16 o 32 "cuerdas" (bitrates de 1,5 a 12 kbps) |
| Idiomas soportados | Ruso (voz) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo indica 0.0 GB; se mencionan ficheros `.raq` como formato de audio comprimido) |

## Arquitectura y entrenamiento

RAQ es un códec de audio neuronal que opera sobre dos tramas adyacentes de 100 bandas de frecuencia (200 valores de entrada). A diferencia de los códecs neuronales convencionales, el autor eliminó el autoencoder intermedio para no perder detalle antes de la cuantización, y sustituyó el redondeo clásico al punto más cercano del codebook por un esquema en el que cada byte selecciona una de 256 entradas que almacenan la geometría de las proyecciones del vector. El decodificador utiliza el contexto de los vectores vecinos para refinar la reconstrucción, de modo que el mismo byte puede dar lugar a vectores distintos según su entorno.

El nombre y la inspiración provienen de la tomografía computerizada: el modelo "proyecta" el vector bajo varios ángulos y reconstruye a partir de esas proyecciones. La analogía de las "cuerdas" corresponde a capas sucesivas de cuantización: la primera captura la mayor parte de la información, la segunda el residuo, la tercera el residuo de las dos anteriores, etc. Esto permite escalar el bitrate (4, 8, 16 o 32 cuerdas) con una sola red. El entrenamiento se realizó en una RTX 3060 y en una L4 de Google Colab, según el autor; no se especifican número de tokens, horas de audio, composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Compresión y descompresión de audio de voz a 24 kHz en mono.
- Bitrates seleccionables de 1,5, 6 y 12 kbps (y 4, 8, 16, 32 cuerdas) con una única instancia del modelo.
- Reconstrucción guiada por contexto temporal: los fotogramas vecinos se refuerzan mutuamente en sonidos sostenidos (vocales) y se desacoplan en transiciones abruptas (consonantes oclusivas como "t").
- Cuantización vectorial de 256 entradas por codebook con información geométrica por entrada.
- Formato propio de fichero `.raq` para audio comprimido.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad; es un códec de audio, no un modelo de lenguaje.

## Casos de uso

- Compresión de voz para almacenamiento de bajo coste: el códec permite reducir una grabación de voz en ruso a 1,5-12 kbps, lo que supone entre 32x y 256x respecto a PCM de 24 kHz/16 bits, útil para archivar grandes volúmenes de locuciones o audiolibros.
- Transmisión de voz en entornos de ancho de banda muy limitado: al ofrecer bitrates desde 1,5 kbps, RAQ puede emplearse en comunicaciones de voz sobre redes móviles degradadas o enlaces satelitales donde los códecs tradicionales no bajan de 6-8 kbps.
- Investigación en cuantización vectorial: el método de cuantización geométrica inspirada en Radon es reutilizable para otros dominios (imagen, embeddings, series temporales), por lo que el repositorio sirve como base experimental para estudiar cuantizadores no deterministas.
- Evaluación comparativa de códecs neuronales: el autor incluye muestras de una trabalenguas rusa a 12 y 6 kbps para comparar subjetivamente con EnCodec de Meta a bitrates equivalentes, lo que permite reproducir la comparación.
- Prototipado de pipelines de audio en entornos educativos: al haberse entrenado en una RTX 3060 y en Colab, el proyecto es reproducible con recursos modestos y sirve como ejemplo didáctico de diseño de códecs neuronales.
- Integración en aplicaciones de voz en ruso con licencia permisiva: la licencia MIT permite incorporar el códec a productos comerciales sin obligaciones de copyleft, siempre que se respete la atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una comparación subjetiva ("a mis oídos RAQ me gustó más") frente a EnCodec de Meta en las mismas grabaciones y a bitrates equivalentes, sin métricas objetivas como PESQ, STOI, ViSQOL o MOS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo indica 0.0 GB y no se detalla el tamaño de los pesos; el autor menciona entrenamiento en RTX 3060 y L4, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo).
- GPU recomendadas: no disponible; por el contexto de entrenamiento, una RTX 3060 (12 GB) o superior es suficiente para entrenamiento, y la inferencia debería caber en GPUs de gama media e incluso en CPU.
- Cabe en GPU de consumo: sí, según el autor entrenó en una RTX 3060; no se especifica el modelo mínimo.
- Opciones de despliegue: no disponible; el autor enlaza código en GitHub y documentación de uso del códec, pero no menciona vLLM, llama.cpp, Ollama ni TGI (no aplican a un códec de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Bitrates | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAQ (vfdanil) | Códec de audio neuronal con cuantización geométrica | 1,5-12 kbps (4-32 cuerdas) | Ruso | MIT | Hugging Face + GitHub |
| EnCodec (Meta) | Códec de audio neuronal con RVQ | 1,5-24 kbps (múltiples configuraciones) | Multilingüe | MIT (según versión) | Hugging Face / GitHub |
| SoundStream (Google) | Códec de audio neuronal con RVQ | 3-18 kbps | Multilingüe | No disponible | Paper + implementaciones |
| Lyra (Google) | Códec de voz con modelo generativo | 3,2 kbps | Multilingüe | Apache 2.0 | GitHub |

RAQ se distingue de EnCodec, SoundStream y Lyra por sustituir la cuantización residual vectorial clásica por un esquema geométrico inspirado en Radon, y por estar entrenado únicamente para voz en ruso. Frente a EnCodec, el autor reporta una preferencia subjetiva, pero no hay métricas objetivas que permitan una comparación rigurosa. La licencia MIT de RAQ es más permisiva que la de algunas implementaciones de referencia de los códecs de Google.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado solo con voz en ruso; su comportamiento con otros idiomas, música o audio ambiental no está documentado.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero un códec generativo puede inventar detalle en pasajes muy comprimidos (1,5 kbps) y producir artefactos audibles, especialmente en consonantes rápidas.
- Limitaciones de contexto o idioma: no se especifica la duración máxima de audio soportada ni el comportamiento fuera de 24 kHz mono.
- Restricciones de licencia: MIT permite uso comercial, pero el repositorio no incluye los pesos (0.0 GB) ni una ficha de pipeline estándar, lo que dificulta verificar el estado real de los artefactos publicados.
- Caveats para producción: proyecto experimental con 0 descargas y 0 likes; sin benchmarks objetivos, sin documentación de latencia ni de requisitos de despliegue; el formato `.raq` es propio y no está estandarizado; la model card está redactada en ruso y no sigue la plantilla estándar de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/vfdanil/RAQ
- Repositorio GitHub: https://github.com/danil202011/RAQ
- Documentación del método: https://huggingface.co/vfdanil/RAQ/blob/main/THEORY.md
- Documentación del códec: https://huggingface.co/vfdanil/RAQ/blob/main/CODEC.md
- Muestras de audio (original 24 kHz): https://huggingface.co/vfdanil/RAQ/resolve/main/samples/skorogovorka/source_24k.wav
- Muestra RAQ 12 kbps: https://huggingface.co/vfdanil/RAQ/resolve/main/samples/skorogovorka/decoded_12kbps.wav
- Muestra RAQ 6 kbps: https://huggingface.co/vfdanil/RAQ/resolve/main/samples/skorogovorka/raq_6kbps_64x.wav
- Fichero comprimido `.raq`: https://huggingface.co/vfdanil/RAQ/resolve/main/samples/skorogovorka/skorogovorka_12kbps.raq
