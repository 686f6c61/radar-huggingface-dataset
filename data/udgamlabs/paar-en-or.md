# udgamlabs/Paar-en-or

## Resumen

Paar English → Odia es un modelo de traducción automática neuronal especializado en la dirección inglés → odia (oriya), desarrollado por Udgam Labs. Con solo 17,3 millones de parámetros, es un modelo compacto destilado de IndicTrans2 dist-200M: aprendió a partir de frases en inglés que IndicTrans2 había traducido previamente, lo que permite obtener una calidad razonable con una huella de memoria mínima. Su relevancia radica en que puede ejecutarse completamente offline en CPU convencional e incluso dentro de un navegador web mediante transformers.js, algo que ningún modelo de traducción inglés-odia incluido en Firefox ofrece.

El modelo emplea la arquitectura Marian (transformer encoder-decoder), la misma familia que usan los modelos de traducción de Helsinki-NLP, y se distribuye en tres formatos: pesos originales en safetensors para Transformers, una build CTranslate2 int8 optimizada para CPU y una build ONNX int8 para transformers.js. El archivo int8 ocupa 17,7 MB (19,7 MB con vocabulario) y la versión para navegador suma 28,8 MB de descarga única.

Forma parte de una familia de doce modelos inglés → lengua índica (hindi, bengalí, maratí, telugu, tamil, gujarati, urdu, kannada, malayalam, punyabí, odia y asamés), todos con licencia Apache 2.0, lo que facilita su integración comercial y su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 17.170.688 (17,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 127 piezas de SentencePiece por entrada (truncado) |
| Tipos de cuantizacion | int8 (CTranslate2 y ONNX); pesos fp32 originales |
| Idiomas soportados | inglés (en) → odia (or) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), CTranslate2 int8, ONNX int8 (transformers.js) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, con tokenización SentencePiece. Cuenta con 17,3 millones de parámetros, un tamaño muy reducido en comparación con los modelos multilingües de traducción habituales. El entrenamiento se realizó mediante destilación: el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M había traducido al odia, lo que le permite aproximar el comportamiento del modelo profesor con una fracción de su tamaño. El conjunto de datos de referencia declarado es ai4bharat/IndicCorpV2.

La decodificación evaluada fue greedy (`num_beams=1`); el beam search no se probó según la model card. La build CTranslate2 int8 se sitúa a 0,01 chrF++ de los pesos fp32 en FLORES+ y el 76 % de sus traducciones son idénticas palabra por palabra. La build ONNX int8 queda a 0,02 chrF++ de los pesos fp32 en ambos conjuntos de test. El modelo procesa una frase por entrada: los párrafos deben dividirse en frases antes de la inferencia y las entradas se truncan a 127 piezas.

## Capacidades

- Traducción de texto inglés → odia, una frase por inferencia.
- Ejecución offline en CPU, sin dependencia de servicios en la nube.
- Inferencia en navegador mediante transformers.js (build ONNX int8).
- Despliegue ligero con CTranslate2 int8 para alto rendimiento en CPU.
- Preservación de números: 94,9 % en FLORES+ y 92,8 % en IN22-Conv (frases cuyos números sobreviven íntegros).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad monolingüe de destino (solo odia); no es un modelo multilingüe general.

## Casos de uso

- Traducción de documentación técnica al odia: el modelo puede traducir guías y manuales frase a frase dentro de un pipeline de preprocesado, con la ventaja de ejecutarse en CPU y sin coste por token.
- Localización de interfaces y textos de producto: integrado en un proceso de build que traduzca cadenas de UI al odia, aprovechando su huella de 19,7 MB y su velocidad de unos 31 ms por frase.
- Traducción en el navegador sin servidor: mediante transformers.js, una aplicación web puede ofrecer traducción inglés-odia completamente offline, con una descarga única de 28,8 MB.
- Atención al cliente en odia: traducción de mensajes de usuarios angloparlantes a odia en sistemas de soporte con recursos limitados, ejecutándose en el mismo servidor de CPU que el resto del servicio.
- Procesamiento por lotes de corpus: con CTranslate2 int8 y decodificación greedy, el modelo alcanza unas 214 frases por segundo en modo batch, adecuado para traducir grandes volúmenes de texto en servidores sin GPU.
- Aplicaciones de campo con conectividad intermitente: herramientas de traducción para dispositivos de gama baja o entornos sin red, donde un modelo de 17,7 MB cabe en memoria y funciona en un solo hilo de CPU.
- Filtrado y pre-traducción en flujos de revisión humana: generar borradores automáticos de traducción al odia que un revisor nativo corrija después, reduciendo el esfuerzo manual en la parte más mecánica.

