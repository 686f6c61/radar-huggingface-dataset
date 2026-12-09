# onnx-community/versorMT-EU10-ONNX

## Resumen

versorMT-EU10 es un modelo de traducción automática multilingüe desarrollado por Software Mansion que traduce directamente entre cualquier par de 10 lenguas europeas (alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués y rumano), cubriendo 90 direcciones sin pasar por el inglés como pivote. Con solo 45 millones de parámetros, alcanza 52,9 chrF en FLORES-200, prácticamente al nivel de NLLB-200 distilled 600M (53,1 chrF) pese a ser 14 veces más pequeño.

La innovación central es el uso de rotaciones ortogonales (versores): cada lengua dispone de dos matrices ortogonales que rotan los embeddings de entrada y la salida del codificador, de modo que dos matrices por lengua cubren las 90 direcciones sin necesidad de etiquetas de idioma. La arquitectura es un transformer encoder-decoder de anchura 512, con 5 capas de encoder ejecutadas dos veces y 3 capas de decoder con mezcla de expertos.

Esta ficha describe la conversión ONNX publicada por onnx-community, lista para ejecutarse en el navegador y en Node.js mediante Transformers.js. Es relevante para despliegues de traducción en el cliente (on-device, navegador) donde el tamaño, la latencia y la privacidad importan más que la calidad punta de un modelo grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con rotaciones ortogonales por lengua; encoder de anchura 512 con 5 capas ejecutadas dos veces, decoder de 3 capas con mezcla de expertos |
| Parametros totales | 45M |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp32, q4, q4f16 (variantes ONNX); fp32 en PyTorch original |
| Idiomas soportados | 10 lenguas europeas: aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues y rumano (90 direcciones) |
| Licencia | software-mansion-ai-license (licencia propia, no estandar) |
| Formato de pesos | ONNX (Transformers.js); el modelo base en PyTorch, ExecuTorch (XNNPACK, MLX) y ruNNtime para navegador |

## Arquitectura y entrenamiento

El modelo parte de la idea de que traducir es más sencillo si la entrada ya se parece a una traducción palabra por palabra al idioma destino: la red solo tiene que corregir orden, gramática e idiomatismos. Para ello, todas las lenguas comparten una única tabla de embeddings y cada frase se rota dos veces. Primero, antes del encoder, una matriz ortogonal por lengua rota los embeddings de origen y destino conjuntamente; estas matrices se ajustan antes del entrenamiento para que inicialmente una palabra quede cerca de su traducción. Después, tras el encoder, una segunda matriz ortogonal de la lengua destino rota la salida del encoder y fija el idioma en que escribe el decoder. Así, dos matrices por lengua cubren las 90 direcciones y no hacen falta etiquetas de idioma.

El entrenamiento emplea unos 20 millones de ejemplos, la misma cantidad para cada una de las 90 direcciones. Cada ejemplo es un pasaje real de 1 a 64 frases consecutivas de un mismo documento (unas 1,6 frases de media, hasta 1.600 caracteres), extraído de Wikipedia (wikimedia/wikipedia, 20231101), texto web de HPLT 3.0 y Europarl v8, más frases sueltas de Tatoeba. Los objetivos son traducciones de pasajes completos generadas por Index-Translate 9B. Tras el entrenamiento se aplican tres rondas de ajuste fino sobre nuevos ejemplos centrados en los errores persistentes del modelo, y finalmente se promedian esos pesos con los anteriores. La decodificación por defecto usa beam 4 con prohibición de repetición de trigramas; la conversión ONNX de Transformers.js usa decodificación greedy.

## Capacidades

