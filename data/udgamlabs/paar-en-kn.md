# udgamlabs/Paar-en-kn

## Resumen

Paar English → Kannada es un modelo de traducción automática neuronal especializado en la dirección inglés → kannada, desarrollado por Udgam Labs. Con 17,17 millones de parámetros, es un modelo compacto basado en la arquitectura Marian (transformer encoder-decoder) que prioriza la eficiencia: funciona sin conexión en CPU convencional y en navegador web, con un consumo de memoria mínimo. El modelo fue destilado a partir de IndicTrans2 dist-200M, aprendiendo de frases en inglés que dicho modelo tradujo al kannada.

La relevancia de este modelo reside en su relación entre calidad y tamaño. Con solo 17,7 MB en cuantización int8, ofrece resultados competitivos frente a alternativas mucho mayores: en FLORES+ devtest obtiene 51,93 chrF++, prácticamente a la par de indicMT (153,8M parámetros) y a 1,21 puntos del modelo offline de Firefox (17,1 MB). En IN22-Conv (conversación cotidiana) alcanza 30,29 chrF++, por detrás de indicMT (−1,37) y de IndicTrans2 dist-200M.

El modelo forma parte de una familia de doce pares inglés → lengua india (hindi, bengalí, maratí, telugu, tamil, guyaratí, urdu, kannada, malayalam, punyabí, odia y asamés), todos con la misma filosofía de despliegue ligero. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 17.170.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 127 piezas de SentencePiece por entrada (truncado) |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX), q8 (transformers.js) |
| Idiomas soportados | Inglés (en) → kannada (kn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, CTranslate2 int8 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática. Con 17,17 millones de parámetros, sigue el paradigma de modelos compactos optimizados para inferencia en entornos con recursos limitados. La tokenización utiliza SentencePiece, con truncado de entradas a 127 piezas.

El entrenamiento se realizó mediante destilación desde IndicTrans2 dist-200M: el modelo aprendió a partir de frases en inglés que dicho modelo de mayor tamaño tradujo al kannada. El dataset de referencia es ai4bharat/IndicCorpV2. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. La decodificación evaluada fue greedy (num_beams=1); no se probó beam search. El build int8 de CTranslate2 se mantiene a 0,03 chrF++ de los pesos fp32 en FLORES+, con un 79% de traducciones idénticas palabra por palabra.

## Capacidades

- Traducción de texto inglés → kannada, una frase por entrada.
- Ejecución offline en CPU convencional (aproximadamente 29 ms por frase en un núcleo de Mac mini).
- Ejecución en navegador web mediante transformers.js con ONNX int8 (28,8 MB descargados una vez).
- Despliegue en Node.js y entornos JavaScript sin GPU.
- Integración con CTranslate2 para inferencia int8 de alto rendimiento en CPU.
- Compatibilidad con la librería transformers de Hugging Face (MarianMTModel y MarianTokenizer).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par inglés → kannada.

## Casos de uso

- Traducción de documentación técnica al kannada: el modelo puede procesar frases sueltas de manuales y guías, dividiendo párrafos en oraciones, con un coste computacional mínimo en CPU.
- Localización de interfaces de usuario: integración en pipelines de CI/CD para traducir cadenas de texto de aplicaciones al kannada sin dependencia de servicios en la nube.
- Traducción en navegador sin conexión: mediante transformers.js, permite ofrecer traducción inglés → kannada en aplicaciones web que deben funcionar offline o con privacidad de datos.
- Atención al cliente en kannada: traducción de respuestas automatizadas o plantillas de correo electrónico del inglés al kannada en sistemas con recursos limitados.
- Procesamiento por lotes en servidores sin GPU: el build CTranslate2 int8 permite traducir grandes volúmenes de frases en CPU con latencia de decenas de milisegundos por frase.
- Aplicaciones móviles o de borde: el tamaño reducido (17,7 MB int8) permite empaquetar el modelo en aplicaciones con restricciones de almacenamiento y memoria.
- Traducción de contenido periodístico o conversacional: adecuado para textos informativos (FLORES+) y diálogo cotidiano (IN22-Conv), aunque con mayor margen de mejora en este último.

## Benchmarks y rendimiento

chrF++ (mayor es mejor), NFC en ambos lados, mismo conjunto de frases para todos los sistemas. Diferencias pareadas con 1.000 remuestreos bootstrap e intervalo de confianza del 95%. Medido entre el 3 y el 16 de noviembre de 2026. Los resultados de Paar corresponden a los pesos fp32.

| Conjunto de prueba (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (17,1 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 51,93 | 51,65 (+0,28 [−0,17, +0,71]) | 54,84 | 53,14 (−1,21 [−1,61, −0,77]) |
| IN22-Conv (1.503) | 30,29 | 31,66 (−1,37 [−1,68, −1,07]) | 32,38 | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está diseñado para inferencia en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: sí, pero no es necesario; el modelo ocupa 17,7 MB en int8.
- Opciones de despliegue: transformers (PyTorch), CTranslate2 (int8), ONNX Runtime, transformers.js (navegador y Node.js).
- Latencia: aproximadamente 29 ms por frase en un núcleo de Mac mini (CPU, int8).
- Throughput: no disponible de forma agregada; depende del hardware y del tamaño de lote.
- Memoria: 19,9 MB incluyendo vocabulario en int8; 28,8 MB para los archivos ONNX int8 en navegador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES+ (chrF++) | IN22-Conv (chrF++) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Paar en-kn | 17,3M | 127 piezas | 51,93 | 30,29 | Apache 2.0 | Hugging Face, GitHub |
| indicMT | 153,8M | no disponible | 51,65 | 31,66 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | 54,84 | 32,38 | no disponible | no disponible |
| Modelo offline de Firefox | 17,1 MB | no disponible | 53,14 | no disponible | no disponible | Firefox |

## Limitaciones y advertencias

- El modelo solo traduce inglés → kannada; no soporta la dirección inversa ni otros pares de idiomas.
- Procesa una frase por entrada; los párrafos deben dividirse en oraciones previamente. Las entradas se truncan a 127 piezas.
- La decodificación evaluada fue greedy (num_beams=1); no se probó beam search, por lo que su comportamiento con otras estrategias de decodificación es desconocido.
- Los ejemplos de traducción mostrados en la model card son salidas sin editar, con errores incluidos, y no han sido revisados por hablantes nativos.
- Riesgo de alucinación y errores en frases largas o complejas, especialmente en texto conversacional (IN22-Conv: 30,29 chrF++).
- El modelo está por detrás del modelo offline de Firefox en FLORES+ (−1,21 chrF++) y de indicMT en IN22-Conv (−1,37 chrF++).
- No se han publicado datos sobre sesgos demográficos, culturales o de género en la información disponible.
- Licencia Apache 2.0: permite uso comercial, modificación y distribución, con obligación de incluir el aviso de licencia y la atribución correspondiente.
- Para producción, se recomienda validar las traducciones con hablantes nativos, especialmente en dominios especializados o texto conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-kn
- Demo en navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning en GitHub: https://github.com/udgamlabs/paar
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/paar
- Modelo hermano inglés → hindi: https://huggingface.co/udgamlabs/Paar-en-hi
- Modelo hermano inglés → bengalí: https://huggingface.co/udgamlabs/Paar-en-bn
- Modelo hermano inglés → maratí: https://huggingface.co/udgamlabs/Paar-en-mr
- Modelo hermano inglés → telugu: https://huggingface.co/udgamlabs/Paar-en-te
- Modelo hermano inglés → tamil: https://huggingface.co/udgamlabs/Paar-en-ta
- Modelo hermano inglés → guyaratí: https://huggingface.co/udgamlabs/Paar-en-gu
- Modelo hermano inglés → urdu: https://huggingface.co/udgamlabs/Paar-en-ur
- Modelo hermano inglés → malayalam: https://huggingface.co/udgamlabs/Paar-en-ml
- Modelo hermano inglés → punyabí: https://huggingface.co/udgamlabs/Paar-en-pa
- Modelo hermano inglés → odia: https://huggingface.co/udgamlabs/Paar-en-or
- Modelo hermano inglés → asamés: https://huggingface.co/udgamlabs/Paar-en-as
- Dataset IndicCorpV2: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
