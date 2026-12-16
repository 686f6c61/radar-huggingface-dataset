# Psalms23Wave/ablt-luganda

## Resumen

ABLT 2.1 (Alkebulan Bantu Language Tokenizer) es un tokenizador morfológico para luganda, una lengua bantú hablada en Uganda, desarrollado por Mathew Sekanjako en Alkebulan Lab y Psalms23Wave LLC. No es un modelo generativo, sino un componente de preprocesamiento: un tokenizador que aplica reglas gramaticales del luganda antes de la segmentación estadística con SentencePiece, de modo que los cortes respeten fronteras morfológicas reales (marcadores de plural, prefijos verbales, raíces).

El problema que resuelve es concreto: los tokenizadores genéricos tipo SentencePiece o BPE cortan palabras aglutinantes del luganda en lugares arbitrarios, separando prefijos de sus raíces y degradando la capacidad de los modelos de lenguaje de aprender morfología. ABLT combina una capa de análisis gramatical con SentencePiece para producir segmentaciones interpretables y reversibles.

Es relevante ahora porque la mayoría de los tokenizadores multilingües están dominados por lenguas de altos recursos y tratan las lenguas africanas con una fragmentación excesiva. ABLT 2.1 reporta un F1 del 99,5 % en fronteras gramaticales sobre 83 palabras de luganda, frente al 41,3 % de SentencePiece plano con el mismo texto y tamaño, y decodificación exacta en 13.542 de 13.542 frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador híbrido: reglas morfológicas de luganda + SentencePiece |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Luganda (código `lg`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros del paquete `ablt` (SentencePiece); el repositorio ocupa 0,0 GB |
| Libreria | `ablt` |
| Tamano del repositorio | 0,0 GB |
| Descargas / likes | 0 descargas, 1 like |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-15 |

## Arquitectura y entrenamiento

ABLT es un tokenizador en dos etapas. La primera etapa aplica reglas gramaticales derivadas de la morfología del luganda para insertar cortes en fronteras lingüísticamente motivadas: por ejemplo, mantiene unido el marcador de plural de personas `aba` en `abanoonyiboobubudamu` ("refugiados"), en lugar de cortar tras `aban` y separar la primera letra de la raíz `noonyi` ("buscador"). La segunda etapa pasa el texto ya marcado por SentencePiece para producir las piezas finales que consume el modelo.

La versión 2.1 corrige fallos de la 2.0 en formas verbales: en `alisoma` ("él o ella leerá"), la 2.0 dejaba la palabra entera y la 2.1 segmenta sujeto, tiempo futuro y verbo (`a + li + soma`). La evaluación se hizo con 83 palabras de luganda para fronteras gramaticales, 7.060 frases de MasakhaNER 2.0 Luganda para piezas por palabra, 13.542 frases para verificar decodificación exacta, 1.526 formas de 45 verbos de UniMorph Luganda para localizar el inicio de la raíz verbal, y el conjunto de test de MasakhaPOS Luganda. Los scripts de evaluación están en el repositorio de GitHub bajo `packages/ablt/tools/`. No se describe en la información disponible un proceso de entrenamiento neuronal ni datos de RLHF o DPO, ya que no se trata de un modelo generativo.

## Capacidades

- Segmentación morfológica de texto en luganda con cortes en fronteras gramaticales (marcadores de plural, prefijos de sujeto, tiempos verbales, raíces).
- Codificación y decodificación exacta: `tokenizer.decode(tokenizer.encode(texto))` devuelve el texto original (13.542 de 13.542 frases verificadas).
- Extracción de morfemas: `tokenizer.morphemes("tebasobola")` devuelve `['te', 'ba', 'sobola']`.
- Marcado de piezas: prefijo `▁` indica inicio de palabra; sufijo `ǀ` indica que la pieza se une a la siguiente.
- Consistencia entre formas relacionadas: `abantu` ("personas") y `omuntu` ("persona") comparten la pieza final `▁ntu`.
- Interfaz de línea de comandos (`ablt --cuts "..."`) y API de Python (`from ablt import ABLT`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesamiento de corpus para entrenar modelos de lenguaje en luganda: usar ABLT como tokenizador base en lugar de SentencePiece genérico mejora la representación de morfología aglutinante, con un F1 de fronteras del 99,5 % frente al 41,3 % de SentencePiece plano.
- Análisis morfológico en herramientas de procesamiento de lenguaje natural: `tokenizer.morphemes()` permite extraer prefijos y raíces para tareas de etiquetado gramatical, lematización o análisis de concordancia, útil en pipelines sobre MasakhaPOS o MasakhaNER.
- Sistemas de búsqueda y recuperación en luganda: la segmentación consistente de formas relacionadas (`abantu`/`omuntu` comparten `▁ntu`) facilita la normalización de términos y la coincidencia entre variantes morfológicas en índices invertidos.
- Traducción automática luganda-inglés: un tokenizador que respeta fronteras morfológicas reduce la fragmentación de palabras aglutinantes y puede mejorar la calidad de los modelos secuencia a secuencia entrenados sobre pares bilingües.
- Educación y documentación lingüística: la CLI `ablt --cuts` muestra visualmente cómo se descompone una palabra en sus morfemas, útil para materiales didácticos de luganda o para revisión manual de segmentaciones.
- Integración en pipelines de evaluación de tokenizadores: el repositorio incluye scripts en `packages/ablt/tools/` para reproducir las métricas (F1 de fronteras, piezas por palabra, decodificación exacta, inicio de raíz verbal en UniMorph), lo que permite comparar tokenizadores candidatos sobre datos propios.
- Verificación de integridad de texto: la garantía de decodificación exacta permite usar ABLT en pipelines donde el texto debe reconstruirse sin pérdida tras la tokenización.

## Benchmarks y rendimiento

| Test | ABLT 2.1 | ABLT 2.0 | SentencePiece plano (mismo texto y tamaño) |
|---|---|---|---|
| F1 de fronteras gramaticales en 83 palabras de luganda | 99,5 % | 91,7 % | 41,3 % |
| Palabras cortadas completamente correctas | 98,8 % | 86,7 % | 18,1 % |
| Piezas por palabra, 7.060 frases de MasakhaNER 2.0 Luganda | 2,21 | 2,20 | 1,94 |
| Decodificación exacta, 13.542 frases | 13.542 de 13.542 | 13.542 de 13.542 | no disponible |

Evaluación adicional de la versión 2.1 sobre datos no usados para escribir las reglas:

| Test | Resultado |
|---|---|
| Inicio exacto de raíz verbal, 1.526 formas de 45 verbos (UniMorph Luganda) | 60,6 % (7,8 % en 2.0) |
| Números cortados de forma distinta a 2.0, MasakhaPOS Luganda | 0 de 240 |
| Sustantivos cortados de forma distinta a 2.0, MasakhaPOS Luganda | 6 de 2.308 |

Comparación de predicción de texto con modelos de unos cinco millones de parámetros (LugaFlow 0.2), en bits por carácter; valores positivos favorecen a ABLT 2.1, negativos al tokenizador comparado; media ± un error estándar sobre cinco semillas emparejadas:

| Comparación | Optimizador | Texto del laboratorio, 6.362 líneas | Noticias externas, 6.958 frases |
|---|---|---:|---:|
| ABLT 2.0 | Sekan | +0,0039 ± 0,0012 | −0,0034 ± 0,0043 |
| ABLT 2.0 | AdamW | +0,0035 ± 0,0004 | +0,0003 ± 0,0055 |
| SentencePiece plano | Sekan | +0,0067 ± 0,0005 | −0,0071 ± 0,0036 |
| SentencePiece plano | AdamW | +0,0031 ± 0,0011 | −0,0098 ± 0,0038 |

## Requisitos de hardware

- Al ser un tokenizador y no un modelo neuronal, no requiere GPU ni VRAM para inferencia; funciona en CPU.
- El repositorio ocupa 0,0 GB y el paquete se instala con `pip install ablt`, que incluye los ficheros del modelo.
- No hay GPU recomendadas ni requisitos de aceleración; no aplica el despliegue con vLLM, llama.cpp, Ollama o TGI, que son servidores de modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de tokenización con reglas y SentencePiece, el coste por frase es del orden de microsegundos a milisegundos en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Tokenizador | Tipo | Idiomas | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| ABLT 2.1 | Reglas morfológicas + SentencePiece | Luganda (`lg`) | Apache 2.0 | Hugging Face, PyPI (`ablt`), GitHub | F1 de fronteras 99,5 %; 2,21 piezas/palabra |
| ABLT 2.0 | Reglas morfológicas + SentencePiece | Luganda (`lg`) | Apache 2.0 | Hugging Face (referenciado en la model card) | F1 de fronteras 91,7 %; 2,20 piezas/palabra |
| SentencePiece plano | SentencePiece sin reglas | Configurable | Apache 2.0 | Librería estándar | F1 de fronteras 41,3 %; 1,94 piezas/palabra |
| Tokenizadores multilingües genéricos (BPE/SentencePiece) | BPE o SentencePiece | Cientos | Variable | Ampliamente disponibles | No disponible en la información proporcionada |

No se dispone de datos comparativos con otros tokenizadores específicos para lenguas bantú en la información proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a luganda (`lg`); no está diseñado ni validado para otras lenguas bantú ni para código mixto luganda-inglés.
- La segmentación depende de reglas escritas a mano; la evaluación sobre UniMorph muestra que el inicio de raíz verbal coincide solo en el 60,6 % de las formas, por lo que el análisis morfológico automático no es fiable para todas las conjugaciones.
- Produce más piezas por palabra que SentencePiece plano (2,21 frente a 1,94), lo que puede aumentar la longitud efectiva de las secuencias en modelos entrenados con este tokenizador.
- En la comparación de predicción de texto con modelos de cinco millones de parámetros, ABLT 2.1 no supera a SentencePiece plano en noticias externas con el optimizador Sekan (−0,0071 ± 0,0036 bits por carácter a favor de SentencePiece); la ventaja no es uniforme entre dominios.
- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling, visión o agentes. No debe confundirse con un modelo generativo.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que las reglas morfológicas y los datos de evaluación incluidos cumplen sus requisitos de atribución.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y poca validación externa.
- No hay información publicada sobre sesgos, tasas de alucinación (no aplica a un tokenizador) ni latencia en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Psalms23Wave/ablt-luganda
- Página de investigación de ABLT 2.1: https://www.alkebulanlab.com/research/ablt-2-1/
- Alkebulan Lab en Hugging Face: https://huggingface.co/alkebulanlab
- Biblioteca de investigación de Alkebulan Lab: https://www.alkebulanlab.com/research/
- Estudio sobre segmentación y LugaFlow: https://www.alkebulanlab.com/research/ablt-lugaflow/
- Código y guía completa: https://github.com/Psalms23Wave/AlkebulanAI
- Paquete en PyPI: https://pypi.org/project/ablt/
- Sitio de Alkebulan Lab: https://www.alkebulanlab.com/
- Sitio de Psalms23Wave LLC: https://www.psalms23wave.com/
- Autor: https://www.sekanjakomathew.com
- Modelo relacionado LugaFlow 0.1: https://huggingface.co/Psalms23Wave/alkebulan-luganda-small-v0.1
- Modelo relacionado LugaFlow 0.2: https://huggingface.co/Psalms23Wave/alkebulan-katonyeze
