# udgamlabs/Paar-en-mr

## Resumen

Paar English → Marathi es un modelo de traducción automática neuronal especializado en la dirección inglés-marathi (devanagari), desarrollado por Udgam Labs. Se trata de un modelo Marian de 17,3 millones de parámetros, destilado a partir de IndicTrans2 dist-200M, que traduce frases en inglés a marathi con un consumo de recursos mínimo: el archivo int8 ocupa 17,7 MB (19,8 MB con el vocabulario) y funciona en CPU convencional a unos 31 ms por frase en un solo núcleo, o directamente en navegador mediante transformers.js.

El modelo resuelve el problema de la traducción inglés-marathi en entornos con recursos limitados: dispositivos sin GPU, aplicaciones de escritorio, extensiones de navegador y despliegues edge. Forma parte de una familia de doce modelos Paar (inglés a hindi, bengalí, marathi, telugu, tamil, gujarati, urdu, kannada, malayalam, punyabí, odia y assamés), todos con la misma filosofía de tamaño reducido y ejecución offline.

Su relevancia radica en que ofrece una calidad competitiva para su tamaño: en FLORES+ devtest obtiene 48,02 chrF++, solo 0,66 puntos por debajo de indicMT (153,8M parámetros, 8,6 veces más grande) y 3,05 puntos por debajo del modelo offline de Firefox (31,6 MB). La licencia Apache 2.0 y los formatos de despliegue (safetensors, CTranslate2 int8, ONNX int8) lo hacen directamente utilizable en producción sin fricción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parámetros totales | 17.170.688 (17,3M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 127 piezas de entrada (truncado); salida hasta 200 tokens |
| Tipos de cuantización | int8 (CTranslate2), int8 (ONNX para transformers.js), fp32 (pesos originales) |
| Idiomas soportados | inglés (en), marathi (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, CTranslate2 (ct2-int8/), ONNX (onnx/, int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder clásico para traducción automática, con 17,3 millones de parámetros totales. Utiliza tokenización SentencePiece (source.spm) y genera traducciones con decodificación greedy (num_beams=1), que es la configuración con la que se evaluó. La entrada se trunca a 127 piezas y la salida se limita a 200 tokens.

El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés que IndicTrans2 dist-200M había traducido al marathi. El dataset de referencia es ai4bharat/IndicCorpV2, un corpus multilingüe indio de gran escala. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. La model card referencia el paper arXiv:2305.16307, asociado a IndicTrans2, que documenta la metodología de los modelos de los que se destila.

## Capacidades

- Traducción de texto inglés a marathi en escritura devanagari, una frase por entrada.
- Ejecución offline en CPU convencional (aproximadamente 31 ms por frase en un núcleo de Mac mini).
- Ejecución en navegador web mediante transformers.js y el build ONNX int8 (28,8 MB descargados una vez).
- Despliegue con CTranslate2 int8 para inferencia rápida en CPU.
- Integración con la librería transformers de Hugging Face (MarianMTModel y MarianTokenizer).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente de traducción.
- No soporta visión, audio ni thinking mode.
- Capacidad multilingüe limitada exclusivamente al par inglés-marathi.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo traduce frases sueltas en inglés a marathi con un consumo mínimo de recursos, adecuado para procesar lotes de documentación en servidores sin GPU. Se recomienda dividir párrafos en frases antes de la inferencia.

- Extensiones de navegador para traducción de páginas web: el build ONNX int8 (28,8 MB) se descarga una vez y funciona en el navegador con transformers.js, sin enviar datos a servidores externos. Adecuado para usuarios que necesitan traducir contenido inglés a marathi preservando la privacidad.

- Aplicaciones móviles o de escritorio offline: con 17,7 MB en int8 y ejecución en CPU, el modelo cabe en aplicaciones ligeras que necesiten traducción inglés-marathi sin conexión a internet, por ejemplo en zonas con conectividad limitada.

- Preprocesamiento en pipelines de datos multilingües: el modelo puede traducir grandes volúmenes de frases en inglés a marathi en CPU para construir corpus paralelos o para normalizar contenido antes de un análisis posterior, gracias a su bajo coste computacional y su velocidad (31 ms por frase).

- Atención al cliente en marathi: integrado en un sistema de chat, el modelo puede traducir respuestas o consultas entre inglés y marathi en tiempo real en infraestructura sin GPU, con latencia de decenas de milisegundos por frase.

- Traducción de contenido para comercio electrónico: descripciones de productos, correos transaccionales y mensajes de soporte en inglés pueden traducirse a marathi de forma automatizada en un servidor modesto, usando CTranslate2 int8 para maximizar el throughput.

- Herramientas de accesibilidad y educación: aplicaciones que necesiten ofrecer contenido en marathi a partir de material en inglés pueden incorporar el modelo en un navegador o dispositivo de bajo coste, sin dependencia de servicios cloud.

## Benchmarks y rendimiento

Resultados en chrF++ (mayor es mejor), medidos del 3 al 16 de noviembre de 2026, con el mismo conjunto de frases para todos los sistemas. Las diferencias son pareadas con intervalos de confianza al 95% (1.000 remuestreos bootstrap). Los resultados de Paar corresponden a los pesos fp32; el build int8 está a 0,07 chrF++ de ellos.

| Test set (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (31,6 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 48,02 | 48,68 (-0,66 [-1,15, -0,19]) | 50,79 | 51,07 (-3,05 [-3,50, -2,62]) |
| IN22-Conv (1.503) | 44,55 | 46,07 (-1,52 [-2,04, -0,96]) | 48,68 | 47,70 (-3,14 [-3,66, -2,60]) |

El build CTranslate2 int8 está a 0,06 chrF++ de los pesos fp32 en FLORES+, y el 69% de sus traducciones son idénticas palabra por palabra. El build ONNX int8 está a 0,08 chrF++ de los pesos fp32 en ambos conjuntos de test.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está diseñado para CPU. En fp32 ocupa aproximadamente 69 MB de RAM (17,3M parámetros × 4 bytes); en int8, unos 17,7 MB.
- GPU recomendadas: no aplica; el modelo no está pensado para GPU. Cualquier GPU podría ejecutarlo, pero no aporta ventaja frente a CPU.
- Cabe en cualquier GPU consumer y en cualquier dispositivo con CPU moderna; también en navegador.
- Opciones de despliegue: transformers (MarianMTModel), CTranslate2 (device="cpu", compute_type="int8"), transformers.js con ONNX int8 (dtype: "q8"), y potencialmente llama.cpp no aplica (no es un modelo GGUF).
- Latencia y throughput: aproximadamente 31 ms por frase en un núcleo de Mac mini con el build int8; en navegador, los archivos int8 (28,8 MB) se descargan una vez y luego la inferencia es local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES+ (chrF++) | IN22-Conv (chrF++) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Paar English → Marathi | 17,3M | 127 piezas entrada | 48,02 | 44,55 | Apache 2.0 | Hugging Face, CTranslate2, ONNX |
| indicMT | 153,8M | no disponible | 48,68 | 46,07 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | 50,79 | 48,68 | no disponible | no disponible |
| Modelo offline de Firefox | 31,6 MB (tamaño archivo) | no disponible | 51,07 | 47,70 | no disponible | Firefox |

Paar es el modelo más pequeño de la comparativa (17,3M parámetros) y queda por debajo de los tres alternativas en calidad, pero con diferencias moderadas: 0,66 chrF++ frente a indicMT (8,6 veces más grande) y 3,05 frente al modelo de Firefox en FLORES+. Su ventaja principal es el tamaño reducido y la licencia Apache 2.0, que facilita su uso comercial y su despliegue en entornos con recursos limitados.

## Limitaciones y advertencias

- Solo traduce inglés a marathi; no soporta la dirección inversa ni otros pares de idiomas.
- Procesa una frase por entrada; es necesario dividir párrafos en frases antes de la inferencia, y las entradas se truncan a 127 piezas.
- La decodificación evaluada es greedy (num_beams=1); no se probó beam search, por lo que el rendimiento con otras configuraciones es desconocido.
- Las traducciones de ejemplo de la model card son salidas sin editar, con errores incluidos, y no han sido revisadas por hablantes nativos.
- Riesgo de alucinación y errores en frases largas o complejas; la calidad disminuye en conversación cotidiana (44,55 chrF++ en IN22-Conv) frente a texto periodístico (48,02 en FLORES+).
- No se especifican sesgos conocidos en la información disponible; al ser un modelo destilado de IndicTrans2, podría heredar sesgos de ese modelo y de IndicCorpV2.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento (IndicCorpV2) para usos específicos.
- Para producción, conviene validar la calidad con hablantes nativos y considerar el build int8 (pérdida de 0,06-0,08 chrF++ respecto a fp32) según los requisitos de latencia y memoria.

## Enlaces

- Hugging Face: https://huggingface.co/udgamlabs/Paar-en-mr
- Demo en navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning: https://github.com/udgamlabs/paar
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/paar
- Paper de referencia (IndicTrans2): https://arxiv.org/abs/2305.16307
- Dataset: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Modelos hermanos: https://huggingface.co/udgamlabs/Paar-en-hi, https://huggingface.co/udgamlabs/Paar-en-bn, https://huggingface.co/udgamlabs/Paar-en-te, https://huggingface.co/udgamlabs/Paar-en-ta, https://huggingface.co/udgamlabs/Paar-en-gu, https://huggingface.co/udgamlabs/Paar-en-ur, https://huggingface.co/udgamlabs/Paar-en-kn, https://huggingface.co/udgamlabs/Paar-en-ml, https://huggingface.co/udgamlabs/Paar-en-pa, https://huggingface.co/udgamlabs/Paar-en-or, https://huggingface.co/udgamlabs/Paar-en-as
