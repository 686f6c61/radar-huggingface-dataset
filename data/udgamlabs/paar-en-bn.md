# udgamlabs/Paar-en-bn

## Resumen

Paar English → Bengali es un modelo de traducción automática neuronal especializado en la dirección inglés-bengalí, desarrollado por Udgam Labs. Se trata de un modelo Marian (transformer encoder-decoder) de tan solo 17,3 millones de parámetros, diseñado explícitamente para inferencia offline en CPU y en navegador. Su propuesta de valor es la eficiencia extrema: el fichero int8 ocupa 17,7 MB y traduce una frase en unos 31 ms en un solo núcleo de un Mac mini.

El modelo se destiló a partir de IndicTrans2: aprendió de frases en inglés que el modelo dist-200M de IndicTrans2 había traducido previamente. Forma parte de una familia de doce modelos inglés → lengua índica (hindi, bengalí, maratí, telugu, tamil, guyaratí, urdu, canarés, malabar, panyabí, odia y asamés), todos con la misma filosofía de tamaño reducido y despliegue ligero.

Es relevante para desarrolladores que necesitan traducción inglés-bengalí de baja latencia en entornos sin GPU, aplicaciones web del lado del cliente o dispositivos con recursos limitados, donde modelos de 150-200M de parámetros resultan inviables. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | 17.170.688 (17,3M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | entradas truncadas a 127 piezas; `max_length=128` en tokenizador; salida hasta 200 tokens |
| Tipos de cuantización | fp32 (pesos originales), int8 (CTranslate2 y ONNX) |
| Idiomas soportados | inglés (en) → bengalí (bn) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8), CTranslate2 (int8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MarianMT, un transformer encoder-decoder estándar para traducción automática, con tokenizador SentencePiece. Con 17,3M de parámetros, se sitúa en la categoría de modelos ultracompactos, muy por debajo de los 200M de IndicTrans2 dist-200M del que se destila.

El entrenamiento se basa en destilación: el modelo aprendió a partir de frases en inglés traducidas por IndicTrans2 dist-200M. El dataset de referencia citado es ai4bharat/IndicCorpV2. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del corpus ni si hubo fases de RLHF o DPO (poco habituales en modelos de traducción de este tamaño). La decodificación evaluada es greedy (`num_beams=1`); no se probó beam search.

## Capacidades

- Traducción de texto inglés → bengalí (escritura bengalí), una frase por entrada.
- Inferencia offline en CPU con latencia muy baja (~31 ms por frase en un núcleo de Mac mini).
- Ejecución en navegador mediante transformers.js con pesos ONNX int8 (28,8 MB descargados una sola vez).
- Despliegue con CTranslate2 int8 para producción en CPU.
- Integración nativa con la librería transformers (MarianMTModel / MarianTokenizer).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidad monolingüe de destino: solo bengalí; no es un modelo multilingüe general.

## Casos de uso

- Traducción en el navegador sin servidor: con transformers.js y los pesos ONNX int8, la traducción ocurre íntegramente en el cliente, sin enviar texto a un backend, lo que preserva la privacidad y elimina costes de infraestructura.
- Aplicaciones móviles o de escritorio offline: el modelo int8 de 17,7 MB cabe en cualquier dispositivo y permite traducción inglés-bengalí sin conexión, útil en zonas con conectividad limitada.
- Localización de interfaces y contenidos: traducción por lotes de cadenas cortas (menús, mensajes, notificaciones) en pipelines de CI/CD, con la ventaja de su reducido consumo de recursos.
- Atención al cliente en bengalí: pre-traducción de mensajes entrantes en inglés a bengalí para agentes humanos o para alimentar un clasificador downstream, con latencia de decenas de milisegundos.
- Procesamiento de documentos a gran escala: traducción de grandes volúmenes de frases en servidores CPU sin GPU, donde el coste por token es determinante.
- Prototipado e investigación: modelo base ligero para experimentos de destilación, evaluación de métricas chrF++ o comparación de estrategias de cuantización sin necesidad de hardware especializado.
- Subtitulado o chat en tiempo real: su latencia de ~31 ms por frase permite traducción interactiva en conversaciones, siempre que se segmenten las entradas por frases.

## Benchmarks y rendimiento

Métricas chrF++ (mayor es mejor), medidas del 3 al 16 de noviembre de 2026, con el mismo conjunto de frases para todos los sistemas. Las diferencias son pareadas con intervalos de confianza al 95% (1.000 remuestreos bootstrap).

| Conjunto de test (frases) | Paar (17,3M) | indicMT (153,8M) | IndicTrans2 dist-200M (211,8M) | Modelo offline de Firefox (17,1 MB) |
|---|---:|---:|---:|---:|
| FLORES+ devtest (1.012) | 50,41 | 50,99 (-0,58 [-1,04, -0,12]) | 53,11 | 51,34 (-0,93 [-1,41, -0,43]) |
| IN22-Conv (1.503) | 44,88 | 47,21 (-2,33 [-2,93, -1,76]) | 48,90 | 43,57 (+1,32 [+0,72, +1,97]) |

El build int8 de CTranslate2 queda a 0,06 chrF++ de los pesos fp32 en FLORES+ (75% de traducciones idénticas palabra por palabra). El build ONNX int8 está a 0,08 chrF++ de fp32 en ambos conjuntos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo funciona en CPU. En fp32 ocupa ~69 MB de RAM; en int8, ~17,7 MB.
- GPU recomendadas: ninguna necesaria. Cualquier GPU sirve pero no aporta ventaja significativa dado el tamaño.
- Cabe en cualquier GPU de consumo e incluso en dispositivos embebidos y navegadores.
- Opciones de despliegue: transformers (PyTorch), CTranslate2 int8, ONNX Runtime / transformers.js, y potencialmente llama.cpp no aplica (no es un modelo GGUF).
- Latencia: ~31 ms por frase en un núcleo de Mac mini (int8). Throughput no especificado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES+ (chrF++) | IN22-Conv (chrF++) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Paar en-bn | 17,3M | 127 piezas | 50,41 | 44,88 | Apache 2.0 | Hugging Face, ONNX, CT2 |
| indicMT | 153,8M | no disponible | 50,99 | 47,21 | no disponible | no disponible |
| IndicTrans2 dist-200M | 211,8M | no disponible | 53,11 | 48,90 | no disponible | Hugging Face (AI4Bharat) |
| Modelo offline de Firefox | 17,1 MB | no disponible | 51,34 | 43,57 | no disponible | Integrado en Firefox |

Paar es entre 8,6 y 12 veces más pequeño que indicMT e IndicTrans2, con una pérdida de calidad moderada en FLORES+ y mayor en conversación (IN22-Conv). Frente al modelo de Firefox, de tamaño similar, gana en conversación pero pierde en texto periodístico.

## Limitaciones y advertencias

- Solo traduce inglés → bengalí; no soporta la dirección inversa ni otras lenguas.
- Procesa una frase por entrada; es necesario segmentar párrafos antes de traducir.
- Entradas truncadas a 127 piezas: frases muy largas se cortan.
- Calidad inferior a modelos 8-12 veces mayores, especialmente en texto conversacional (diferencia de 2,33 chrF++ frente a indicMT en IN22-Conv).
- Las salidas de ejemplo de la model card no han sido revisadas por hablantes nativos y contienen errores.
- Riesgo de alucinación y de traducciones literales en expresiones idiomáticas o dominios especializados.
- No se documentan sesgos específicos ni evaluación de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía de calidad para dominios críticos.
- Decodificación evaluada únicamente con greedy; beam search no probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Paar-en-bn
- Demo en el navegador (Space): https://huggingface.co/spaces/udgamlabs/Paar
- Código y receta de fine-tuning: https://github.com/udgamlabs/paar
- Página del producto: https://udgamlabs.com/models/paar
- Dataset de referencia: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Paper citado (arXiv 2305.16307): https://arxiv.org/abs/2305.16307
- Modelos hermanos de la familia Paar: https://huggingface.co/udgamlabs/Paar-en-hi, https://huggingface.co/udgamlabs/Paar-en-mr, https://huggingface.co/udgamlabs/Paar-en-te, https://huggingface.co/udgamlabs/Paar-en-ta, https://huggingface.co/udgamlabs/Paar-en-gu, https://huggingface.co/udgamlabs/Paar-en-ur, https://huggingface.co/udgamlabs/Paar-en-kn, https://huggingface.co/udgamlabs/Paar-en-ml, https://huggingface.co/udgamlabs/Paar-en-pa, https://huggingface.co/udgamlabs/Paar-en-or, https://huggingface.co/udgamlabs/Paar-en-as