## Benchmarks y rendimiento

chrF++ (mayor es mejor), NFC en ambos lados, mismo conjunto de frases para todos los sistemas. Paar con decodificación greedy; indicMT int8 con beam 5; modelo offline de Firefox con greedy. Las diferencias son pareadas con 1.000 remuestreos bootstrap e intervalo de confianza del 95 %. Medición entre el 3 y el 16 de noviembre de 2026. Las puntuaciones de Paar corresponden a los pesos fp32; la build int8 queda a 0,07 chrF++ de ellos.

| Conjunto de test (frases) | Paar (17,3 M) | indicMT (153,8 M) | IndicTrans2 dist-200M (211,8 M) |
|---|---:|---:|---:|
| FLORES+ devtest (1.012) | 46,40 | 50,24 (-3,85 [-4,35, -3,29]) | 47,63 |
| IN22-Conv (1.503) | 36,37 | 41,19 (-4,82 [-5,26, -4,30]) | 34,80 |

- IN22-Gen: 39,31.
- Preservación de números (FLORES+ / IN22-Conv): 94,9 % / 92,8 %.
- Tamaño: carpeta int8 de 19,7 MB; archivos ONNX int8 para navegador de 28,8 MB; indicMT int8 ocupa 169,2 MB.
- Velocidad (Mac mini, FLORES+ devtest): unos 31 ms por frase en un hilo de CPU (CTranslate2 int8, mediana); unas 214 frases por segundo en modo batch.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En fp32 ocupa aproximadamente 69 MB de pesos (17,3 M × 4 bytes); en int8, unos 17,7 MB.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no es su objetivo.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; funciona en un solo núcleo de CPU.
- Opciones de despliegue: Transformers (PyTorch), CTranslate2 int8, ONNX Runtime / transformers.js (navegador y Node), y cualquier runtime compatible con Marian.
- Latencia y throughput: ~31 ms por frase en un hilo de CPU (Mac mini, mediana); ~214 frases/s en modo batch con CTranslate2 int8.
- Memoria: la build para navegador requiere una descarga única de 28,8 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES+ (chrF++) | IN22-Conv (chrF++) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Paar English → Odia | 17,3 M | 127 piezas | 46,40 | 36,37 | Apache 2.0 | Hugging Face, CTranslate2, ONNX |
| indicMT | 153,8 M | no disponible | 50,24 | 41,19 | no disponible | Hugging Face |
| IndicTrans2 dist-200M | 211,8 M | no disponible | 47,63 | 34,80 | no disponible | Hugging Face |

Paar es entre 8 y 12 veces más pequeño que sus alternativas y, pese a ello, supera a IndicTrans2 dist-200M en IN22-Conv (36,37 frente a 34,80) y queda por debajo en FLORES+ (46,40 frente a 47,63). Frente a indicMT, que es 8,6 veces mayor en descarga, pierde 3,85 puntos en FLORES+ y 4,82 en IN22-Conv, pero con una huella de 19,7 MB frente a 169,2 MB.

## Limitaciones y advertencias

- Calidad inferior a indicMT en ambos conjuntos de evaluación (hasta 4,82 chrF++ por debajo en IN22-Conv).
- Solo traduce una frase por entrada; los párrafos deben dividirse previamente y las entradas se truncan a 127 piezas, lo que puede cortar frases largas.
- Solo se evaluó decodificación greedy; el comportamiento con beam search no está documentado.
- Los ejemplos de la model card son salidas sin editar, con errores incluidos, y ningún hablante nativo las ha revisado.
- Riesgo de alucinación y de traducciones inexactas en terminología especializada, nombres propios o estructuras sintácticas complejas.
- Modelo monolingüe de destino: no cubre otras lenguas índicas ni traducción inversa odia → inglés.
- No dispone de tool calling, agentes ni capacidades multimodales.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre la calidad en dominios específicos.
- La preservación de números ronda el 93-95 %, por lo que puede haber pérdida de cifras en textos con datos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-or
- Demo en el navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning: https://github.com/udgamlabs/paar
- Página del producto: https://udgamlabs.com/models/paar
- Dataset de referencia: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper citado en los tags (arXiv 2305.16307): https://arxiv.org/abs/2305.16307
