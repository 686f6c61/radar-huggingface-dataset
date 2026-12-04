# wasi-master/wmkeyboard-smart-punctuation

## Resumen

WM Keyboard smart punctuation es un par de clasificadores de texto de tipo encoder, desarrollados por wasi-master, que deciden qué signo de puntuación final (punto, interrogación, exclamación o coma) corresponde a una frase inacabada. No es un modelo generativo: son encoders pequenos que actúan como componente auxiliar dentro de la aplicación de teclado WM Keyboard, y su función es alimentar la tecla de puntuación inteligente del teclado.

El modelo se distribuye en dos tamanos, Standard y Large, ambos cuantizados a int8 y empaquetados en un formato propietario llamado `WMPT` que Transformers no puede cargar; el lector de este formato está implementado en Rust en el repositorio del teclado. Cubre 58 idiomas de teclado (contando el portugués de Brasil como variante separada) y se entrenó sobre 41,4 millones de ejemplos procedentes de Tatoeba y OpenSubtitles.

Es relevante por su enfoque de despliegue en dispositivo (on-device): un clasificador de apenas 5 MB y 9 MB que resuelve una tarea lingüística concreta con latencia mínima y sin conexión. La precisión retenida sobre `. ? !` es del 87,4 % en el conjunto global de idiomas y del 93,7 % en inglés, con debilidades conocidas en exclamaciones y en preguntas formuladas como afirmaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unica variante publicada) |
| Idiomas soportados | 58 idiomas de teclado (af, ar, az, bg, bn, bs, ca, cs, da, de, el, en, eo, es, et, eu, fa, fi, fr, gl, he, hi, hr, hu, hy, id, is, it, ka, kk, lt, lv, mk, ml, mr, ms, no, nl, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, sw, ta, te, tl, tr, uk, ur, uz, vi; portugués de Brasil contado aparte) |
| Licencia | MIT |
| Formato de pesos | `WMPT` propietario (int8); no cargable con Transformers |

## Arquitectura y entrenamiento

La model card describe los modelos como "small encoders" sin detallar la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención). El input tiene un formato específico: comienza con el token `<s>` seguido de una etiqueta de idioma `<lang:xx>`, y se admite `<lang:?>` para idiomas no cubiertos. La salida es una clasificación entre cuatro clases de puntuación (`.`, `?`, `!`, `,`).

El entrenamiento se realizó sobre 41,4 millones de ejemplos extraídos de Tatoeba (CC BY 2.0 FR, parte CC0) y de OpenSubtitles 2018 a través de OPUS (Lison y Tiedemann 2016). No se menciona el uso de RLHF, DPO ni técnicas de alineación; se trata de un clasificador supervisado convencional. La versión 3 comparte los mismos datos que la versión 2, lo que permite comparar la evolución: en la versión 2 el recall de exclamaciones era de solo 0,02, y la versión 3 sigue teniendo dificultades con ese signo.

## Capacidades

- Clasificación de puntuación final: elige entre punto, interrogación, exclamación y coma para una frase inacabada.
- Soporte multilingüe para 58 idiomas de teclado, con etiqueta de idioma explícita en la entrada.
- Fallback mediante `<lang:?>` para idiomas no incluidos en el conjunto entrenado.
- Ejecución en dispositivo: disenado para integrarse en un teclado móvil, sin dependencia de red.
- Dos tamanos (Standard y Large) para ajustar el equilibrio entre precisión y coste computacional.
- No soporta generación de texto, tool calling, agentes, visión ni audio; es exclusivamente un clasificador.

## Casos de uso

