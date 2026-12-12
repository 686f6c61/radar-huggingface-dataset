# receptron/yomiscript-ja-pitch

## Resumen

yomiscript-ja-pitch es un modelo de predicción de acento tonal (pitch accent) para japonés desarrollado por receptron dentro del proyecto YomiScript. No es un modelo generativo de texto ni un TTS completo: es el componente de prosodia del paquete `@yomiscript/ja-accent`, encargado de asignar valores de tono a cada mora de una frase japonesa a partir de los núcleos acentuales de un diccionario. Su función es mejorar la naturalidad de la síntesis de voz y de herramientas de lectura asistida en japonés.

Técnicamente es una red LSTM bidireccional de dos capas con 2,12 millones de parámetros, implementada en TypeScript puro y ejecutable tanto en Node como en el navegador. Está entrenada sobre la prosodia de Qwen3-TTS (1.7B Base, voz clonada) leyendo 1.144 frases pares de JSUT BASIC5000 y 4.763 frases de Wikipedia en japonés, con 368 frases adicionales para la selección de época. La versión `qwen-2` mejora a la anterior `qwen-1` (1,78 millones de parámetros, 3.312 frases) en distancia tonal media.

Su relevancia es acotada pero específica: demuestra que un modelo de prosodia de tamaño mínimo puede desplegarse íntegramente en el cliente sin dependencias de Python ni GPU, algo poco habitual en el ecosistema TTS. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB, coherente con un artefacto de pesos comprimidos de pocos megabytes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LSTM bidireccional de 2 capas |
| Parámetros totales | 2,12 millones (`qwen-2`); 1,78 millones (`qwen-1`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en float32 little-endian) |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `pitch.bin.gz` (float32 little-endian) y `pitch.json.gz` (vocabularios, formas de tensores y modelo lineal de pitch) |

## Arquitectura y entrenamiento

El modelo es una LSTM bidireccional de dos capas que recibe las moras de una frase japonesa junto con los núcleos acentuales proporcionados por un diccionario y predice tres valores de pitch por mora. Sobre la salida de la LSTM se aplica un modelo lineal de pitch adicional, cuyos parámetros se almacenan en `pitch.json.gz` junto con los vocabularios y las formas de los tensores. Los pesos se distribuyen en `pitch.bin.gz` en float32 little-endian, lo que permite cargarlos directamente en TypeScript sin conversión a otros formatos.

El entrenamiento se realizó sobre la prosodia generada por Qwen3-TTS (1.7B Base, una voz clonada) al leer 1.144 frases pares de JSUT BASIC5000 y 4.763 frases de Wikipedia en japonés; 368 frases adicionales se reservaron para elegir la época. El vocabulario incluye palabras de esos textos, motivo por el cual el modelo hereda la licencia CC BY-SA 4.0. El conjunto de datos `receptron/yomiscript-ja-qwen-speech` contiene el audio de las frases de `qwen-1`, pero no las 2.595 frases de Wikipedia añadidas para `qwen-2`. El script de reconstrucción es `eval/qwen_prosody/more_train.py`.

## Capacidades

- Predicción de tres valores de pitch por mora en frases japonesas, a partir de los núcleos acentuales de un diccionario.
- Integración con el diccionario de acentos de YomiScript (`pitchYomite`, decisiones D33 y D35 del proyecto).
- Ejecución en TypeScript puro, tanto en Node como en el navegador, sin dependencias de Python ni runtime de inferencia externo.
- Procesamiento de frases completas con contexto bidireccional (la LSTM lee la secuencia en ambos sentidos).
- No soporta tool calling, function calling, agentes, visión, audio de entrada ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al japonés; no se documentan otros idiomas.

## Casos de uso

