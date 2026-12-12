# Synaptics/opus-mt-w8a8-torq

## Resumen

Synaptics/opus-mt-w8a8-torq es un paquete de cuatro modelos de traducción automática neuronal derivados de la familia OPUS-MT de Helsinki-NLP, cuantizados a W8A8 y compilados para la NPU Torq del SoC Synaptics Astra SL2610. No es un modelo único: el repositorio agrupa cuatro pares de traducción (inglés→español, inglés→chino simplificado, inglés→japonés y coreano→inglés), cada uno basado en un modelo MarianMT independiente de aproximadamente 77 millones de parámetros.

La relevancia de esta publicación es la optimización para inferencia en el borde (edge): los grafos originales en fp32 se han convertido a pesos enteros de 8 bits con activaciones también de 8 bits, sin datos de calibración, y se han compilado a formato `vmfb` para ejecutarse en la NPU del SL2610. El resultado son latencias de 46 ms hasta el primer token y una tasa de decodificación de 48 tokens/s, frente a 220 ms y 32 tokens/s en CPU con los mismos grafos.

El modelo resuelve traducción de una sola frase de hasta 64 tokens de origen, con decodificación greedy token a token. Es un componente de despliegue para dispositivos empotrados, no un modelo conversacional: no soporta tool calling, agentes ni contexto largo. La licencia Apache-2.0 de los modelos base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder MarianMT (6 capas de encoder + 6 de decoder) |
| Parámetros totales | ~77 M por par de idiomas |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de origen por frase |
| Tipos de cuantización | W8A8 (pesos int8, activaciones int8 en tiempo de ejecución, sin calibración) |
| Idiomas soportados | en, es, zh, ja, ko (pares: en→es, en→zh, en→ja, ko→en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `vmfb` (NPU Torq), `onnx` (CPU), `npy` (tablas de embeddings), `tokenizer.json` |

## Arquitectura y entrenamiento

Cada par de idiomas es un MarianMT, un transformer encoder-decoder con 6 capas en el encoder y 6 en el decoder. El encoder procesa la frase de origen en una sola pasada sobre 64 tokens y emite las claves y valores de cross-attention de cada capa del decoder; el decoder se invoca una vez por token objetivo, recibiendo y devolviendo las cachés de atención. Las tablas de embeddings de token y posición se consultan en el host, no en la NPU.

Los modelos base fueron entrenados por el Language Technology Research Group de la Universidad de Helsinki (Tiedemann y Thottingal, 2020) sobre corpus OPUS. Esta versión de Synaptics no reentrena: aplica cuantización W8A8 sin datos de calibración y compila los grafos para Torq v2.3.0. La innovación técnica es el despliegue en NPU con separación encoder/decoder y gestión explícita de cachés de atención, más una ruta ONNX equivalente para CPU que sirve de referencia.

## Capacidades

- Traducción de texto frase a frase en cuatro pares: inglés→español, inglés→chino simplificado, inglés→japonés y coreano→inglés.
- Entrada limitada a una frase de hasta 64 tokens de origen.
- Decodificación greedy, un token objetivo por llamada al decoder.
- Tokenizador compatible con la librería `tokenizers` (`tokenizer.json`).
- Ejecución en NPU Torq del Astra SL2610 y, con los mismos grafos, en CPU vía ONNX Runtime.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Cobertura multilingüe limitada a los cinco idiomas listados y solo en las direcciones indicadas.

## Casos de uso

- Traducción local en dispositivos IoT: el modelo corre en la NPU del SL2610 sin conexión a la nube, adecuado para electrónica de consumo que debe traducir texto de interfaz o mensajes.
- Subtitulado y transcripción en el borde: con 46 ms hasta el primer token y 48 tokens/s, puede traducir frases cortas en tiempo casi real dentro de un pipeline de voz a texto más traducción.
- Asistentes de voz empotrados: integración de en→es o en→ja en altavoces o wearables para respuestas multilingües con latencia baja y sin coste de API.
- Procesamiento por lotes en CPU: la ruta ONNX permite desplegar los mismos grafos en servidores sin NPU, útil para preprocesar corpus o comparar calidad.
- Señalización y menús de dispositivos: traducción de cadenas cortas (hasta 64 tokens) en firmware, donde el tamaño de 0,9 GB del repo y los ~77 M de parámetros por modelo son manejables.
- Evaluación de cuantización en producción: sirve como referencia para medir la pérdida de BLEU al pasar de fp32 a W8A8 en tareas de traducción antes de adoptar Torq en un producto.

## Benchmarks y rendimiento

Mediciones en SL2610 con Torq v2.3.0, decodificación greedy, medianas sobre 200 frases por par (100 de Tatoeba, 100 de FLORES-200 devtest):

| Métrica | Torq NPU | CPU (ONNX Runtime, 2 hilos) |
|---|---|---|
| Tiempo hasta el primer token | 46 ms | 220 ms |
| Tasa de decodificación | 48 tokens/s | 32 tokens/s |

BLEU sobre las mismas frases (Tatoeba / FLORES):

| Par | Torq NPU (W8A8) | Modelo origen (fp32) |
|---|---|---|
| Inglés→español | 54,7 / 27,2 | 54,1 / 28,1 |
| Inglés→chino | 38,8 / 29,8 | 36,9 / 30,1 |
| Inglés→japonés | 26,7 / 26,5 | 25,6 / 27,6 |
| Coreano→inglés | 33,0 / 17,2 | 33,6 / 18,1 |

## Requisitos de hardware

- Plataforma objetivo: Synaptics Astra SL2610 con NPU Torq (runtime v2.3.0).
- VRAM: no aplica; el modelo está pensado para MPU/NPU empotrada, no para GPU dedicada.
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- GPU de consumo: no aplica según la información disponible.
- Alternativa en CPU: los grafos `encoder.onnx` y `decoder.onnx` con ONNX Runtime (2 hilos en las mediciones).
- Despliegue: demo `opus_mt` de `torq-examples`; recompilación con el compilador Torq.
- Latencia y throughput: 46 ms hasta el primer token y 48 tokens/s en NPU; 220 ms y 32 tokens/s en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Synaptics/opus-mt-w8a8-torq | ~77 M por par | 64 tokens | vmfb, onnx | Apache-2.0 | NPU Torq SL2610, CPU |
| Helsinki-NLP/opus-mt-en-es (base) | ~77 M | 64 tokens | safetensors/PyTorch | Apache-2.0 | CPU/GPU |
| Helsinki-NLP/opus-mt-en-zh (base) | ~77 M | 64 tokens | safetensors/PyTorch | Apache-2.0 | CPU/GPU |
| Helsinki-NLP/opus-tatoeba-en-ja (base) | ~77 M | 64 tokens | safetensors/PyTorch | Apache-2.0 | CPU/GPU |
| Helsinki-NLP/opus-mt-ko-en (base) | ~77 M | 64 tokens | safetensors/PyTorch | Apache-2.0 | CPU/GPU |

La diferencia principal frente a los originales es el formato compilado y cuantizado para NPU; la calidad BLEU es prácticamente equivalente en Tatoeba y ligeramente inferior en FLORES para en→es y ko→en.

## Limitaciones y advertencias

- Solo traduce una frase de hasta 64 tokens; no maneja documentos largos ni conversaciones multi-turno.
- Decodificación greedy: no hay búsqueda por haz ni muestreo, lo que limita la calidad frente a configuraciones más costosas.
- Cuantización W8A8 sin calibración: puede degradar casos límite no reflejados en la media de BLEU.
- Cobertura de idiomas restringida a cinco lenguas y cuatro direcciones; no hay es→en ni otros pares.
- Dependencia de la NPU Torq y del runtime v2.3.0 para el máximo rendimiento; fuera de esa plataforma solo queda la ruta ONNX.
- Riesgo de alucinación y de traducciones erróneas en frases ambiguas o dominios especializados, inherente a modelos MarianMT pequeños.
- Sesgos heredados de los corpus OPUS de entrenamiento; no se documenta mitigación específica.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base y de Torq.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synaptics/opus-mt-w8a8-torq
- Modelo base en→es: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Modelo base en→zh: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
- Modelo base en→ja: https://huggingface.co/Helsinki-NLP/opus-tatoeba-en-ja
- Modelo base ko→en: https://huggingface.co/Helsinki-NLP/opus-mt-ko-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Ejemplos Torq: https://github.com/synaptics-torq/torq-examples
- Documentación del compilador Torq: https://synaptics-torq.github.io/torq-compiler/v/latest/
- Synaptics: https://www.synaptics.com/
