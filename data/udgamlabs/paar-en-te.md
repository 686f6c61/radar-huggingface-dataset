# udgamlabs/Paar-en-te

## Resumen

Paar English → Telugu es un modelo de traducción automática neuronal especializado en la dirección inglés-telugu, desarrollado por Udgam Labs. Se trata de un modelo Marian (transformer encoder-decoder) de tan solo 17,3 millones de parámetros, destilado a partir de IndicTrans2 dist-200M, lo que le permite ofrecer traducciones de calidad razonable con un coste computacional mínimo. Su propuesta de valor es la eficiencia extrema: el fichero en int8 ocupa 17,7 MB y puede ejecutarse offline en una CPU convencional o incluso en un navegador web mediante transformers.js.

El modelo forma parte de una familia de doce pares de traducción inglés → lenguas índicas (hindi, bengalí, maratí, telugu, tamil, guyaratí, urdu, canarés, malabar, panyabí, odia y asamés). Está pensado para escenarios donde el despliegue en el dispositivo, la privacidad y la ausencia de conectividad priman sobre la calidad máxima absoluta. Con aproximadamente 30 ms por frase en un solo núcleo de un Mac mini, es adecuado para aplicaciones de traducción en tiempo real en hardware modesto.

La relevancia actual del modelo radica en su enfoque de destilación y compresión: demuestra que un modelo de 17 millones de parámetros puede acercarse a alternativas entre 8 y 12 veces más grandes en dominios conversacionales, manteniendo una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 17.170.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada truncada a 127 piezas SentencePiece; salida hasta 200 tokens) |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | inglés (en), telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, CTranslate2 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, con tokenización SentencePiece. Cuenta con 17,3 millones de parámetros totales, lo que lo sitúa en la categoría de modelos ultraligeros. Fue destilado a partir de IndicTrans2 dist-200M (211,8 millones de parámetros): el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M había traducido al telugu, siguiendo un esquema de destilación conocimiento. El dataset de referencia citado es ai4bharat/IndicCorpV2.

La innovación principal no reside en la arquitectura, sino en la compresión agresiva manteniendo calidad competitiva. El modelo se distribuye en tres formatos optimizados: pesos fp32 en safetensors para Transformers, una build int8 para CTranslate2 orientada a CPU, y una build ONNX int8 para transformers.js que permite ejecución en el navegador. La build CTranslate2 int8 se sitúa a 0,07 chrF++ de los pesos fp32 en FLORES+, con un 79% de traducciones idénticas palabra por palabra. La build ONNX int8 está dentro de 0,11 chrF++ de los pesos fp32 en ambos conjuntos de test. No se menciona el uso de RLHF ni DPO; el entrenamiento se basa en destilación supervisada.

## Capacidades

- Traducción de texto inglés → telugu, una frase por entrada.
- Ejecución offline en CPU convencional (aproximadamente 30 ms por frase en un núcleo de Mac mini).
- Ejecución en navegador web mediante transformers.js con la build ONNX int8 (28,8 MB descargados una vez).
- Despliegue en Node.js y entornos JavaScript sin dependencias de servidor.
- Inferencia con decodificación greedy (num_beams=1), que es la configuración evaluada.
- Soporte de CTranslate2 para inferencia optimizada en CPU con cuantización int8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par inglés-telugu.

## Casos de uso