- Síntesis de voz en el navegador: el modelo se carga como pesos float32 comprimidos y calcula la prosodia en cliente, lo que permite un TTS japonés sin backend y con latencia de milisegundos por frase.
- Lectura asistida de japonés: integrado en un lector que muestra furigana y acento tonal, el modelo asigna el patrón de pitch a cada mora para indicar la pronunciación correcta al estudiante.
- Corrección de prosodia en pipelines TTS existentes: se usa como post-proceso sobre la salida de un sintetizador para acercar el contorno tonal al de una referencia natural.
- Herramientas de aprendizaje de japonés: generación de diagramas de acento (pitch contours) para vocabulario y frases de un curso, con la ventaja de ejecutarse sin GPU.
- Aplicaciones de accesibilidad: lectura en voz alta con prosodia marcada para usuarios con dificultades de lectura, donde el contorno tonal correcto mejora la inteligibilidad.
- Investigación en prosodia: el modelo sirve como línea base ligera para comparar métodos de predicción de acento en japonés con un coste computacional mínimo.
- Extensiones de navegador y widgets: al ser TypeScript puro, puede empaquetarse en una extensión que resalte el acento de palabras seleccionadas en páginas web.

## Benchmarks y rendimiento

Distancia al pitch de Qwen en 1.214 frases no vistas, en semitonos y con cada frase centrada:

| Sistema | Distancia media (semitonos) |
|---|---|
| Núcleos del diccionario | 1,871 |
| `qwen-1` | 1,592 |
| `qwen-2` | 1,543 |
| Núcleos leídos del propio pitch de Qwen por frase | 1,494 |

Evaluación a ciegas con 12 frases y 2 repeticiones, un solo oyente: 13 valoraciones iguales a `qwen-1`, 1 mejor y ninguna peor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable dado que el modelo no es generativo de texto.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: ninguna; el cálculo es de 2,12 millones de parámetros en float32 (del orden de 8,5 MB de pesos, más el modelo lineal y vocabularios).
- Cabe en cualquier dispositivo con un runtime de JavaScript: navegador de escritorio, móvil o Node.
- Opciones de despliegue: ejecución directa en TypeScript/JavaScript mediante el paquete `@yomiscript/ja-accent`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; por el tamaño y la arquitectura, la inferencia es del orden de milisegundos por frase en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yomiscript-ja-pitch (`qwen-2`) | 2,12 M | Predicción de pitch por mora (ja) | no disponible | CC BY-SA 4.0 | Hugging Face, TypeScript |
| yomiscript-ja-pitch (`qwen-1`) | 1,78 M | Predicción de pitch por mora (ja) | no disponible | CC BY-SA 4.0 | Hugging Face, TypeScript |
| Qwen3-TTS (1.7B Base) | 1.700 M | TTS completo con prosodia | no disponible | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de predicción de acento tonal japonés en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo predice pitch, no genera audio: no sustituye a un TTS y depende de un diccionario de núcleos acentuales para funcionar.
- Solo cubre japonés; no se documenta soporte para otros idiomas ni para variantes dialectales.
- El vocabulario se limita a las palabras presentes en JSUT BASIC5000 y en las frases de Wikipedia usadas en el entrenamiento; palabras fuera de ese vocabulario pueden no representarse correctamente.
- El entrenamiento se hizo sobre la prosodia de una única voz clonada de Qwen3-TTS, por lo que el modelo reproduce el estilo prosódico de esa referencia y no una norma neutra del japonés.
- La evaluación subjetiva se basa en un solo oyente y 12 frases con 2 repeticiones, una muestra muy pequeña que limita la confianza en las conclusiones perceptuales.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir las obras derivadas bajo la misma licencia y a atribuir, lo que puede ser restrictivo para uso comercial propietario.
- Riesgo de alucinación prosódica en frases ambiguas o con nombres propios no vistos; no se documentan métricas de calibración.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de adopción ni de mantenimiento a largo plazo.
- No se documentan sesgos demográficos ni de género en la prosodia; al derivarse de una voz clonada concreta, puede heredar sus características.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/receptron/yomiscript-ja-pitch
- Dataset de voz: https://huggingface.co/datasets/receptron/yomiscript-ja-qwen-speech
- Repositorio YomiScript: https://github.com/receptron/yomiscript