- Puntuación automática en teclados móviles: al escribir una frase, el clasificador decide si el usuario pretende cerrar con punto, interrogación, exclamación o coma, mejorando la experiencia de escritura en 58 idiomas sin llamadas a servidor.
- Autocompletado de mensajes en aplicaciones de mensajería: integrado en el pipeline de entrada, puede sugerir el signo final antes de que el usuario lo escriba, con latencia de milisegundos al ejecutarse on-device.
- Corrección de transcripciones de voz: tras un sistema de reconocimiento de voz, el clasificador añade la puntuación final adecuada a cada segmento, usando la etiqueta de idioma correspondiente.
- Preprocesado de subtítulos: dado que se entrenó con OpenSubtitles, es adecuado para normalizar la puntuación de corpus de subtítulos antes de usarlos en otros pipelines de NLP.
- Filtrado y limpieza de datasets multilingües: puede clasificar la intención final de frases en corpus de Tatoeba u OpenSubtitles para enriquecer metadatos de puntuación.
- Componente de bajo coste en sistemas embebidos: con 5,2 MB (Standard) y 9,5 MB (Large) en int8, cabe en dispositivos con recursos muy limitados y no requiere GPU.
- Detección de tipo de frase para análisis lingüístico: distinguir preguntas, exclamaciones y afirmaciones en textos multilingües como paso previo a tareas de análisis sintáctico o de diálogo.

## Benchmarks y rendimiento

| Metrica | Standard | Large |
|---|---|---|
| Precisión retenida sobre `. ? !` (todos los idiomas) | 87,4 % | 87,4 % |
| Precisión retenida en inglés | 93,7 % | 93,7 % |
| Precisión en persa | 0,72 | 0,73 |
| Recall de exclamación (versión 2, misma data) | 0,02 | 0,02 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Los datos anteriores son los únicos reportados por el autor.

## Requisitos de hardware

- VRAM estimada: no aplica; son modelos int8 de 5,2 MB y 9,5 MB que se ejecutan en CPU.
- GPU recomendadas: no necesarias; el despliegue objetivo es en dispositivo (móvil, embebido).
- Cabe en cualquier GPU de consumo y en la mayoría de microcontroladores con suficiente memoria flash y RAM.
- Opciones de despliegue: el formato `WMPT` solo se carga con el lector Rust del repositorio WM Keyboard (`punct.rs`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamano del modelo, se espera latencia de milisegundos en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación de puntuación on-device con formato propietario y cobertura de 58 idiomas. Como referencia cualitativa, los modelos de puntuación basados en BERT multilingüe suelen ser órdenes de magnitud mayores (cientos de MB) y no están disenados para ejecución en teclados móviles.

## Limitaciones y advertencias

- Dificultad con exclamaciones: la versión 3 sigue teniendo problemas con el signo `!`, y la versión 2 mostraba un recall de solo 0,02.
- Confusión entre preguntas y afirmaciones: las preguntas formuladas como afirmaciones se clasifican mal con frecuencia.
- Precisión variable por idioma: el persa obtiene 0,72-0,73, muy por debajo del inglés (93,7 %).
- Sin datos de sesgo: la model card no documenta sesgos conocidos; al entrenarse con Tatoeba y OpenSubtitles, puede heredar los sesgos de esos corpus.
- Riesgo de alucinación bajo en sentido generativo (es un clasificador), pero puede producir clasificaciones erróneas en frases ambiguas o muy cortas.
- Formato propietario: no es usable fuera del ecosistema WM Keyboard sin implementar un lector `WMPT`.
- Licencia MIT: permite uso comercial, pero los datos de entrenamiento tienen licencias propias (Tatoeba CC BY 2.0 FR/CC0, OpenSubtitles vía OPUS) que conviene revisar para redistribución.
- Sin soporte de contexto largo documentado; está pensado para frases individuales, no para documentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/wmkeyboard-smart-punctuation
- Repositorio WM Keyboard: https://github.com/wasi-master/wmkeyboard
- Lector del formato WMPT: https://github.com/wasi-master/wmkeyboard/blob/main/native/wm-engine/src/punct.rs
- Código de entrenamiento y resultados por idioma: https://github.com/wasi-master/wmkeyboard/tree/main/tools/wmpunct
- Tatoeba: https://tatoeba.org/
- OpenSubtitles: https://www.opensubtitles.org/
- OPUS: https://opus.nlpl.eu/