- Traducción directa entre 90 pares de 10 lenguas europeas sin pivote por inglés.
- Traducción de frases sueltas y de pasajes completos de hasta 512 tokens en una sola pasada.
- Robustez ante texto mal escrito: la calidad apenas cae con minúsculas iniciales, sin puntuación final, sin puntuación interna, todo en minúsculas o sin diacríticos.
- Ejecución en navegador y en Node.js mediante Transformers.js, con variantes fp32, q4 y q4f16.
- Formatos on-device adicionales en el modelo base: ExecuTorch para CPU (XNNPACK) y GPU de Apple (MLX), y pesos para navegador (ruNNtime).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de traducción.
- Capacidades multilingües limitadas a las 10 lenguas listadas; no cubre otras lenguas europeas ni extraeuropeas.

## Casos de uso

- Traducción en el navegador sin servidor: con la variante q4f16 y Transformers.js, la traducción se ejecuta íntegramente en el cliente, de modo que el texto del usuario nunca sale del dispositivo; adecuado para extensiones, widgets y aplicaciones web de privacidad estricta.
- Traducción de documentación técnica y artículos: los pasajes de hasta 512 tokens permiten traducir párrafos completos manteniendo coherencia entre frases, algo que un modelo frase a frase pierde.
- Atención al cliente multilingüe en el borde: integrado en una app o backend ligero, traduce mensajes entrantes y salientes entre las 10 lenguas con latencia de unos 128 ms por frase en CPU de portátil, sin necesidad de GPU.
- Traducción offline en dispositivos de recursos limitados: los 45M de parámetros y las variantes cuantizadas permiten empaquetar el modelo en aplicaciones móviles o de escritorio con ExecuTorch, sin conexión.
- Preprocesado en pipelines de datos: traducir corpus multilingües a una lengua común para análisis, búsqueda o entrenamiento de otros modelos, aprovechando el bajo coste computacional frente a NLLB-200.
- Herramientas de accesibilidad y lectura: traducción al vuelo de contenido web o de subtítulos entre lenguas europeas dentro de una interfaz, con el modelo ejecutándose localmente y sin cuotas de API.
- Prototipado rápido de funciones de traducción: al estar disponible en Transformers.js con una API de pipeline, se puede integrar en una demo o MVP en pocas líneas y migrar después a otros formatos del mismo modelo.

## Benchmarks y rendimiento

FLORES-200 devtest, las 1.012 frases de las 90 direcciones, frente a otros modelos únicos que cubren todas ellas; medias sobre las direcciones. Todos con beam 4; versorMT además prohíbe trigramas repetidos. El tiempo de CPU es la media por frase en un portátil Apple M-series, una frase por dirección, con versorMT en fp32 PyTorch sin cuantizar.

| Modelo | Parametros | chrF | chrF++ | BLEU | spBLEU | COMET-22 | MetricX-24 | Tiempo CPU |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| versorMT-EU10 | 45M | 52,9 | 50,1 | 23,0 | 29,3 | 83,8 | 3,30 | 128 ms |
| NLLB-200 distilled 600M | 615M | 53,1 | 50,4 | 24,7 | 30,5 | 84,9 | 3,06 | 1.954 ms |
| SMaLL-100 | 333M | 51,8 | 49,1 | 22,6 | 28,2 | 82,2 | 3,99 | 778 ms |
| M2M-100 418M | 484M | 51,0 | 48,3 | 21,8 | 27,2 | 81,5 | 4,18 | 1.526 ms |
| OPUS-MT mul-mul | 250M | 49,8 | 47,1 | 20,3 | 25,4 | 79,0 | 5,16 | 793 ms |

Robustez ante texto descuidado (chrF frente a las mismas referencias):

