# olaverse/YellowMIST-Encoder-15M-ESA

## Resumen

YellowMIST-Encoder-15M-ESA es un encoder de caracteres de tamano muy reducido (15,0 millones de parametros) desarrollado por olaverse para tareas de texto en dispositivo ("on-device") sobre lenguas de Africa central, oriental y meridional escritas en alfabeto latino. Cubre 44 idiomas, entre ellos el suajili, zulu, xhosa, somali, afrikaans, kinyarwanda, kirundi, luganda y una larga cola de lenguas de bajos recursos. No es un modelo generativo: es un encoder bidireccional tipo BERT pensado para ser afinado en tareas de etiquetado y correccion de texto.

El modelo resuelve un problema concreto: la mayoria de las lenguas africanas no disponen de herramientas ligeras de normalizacion (puntuacion, mayusculas, restauracion de tonos y diacriticos, segmentacion de palabras, deteccion de cambio de codigo). Al operar a nivel de caracter (puntos de codigo NFC) prescinde de tokenizador, lo que le permite manejar cualquier ortografia o marca tonal de su script sin vocabulario fijo.

La arquitectura es un hibrido Dew `dew-1-enc-hybrid`: 6 capas con 4 capas bidireccionales Gated DeltaNet y 2 capas de atencion, tamano oculto 320 y contexto de entrenamiento de 512 caracteres. Su interes actual es la eficiencia: 60 MB en fp32 y unos 15 MB en int8, lo que lo hace desplegable en movil o en entornos con recursos muy limitados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-enc-hybrid`: 6 capas (4 bidireccionales Gated DeltaNet + 2 de atencion), FFN SwiGLU denso, tamano oculto 320 |
| Parametros totales | 15.018.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento; funciona con textos mas largos |
| Tipos de cuantizacion | int8 previsto (unos 15 MB); el archivo cuantizado aun no esta exportado; fp32 disponible (60 MB) |
| Idiomas soportados | 44 lenguas de Africa central, oriental y meridional en script latino (afr, swh, zul, xho, som, kin, nya, sna, sot, lug, run, lin, tso, nde, mfe, tsn, ven, nso, rcf, ssw, nbl, luo, kik, etc.) mas ingles (eng) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue el preset denso pequeno de Dew (`dew-1-enc-hybrid`): seis capas, de las cuales cuatro son capas Gated DeltaNet bidireccionales (memoria de tamano fijo leida en sentido directo e inverso) y dos son capas de atencion, cada una con un bloque feed-forward SwiGLU denso y tamano oculto de 320. La capa Gated DeltaNet proviene del trabajo de Yang, Kautz y Hatamizadeh sobre Gated Delta Networks (2024), y el entrenamiento usa los kernels de flash-linear-attention en GPU. El primer token de cada texto es una etiqueta de idioma con el formato `<|lang:xxx_Xxxx|>`. El autor justifica el diseno con un piloto de 3 semillas sobre datos de Africa occidental en el que esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas, por encima de la variabilidad entre semillas.

El objetivo de entrenamiento es enmascaramiento de caracteres: se ocultan tramos de 3 caracteres en el 15 % de las posiciones y el modelo los rellena. Los datos proceden de texto web y de chat del corpus YellowMIST, filtrado por licencia, con 4.760 millones de caracteres unicos en este grupo. Se entreno sobre 8.000 millones de caracteres (122.070 pasos de 128 x 512). Las lenguas pequenas se repiten como maximo 4 veces y el ingles esta limitado a un cuarto del texto de entrenamiento. No se menciona RLHF ni DPO; es un modelo base para afinado supervisado.

## Capacidades

- Relleno de caracteres enmascarados (tarea `fill-mask`) a nivel de caracter, sin tokenizador.
- Deteccion de cambio de codigo ("code-switching") entre lenguas del grupo.
- Segmentacion de palabras (determinacion de fronteras de palabra).
- Autocorreccion ortografica.
- Restauracion de marcas tonales y diacriticos (en las lenguas que los usan).
- Restauracion de puntuacion.
- Restauracion de mayusculas.
- Reconocimiento de entidades nombradas (NER) de alcance limitado.
- Etiquetado de idioma por palabra.
- Procesamiento bidireccional del texto, como BERT.
- No genera texto: solo etiqueta o corrige texto existente.
- No soporta tool calling ni razonamiento multi-paso; no es un modelo conversacional.

## Casos de uso

- Normalizacion de texto en aplicaciones moviles: el modelo cabe en unos 15 MB en int8 y puede ejecutarse en el propio dispositivo para restaurar mayusculas y puntuacion en mensajes de chat antes de mostrarlos o indexarlos.
- Restauracion de diacriticos y tonos: para lenguas como el venda, el ndebele del sur o el sesotho del norte, donde los probes de restauracion de marcas alcanzan entre el 92,8 % y el 98,7 % de palabras correctas, el modelo puede usarse para reinsertar marcas tonales en texto escrito sin ellas.
- Segmentacion de palabras en lenguas con ortografia aglutinante: util como paso previo a la indexacion o a la busqueda en corpus de suajili, zulu o xhosa, donde las fronteras de palabra no siempre estan claras.
- Deteccion de cambio de codigo en redes sociales: el encoder puede afinarse para marcar fragmentos en distintas lenguas dentro de un mismo mensaje, algo frecuente en comunidades multilingues de Africa oriental y meridional.
- Preprocesado para pipelines de NLP de bajos recursos: sirve como encoder base ligero que alimenta tareas posteriores (clasificacion, NER) cuando no hay presupuesto para modelos grandes.
- Correccion ortografica en teclados y correctores: al leer caracteres y no subpalabras, tolera erratas y variantes ortograficas, lo que lo hace adecuado para autocorreccion en dispositivos con recursos limitados.
- Etiquetado de idioma por palabra en corpus multilingues: permite anotar que lengua corresponde a cada palabra en documentos mezclados, con la etiqueta de idioma como primer token de control.

## Benchmarks y rendimiento

Resultados sobre documentos reservados (nunca vistos en entrenamiento). La media de grupo es 72,2 % de caracteres enmascarados acertados; en los probes cortos de afinado, restauracion de marcas 95,5 % de palabras correctas (media de 3 lenguas), F1 de puntuacion 40,4 y F1 de mayusculas 63,9. La tabla siguiente recoge una seleccion de las lenguas con mas datos; el resto figuran en la model card.

| Lengua | Caracteres enmascarados % | Restauracion de marcas % | F1 puntuacion | F1 mayusculas | Caracteres unicos |
|---|---|---|---|---|---|
| eng_Latn | 82,2 | – | 45,4 | 81,6 | 1.160M |
| kin_Latn | 84,0 | – | 32,4 | 76,5 | 287M |
| som_Latn | 83,5 | – | 42,1 | 75,4 | 296M |
| swh_Latn | 80,9 | – | 39,4 | 66,1 | 341M |
| sna_Latn | 80,7 | – | 43,9 | 74,9 | 293M |
| plt_Latn | 80,5 | – | 25,5 | 70,6 | 279M |
| sot_Latn | 80,0 | – | 41,9 | 73,0 | 292M |
| nya_Latn | 79,3 | – | 35,2 | 73,8 | 295M |
| lug_Latn | 78,9 | – | 34,1 | 66,7 | 64M |
| xho_Latn | 78,8 | – | 42,2 | 68,1 | 297M |
| zul_Latn | 77,5 | – | 41,5 | 62,6 | 294M |
| afr_Latn | 73,6 | – | 43,5 | 78,4 | 378M |
| nso_Latn | 70,5 | 98,7 | 42,6 | 29,6 | 10M |
| ven_Latn | 71,4 | 94,9 | 56,6 | 46,3 | 3M |
| rcf_Latn | 46,2 | 92,8 | 22,9 | 42,7 | 2M |

El autor publica ademas un piloto de 3 semillas (datos de Africa occidental, entrenamiento mas corto, no comparable con la tabla anterior) en el que esta arquitectura supera a un encoder transformer del mismo tamano:

| Modelo (15M, mismos datos y pasos, 3 semillas) | Caracteres enmascarados | Restauracion de marcas | F1 puntuacion | F1 mayusculas |
|---|---|---|---|---|
| Dew `dew-1-enc-hybrid` | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32; unos 15-20 MB en int8 (cuando se exporte el archivo cuantizado).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es tan pequeno que no requiere A100 ni H100. Una RTX 4090, una RTX 3060 o incluso una GPU integrada son suficientes.
- Cabe holgadamente en GPU de consumo y en CPU; tambien en dispositivos moviles.
- Opciones de despliegue: transformers (libreria nativa), la libreria `yellowmist` (`pip install yellowmist`) para las tareas ya construidas, y exportacion a GGUF/ONNX para despliegue movil (no se documenta un export oficial en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros encoders de caracteres multilingues en la informacion proporcionada. El unico punto de comparacion documentado es el piloto interno frente a un encoder transformer del mismo tamano (ver seccion de benchmarks), donde la arquitectura Dew obtiene mejores resultados en las cuatro metricas. Frente a modelos como mBERT o XLM-R, la diferencia principal es el tamano (15M frente a cientos de millones de parametros) y la cobertura de lenguas africanas de bajos recursos, pero no hay datos de rendimiento comparables publicados.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo etiqueta o corrige texto existente.
- El contexto de entrenamiento es de 512 caracteres; textos mas largos se procesan, pero el rendimiento fuera de esa ventana no esta garantizado.
- Cobertura desigual: muchas lenguas tienen menos de 1 millon de caracteres y sus puntuaciones no son estables o no se publican (aparecen como "–").
- La restauracion de marcas solo se evalua en lenguas con diacriticos o tonos; en el resto no aplica.
- Riesgo de sesgo hacia las lenguas con mas datos (ingles, suajili, zulu, xhosa) en detrimento de la cola larga.
- Es un modelo base: requiere afinado para cada tarea concreta; los resultados de la model card corresponden a probes cortos, no a produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad en lenguas de muy bajos recursos.
- El archivo int8 aun no esta exportado; quien necesite el modelo cuantizado tendra que generarlo.
- No hay datos publicados de latencia ni de throughput en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-ESA
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Kernels flash-linear-attention: https://github.com/fla-org/flash-linear-attention
