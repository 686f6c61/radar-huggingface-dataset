# udgamlabs/Paar-en-pa

## Resumen

Paar English → Punjabi es un modelo de traducción automática neuronal especializado en la dirección inglés → panyabí (Gurmukhi), desarrollado por Udgam Labs. Con 17,17 millones de parámetros, es un modelo Marian (transformer encoder-decoder) destilado a partir de IndicTrans2 dist-200M, entrenado sobre frases en inglés que el modelo profesor tradujo al panyabí. Su propuesta es la eficiencia extrema: el fichero int8 ocupa 17,7 MB (19,5 MB con vocabulario) y traduce a unos 37 ms por frase en un solo hilo de CPU, lo que permite inferencia totalmente offline en hardware modesto y en el navegador mediante transformers.js.

El modelo resuelve un nicho concreto: no existía un modelo inglés → panyabí en Firefox, y las alternativas de calidad (indicMT, IndicTrans2) requieren descargas de 169 MB o más. Paar sacrifica entre 2,5 y 3,3 puntos de chrF++ frente a indicMT a cambio de ser aproximadamente 8,7 veces más pequeño. Forma parte de una familia de doce modelos inglés → lengua índica (hindi, bengalí, maratí, telugu, tamil, guyaratí, urdu, canarés, malayalam, panyabí, odia y asamés) con el mismo diseño.

