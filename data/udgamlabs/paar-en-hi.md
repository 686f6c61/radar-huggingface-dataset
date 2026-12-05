# udgamlabs/Paar-en-hi

## Resumen

Paar English → Hindi es un modelo de traducción automática neuronal especializado en la dirección inglés → hindi (devanagari), desarrollado por Udgam Labs. Se trata de un modelo Marian compacto de 17,3 millones de parámetros (17,1 millones según los pesos en safetensors) que ocupa apenas 17,7 MB en cuantización int8, lo que lo hace apto para inferencia offline en CPU convencional e incluso en navegador mediante transformers.js. Forma parte de una familia de doce modelos de traducción del inglés a lenguas índicas.

El modelo se destiló a partir de IndicTrans2 dist-200M: aprendió a traducir a partir de frases en inglés que el modelo mayor había traducido previamente. El objetivo es ofrecer traducción de calidad razonable con un coste computacional mínimo, priorizando el despliegue en entornos con recursos limitados (dispositivos de borde, navegadores, aplicaciones sin conexión) frente a la máxima calidad posible.

Su relevancia radica en la combinación de tamaño reducido, licencia permisiva Apache 2.0 y múltiples formatos de despliegue (safetensors, CTranslate2 int8, ONNX para transformers.js), lo que facilita integrarlo en productos reales sin infraestructura GPU. No obstante, queda por detrás de alternativas mayores como indicMT o IndicTrans2 en métricas de calidad, y también de un modelo de tamaño similar como el de Firefox offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traducción) |
| Parametros totales | 17.170.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada truncada a 127 piezas SentencePiece; salida hasta 200 tokens nuevos |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | Inglés (en) → hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CTranslate2 (int8), ONNX (int8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder clásico para traducción automática, con tokenización SentencePiece. Cuenta con 17,3 millones de parámetros, un tamaño muy reducido en comparación con los modelos de traducción de referencia actuales. La decodificación evaluada por el autor es greedy (num_beams=1); la búsqueda por haz no se probó.

El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M (211,8 millones de parámetros) había traducido previamente al hindi. El conjunto de datos citado en la model card es ai4bharat/IndicCorpV2. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona una receta de ajuste fino disponible en GitHub.

## Capacidades

- Traducción de texto de inglés a hindi en escritura devanagari, una frase por entrada.
- Inferencia offline en CPU convencional: aproximadamente 36 ms por frase en un núcleo de un Mac mini.
- Ejecución en navegador mediante transformers.js con el build ONNX int8.
- Despliegue ligero con CTranslate2 int8 en CPU.
- Procesamiento por lotes (batch) mediante la API de Transformers y CTranslate2.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada estrictamente al par inglés → hindi.

## Casos de uso

- Traducción de interfaz de usuario en aplicaciones web: el build ONNX int8 (28,7 MB descargados una sola vez) permite traducir cadenas de la interfaz al hindi directamente en el navegador, sin enviar texto a un servidor y funcionando sin conexión.
- Traducción de correspondencia y correos electrónicos: con 36 ms por frase en CPU, puede procesar lotes de mensajes en un servidor modesto o en un portátil, traduciendo cada frase por separado tras dividir el párrafo.
- Aplicaciones móviles o de escritorio sin conexión: el tamaño de 17,7 MB en int8 permite empaquetar el modelo dentro de la aplicación y ofrecer traducción local sin dependencia de red.
- Preprocesado en pipelines de datos: traducción masiva de corpus en inglés al hindi en máquinas sin GPU, usando CTranslate2 int8 con procesamiento por lotes.
- Atención al cliente en mercados de habla hindi: traducción de respuestas o mensajes de soporte en tiempo real en infraestructura de bajo coste, aceptando la menor calidad frente a modelos mayores.
- Prototipado y demos educativas: el espacio de Hugging Face y la receta de ajuste fino en GitHub permiten experimentar con traducción neuronal sin recursos de GPU.
- Traducción de documentación técnica o contenido web en procesos batch nocturnos donde el throughput importa más que la latencia por frase.

## Benchmarks y rendimiento

Métricas chrF++ (mayor es mejor), medidas entre el 3 y el 16 de noviembre de 2026 con el mismo conjunto de frases para todos los sistemas. Las diferencias son pareadas con intervalos de confianza del 95 % (1.000 remuestreos bootstrap).

| Conjunto de prueba (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (17,1 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 55,49 | 56,92 (-1,43 [-1,89, -0,97]) | 58,60 | 58,13 (-2,64 [-3,07, -2,16]) |
| IN22-Conv (1.503) | 44,92 | 47,22 (-2,30 [-2,83, -1,81]) | 48,79 | 46,79 (-1,87 [-2,36, -1,37]) |

Notas del autor: el build CTranslate2 int8 queda a 0,02 chrF++ de los pesos fp32 en FLORES+ (el 80 % de las traducciones idénticas palabra por palabra); el build ONNX int8 está a 0,16 chrF++ de fp32 en ambos conjuntos. Las puntuaciones de Paar corresponden a los pesos fp32.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia en CPU. El modelo fp32 ocupa aproximadamente 70 MB en memoria; el build int8, unos 17,7 MB (19,6 MB con vocabulario).
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU moderna podría ejecutarlo, pero no aporta ventaja práctica.
- Cabe en cualquier GPU de consumo e incluso en dispositivos de gama baja; también en navegador.
- Opciones de despliegue: Transformers (PyTorch), CTranslate2 (int8, CPU), ONNX Runtime / transformers.js (navegador y Node), y el espacio de Hugging Face para pruebas.
- Latencia: aproximadamente 36 ms por frase en un núcleo de un Mac mini con el build int8. Throughput estimado de decenas de frases por segundo por núcleo, según esa latencia; no se publican cifras adicionales.
- En navegador, la descarga inicial del build int8 es de 28,7 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / uso | chrF++ FLORES+ | chrF++ IN22-Conv | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Paar English → Hindi | 17,3M | Frase a frase, 127 piezas de entrada | 55,49 | 44,92 | Apache 2.0 | Hugging Face, CTranslate2, ONNX |
| indicMT | 153,8M | Beam 5 según su model card | 56,92 | 47,22 | No disponible en la información | No disponible en la información |
| IndicTrans2 dist-200M | 211,8M | Modelo de referencia | 58,60 | 48,79 | No disponible en la información | No disponible en la información |
| Modelo offline de Firefox | 17,1 MB | Greedy, como lo ejecuta Firefox | 58,13 | 46,79 | No disponible en la información | Integrado en Firefox |

Paar es el más pequeño y ligero de los cuatro, pero también el de menor calidad en ambas métricas. Frente a indicMT, que es unas 8,6 veces mayor en descarga, pierde 1,43 chrF++ en FLORES+ y 2,30 en IN22-Conv. Frente al modelo de Firefox, de tamaño similar, pierde 2,64 y 1,87 respectivamente.

## Limitaciones y advertencias

- Calidad inferior a modelos mayores y a un modelo de tamaño similar (Firefox offline) en ambos conjuntos de evaluación.
- Solo traduce del inglés al hindi; no soporta la dirección inversa ni otros idiomas.
- Procesa una frase por entrada: es necesario dividir los párrafos en frases antes de traducir; las entradas se truncan a 127 piezas.
- La decodificación evaluada es greedy; la búsqueda por haz no se probó, por lo que no hay garantías de rendimiento con otras estrategias.
- Las traducciones de ejemplo de la model card son salidas sin editar, con errores incluidos, y ningún hablante nativo las ha revisado; se observan fallos de naturalidad (por ejemplo, traducciones literales de expresiones idiomáticas).
- Riesgo de alucinación y de traducciones literales en frases ambiguas o expresiones coloquiales; el conjunto IN22-Conv muestra un rendimiento notablemente inferior al de noticias (FLORES+).
- No se documentan sesgos específicos ni evaluación de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la calidad en dominios especializados (legal, médico, técnico).
- No soporta tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-hi
- Demo en el navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de ajuste fino: https://github.com/udgamlabs/paar
- Página del producto: https://udgamlabs.com/models/paar
- Dataset citado: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
- Modelos hermanos de la familia Paar: en-hi, en-bn, en-mr, en-te, en-ta, en-gu, en-ur, en-kn, en-ml, en-pa, en-or, en-as (en https://huggingface.co/udgamlabs)
