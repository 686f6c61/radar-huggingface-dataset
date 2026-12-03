# orz99/Libra-TTS

## Resumen

Libra TTS es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por el usuario orz99 (vinculado al repositorio de GitHub de Ekam Brar) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo destilado a partir de Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, reducido a unos 307 millones de parámetros (0,3B), lo que lo sitúa en la categoría de modelos TTS ligeros capaces de ejecutarse en hardware de consumo. Su propuesta de valor es clara: mantener una calidad de síntesis competitiva con solo una fracción de los parámetros de sus modelos de referencia.

El modelo cubre 16 idiomas (inglés, chino, japonés, coreano, alemán, francés, español, italiano, portugués, ruso, árabe, hindi, panyabí, bengalí, urdu e indonesio), seis más que su modelo base, e incorpora 8 voces predefinidas con 12 estilos de habla configurables. Según la model card, alcanza una tasa de error de palabra (WER) en inglés del 1,64%, inferior a la de Magpie-357M, Kokoro-82M y los propios Qwen3-TTS de 1,7B y 0,6B.

La relevancia actual del modelo reside en su eficiencia: funciona en Apple Silicon mediante MLX, en GPU NVIDIA mediante PyTorch con CUDA graphs y en CPU mediante ONNX Runtime, con velocidades de 7,7x a 8,7x por encima del tiempo real en una sola frase y de 44x a 72x en texto largo. Esto lo hace apto para despliegues en local, edge computing y aplicaciones de accesibilidad sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-TTS (transformer de síntesis de voz), destilada; formatos MLX, ONNX y safetensors |
| Parametros totales | 307.149.568 (aproximadamente 0,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye safetensors, ONNX y pesos MLX; no se detallan esquemas de cuantización) |
| Idiomas soportados | 16: en, zh, ja, ko, de, fr, es, it, pt, ru, ar, hi, pa, bn, ur, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, MLX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que deriva de Qwen3-TTS-12Hz-1.7B-CustomVoice, un modelo de síntesis de voz de la familia Qwen3. Libra TTS es el resultado de un proceso de destilación que reduce el modelo original de 1,7B a aproximadamente 0,3B parámetros, conservando las capacidades multilingües y añadiendo seis idiomas adicionales. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es la compresión del modelo manteniendo (y en algunos casos superando) la calidad del modelo base: según la model card, Libra TTS logra un 1,77% de error medio en los diez idiomas de Qwen3-TTS frente al 2,75% y 2,62% de las versiones de 1,7B y 0,6B, y por debajo del 1,91% del modelo de 1,9B del que fue destilado. El modelo se distribuye en tres formatos de ejecución (MLX para Apple Silicon, PyTorch con CUDA graphs para NVIDIA y ONNX Runtime para CPU), lo que refleja un diseño orientado al despliegue multiplataforma. También incorpora lectura de texto crudo (números, fechas, horas y divisas sin preprocesamiento) y 12 estilos de habla.

## Capacidades

- Síntesis de voz multilingüe en 16 idiomas con 8 voces predefinidas (Nina, Bob, Sofia, Aliya, Maya, Sam, Jon, Omar).
- 12 estilos de habla configurables, desde tono cálido hasta susurro, con control de velocidad (más lento o más rápido).
- Lectura de texto crudo: números, fechas, horas y divisas sin necesidad de preprocesamiento.
- Ejecución en Apple Silicon (MLX), GPU NVIDIA (PyTorch con CUDA graphs) y CPU (ONNX Runtime).
- Rendimiento superior al tiempo real: 7,7x en MacBook Pro y 8,7x en RTX 3090 para una frase; 44x y 72x respectivamente para texto largo.
- Soporte de despliegue en macOS, Windows y Linux con Python 3.10+.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (es un modelo TTS, no un LLM conversacional).

## Casos de uso