Es relevante para despliegues en el borde (edge), aplicaciones web sin backend y entornos con restricciones de memoria o conectividad, donde un modelo de traducción de decenas de megabytes encaja en el presupuesto de recursos de un navegador o de un dispositivo embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | 17.170.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 127 piezas de entrada (truncado en el tokenizador); salida hasta 200 tokens |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2), int8 ONNX (transformers.js) |
| Idiomas soportados | inglés (en) → panyabí (pa, Gurmukhi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CTranslate2 (ct2-int8), ONNX (onnx/) |

## Arquitectura y entrenamiento

El modelo es un MarianMT estándar, la arquitectura seq2seq de traducción automática de Hugging Face, con 17,3 millones de parámetros. Se entrenó mediante destilación: el modelo profesor IndicTrans2 dist-200M tradujo frases en inglés al panyabí y Paar aprendió de esas traducciones. El dataset de referencia citado es ai4bharat/IndicCorpV2, aunque la model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del corpus.

La innovación principal no está en la arquitectura sino en el empaquetado para despliegue: se ofrecen tres builds (Transformers fp32, CTranslate2 int8 y ONNX int8 para transformers.js) con degradación controlada de calidad. El build CTranslate2 int8 pierde 0,05 chrF++ respecto a fp32 en FLORES+ y el 80 % de sus traducciones son idénticas palabra por palabra; el build ONNX int8 queda a 0,08 chrF++ de fp32 en ambos conjuntos de test. La decodificación evaluada es greedy (num_beams=1); no se probó beam search.

## Capacidades

- Traducción de texto inglés → panyabí (Gurmukhi), una frase por entrada.
- Inferencia offline en CPU, sin GPU ni conexión a red.
- Ejecución en navegador mediante transformers.js (build ONNX int8, 28,7 MB descargados una vez).
- Ejecución en Node.js y en Python (Transformers, CTranslate2).
- Preservación razonable de números: 95,9 % en FLORES+ y 98,8 % en IN22-Conv de frases con todos los números intactos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- Capacidad multilingüe limitada a un único par de idiomas.

## Casos de uso

- Traducción en navegador sin backend: integrar el build ONNX int8 con transformers.js para traducir contenido inglés a panyabí en el cliente, sin enviar texto a un servidor y con 28,7 MB de descarga única.
- Aplicaciones de escritorio offline: usar CTranslate2 int8 en un portátil o equipo de gama baja para traducir documentación o interfaces, con ~37 ms por frase en un hilo de CPU.
- Localización de interfaces de usuario: traducir cadenas cortas de aplicaciones (menús, mensajes de error, formularios) en tiempo de ejecución, aprovechando el tamaño reducido del modelo.
- Extensiones de navegador y lectores: traducir páginas o artículos en inglés al panyabí sobre la marcha, ya que el modelo cabe en el presupuesto de memoria de una extensión.
- Dispositivos embebidos y edge computing: desplegar en Raspberry Pi u otros equipos ARM sin GPU, dado que el binario int8 ocupa menos de 20 MB y funciona en CPU.
- Preprocesado en pipelines de datos: traducir grandes volúmenes de frases en inglés a panyabí en lote con CTranslate2, donde el throughput en CPU es aceptable para tareas de anotación o aumento de datos.
- Atención al cliente en panyabí: traducir respuestas o consultas en inglés a Gurmukhi en un chat, siempre que se acepte la pérdida de calidad frente a modelos mayores.

## Benchmarks y rendimiento

chrF++ (mayor es mejor), evaluación con el mismo harness y las mismas frases para todos los sistemas. Paar en greedy; indicMT int8 con beam 5; IndicTrans2 dist-200M como referencia. Diferencias pareadas con 1.000 remuestreos bootstrap e intervalo de confianza al 95 %.

| Conjunto de test (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) |
|---|---:|---:|---:|
| FLORES+ devtest (1.012) | 49,41 | 51,89 (-2,48 [-2,88, -2,05]) | 52,73 |
| IN22-Conv (1.503) | 51,47 | 54,72 (-3,25 [-3,89, -2,68]) | 55,32 |
| IN22-Gen | 46,42 | no disponible | no disponible |

Datos adicionales: preservación de números del 95,9 % (FLORES+) y 98,8 % (IN22-Conv). El build CTranslate2 int8 queda a 0,05 chrF++ de fp32 en FLORES+; el ONNX int8, a 0,08 chrF++ en ambos conjuntos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para CPU. En fp32 ocupa ~68 MB de pesos; en int8, ~17,7 MB.
- GPU recomendadas: no aplica; cualquier GPU es sobredimensionada para este modelo.
- Cabe en cualquier GPU de consumo y en CPU de gama baja; también en navegador y dispositivos embebidos.
- Opciones de despliegue: Transformers (PyTorch), CTranslate2, transformers.js (ONNX), y cualquier runtime compatible con ONNX.
- Latencia: ~37 ms por frase en un solo hilo de CPU de un Mac mini (FLORES+ devtest) con CTranslate2 int8.
- Throughput: no se publican cifras de frases por segundo en lote; el dato de latencia por frase en un hilo es la única referencia disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ FLORES+ | chrF++ IN22-Conv | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Paar en-pa | 17,3M | 127 piezas | 49,41 | 51,47 | Apache 2.0 | HF, CTranslate2, ONNX |
| indicMT | 153,8M | no disponible | 51,89 | 54,72 | no disponible | HF (int8 169,2 MB) |
| IndicTrans2 dist-200M | 211,8M | no disponible | 52,73 | 55,32 | no disponible | HF |

Paar es entre 9 y 12 veces más pequeño que las alternativas y pierde entre 2,5 y 3,3 puntos de chrF++ en los conjuntos evaluados. Su ventaja es el tamaño y la capacidad de ejecución offline en CPU y navegador; su desventaja, la calidad absoluta frente a modelos mayores.

## Limitaciones y advertencias

- Calidad inferior a indicMT e IndicTrans2: entre 2,48 y 3,25 puntos de chrF++ por debajo en los test publicados.
- Solo traduce una frase por entrada; es necesario dividir párrafos en frases antes de inferir.
- Entrada truncada a 127 piezas; frases largas pueden perder contenido.
- Decodificación evaluada únicamente en greedy; beam search no fue probado y su efecto es desconocido.
- Las traducciones de ejemplo de la model card no han sido revisadas por hablantes nativos y contienen errores.
- Riesgo de alucinación y de traducciones literales en frases ambiguas o con terminología especializada.
- Sesgos no documentados: no se publica análisis de sesgos de género, dialectales o culturales.
- Un único par de idiomas (en → pa); no soporta la dirección inversa ni otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de calidad para dominios críticos.
- Para producción sensible (legal, médico, financiero) se recomienda revisión humana o un modelo de mayor tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-pa
- Demo en navegador (Space): https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning: https://github.com/udgamlabs/paar
- Página del producto: https://udgamlabs.com/models/paar
- Modelos hermanos de la familia Paar: https://huggingface.co/udgamlabs/Paar-en-hi, https://huggingface.co/udgamlabs/Paar-en-bn, https://huggingface.co/udgamlabs/Paar-en-mr, https://huggingface.co/udgamlabs/Paar-en-te, https://huggingface.co/udgamlabs/Paar-en-ta, https://huggingface.co/udgamlabs/Paar-en-gu, https://huggingface.co/udgamlabs/Paar-en-ur, https://huggingface.co/udgamlabs/Paar-en-kn, https://huggingface.co/udgamlabs/Paar-en-ml, https://huggingface.co/udgamlabs/Paar-en-or, https://huggingface.co/udgamlabs/Paar-en-as
- Dataset citado: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv 2305.16307): https://arxiv.org/abs/2305.16307
