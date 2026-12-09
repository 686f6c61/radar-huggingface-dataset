# Prahaladha/hima-tts-nano-te-mlx-8bit

## Resumen

hima-tts-nano-te-mlx-8bit es una conversión a MLX con pesos de 8 bits del modelo de síntesis de voz hima-tts-nano-te, desarrollado por Prahaladha. Se trata de un sistema text-to-speech especializado en telugu (con soporte adicional de inglés en el texto de entrada) que convierte texto en audio de 24 kHz en float32. Su relevancia radica en que permite ejecutar síntesis de voz en la GPU de Macs con Apple Silicon sin necesidad de PyTorch, con un tamaño de descarga reducido y una velocidad de generación muy alta.

El modelo base declara 62 millones de parámetros, aunque el repositorio de esta conversión contiene 20.998.017 parámetros en safetensors (correspondientes a los pesos cuantizados a 8 bits, no al recuento del modelo original). El repositorio ocupa 0,2 GB e incluye seis voces integradas (tres femeninas y tres masculinas), además de la posibilidad de generar voces aleatorias o clonar voces a partir de grabaciones mediante el repositorio principal en PyTorch.

La ficha se centra en la variante MLX de 8 bits, pensada para inferencia local rápida en hardware Apple. Existe también una versión float16 del mismo modelo, y el modelo base original está disponible por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS; conversión MLX del modelo base) |
| Parametros totales | 20.998.017 (safetensors de esta conversión); el modelo base declara 62M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta versión); float16 disponible en repo alternativo |
| Idiomas soportados | telugu (te), inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Voces integradas | Bhavana, Lakshmi, Sravani (femeninas); Srinivas, Karthik, Pranay (masculinos) |
| Libreria | mlx |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la información proporcionada. La model card indica únicamente que se trata de un modelo de text-to-speech para telugu de 62M de parámetros, convertido a MLX con pesos de 8 bits. El repositorio incluye componentes separados: el modelo principal (`model.safetensors`), una variante ajustada para las seis voces (`voices/model.safetensors`), un codec que transforma la salida del modelo en audio (`codec.safetensors`), un tokenizador de texto (`tokenizer.model`) y un módulo de normalización textual (`text/`) que convierte números, fechas y cantidades en palabras.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La clonación de voces requiere ejecutar el repositorio principal en PyTorch para extraer un fichero de voz (`--save-voice me.safetensors --from me.wav`), que después puede usarse en esta versión MLX.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en telugu, con salida de audio a 24 kHz en float32.
- Seis voces predefinidas: Bhavana, Lakshmi y Sravani (femeninas); Srinivas, Karthik y Pranay (masculinos).
- Generación de voz aleatoria si se omite el parámetro de voz.
- Clonación de voz a partir de una grabación, mediante el repositorio principal (requiere PyTorch una vez).
- Reproducibilidad mediante semilla (`seed=`), para obtener la misma toma en cada generación.
- Procesamiento por lotes con `say_many`, que mejora notablemente el rendimiento total.
- Normalización de texto: conversión de números, fechas y cantidades a palabras.
- Mezcla de telugu e inglés en el texto de entrada (el ejemplo de la model card incluye palabras en inglés dentro de una frase en telugu).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Generación de audiolibros y contenido narrado en telugu: el modelo produce audio a 24 kHz con voces consistentes y permite fijar una semilla para mantener el mismo timbre a lo largo de capítulos.
- Locuciones para vídeos y pódcasts: con `say_many` se pueden sintetizar lotes de frases de forma rápida en un Mac con Apple Silicon, integrando la salida WAV en un pipeline de edición.
- Accesibilidad y lectura de pantalla: conversión de texto de interfaces o documentos a voz en telugu para usuarios con discapacidad visual, ejecutándose localmente sin depender de servicios en la nube.
- Pruebas de voz y prototipado de producto: las seis voces integradas y la voz aleatoria permiten comparar timbres rápidamente antes de decidir una locución definitiva.
- Clonación de voz para contenido personalizado: a partir de una muestra de audio se puede crear un fichero de voz y reutilizarlo en esta versión MLX para generar nuevas locuciones.
- Asistentes de voz locales en macOS: al no requerir PyTorch y ejecutarse sobre MLX, el modelo puede integrarse en aplicaciones de escritorio que necesiten TTS offline con baja latencia.
- Normalización y lectura de datos estructurados: el módulo `text/` convierte números, fechas y cantidades en palabras, útil para sistemas que leen facturas, horarios o precios en voz alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta una medida de velocidad: en un Apple M4 Pro, 50x tiempo real con `say_many` sobre 48 textos a la vez (70x en la versión float16). La precisión de lectura se remite a la sección correspondiente del repositorio base, medida sobre 1.202 frases, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Inferencia sobre GPU de Apple Silicon mediante MLX; no se especifica VRAM ni memoria unificada mínima.
- Tamaño del repositorio: 0,2 GB, lo que sugiere un requisito de memoria moderado para un modelo de 21M de parámetros en 8 bits.
- Hardware de referencia declarado: Apple M4 Pro, con 50x tiempo real en modo por lotes (48 textos).
- No está pensado para GPU NVIDIA ni para despliegue con vLLM, TGI o llama.cpp; la librería es MLX.
- Opciones de despliegue: instalación vía `huggingface_hub` y ejecución con el paquete `hima_mlx` incluido en el repositorio.
- La clonación de voz requiere ejecutar una vez el repositorio principal con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hima-tts-nano-te-mlx-8bit | 20.998.017 (safetensors); base declara 62M | te, en | safetensors MLX 8-bit | other | TTS para telugu en Apple Silicon |
| hima-tts-nano-te-mlx-fp16 | no disponible | te, en | safetensors MLX float16 | other | Misma familia, 70x tiempo real en M4 Pro |
| hima-tts-nano-te | 62M (declarado) | te, en | PyTorch (repo base) | other | Modelo original, necesario para clonar voces |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia es "other": no se detallan los términos exactos, por lo que es imprescindible revisar las condiciones antes de un uso comercial.
- El modelo está especializado en telugu; el soporte de inglés se limita al texto de entrada mezclado, no a una síntesis nativa completa en inglés.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado para una lengua y un conjunto de voces concretos puede presentar limitaciones de naturalidad en dominios alejados de los datos de entrenamiento.
- Riesgo de errores de pronunciación en nombres propios, siglas o términos técnicos no cubiertos por la normalización textual.
- La clonación de voz plantea riesgos de suplantación y requiere consentimiento explícito de la persona cuya voz se copia.
- La clonación de voz no es posible directamente en esta versión MLX: exige el repositorio principal con PyTorch.
- El rendimiento declarado (50x tiempo real) está medido en un Apple M4 Pro con procesamiento por lotes; en otros equipos o con frases individuales la latencia será mayor.
- No se especifican la longitud máxima de texto por llamada ni el contexto del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prahaladha/hima-tts-nano-te-mlx-8bit
- Modelo base: https://huggingface.co/Prahaladha/hima-tts-nano-te
- Versión float16: https://huggingface.co/Prahaladha/hima-tts-nano-te-mlx-fp16
