# umiyosh/zenz-v3.2-small-coreml

## Resumen

zenz-v3.2-small-coreml es una conversión a Core ML del modelo zenz-v3.2-small de Miwa-Keita, un GPT-2 de pequeno tamano especializado en conversión kana-kanji (transliteración de lecturas en katakana a texto japonés con la ortografía kanji correcta). El autor de la conversión es umiyosh, que la realizó para Kotobae, una aplicación de corrección de textos para macOS. Los pesos son los originales: no se ha reentrenado el modelo, solo se ha reescrito su cómputo para el runtime de Apple y se ha cuantizado a 8 bits.

El modelo resuelve un problema muy concreto del procesamiento del japonés: dado un texto con lecturas fonéticas, producir la secuencia de kanji y kana correcta. Se distribuye como un paquete `.mlpackage` de 91 MB con pesos en cuantización lineal simétrica de 8 bits, tokenizador BPE de 6.000 tokens y 5.764 merges, y una longitud de entrada fija de 128 o 256 tokens. La relevancia actual está en la inferencia totalmente local en dispositivos Apple: al ejecutarse sobre Core ML, no requiere GPU dedicada ni conexión de red, lo que lo hace adecuado para aplicaciones de escritorio con requisitos de privacidad.

La ficha del modelo base no especifica su modelo de partida, pero las fichas de versiones anteriores de la serie (zenz-v1, zenz-v2.5-small) indican que están afinadas a partir de ku-nlp/gpt2-small-japanese-char, también bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (decoder-only), reescrito para Core ML como ML Program |
| Parametros totales | no disponible (el modelo base es gpt2-small-japanese-char; el paquete Core ML ocupa 91 MB con pesos a 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 o 256 tokens, fija segun la variante compilada (padding obligatorio en entradas mas cortas) |
| Tipos de cuantizacion | 8 bits lineal simetrica (coremltools, ajustes por defecto); pesos almacenados a media precision antes de cuantizar |
| Idiomas soportados | japonés (ja) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.mlpackage` (ML Program, requiere macOS 15 o superior); tokenizador en `vocab.json` |
| Vocabulario | 6.000 tokens, 5.764 merges (BPE byte-level) |
| Entradas | `ids` (1,n) int32; `pos` (1,n) int32; `mask` (1,n,n) float16 |
| Salida | `logits` (1,n,6000) float16 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un GPT-2 decoder-only de tamano small, derivado de ku-nlp/gpt2-small-japanese-char segun la estela de versiones anteriores de la serie. La conversión no implica entrenamiento: los pesos del GGUF original (`ggml-model-Q5_K_M.gguf`, revision `ef3e66e3665fe6a19598e6578e9b88a994b647fd`, SHA-256 `29c223d4c23327b80fd13ebb5ab2555057a46317997d5da391584ffbef0db673`) se devuelven a coma flotante, se reescribe el cómputo de GPT-2 para Core ML, se almacenan a media precision y finalmente se cuantizan a 8 bits con la cuantización lineal simétrica por defecto de coremltools 9.0.

La innovación técnica de esta conversión no está en el entrenamiento sino en la interfaz de inferencia: la posición de cada token (`pos`) y la máscara de atención (`mask`) son entradas explícitas del modelo, de modo que una sola pasada puede evaluar varias continuaciones de un mismo texto en paralelo. Con `pos` = 0..n-1 y máscara -10000 por encima de la diagonal, el modelo equivale a un GPT-2 estándar. El prompt replica el del modelo original (versión 3): carácter U+EE02 + texto previo, U+EE07 + texto posterior, U+EE00 + lectura en katakana, U+EE01, tras lo cual el modelo genera la conversión; los espacios se codifican como U+3000 y los saltos de línea se eliminan. La salida termina en `</s>` (id 3). No se añade token de inicio.

## Capacidades

- Conversión kana-kanji: genera la secuencia de kanji y kana correcta a partir de una lectura en katakana y el contexto circundante.
- Detección de conversiones erróneas: el modelo puntúa alternativas de conversión para una lectura dada, lo que permite comparar candidatos y señalar homófonos mal convertidos.
- Generación de candidatos en lote: gracias a las entradas `pos` y `mask`, una sola pasada evalúa varias continuaciones simultáneamente.
- Procesamiento de contexto local: usa el texto previo y posterior a la palabra sospechosa para desambiguar.
- Inferencia en dispositivo: ejecución sobre Core ML en macOS, sin necesidad de servidor ni GPU dedicada.
- No soporta tool calling, function calling, razonamiento multi-paso general, visión, audio ni modo de pensamiento; el alcance es estrictamente la conversión kana-kanji y la puntuación de alternativas.
- Capacidad multilingüe: únicamente japonés.

## Casos de uso

- Corrección ortográfica en aplicaciones de escritorio macOS: el modelo genera las alternativas que un corrector compara y puntúa para detectar homófonos mal convertidos, como hace Kotobae con su comprobación en dispositivo.
- Procesamiento de texto japonés en local con privacidad: al ejecutarse vía Core ML, el texto del usuario no sale del equipo, lo que encaja en herramientas de edición y ofimática con requisitos de confidencialidad.
- Pretratamiento de corpus japoneses: normalización de lecturas fonéticas a kanji antes de indexar o analizar documentos, con un modelo de 91 MB que cabe en cualquier Mac reciente.
- Integración en editores de texto y entradas IME: generación de candidatos de conversión para un motor de entrada japonés que necesite puntuar alternativas con un modelo neuronal pequeño.
- Filtrado de errores en pipelines de subtitulado o transcripción: dado un texto transcrito con lecturas en katakana, producir la forma kanji esperada y marcar discrepancias.
- Evaluación comparativa de cuantizaciones: el modelo sirve como banco de pruebas para medir la degradación de la cuantización a 8 bits frente a media precisión en una tarea lingüística concreta (ver sección de rendimiento).
- Herramientas de control de calidad editorial: verificación de conversiones homófonas en textos japoneses antes de publicación, usando la puntuación de alternativas para priorizar revisiones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye únicamente métricas de fidelidad de la conversión frente al modelo original:

| Comparacion | Conjunto de evaluacion | Resultado |
|---|---|---|
| Media precision vs. GGUF original (llama.cpp) | 40 frases de evaluacion | 548 de 549 alternativas identicas |
| 8 bits vs. media precision (procedimiento de Kotobae) | 6.422 textos (350.000 caracteres) | 27.233 alternativas identicas; 903 solo a media precision; 790 solo a 8 bits |
| Diferencia de log-probabilidad (8 bits vs. media precision) | mismos textos | 0,07 de media |
| Deteccion de malas conversiones homofonas (JWTD v2) | 1.782 casos | 1.435 a 8 bits frente a 1.434 a media precision |
| Marcas en texto correcto | conjunto de evaluacion | 203 a 8 bits frente a 202 a media precision |

La conversión a 8 bits no se ha evaluado para conversión kana-kanji simple; el autor recomienda usar el GGUF original cuando importe la salida exacta del modelo original.

## Requisitos de hardware

- VRAM: no aplica en el sentido convencional; el modelo se ejecuta sobre Core ML con pesos de 91 MB, lo que supone una huella de memoria muy reducida en el dispositivo.
- Plataforma: macOS 15 o superior (ML Program). No hay soporte documentado para iOS, Linux ni Windows en la información disponible.
- GPU: no requiere GPU dedicada; Core ML puede asignar el cómputo a la CPU, la GPU integrada o el Neural Engine de Apple según la configuración del runtime.
- Cabe en cualquier Mac compatible con macOS 15, incluidos equipos con GPU integrada; no se especifican requisitos mínimos de memoria unificada.
- Opciones de despliegue: Core ML (coremltools 9.0 para la conversión); el modelo original está disponible en formato GGUF para llama.cpp.
- Latencia y throughput: no disponibles. La arquitectura de entradas `pos`/`mask` permite evaluar varias continuaciones en una sola pasada, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zenz-v3.2-small-coreml (este) | no disponible (GPT-2 small) | 128 o 256 tokens fijos | Core ML, 8 bits | CC BY-SA 4.0 | Conversion local en macOS; fidelidad medida frente al GGUF original |
| Miwa-Keita/zenz-v3.2-small-gguf | no disponible (GPT-2 small) | no disponible | GGUF (Q5_K_M) | CC BY-SA 4.0 | Modelo original; recomendado cuando importa la salida exacta |
| Miwa-Keita/zenz-v2.5-small | no disponible (GPT-2 small) | no disponible | no disponible | CC BY-SA 4.0 | Version anterior de la serie, afinada desde ku-nlp/gpt2-small-japanese-char |
| Miwa-Keita/zenz-v1 | no disponible (GPT-2 small) | no disponible | no disponible | CC BY-SA 4.0 | Primera version de la serie |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: el modelo solo realiza conversión kana-kanji y puntuación de alternativas; no es un modelo de propósito general.
- Idioma único: únicamente japonés; no hay soporte multilingüe.
- Contexto fijo y corto: la entrada se limita a 128 o 256 tokens con padding obligatorio; textos más largos deben fragmentarse.
- Cuantización a 8 bits: el autor advierte que no se ha evaluado para conversión kana-kanji simple y que puede diferir del modelo original; para resultados exactos debe usarse el GGUF original.
- Dependencia de plataforma: requiere macOS 15 o superior; no hay versión para otras plataformas en la información disponible.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar la integración en productos propietarios.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo puede producir conversiones plausibles pero incorrectas; la model card recomienda su uso dentro de un procedimiento de puntuación con otros modelos, no como salida única.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Sin benchmarks estándar: no hay datos de MMLU, HumanEval ni similares, por lo que la comparación con otros modelos se limita a métricas de fidelidad de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umiyosh/zenz-v3.2-small-coreml
- Modelo base (GGUF): https://huggingface.co/Miwa-Keita/zenz-v3.2-small-gguf
- zenz-v1: https://huggingface.co/Miwa-Keita/zenz-v1
- zenz-v2.5-small: https://huggingface.co/Miwa-Keita/zenz-v2.5-small
- Modelo de partida de la serie: https://huggingface.co/ku-nlp/gpt2-small-japanese-char
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
