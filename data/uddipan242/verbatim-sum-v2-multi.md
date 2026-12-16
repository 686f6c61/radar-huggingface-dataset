# Uddipan242/verbatim-sum-v2-multi

## Resumen

Verbatim-Sum v2 Multi es un modelo de resumen extractivo multilingue disenado para ejecutarse en dispositivos (moviles, WebGPU/WASM en navegador y servidores CPU de bajo coste). Lo desarrolla el autor independiente Uddipan242 y se construye sobre el encoder `jhu-clsp/mmBERT-small`, con un vocabulario de 256.000 tokens que cubre mas de 1.800 idiomas en modo zero-shot. Su propuesta principal es un resumen con "cero alucinacion": al ser extractivo, todas las frases del resumen provienen literalmente del texto fuente.

La version v2 amplia la anterior `verbatim-sum-24m` con 18 idiomas supervisados mas Hinglish, contexto nativo de 1.024+ tokens en una sola pasada con puntuacion entre ventanas anclada al lead, una cabeza dual de saliencia y legibilidad destilada de `deepseek-flash`, busqueda por haces desacoplada y resumen de clusters RSS multi-documento. Se distribuye en dos exportaciones ONNX cuantizadas (4-bit de 42,73 MB e INT8 de 52,94 MB) pensadas para telefonos y CPU de escritorio.

