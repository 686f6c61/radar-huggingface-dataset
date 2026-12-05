# udgamlabs/Paar-en-ml

## Resumen

Paar English → Malayalam es un modelo de traducción automática neuronal especializado en la dirección inglés → malayés (malayalam), desarrollado por Udgam Labs. Se trata de un modelo Marian de 17,3 millones de parámetros, diseñado específicamente para funcionar en entornos con recursos limitados: CPU convencional, navegador web o dispositivos sin GPU. Su peso int8 ocupa apenas 17,7 MB, lo que lo convierte en una opción viable para aplicaciones offline y despliegues en el borde.

El modelo se obtuvo mediante destilación a partir de IndicTrans2 dist-200M, aprendiendo de frases en inglés que ese modelo mayor tradujo al malayés. Forma parte de una familia de doce modelos Paar que cubren otras tantas lenguas indias, todos con la misma filosofía de eficiencia extrema. La relevancia actual radica en que demuestra que un modelo de traducción de calidad competitiva puede ejecutarse en un navegador o en un solo núcleo de CPU con latencias de aproximadamente 31 ms por frase.

Con una licencia Apache 2.0 y pesos disponibles en safetensors, ONNX y CTranslate2, el modelo está pensado para integración directa en aplicaciones web, herramientas de escritorio y pipelines de traducción de bajo coste. No obstante, sus capacidades se limitan estrictamente a la traducción de una sola frase por entrada, sin soporte para conversación, razonamiento ni otras tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 17.170.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 127 piezas de SentencePiece por entrada (truncado) |
| Tipos de cuantizacion | int8 (CTranslate2 y ONNX), fp32 (pesos originales) |
| Idiomas soportados | inglés (en), malayés/malayalam (ml) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), CTranslate2 (int8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, con 17,3 millones de parámetros totales. La tokenización se realiza mediante SentencePiece, con un límite práctico de 127 piezas por frase de entrada. El entrenamiento se basa en destilación: el modelo aprendió a partir de pares de frases en inglés y sus traducciones al malayés generadas por IndicTrans2 dist-200M, un modelo de 211,8 millones de parámetros. El dataset de referencia citado es ai4bharat/IndicCorpV2.

No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La decodificación evaluada es greedy (num_beams=1); no se probó búsqueda por haz. Se ofrecen builds cuantizados en int8 para CTranslate2 y ONNX, con una degradación medida de 0,04 chrF++ respecto a los pesos fp32 en FLORES+ para CTranslate2, y de hasta 0,05 chrF++ para ONNX en ambos conjuntos de prueba.

## Capacidades

- Traducción de texto de inglés a malayés, una frase por entrada.
- Ejecución offline en CPU convencional, con latencia aproximada de 31 ms por frase en un núcleo de Mac mini.
- Ejecución en navegador web mediante transformers.js con el build ONNX int8.
- Despliegue mediante CTranslate2 en CPU con cuantización int8.
- Integración con la librería Transformers de Hugging Face (MarianMTModel y MarianTokenizer).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.
- Capacidad multilingüe limitada exclusivamente al par inglés-malayés.

## Casos de uso

- Traducción de interfaz de usuario en aplicaciones web: el modelo puede traducir cadenas de texto de la interfaz del inglés al malayés directamente en el navegador con transformers.js, sin necesidad de servidor ni conexión a internet, gracias a sus 28,9 MB de archivos int8 descargados una sola vez.
- Herramientas de traducción offline para escritorio: integrable mediante CTranslate2 en aplicaciones nativas que requieran traducción inglés-malayés sin conectividad, con un consumo de memoria mínimo y latencia de decenas de milisegundos por frase en CPU.
- Procesamiento por lotes de documentación: adecuado para traducir grandes volúmenes de frases sueltas (manuales, correos, mensajes) en servidores sin GPU, dividiendo previamente los párrafos en frases y respetando el límite de 127 piezas por entrada.
- Atención al cliente automatizada en malayés: puede traducir respuestas generadas en inglés por un sistema mayor hacia el malayés para su presentación al usuario final, actuando como capa de traducción de bajo coste en pipelines multietapa.
- Extensiones de navegador para traducción de páginas: el build ONNX int8 permite traducir contenido web del inglés al malayés localmente, preservando la privacidad del usuario al no enviar texto a servidores externos.
- Sistemas embebidos y dispositivos de bajo consumo: su reducido tamaño (17,7 MB en int8) y su capacidad de ejecución en CPU lo hacen apto para dispositivos con recursos limitados donde no es posible desplegar modelos mayores.
- Traducción de mensajes en aplicaciones de mensajería: integrable como servicio local para traducir mensajes individuales entre usuarios angloparlantes y malayoparlantes, con latencia suficientemente baja para uso interactivo.

## Benchmarks y rendimiento

Los resultados publicados emplean chrF++ (mayor es mejor), con normalización NFC en ambos lados y el mismo conjunto de frases para todos los sistemas. Las diferencias son pareadas con 1.000 remuestreos bootstrap e intervalo de confianza del 95%. Las mediciones se realizaron entre el 3 y el 16 de noviembre de 2026.

| Conjunto de prueba (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (17,1 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 52,64 | 52,22 (+0,42 [-0,07, +0,94]) | 55,71 | 53,38 (-0,74 [-1,28, -0,17]) |
| IN22-Conv | nivel (sin diferencia medible) | -2,63 respecto a Paar | no disponible | nivel (sin diferencia medible) |

El modelo queda 0,74 chrF++ por detrás del modelo offline de Firefox en FLORES+ y sin diferencia medible en IN22-Conv. Frente a indicMT, está nivelado en FLORES+ y 2,63 puntos por delante en IN22-Conv. Frente a IndicTrans2 dist-200M, el modelo mayor obtiene 55,71 en FLORES+, superior a los 52,64 de Paar.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo funciona en CPU. En fp32 ocupa aproximadamente 68 MB de memoria; en int8, unos 17,7 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y navegador.
- Cabe en cualquier GPU consumer y en CPU convencional; no necesita GPU dedicada.
- Opciones de despliegue: Transformers (PyTorch), CTranslate2 (int8), ONNX Runtime / transformers.js (int8), integrable en aplicaciones de escritorio y web.
- Latencia estimada: aproximadamente 31 ms por frase en un núcleo de CPU de Mac mini con el build CTranslate2 int8.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES+ (chrF++) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Paar English → Malayalam | 17,3M | 127 piezas | 52,64 | Apache 2.0 | Hugging Face, ONNX, CTranslate2 |
| indicMT | 153,8M | no disponible | 52,22 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | 55,71 | no disponible | no disponible |
| Modelo offline de Firefox (en→ml) | 17,1 MB (tamaño de archivo) | no disponible | 53,38 | no disponible | integrado en Firefox |

Paar destaca por su tamaño extremadamente reducido (17,3M de parámetros) frente a alternativas de mayor escala como indicMT (153,8M) e IndicTrans2 dist-200M (211,8M), manteniendo un rendimiento competitivo en chrF++ y superando a indicMT en conversación cotidiana (IN22-Conv). Su principal ventaja es la eficiencia y la disponibilidad de builds para CPU y navegador.

## Limitaciones y advertencias

- El modelo solo traduce de inglés a malayés; no soporta la dirección inversa ni otros pares de idiomas.
- Procesa una sola frase por entrada; es necesario dividir párrafos en frases antes de la traducción.
- Las entradas se truncan a 127 piezas de SentencePiece, lo que puede provocar pérdida de contenido en frases largas.
- La decodificación evaluada es greedy; no se ha probado búsqueda por haz, por lo que el rendimiento con otras estrategias de decodificación es desconocido.
- Los ejemplos de traducción mostrados en la model card no han sido revisados por hablantes nativos e incluyen errores.
- Riesgo de alucinación y de traducciones inexactas en dominios especializados, textos técnicos o vocabulario poco frecuente.
- No se han documentado sesgos específicos, pero al derivarse de IndicTrans2 puede heredar sesgos presentes en los datos de entrenamiento de ese modelo.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento (IndicCorpV2) para usos concretos.
- No apto para tareas generativas distintas de la traducción, ni para razonamiento, código o conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-ml
- Demo en navegador (Space): https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning en GitHub: https://github.com/udgamlabs/paar
- Página del fabricante: https://udgamlabs.com/models/paar
- Dataset de referencia: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper citado (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
- Modelos hermanos de la familia Paar: https://huggingface.co/udgamlabs/Paar-en-hi, https://huggingface.co/udgamlabs/Paar-en-bn, https://huggingface.co/udgamlabs/Paar-en-mr, https://huggingface.co/udgamlabs/Paar-en-te, https://huggingface.co/udgamlabs/Paar-en-ta, https://huggingface.co/udgamlabs/Paar-en-gu, https://huggingface.co/udgamlabs/Paar-en-ur, https://huggingface.co/udgamlabs/Paar-en-kn, https://huggingface.co/udgamlabs/Paar-en-pa, https://huggingface.co/udgamlabs/Paar-en-or, https://huggingface.co/udgamlabs/Paar-en-as