| Fuente | chrF |
|:---|---:|
| tal cual | 52,88 |
| primera letra en minúscula | 52,87 |
| sin puntuación final | 52,65 |
| sin puntuación interna | 52,31 |
| todo en minúsculas | 52,27 |
| sin diacríticos | 52,27 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp32 ocupa aproximadamente 180 MB de pesos (45M parámetros); en q4 se reduce a decenas de MB, y el repositorio ONNX completo pesa 0,7 GB al incluir varias variantes.
- GPU recomendadas: no requiere GPU; funciona en CPU. Para lotes grandes o servidores, cualquier GPU moderna (A100, H100, RTX 4090, RTX 3060) acelera la inferencia, pero el modelo está pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU de portátil y en el navegador; no necesita GPU dedicada.
- Opciones de despliegue: Transformers.js (navegador y Node.js) con las variantes fp32, q4 y q4f16; el modelo base ofrece además ExecuTorch (XNNPACK para CPU, MLX para GPU de Apple) y ruNNtime para navegador.
- Latencia y throughput: unos 128 ms por frase en CPU de portátil Apple M-series en fp32 PyTorch, frente a 1.954 ms de NLLB-200 distilled 600M; la conversión ONNX cuantizada reduce aún más el coste en el cliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | chrF (FLORES-200) | Licencia | Disponibilidad |
|:---|---:|---:|---:|---:|---|---|
| versorMT-EU10 | 45M | 512 tokens | 10 europeas (90 direcciones) | 52,9 | software-mansion-ai-license | Hugging Face, ONNX, ExecuTorch, ruNNtime |
| NLLB-200 distilled 600M | 615M | 512 tokens | 200 lenguas | 53,1 | CC-BY-NC 4.0 | Hugging Face |
| SMaLL-100 | 333M | 512 tokens | 100 lenguas | 51,8 | MIT | Hugging Face |
| M2M-100 418M | 484M | 512 tokens | 100 lenguas | 51,0 | MIT | Hugging Face |

versorMT-EU10 ofrece una calidad cercana a NLLB-200 600M con una fracción del tamaño y una latencia 15 veces menor, a cambio de cubrir solo 10 lenguas europeas y de una licencia propia que exige atribución en aplicaciones y APIs.

## Limitaciones y advertencias

- Cobertura limitada a 10 lenguas europeas; no traduce otras lenguas ni variantes dialectales no contempladas.
- Ventana de contexto de 512 tokens; los documentos más largos deben segmentarse, lo que puede romper la coherencia entre segmentos.
- Riesgo de alucinación y de omisión o adición de contenido en pasajes largos o ambiguos, propio de los modelos de traducción neuronales.
- Sesgos heredados de los datos de entrenamiento (Wikipedia, HPLT 3.0, Europarl, Tatoeba) y de las traducciones sintéticas de Index-Translate 9B usadas como objetivo, que pueden introducir artefactos.
- Licencia software-mansion-ai-license, no estándar: exige mostrar la atribución de NOTICE.md en aplicaciones y APIs donde se ofrezca traducción a terceros, y adjuntar la licencia si se distribuyen los pesos; revisar las condiciones antes de uso comercial.
- La conversión ONNX usa decodificación greedy, mientras que los benchmarks del modelo base emplean beam 4 con prohibición de trigramas; la calidad en la variante ONNX puede diferir de la reportada.
- Requiere una versión de @huggingface/transformers con soporte de VersorMT (PR 2004); versiones anteriores no cargarán el modelo.
- No dispone de tool calling, agentes ni razonamiento multi-paso; no debe usarse como modelo generalista.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/onnx-community/versorMT-EU10-ONNX
- Modelo base: https://huggingface.co/software-mansion/versorMT-EU10
- Repositorio GitHub: https://github.com/software-mansion-labs/versorMT-EU10
- Demo (Space): https://huggingface.co/spaces/software-mansion/versorMT-EU10-runntime
- PR de soporte VersorMT en Transformers.js: https://github.com/huggingface/transformers.js/pull/2004
- Licencia: https://huggingface.co/onnx-community/versorMT-EU10-ONNX/blob/main/LICENSE
- Atribución (NOTICE.md): https://huggingface.co/onnx-community/versorMT-EU10-ONNX/blob/main/NOTICE.md
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- SMaLL-100: https://huggingface.co/alirezamsh/small100
- M2M-100 418M: https://huggingface.co/facebook/m2m100_418M
- OPUS-MT mul-mul: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul
