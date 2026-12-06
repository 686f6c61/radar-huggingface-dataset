# udgamlabs/Paar-en-ur

## Resumen

Paar English → Urdu es un modelo de traducción automática neuronal especializado en la dirección inglés → urdu, desarrollado por Udgam Labs. Se trata de un modelo Marian de 17,3 millones de parámetros, destilado a partir de IndicTrans2, que traduce frases en inglés a urdu (escritura urdu) con un tamaño reducido que permite su ejecución offline en CPU convencional o incluso en navegador web mediante transformers.js. Su relevancia radica en ofrecer traducción de calidad razonable con un coste computacional mínimo: el fichero int8 ocupa 17,7 MB.

El modelo forma parte de una familia de doce traductores inglés → lenguas índicas (hindi, bengalí, marathi, telugu, tamil, gujarati, urdu, kannada, malayalam, punyabí, odia y asamés). Su enfoque es claramente de despliegue en el borde: inferencia en CPU de un solo núcleo a unos 36 ms por frase en un Mac mini, o en el navegador con transformers.js. Está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en productos.

La arquitectura es un transformer encoder-decoder tipo Marian (el mismo empleado por Helsinki-NLP), con 17,3 M de parámetros totales y una ventana de contexto limitada a 127 piezas de SentencePiece por frase. No es un modelo conversacional ni multimodal: es un traductor de frases puro y duro, pensado para integrarse en pipelines de traducción ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian |
| Parametros totales | 17.170.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 127 piezas SentencePiece por frase |
| Tipos de cuantizacion | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | inglés (en) → urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), CTranslate2 int8, ONNX int8 (transformers.js) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática, con tokenizador SentencePiece. Cuenta con 17,3 M de parámetros totales y se distribuye en tres formatos: pesos safetensors para transformers, un build CTranslate2 int8 para inferencia rápida en CPU y un build ONNX int8 para transformers.js.

El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés traducidas por IndicTrans2 dist-200M (211,8 M de parámetros), según indica la model card. El dataset citado en los metadatos es ai4bharat/IndicCorpV2. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO; al ser un modelo de traducción supervisada, lo habitual sería entrenamiento supervisado con pares de frases, pero este dato no se confirma. La innovación principal es la compresión extrema: un modelo 12 veces menor que IndicTrans2 que conserva una calidad cercana en chrF++.

## Capacidades

- Traducción de texto inglés → urdu (escritura urdu), una frase por entrada.
- Ejecución offline en CPU convencional (aproximadamente 36 ms por frase en un núcleo de Mac mini).
- Ejecución en navegador web mediante transformers.js (build ONNX int8, 28,6 MB descargados una vez).
- Inferencia con CTranslate2 int8 para despliegues de bajos recursos.
- Decodificación greedy (num_beams=1) como configuración evaluada; no se probó beam search.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es multimodal: solo texto.
- Capacidad monolingüe de destino: únicamente traduce al urdu.

## Casos de uso

- Traducción de interfaz de usuario en aplicaciones móviles: el modelo cabe en 17,7 MB int8 y puede ejecutarse en el dispositivo sin conexión, traduciendo cadenas de inglés a urdu en tiempo de ejecución con latencia de decenas de milisegundos.
- Traducción de correos y mensajes en herramientas de productividad: al procesar una frase por entrada y requerir solo CPU, se puede integrar en un complemento de escritorio que traduzca párrafos divididos en frases.
- Atención al cliente en mercados de habla urdu: traducción de respuestas predefinidas o mensajes de soporte del inglés al urdu en un servidor modesto, con CTranslate2 int8 y sin GPU.
- Traducción en el navegador para lectores de noticias: mediante transformers.js, el modelo traduce titulares y párrafos de inglés a urdu del lado del cliente, sin enviar texto a un servidor y preservando la privacidad.
- Procesamiento por lotes de documentación técnica: dividiendo el texto en frases, se puede traducir documentación de inglés a urdu en pipelines de CI/CD o scripts de escritorio con throughput alto en CPU.
- Traducción de subtítulos o transcripciones: al ser rápido y ligero, puede traducir líneas de subtítulos en inglés a urdu en tiempo casi real en un equipo de bajos recursos.
- Aplicaciones educativas offline: traducción de material didáctico inglés → urdu en entornos con conectividad limitada, ejecutándose en hardware de gama baja.