- Traducción en el navegador sin conexión: integrable mediante transformers.js para ofrecer traducción inglés-telugu directamente en el cliente, sin enviar texto a servidores externos, gracias a sus 28,8 MB de descarga única y ejecución en CPU.
- Aplicaciones móviles o de escritorio offline: el modelo int8 de 17,7 MB cabe en cualquier dispositivo y permite traducción local en tiempo real, adecuado para apps de viaje o comunicación en zonas con conectividad limitada.
- Procesamiento por lotes de bajo coste: al ejecutarse en CPU con CTranslate2 int8, permite traducir grandes volúmenes de frases en servidores sin GPU, con un coste energético y económico mínimo.
- Atención al cliente automatizada en telugu: traducción de mensajes entrantes en inglés a telugu para agentes o sistemas de respuesta, con latencia de decenas de milisegundos por frase.
- Subtitulado y localización de contenido: traducción frase a frase de guiones o textos para subtítulos, dado que el modelo procesa una frase por entrada y es rápido en CPU.
- Herramientas de accesibilidad y educación: traducción instantánea de materiales didácticos o interfaces de usuario del inglés al telugu en entornos con hardware modesto.
- Preprocesamiento en pipelines de NLP: traducción rápida como paso previo a otros sistemas (análisis de sentimiento, indexación) en contextos donde el telugu es la lengua destino.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor), según la model card. Las diferencias son pareadas con intervalos de confianza al 95% (1.000 remuestreos bootstrap). Medido entre el 3 y el 16 de noviembre de 2026. Los scores de Paar corresponden a los pesos fp32; la build int8 está dentro de 0,07 chrF++ de ellos.

| Conjunto de test (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (17,1 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 55,50 | 56,56 (-1,06 [-1,56, -0,59]) | 58,63 | 56,62 (-1,12 [-1,60, -0,61]) |
| IN22-Conv (1.503) | 40,94 | 42,62 (-1,68 [-2,18, -1,19]) | 44,69 | 40,21 (+0,73 [+0,26, +1,22]) |

- IN22-Gen: 47,41 (dato parcial en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para CPU. En fp32 ocuparía aproximadamente 70 MB de RAM; en int8, unos 17,7 MB.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. Cualquier GPU moderna podría ejecutarlo, pero no es su objetivo.
- Cabe en cualquier GPU consumer y en dispositivos de gama baja; también en navegadores y entornos embebidos.
- Opciones de despliegue: Transformers (PyTorch), CTranslate2 (CPU, int8), ONNX Runtime, transformers.js (navegador y Node.js).
- Latencia estimada: aproximadamente 30 ms por frase en un núcleo de Mac mini (CPU). Throughput no disponible más allá de esta cifra.
- Descarga: 17,7 MB en int8 (19,9 MB con vocabulario); 28,8 MB para los ficheros ONNX int8 en navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ FLORES+ | chrF++ IN22-Conv | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Paar English → Telugu | 17,3M | no disponible (127 piezas entrada) | 55,50 | 40,94 | Apache 2.0 | Hugging Face, GitHub, demo web |
| indicMT | 153,8M | no disponible | 56,56 | 42,62 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | 58,63 | 44,69 | no disponible | no disponible |
| Modelo offline de Firefox | 17,1 MB (aprox. 17M) | no disponible | 56,62 | 40,21 | no disponible | Integrado en Firefox |

Paar se sitúa por detrás de indicMT e IndicTrans2 en ambos conjuntos, pero con una diferencia de tamaño de aproximadamente 8,5x y 12x respectivamente. Frente al modelo offline de Firefox, de tamaño similar, pierde 1,12 chrF++ en FLORES+ pero gana 0,73 en IN22-Conv (conversación cotidiana).

## Limitaciones y advertencias

- Calidad inferior a modelos más grandes: está por detrás de indicMT e IndicTrans2 dist-200M en ambos conjuntos de evaluación.
- Procesa una sola frase por entrada; es necesario dividir párrafos en frases antes de traducir.
- Entrada truncada a 127 piezas SentencePiece; frases largas pueden perder contenido.
- Solo se evaluó decodificación greedy (num_beams=1); el beam search no fue probado.
- Las traducciones de ejemplo de la model card son salidas sin editar, con errores incluidos, y no han sido revisadas por hablantes nativos.
- Riesgo de alucinación y errores gramaticales en textos complejos o dominios especializados, dado el tamaño reducido del modelo.
- Cobertura limitada exclusivamente al par inglés-telugu; no soporta otras direcciones ni otros idiomas.
- La build CTranslate2 int8 produce un 79% de traducciones idénticas palabra por palabra a fp32, con una diferencia de 0,07 chrF++ en FLORES+; puede haber variaciones menores.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni soporte.
- No se han publicado datos sobre sesgos demográficos o culturales específicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-te
- Demo en navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning en GitHub: https://github.com/udgamlabs/paar
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/paar
- Dataset de referencia: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper citado (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