- Audiolibros y narración automatizada: el modelo puede leer texto largo a 44x-72x el tiempo real, lo que permite generar horas de audio en minutos; los 12 estilos de habla permiten variar el tono según el contenido.
- Accesibilidad y lectores de pantalla: al ejecutarse en CPU mediante ONNX Runtime a 2,4x el tiempo real, puede integrarse en aplicaciones de escritorio y dispositivos sin GPU dedicada para convertir texto en voz en local.
- Asistentes de voz locales: su tamaño de 0,3B y su funcionamiento en Apple Silicon y GPU de consumo lo hacen adecuado para integrarse en asistentes personales que no envían datos a la nube.
- Generación de voces para vídeos y pódcast: las 8 voces y 16 idiomas permiten producir contenido multilingüe con una sola herramienta, incluyendo idiomas menos cubiertos como panyabí, bengalí, urdu e indonesio.
- Sistemas de anuncios y avisos públicos: la lectura de números, fechas y divisas sin preprocesamiento simplifica la generación dinámica de mensajes en aplicaciones de transporte, comercio o emergencias.
- Pruebas de integración en pipelines de CI/CD: al distribuirse en formatos MLX, ONNX y safetensors con licencia Apache 2.0, puede incorporarse en flujos de prueba automatizados para validar la calidad de síntesis en distintos idiomas.
- Localización de contenidos educativos: la cobertura de 16 idiomas permite doblar materiales formativos a mercados como India (hindi, panyabí, bengalí, urdu) u Oriente Medio (árabe) sin depender de servicios externos.

## Benchmarks y rendimiento

| Benchmark | Libra TTS (0,3B) | Qwen3-TTS 1.7B | Qwen3-TTS 0.6B | Magpie-357M | Kokoro-82M | Modelo base 1.9B |
|---|---|---|---|---|---|---|
| WER inglés (%) | 1,64 | 2,74 | 3,21 | superior a 1,64 | superior a 1,64 | no disponible |
| Error medio 10 idiomas Qwen3-TTS (%) | 1,77 | 2,75 | 2,62 | no disponible | no disponible | 1,91 |

Los datos de WER y error medio provienen de la model card del autor. No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 307M parámetros, en fp16 ocuparía aproximadamente 0,6 GB de pesos, por lo que cabría holgadamente en cualquier GPU de consumo.
- GPU recomendadas: RTX 3090 (referencia de la model card, 8,7x tiempo real en frase y 72x en texto largo); GeForce RTX 20-series o superior según los requisitos del autor.
- Cabe en GPU de consumo: sí, cualquier GPU NVIDIA moderna con al menos 2-4 GB de VRAM disponible.
- Apple Silicon: soporte nativo mediante MLX, con 7,7x tiempo real en frase y 44x en texto largo en un MacBook Pro.
- CPU: soporte mediante ONNX Runtime a 2,4x el tiempo real.
- Opciones de despliegue: paquete `libra-tts` vía pip (con extras `[ja]` y `[cuda,ja]`), MLX en macOS, PyTorch con CUDA graphs en Windows/Linux y ONNX Runtime en CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,7x-8,7x tiempo real en una frase; 44x-72x en texto largo; en Linux, la compilación de capas al cargar añade unos segundos pero mejora el rendimiento en torno a un 15% en modo frase a frase.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER inglés (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Libra TTS | 0,3B | 16 | 1,64 | Apache 2.0 | Hugging Face, GitHub, demo |
| Qwen3-TTS 1.7B | 1,7B | 10 | 2,74 | no disponible en la información | Hugging Face (modelo base) |
| Qwen3-TTS 0.6B | 0,6B | 10 | 3,21 | no disponible en la información | Hugging Face |
| Magpie-357M | 357M | no disponible | superior a 1,64 | no disponible | no disponible |
| Kokoro-82M | 82M | no disponible | superior a 1,64 | no disponible | no disponible |

Libra TTS ofrece la menor tasa de error en inglés de los modelos comparados en la model card, con un tamaño intermedio entre Kokoro-82M y Magpie-357M, y supera en cobertura lingüística a los Qwen3-TTS con los que comparte origen.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un derivado de Qwen3-TTS, podría heredar sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de pronunciación incorrecta o entonación inadecuada en textos ambiguos o idiomas con menor representación.
- No se especifica la longitud máxima de contexto ni de texto de entrada; textos muy largos podrían requerir fragmentación.
- La calidad en los seis idiomas añadidos (árabe, hindi, panyabí, bengalí, urdu e indonesio) no está cuantificada en los benchmarks publicados, que se centran en inglés y en los diez idiomas de Qwen3-TTS.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3-TTS para usos comerciales, ya que la información disponible no detalla su licencia.
- El modelo tiene solo 45 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación comunitaria.
- No se documentan mecanismos de clonación de voz ni control fino de prosodia más allá de los 12 estilos predefinidos y la velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/orz99/Libra-TTS
- Model card de referencia del autor: https://huggingface.co/Ekam/Libra-TTS
- Demo en vivo: https://huggingface.co/spaces/Ekam/Libra-TTS
- Repositorio GitHub: https://github.com/ekambrar100/Libra-TTS
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
