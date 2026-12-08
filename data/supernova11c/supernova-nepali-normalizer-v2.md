# Supernova11c/Supernova-Nepali-Normalizer-V2

## Resumen

Supernova Nepali Normalizer V2 es un sistema de normalización de texto determinista, basado en reglas, publicado por el autor Supernova11c en Hugging Face. No se trata de un modelo de lenguaje neuronal: no contiene pesos entrenados ni realiza inferencia con transformers o PyTorch. Su función es limpiar inconsistencias de Unicode, caracteres de ancho cero, variantes tipográficas de puntuación y espaciado en texto nepalí y en texto mixto nepalí-inglés, preservando URLs, correos electrónicos y emojis.

El componente es relevante como capa de preprocesado en pipelines de PLN en nepalí, un idioma con relativamente pocos recursos y donde los errores de normalización Unicode degradan la tokenización y la calidad de los modelos posteriores. Al ser determinista, elimina el riesgo de alucinación en la fase de limpieza y puede colocarse antes o después de normalizadores neuronales como una capa de seguridad. Se distribuye como paquete de Python (`supernova-norm`) y como repositorio clonable.

La validación reportada por el autor cubre 9.112 muestras de texto (aproximadamente 936.000 caracteres), con cero fallos UTF-8, cero fallos NFC, cero salidas vacías y 17 de 17 pruebas de estrés superadas. La velocidad declarada es de unas 12.490 muestras por segundo en el entorno de desarrollo, sobre CPU estándar y sin dependencia de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema determinista basado en reglas (sin pesos neuronales) |
| Parametros totales | no disponible (no aplica: no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: procesamiento por reglas, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica: no hay pesos que cuantizar) |
| Idiomas soportados | Nepalí (ne) y texto mixto nepalí-inglés |
| Licencia | supernova-horizon (etiqueta `other` en Hugging Face); la model card menciona Apache-2.0 en una sección, con discrepancia sin resolver |
| Formato de pesos | no disponible (código Python; sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

V2 es un normalizador determinista compuesto por reglas explícitas. Aplica normalización Unicode NFC, eliminación de caracteres de ancho cero (`\u200c`, `\u200d`) en posiciones no deseadas, normalización de espacios en blanco, saltos de línea y tabuladores, y unificación de variantes de puntuación (guiones largos y medios a guion simple, comillas tipográficas a comillas rectas). También preserva de forma explícita URLs, direcciones de correo y emojis, y mantiene intacto el texto en inglés mezclado con nepalí.

No existe entrenamiento, ajuste fino, RLHF ni DPO: el autor indica que V2 no utiliza pesos de modelo neuronal ni realiza corrección ortográfica dependiente del contexto. El dataset citado en la model card (`Supernova11c/Supernova-teraillm`) figura como referencia del ecosistema del autor, no como corpus de entrenamiento en el sentido habitual. La validación se realizó sobre 9.112 muestras y unos 936.000 caracteres, con pruebas de estrés y métricas de velocidad en CPU. La model card menciona además cifras agregadas de su arquitectura de procesamiento de texto (más de 1.237 millones de caracteres por segundo para detección y procesamiento de idioma) medidas en una instancia gratuita de Google Colab; se trata de una cifra de marketing del proyecto y no de un benchmark reproducible de este componente concreto.

## Capacidades

- Normalización Unicode NFC de texto nepalí y mixto nepalí-inglés.
- Eliminación de caracteres de ancho cero en posiciones no deseadas.
- Normalización de espacios, saltos de línea y tabuladores.
- Unificación de variantes de puntuación (guiones, comillas simples y dobles).
- Preservación de URLs, correos electrónicos y emojis durante la limpieza.
- Procesamiento rápido en CPU, sin GPU, sin PyTorch y sin conexión a internet.
- Uso como capa de preprocesado antes de la tokenización o de la inferencia de modelos.
- Uso como capa de seguridad determinista alrededor de normalizadores neuronales (por ejemplo, V3).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo generativo.

## Casos de uso

- Preprocesado de corpus nepalíes: limpiar texto extraído de webs, PDFs y redes sociales antes de entrenar o ajustar modelos de PLN, eliminando caracteres invisibles que rompen la tokenización.
- Capa previa a la tokenización en pipelines de NLP: aplicar `normalize()` sobre cada documento antes de pasarlo a un tokenizador nepalí, reduciendo tokens espurios y variantes de puntuación.
- Limpieza de datos para ajuste fino: normalizar instrucciones y respuestas en nepalí para que el modelo entrenado no aprenda variantes inconsistentes de comillas y espacios.
- Capa de seguridad tras un normalizador neuronal: ejecutar V2 después de V3 para garantizar que la salida cumple invariantes Unicode y no contiene caracteres de ancho cero residuales.
- Depuración de sistemas de búsqueda y recuperación: normalizar consultas y documentos nepalíes para mejorar la coincidencia exacta y reducir fallos por comillas tipográficas o guiones distintos.
- Preparación de textos para TTS y ASR en nepalí: homogeneizar puntuación y espaciado antes de la síntesis o de la alineación fonética.
- Validación en CI/CD de datasets: integrar el normalizador como paso de verificación que falla si aparecen caracteres de ancho cero o salidas vacías, usando las mismas comprobaciones que el autor reporta (UTF-8, NFC, salidas vacías).

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Muestras de validación | 9.112 |
| Caracteres de validación | ~936.000 |
| Fallos UTF-8 | 0 |
| Fallos NFC | 0 |
| Salidas vacías | 0 |
| Pruebas de estrés | 17/17 superadas |
| Velocidad de procesamiento | ~12.490 muestras/s en el entorno de desarrollo |
| Dependencia de GPU | Ninguna (CPU estándar) |

No se han publicado resultados de benchmarks de calidad lingüística (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje. Las cifras de más de 1.237 millones de caracteres por segundo corresponden a la arquitectura de procesamiento de texto del proyecto y no a un benchmark independiente de este componente.

## Requisitos de hardware

- VRAM: no requiere VRAM; se ejecuta íntegramente en CPU.
- GPU: no es necesaria ninguna GPU (ni A100, ni H100, ni RTX 4090).
- GPU de consumo: irrelevante; el componente no usa aceleración por hardware.
- Memoria: huella muy baja, adecuada para entornos con recursos limitados y contenedores pequeños.
- Despliegue: instalación como paquete de Python (`pip install supernova-norm`) o clonación del repositorio desde Hugging Face; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 12.490 muestras por segundo en el entorno de desarrollo del autor; el rendimiento real dependerá de la longitud media de los textos y de la CPU.
- Funciona sin conexión a internet durante la inferencia.

## Comparativa con modelos similares

| Herramienta | Tipo | Idiomas | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova Nepali Normalizer V2 | Normalizador determinista por reglas | Nepalí y mixto nepalí-inglés | Python estándar, sin GPU | supernova-horizon (con mención de Apache-2.0 en la model card) | Hugging Face, 52 descargas |
| Supernova Nepali Normalizer V3 | Normalizador del mismo autor, presumiblemente con componente aprendido | Nepalí | no disponible | no disponible | Hugging Face (mismo autor) |
| `unicodedata` de la biblioteca estándar de Python | Normalización Unicode genérica | Multilingüe | Python estándar | PSF | Biblioteca estándar |
| `regex` / `ftfy` | Limpieza de texto y Unicode basada en reglas | Multilingüe | Python | MIT / Apache-2.0 | PyPI |

La comparación con modelos neuronales de normalización no procede: V2 no compite en generación ni en corrección contextual, sino en limpieza determinista. Frente a `unicodedata` o `ftfy`, V2 añade reglas específicas para nepalí, preservación de URLs, correos y emojis, y una capa de validación documentada.

## Limitaciones y advertencias

- No corrige ortografía ni errores gramaticales dependientes del contexto; solo aplica reglas explícitas.
- No genera texto ni realiza predicciones: no debe evaluarse con benchmarks de modelos de lenguaje.
- Solo cubre nepalí y texto mixto nepalí-inglés; su comportamiento con otros idiomas no está documentado.
- La licencia presenta una discrepancia: la etiqueta de Hugging Face es `other` con nombre `supernova-horizon`, mientras que una sección de la model card menciona Apache-2.0. Antes de uso comercial debe verificarse el archivo `LICENSE` del repositorio.
- Las cifras de rendimiento proceden del autor y de su entorno de desarrollo; no hay una evaluación independiente publicada.
- El proyecto tiene muy poca tracción (52 descargas, 1 like), por lo que el soporte y el mantenimiento a largo plazo no están garantizados.
- No se han documentado sesgos lingüísticos específicos, pero al ser un sistema de reglas puede tratar de forma desigual variantes dialectales o transliteraciones no contempladas.
- La eliminación de caracteres de ancho cero puede alterar texto donde esos caracteres sean significativos (por ejemplo, uniones en escritura compleja); conviene revisar los casos de uso antes de aplicarlo de forma masiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernova11c/Supernova-Nepali-Normalizer-V2
- Dataset citado en la model card: https://huggingface.co/datasets/Supernova11c/Supernova-teraillm
- Repositorio clonable: https://huggingface.co/Supernova11c/Supernova-Nepali-Normalizer-V2 (git clone)
- Perfil del autor: https://huggingface.co/Supernova11c