Es relevante ahora porque cubre un nicho concreto: resumen de feeds RSS y articulos en el propio dispositivo, sin llamadas a API ni coste por token, con latencia de decenas de milisegundos en CPU y sin riesgo de fabricar contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base `jhu-clsp/mmBERT-small`) con cabeza dual de saliencia y legibilidad |
| Parametros totales | no disponible (repo de 0,3 GB; el predecesor se denomina `verbatim-sum-24m`, pero no se confirma el conteo exacto de esta version) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024+ tokens en una pasada, con puntuacion entre ventanas para articulos largos |
| Tipos de cuantizacion | 4-bit (`MatMulNBits` + embeddings factorizados SVD con INT8 por fila) e INT8 |
| Idiomas soportados | 18 supervisados + Hinglish (ar, bn, de, en, es, fr, gu, hi, id, ja, ko, mr, pt, ru, ta, te, tr, ur, zh); zero-shot en 1.800+ idiomas via vocabulario mmBERT |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`verbatim-sum-v2-multi-q4.onnx`, `verbatim-sum-v2-multi-int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingue `jhu-clsp/mmBERT-small` y anade dos cabezas de puntuacion: una de saliencia (que frases son informativamente relevantes) y otra de legibilidad (que frases son faciles de leer), lo que permite estilos de salida "easy", "bullets" y "concise". El resumen se genera mediante busqueda por haces desacoplada, de modo que la expansion parcial no penaliza prematuramente el conteo de palabras incompleto. Para articulos que exceden la ventana, aplica una puntuacion entre ventanas anclada al lead para evitar la ceguera en los limites de ventana.

El entrenamiento uso 46.371 documentos, incluidos 1.722 documentos destilados del profesor `deepseek-flash` y negativos duros de boilerplate web (menus, cookies, avisos legales). La destilacion combina oraculos ROUGE multilingues conjuntos con perdidas ListNet y de ranking por margenes por pares. El resultado declarado es una tasa de rechazo de boilerplate del 100,0% y una tasa de alucinacion del 0,0%, consecuencia directa de que la salida es 100% extractiva y anclada al texto fuente. Tambien soporta resumen multi-documento (`summarize_multi`) de clusters RSS mediante embeddings semanticos normalizados en L2.

## Capacidades

- Resumen extractivo multilingue con garantia de verbatim: cada frase proviene del texto original.
- Estilos de salida configurables: parrafo "easy", lista de vinetas "bullets" y "concise" para feeds.
- Control de longitud objetivo (`target_words`).
- Resumen de clusters multi-documento / multi-fuente (`summarize_multi`) para agregadores RSS.
- Supresion de boilerplate web (100,0% de rechazo declarado).
- Contexto nativo de 1.024+ tokens con manejo de articulos largos por ventanas.
- Inferencia en dispositivo: ONNX Runtime en CPU, WebGPU y WASM.
- Cobertura multilingue: 18 idiomas supervisados + Hinglish, con capacidad zero-shot en 1.800+ idiomas.
- No dispone de tool calling, modo de razonamiento, vision ni audio: es un modelo puramente extractivo de resumen.

## Casos de uso

- Lector RSS movil: integrar el modelo en una app Android/iOS para resumir cada articulo del feed en el dispositivo con la variante 4-bit (42,73 MB, 35,29 ms p50 en CPU), sin enviar contenido a la nube ni coste por token.
- Extension de navegador con WebGPU/WASM: resumir articulos abiertos en Chromium/WebView usando la exportacion 4-bit, combinada con `web2rss-ondevice-multi` para un pipeline 100% local de pagina web a resumen.
- Agregador de noticias con clusters: usar `summarize_multi` para fusionar varias fuentes sobre el mismo evento en un unico resumen, aprovechando los embeddings L2-normalizados.
- Servidor VPS de bajo coste: desplegar la variante INT8 (52,94 MB, 30,22 ms p50) en CPU sin GPU para resumir feeds de forma masiva y economica.
- Moderacion y extraccion de contenido en idiomas de India: el soporte supervisado de hi, bn, ta, te, mr, ur, gu y Hinglish permite resumir contenido regional con ROUGE-1 de 51,22 en hindi y 53,96 en tamil.
- Generacion de boletines automaticos: producir resumenes "bullets" de varios articulos para newsletters, con la ventaja de cero alucinacion al ser extractivo.
- Accesibilidad: generar versiones "easy" de articulos complejos para lectores con dificultades, usando la cabeza de legibilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test multilingue no visto (20 idiomas, ROUGE-1 y ROUGE-2 frente a la linea base "Lead", que toma las primeras frases):

| Metrica | Verbatim-Sum v2 | Lead baseline | Diferencia |
|---|---:|---:|---:|
| ROUGE-1 global | 29,20 | 32,02 | -2,83 |
| ROUGE-2 global | 9,97 | no disponible | no disponible |
| Rechazo de boilerplate | 100,0% | no disponible | no disponible |
| Tasa de alucinacion | 0,0% | no disponible | no disponible |

Desglose por idioma (seleccion):

| Idioma | Docs test | Lead R1 | Verbatim-Sum v2 R1 | Diferencia R1 | R2 |
|---|---:|---:|---:|---:|---:|
| en | 663 | 32,03 | 26,06 | -5,97 | 10,97 |
| hi | 116 | 51,02 | 51,22 | +0,20 | 16,57 |
| bn | 69 | 51,69 | 51,89 | +0,20 | 17,62 |
| ta | 59 | 54,01 | 53,96 | -0,05 | 19,32 |
| te | 49 | 54,68 | 52,67 | -2,01 | 17,41 |
| gu | 50 | 45,46 | 46,03 | +0,57 | 13,78 |
| mr | 50 | 51,35 | 45,97 | -5,38 | 11,87 |
| es | 100 | 21,14 | 20,64 | -0,51 | 2,63 |
| pt | 80 | 18,56 | 20,70 | +2,14 | 3,04 |
| de | 79 | 31,81 | 23,50 | -8,31 | 12,63 |
| fr | 80 | 25,87 | 22,86 | -3,01 | 5,84 |
| ja | 79 | 37,94 | 35,42 | -2,52 | 14,79 |
| zh | 79 | 29,37 | 28,87 | -0,49 | 13,24 |
| ar | 80 | 14,46 | 13,89 | -0,57 | 2,48 |
| ru | 80 | 14,20 | 13,93 | -0,27 | 2,18 |
| tr | 60 | 14,16 | 15,42 | +1,26 | 3,98 |
| ko | 60 | 33,01 | 32,40 | -0,61 | 10,65 |
| id | 80 | 22,55 | 20,05 | -2,50 | 4,94 |
| hinglish | 80 | 25,04 | 23,47 | -1,57 | 4,67 |
| ur | 4 | 23,89 | 20,23 | -3,66 | 4,60 |

Nota: en ROUGE-1 global el modelo queda por debajo de la linea base Lead, aunque supera a Lead en hi, bn, gu, pt y tr, y garantiza cero alucinacion y rechazo total de boilerplate.

## Requisitos de hardware

- VRAM/tamano en disco: 42,73 MB (variante 4-bit) y 52,94 MB (variante INT8); el repo completo ocupa 0,3 GB.
- CPU: latencia p50 declarada de 35,29 ms (4-bit) y 30,22 ms (INT8) por inferencia en CPU.
- GPU: no requiere GPU; puede ejecutarse en WebGPU en navegador.
- Consumer GPU: no aplica, el modelo cabe en cualquier dispositivo con CPU moderna o GPU integrada.
- Opciones de despliegue: ONNX Runtime (CPU, WebGPU, WASM); runtime Python incluido en `runtime/python/extractive_summarizer_v2.py` con la clase `VerbatimSumV2`.
- Movil: disenado explicitamente para telefonos y apps RSS on-device.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Verbatim-Sum v2 Multi | Extractivo, ONNX | no disponible (base mmBERT-small) | 1.024+ | Apache 2.0 | On-device, cero alucinacion, 18 idiomas |
| Verbatim-Sum 24m (v1) | Extractivo | ~24M | no disponible | no disponible | Predecesor, menos idiomas |
| Modelos generativos tipo Qwen/Gemma de 1-3B | Abstractivo | 1-3B | 8K+ | variable | Mayor ROUGE potencial, pero con riesgo de alucinacion y mayor coste |
| Lead baseline (extractivo trivial) | Extractivo | 0 | ilimitado | no aplica | ROUGE-1 global 32,02, pero sin seleccion de saliencia ni supresion de boilerplate |

No se dispone de comparativas directas con otros modelos extractivos on-device en la informacion proporcionada.

## Limitaciones y advertencias

- ROUGE-1 global (29,20) inferior a la linea base trivial Lead (32,02); en ingles la diferencia es -5,97 y en aleman -8,31. La calidad del resumen extractivo puede ser inferior a tomar las primeras frases en esos idiomas.
- Al ser extractivo, no puede parafrasear ni comprimir frases largas; la longitud del resumen depende de la longitud de las frases seleccionadas.
- El conjunto de test de urdu tiene solo 4 documentos, por lo que su metrica no es fiable.
- Aunque declara 1.800+ idiomas zero-shot, el rendimiento fuera de los 18 idiomas supervisados no esta medido.
- Tasa de alucinacion 0,0% garantizada por diseno extractivo, pero puede seleccionar frases irrelevantes o mal ordenadas si la saliencia falla.
- Licencia Apache 2.0: uso comercial permitido con atribucion.
- Modelo con 0 descargas y 0 likes en Hugging Face: no hay validacion comunitaria ni mantenimiento garantizado.
- Su uso como resumidor abstractivo o para tareas generativas no es adecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Uddipan242/verbatim-sum-v2-multi
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo complementario para pipeline RSS: https://huggingface.co/Uddipan242/web2rss-ondevice-multi
- Predecesor: https://huggingface.co/Uddipan242/verbatim-sum-24m