## Benchmarks y rendimiento

Los resultados publicados en la model card emplean chrF++ (mayor es mejor), con NFC en ambos lados, decodificación greedy para Paar y Firefox, e indicMT int8 con beam 5. Las diferencias son pareadas con intervalos de confianza del 95 % (1.000 remuestreos bootstrap). Medido entre el 3 y el 16 de noviembre de 2026.

| Test set (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (31,6 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 48,24 | 49,15 (-0,91 [-1,34, -0,49]) | 50,91 | 50,68 (-2,44 [-2,81, -2,04]) |
| IN22-Conv (1.503) | 56,06 | 57,91 (-1,84 [-2,48, -1,18]) | 60,51 | 59,62 (-3,56 [-4,19, -2,92]) |

El build CTranslate2 int8 queda a 0,01 chrF++ de los pesos fp32 en FLORES+ (el 80 % de sus traducciones son idénticas palabra por palabra). El build ONNX int8 está a 0,09 chrF++ de fp32 en ambos conjuntos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general, ya que el modelo es exclusivamente de traducción.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 17,7 MB (19,4 MB con vocabulario) y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU, funcionaría en cualquier tarjeta, pero no es su objetivo.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.), aunque no se aprovecha su potencia; el despliegue típico es en CPU.
- Opciones de despliegue: transformers (PyTorch), CTranslate2 (int8, CPU), transformers.js (ONNX int8, navegador o Node), y potencialmente llama.cpp no aplica (no es un modelo GGUF).
- Latencia estimada: aproximadamente 36 ms por frase en un núcleo de Mac mini con el build CTranslate2 int8.
- Throughput: no disponible de forma agregada; depende del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ FLORES+ | chrF++ IN22-Conv | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Paar English → Urdu | 17,3 M | 127 piezas | 48,24 | 56,06 | Apache 2.0 | Hugging Face, CTranslate2, ONNX, transformers.js |
| indicMT | 153,8 M | no disponible | 49,15 | 57,91 | no disponible | Hugging Face |
| IndicTrans2 dist-200M | 211,8 M | no disponible | 50,91 | 60,51 | no disponible | Hugging Face |
| Modelo offline de Firefox | 31,6 MB (tamaño de fichero) | no disponible | 50,68 | 59,62 | no disponible | Integrado en Firefox |

Paar es el más pequeño de los cuatro y queda ligeramente por detrás en calidad, pero su ventaja es el tamaño (17,3 M frente a 153,8 M y 211,8 M) y la posibilidad de ejecución en navegador y CPU. Frente al modelo de Firefox, es un 45 % más pequeño en disco (17,7 MB frente a 31,6 MB) y queda 2,44 chrF++ por detrás en FLORES+ y 3,56 en IN22-Conv.

## Limitaciones y advertencias

- Solo traduce una frase por entrada: es necesario dividir párrafos en frases antes de la inferencia; las entradas se cortan a 127 piezas.
- La decodificación evaluada es greedy (num_beams=1); no se probó beam search, por lo que no hay garantía de mejora con otras estrategias.
- No es un modelo conversacional ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación y errores de traducción: la model card indica que los ejemplos mostrados son salidas sin editar, con errores incluidos, y que ningún hablante nativo las ha revisado.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo destilado de IndicTrans2, podría heredar sesgos de ese modelo, pero no se detalla.
- Limitaciones de idioma: únicamente inglés → urdu; no soporta otras direcciones ni otros idiomas.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y aviso de licencia.
- Para producción: al ser un modelo pequeño y destilado, la calidad en dominios especializados (técnico, legal, médico) puede degradarse; se recomienda evaluar con datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/udgamlabs/Paar-en-ur
- Demo en navegador: https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning: https://github.com/udgamlabs/paar
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/paar
- Dataset citado: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper de referencia (arXiv:2305.16307): https://arxiv.org/abs/2305.16307
