# qmmughal/urdu-diacritizer

## Resumen

El Urdu Diacritizer (Aerab) es un modelo de diacritización de texto en urdu desarrollado por Qaiser Mehmood (`qmmughal`) como parte de su Urdu Open NLP Suite. Su tarea es restaurar los signos diacríticos del urdu (اعراب: zabar, zer, pesh, jazm, shadd, khari zabar, do zabar y noon ghunna) sobre texto plano sin vocales, un problema central en el procesamiento del idioma urdu, donde la escritura árabe-persa omite habitualmente las vocales breves.

Se trata de un modelo pequeño y ligero de 1.726.797 parámetros con arquitectura de red neuronal recurrente (Conv-BiLSTM) que opera a nivel de carácter, con una ventana de contexto limitada al nivel de oración y diseñado para inferencia offline en CPU mediante ONNX Runtime (6,92 MB en fp32 y 1,77 MB en int8 dinámico). Su relevancia actual radica en que ofrece una alternativa de despliegue local y sin dependencias de GPU para tareas de normalización y accesibilidad de texto urdu, aunque se trata de una versión preview v1 con etiquetas de entrenamiento y evaluación generadas por un LLM (`google/gemma-4-31b-it`) que aún no han sido revisadas por humanos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente convolucional: embedding de caracteres (dim=128, vocabulario de 270 caracteres), convolución residual 1D (kernel_size=5) y BiLSTM de 3 capas (hidden_dim=160 por dirección, dropout=0,2) con clasificador por carácter sobre 13 clases diacríticas |
| Parametros totales | 1.726.797 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de nivel de oración/carácter; no se especifica la ventana máxima) |
| Tipos de cuantizacion | fp32 (ONNX, 6,92 MB) e int8 dinámico (ONNX, 1,77 MB) |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model.onnx`, `model.int8.onnx`); también `safetensors` según los tags del repositorio |

## Arquitectura y entrenamiento

El modelo es una arquitectura híbrida Conv-BiLSTM a nivel de carácter. Cada carácter del urdu se proyecta en un embedding de dimensión 128 sobre un vocabulario de 270 caracteres; la secuencia pasa por una convolución residual 1D con kernel de 5 y por una BiLSTM de 3 capas con 160 unidades ocultas por dirección y dropout de 0,2. La salida es un clasificador por posición que asigna una de 13 clases diacríticas (`none`, `َ`, `ْ`, `ُ`, `ِ`, `٘`, `َّ`, `ّ`, `ّٰ`, `ِّ`, `ُّ`, `ٰ`, `ً`).

El entrenamiento se hizo exclusivamente con datos propios del autor en tres bloques: 31.026 pares de diacritización léxica procedentes de `qmmughal/urdu-open-lexicon` (derivado de Wiktionary; 24.857 train / 3.155 validación / 3.014 test), 49.990 oraciones de corpus propios supervisadas mediante léxico y reglas de desambiguación contextual, y 3.167 oraciones etiquetadas como silver por `google/gemma-4-31b-it` (Apache-2.0) a través de OpenRouter. Estas etiquetas LLM se validaron automáticamente para garantizar que al eliminar los diacríticos se recuperase el texto original, y se enmascararon errores recurrentes del LLM en palabras funcionales (`کِے`/`کَے`, `کُو`, `مَیں` no inicial, `سَے`, `نَے`). No se aplicaron técnicas de RLHF ni DPO.

## Capacidades

- Restauración de diacríticos (aerab) sobre texto plano en urdu a nivel de carácter y de palabra.
- Desambiguación contextual de homógrafos frecuentes (p. ej. `کہ`, `بنا`, `علم`, `سن`, `دور`), con precisión del 85,15% en el conjunto de prueba contextual de 1.500 oraciones y 1.858 objetivos.
- Inferencia completamente offline en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Dos variantes de tamaño: fp32 (6,92 MB) e int8 dinámico (1,77 MB), con métricas muy similares (DER 19,79% frente a 19,75%).
- Clasificación explícita de 13 clases diacríticas que cubren zabar, zer, pesh, jazm, shadd, khari zabar, do zabar y noon ghunna.
- No dispone de soporte de tool calling, function calling, modo agente, visión, audio ni razonamiento multi-paso: es un modelo de tarea única, especializado en diacritización.

## Casos de uso

- Normalización de texto en corpus urdu: preprocesar colecciones de noticias, Wikipedia o literatura para añadir vocales y mejorar la legibilidad antes de alimentar sistemas de TTS o ASR. La tarea es directamente la especialidad del modelo y funciona en CPU sin coste de GPU.
- Sistemas de texto a voz (TTS) en urdu: la diacritización correcta es crítica para pronosticar las vocales breves; con el modelo (DER ~19,8% en el conjunto gold) se reduce la ambigüedad de pronóstico en `کہ`, `بنا` o `علم`, donde la precisión contextual alcanza el 95%, 99% y 95% respectivamente.
- Edición y publicación editorial: automatizar la inserción de aerab en artículos y documentos académicos urdu como borrador previo a la revisión humana, usando la variante fp32 para máxima calidad.
- Aplicaciones educativas para aprendizaje de urdu: generar versiones vocalizadas de oraciones y textos para estudiantes que aprenden la lectura del árabe-persa y necesitan apoyo de diacritización.
- Procesamiento de documentos escaneados con OCR en urdu: en pipelines donde el OCR devuelve texto sin vocales, el diacritizador añade la información diacrítica para mejorar la búsqueda y la anotación posterior.
- Procesamiento lingüístico y anotación de bajo recurso: como componente en pipelines de etiquetado para tareas de morfología o análisis sintáctico del urdu, dado su tamaño reducido (1,73M parámetros) y que funciona en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | v0.1 (fp32) | v1 (fp32) | v1 (int8) | Notas |
|---|---|---|---|---|
| Conjunto gold de 300 oraciones (DER / WER) | 27,41% / 66,63% | 19,79% / 51,56% | 19,75% / 51,48% | Etiquetado por LLM (`google/gemma-4-31b-it`), sin revisión humana; ~33% de oraciones tienen algún error obvio en vocales de palabras funcionales |
| Subconjunto gold limpio de 200 oraciones (DER / WER) | 26,83% / 65,56% | 19,45% / 50,56% | 19,48% / 50,59% | Sin errores obvios de palabras funcionales |
| Test contextual (1.500 oraciones, 1.858 objetivos) | 71,47% | 85,15% | 85,04% | Precisión de desambiguación (`کہ` 30%→95%, `بنا` 28%→99%, `علم` 58%→95%, `سن` 65%→79%, `دور` 54%→70%) |
| Palabras sueltas estrictamente no vistas (905 palabras) | 8,82% / 32,60% | 8,35% / 31,38% | 8,35% / 31,38% | Palabras de test del léxico nunca vistas en ninguna forma de entrenamiento |
| Todas las palabras sueltas del léxico (1.094 palabras) | 8,31% / 30,99% | 7,75% / 29,34% | 7,78% / 29,52% | Entradas de léxico held-out |
| Todo el test del léxico (6.120 palabras) | 3,26% / 9,62% | 3,12% / 9,43% | 3,13% / 9,46% | Palabras sueltas y frases de léxico |
| Dev set de oraciones (24.673 palabras) | 1,76% / 5,04% | 2,57% / 7,62% | 2,58% / 7,65% | Dev set de corpus etiquetado con léxico; v1 marca de forma más densa por los datos silver |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX orientado a CPU, no requiere memoria de GPU. El tamaño del archivo de pesos es de 6,92 MB (fp32) o 1,77 MB (int8), por lo que el modelo cabe holgadamente en cualquier entorno.
- GPU recomendadas: no aplica; el modelo está diseñado para inferencia en CPU offline con ONNX Runtime.
- ¿Cabe en GPU consumer? Sí, aunque no es su escenario objetivo: el modelo entero ocupa menos de 7 MB en memoria.
- Opciones de despliegue: ONNX Runtime (Python, `pip install onnxruntime numpy`), con un wrapper `Diacritizer` incluido en `diacritize.py` que usa por defecto `model.onnx` (fp32) y permite seleccionar `model.int8.onnx`. No se indican exportaciones a GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. El autor no proporciona referencias a otros diacritizadores de urdu ni datos comparativos con alternativas de la misma categoría.

## Limitaciones y advertencias

- Etiquetas de evaluación sin revisión humana: el conjunto gold de 300 oraciones fue generado por `google/gemma-4-31b-it` y contiene ruido; aproximadamente el 33% de las oraciones tiene al menos un error obvio en vocales de palabras funcionales.
- Homógrafos difíciles: la precisión contextual sigue siendo baja en `عمر` (34%, edad frente a nombre propio) y `بین` (2%, prefijo `بَین الاقوامی`).
- Estilo de marcado denso: como las oraciones silver provienen de un LLM, el modelo añade en ocasiones jazms extra (p. ej. `آپْ`, `نَامْ`) o marca letras de vocal larga de forma más densa que las entradas estrictas de diccionario (`پَاکِسْتَان`, `کَا`).
- Palabras fuera de vocabulario y expresiones arabizadas: nombres propios poco frecuentes, construcciones de izafat y poesía clásica pueden recibir vocales incorrectas.
- Sin revisión humana pendiente: la versión es un preview v1 y el autor indica que habrá un v2 guiado por la revisión humana.
- Licencia: CC BY-SA 4.0, heredada del léxico `qmmughal/urdu-open-lexicon` derivado de Wiktionary; implica obligación de atribución y compartición bajo la misma licencia de obras derivadas, lo que debe tenerse en cuenta en uso comercial y en la redistribución del modelo o de sus salidas derivadas.
- Limitación de idioma: solo urdu; no se declara soporte de otros idiomas.
- No apto para tareas fuera de la diacritización: no dispone de capacidades de generación libre, razonamiento, código ni tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qmmughal/urdu-diacritizer
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/qmmughal/urdu-diacritizer
- Léxico de urdu: `qmmughal/urdu-open-lexicon` (referenciado en la model card; no se proporciona URL directa)
- Modelo LLM utilizado para etiquetado silver: `google/gemma-4-31b-it` (Apache-2.0; referenciado en la model card; no se proporciona URL directa)
- No se han proporcionado enlaces a paper, blog, repositorio de código ni dataset adicionales.
