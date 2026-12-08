# software-mansion/versorMT-EU10

## Resumen

versorMT-EU10 es un modelo de traducción automática multilingüe desarrollado por software-mansion que traduce directamente entre cualquiera de 10 idiomas europeos (alemán, griego, inglés, español, francés, italiano, neerlandés, polaco, portugués y rumano) en las 90 direcciones posibles, sin pasar por el inglés como idioma pivote. Con solo 45 millones de parámetros, alcanza 52,9 chrF en FLORES-200, un resultado muy cercano al de NLLB-200 distilled 600M (53,1 chrF), un modelo catorce veces más grande. Está diseñado específicamente para inferencia en dispositivo (on-device), con formatos ExecuTorch para CPU y GPU de Apple, y pesos para navegador.

La innovación central es el uso de rotaciones ortogonales (versores) para alinear los espacios de embeddings entre idiomas: una matriz por idioma antes del codificador orienta las palabras hacia su traducción, y otra después del codificador fija el idioma de salida. Esto permite cubrir las 90 direcciones con solo dos matrices por idioma y sin etiquetas de idioma explícitas. La arquitectura es un transformer encoder-decoder de anchura 512, con 5 capas de codificador ejecutadas dos veces y 3 capas de decodificador con mezcla de expertos.

El modelo se entrenó con aproximadamente 20 millones de ejemplos por dirección, generados por un profesor de 9B parámetros (Index-Translate 9B) sobre pasajes reales de Wikipedia, HPLT 3.0, Europarl v8 y Tatoeba. Su licencia Apache 2.0 y su reducido tamaño lo hacen adecuado para despliegues en producción con requisitos estrictos de latencia y privacidad, incluyendo traducción local sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con rotaciones ortogonales por idioma; 5 capas de codificador ejecutadas dos veces y 3 capas de decodificador con mezcla de expertos |
| Parametros totales | 45M |
| Parametros activos | no disponible (mezcla de expertos en el decodificador, sin desglose publicado) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (se menciona fp32 en PyTorch para benchmarks; formatos ExecuTorch XNNPACK y MLX) |
| Idiomas soportados | de, el, en, es, fr, it, nl, pl, pt, ro (90 direcciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ExecuTorch (XNNPACK para CPU, MLX para GPU de Apple), pesos para navegador (ruNNtime) |

## Arquitectura y entrenamiento

versorMT-EU10 emplea un transformer encoder-decoder de anchura 512. La particularidad es el mecanismo de rotación: todos los idiomas comparten una única tabla de embeddings de tokens, y cada frase se rota dos veces. Primero, antes del codificador, una matriz ortogonal por idioma rota los embeddings de origen junto con los del idioma destino, de modo que inicialmente cada palabra queda cerca de su traducción. Después del codificador, una segunda matriz ortogonal por idioma destino rota la salida del codificador para fijar el idioma de generación. Así, dos matrices por idioma cubren las 90 direcciones sin necesidad de etiquetas de idioma.

El entrenamiento partió de unos 20 millones de ejemplos por dirección, equilibrados entre las 90 direcciones. Cada ejemplo es un pasaje real de 1 a 64 frases consecutivas (media de 1,6 frases, hasta 1.600 caracteres) extraído de Wikipedia (20231101), HPLT 3.0, Europarl v8 y frases sueltas de Tatoeba. Los objetivos de traducción fueron generados por un profesor Index-Translate 9B sobre los pasajes completos. Tras el entrenamiento inicial se aplicaron tres rondas de ajuste fino centradas en los errores persistentes del modelo, y finalmente se promediaron los pesos resultantes con los previos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Traducción directa entre las 90 combinaciones de los 10 idiomas europeos soportados, sin pivote por inglés.
- Traducción de frases sueltas y de pasajes completos de hasta 512 tokens en una sola pasada.
- Generación de traducciones con beam search (beam 4 por defecto) y prohibición de repetición de 3-gramas.
- Ejecución en dispositivo: programas ExecuTorch para CPU (XNNPACK) y GPU de Apple (MLX), y pesos para navegador mediante ruNNtime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada a los 10 idiomas europeos listados; no se documentan otros idiomas.

## Casos de uso

- Traducción local en aplicaciones de escritorio y móviles: al ejecutarse con ExecuTorch en CPU y GPU de Apple, permite traducir texto sin enviar datos a la nube, lo que resulta adecuado para aplicaciones que manejan información confidencial o funcionan sin conexión.
- Traducción en el navegador: los pesos para ruNNtime permiten integrar traducción del lado del cliente en aplicaciones web, eliminando costes de servidor y latencia de red en la traducción de contenido.
- Localización de documentación técnica y contenido web: con contexto de 512 tokens y capacidad de traducir pasajes completos, puede procesar párrafos y secciones manteniendo coherencia entre frases consecutivas.
- Traducción de actas y documentos parlamentarios: el entrenamiento incluye Europarl v8, por lo que el modelo está adaptado al registro institucional y a textos administrativos en los idiomas de la UE.
- Procesamiento por lotes de corpus multilingües: su bajo coste computacional (128 ms por frase en CPU de portátil) permite traducir grandes volúmenes de texto en pipelines de datos con hardware modesto.
- Subtitulado y traducción de diálogos: la capacidad de procesar frases individuales con baja latencia lo hace viable para traducir subtítulos o conversaciones en aplicaciones de mensajería.
- Traducción en dispositivos con recursos limitados: con 45M de parámetros y 1,9 GB de repositorio, puede desplegarse en entornos sin GPU dedicada, como Raspberry Pi o portátiles de gama baja.

## Benchmarks y rendimiento

Resultados en FLORES-200 devtest (1.012 frases, 90 direcciones, media sobre direcciones), con beam 4:

| Modelo | Parametros | chrF | chrF++ | BLEU | spBLEU | COMET-22 | MetricX-24 | Tiempo CPU |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| versorMT-EU10 | 45M | 52,9 | 50,1 | 23,0 | 29,3 | 83,8 | 3,30 | 128 ms |
| NLLB-200 distilled 600M | 615M | 53,1 | 50,4 | 24,7 | 30,5 | 84,9 | 3,06 | 1.954 ms |
| SMaLL-100 | 333M | 51,8 | 49,1 | 22,6 | 28,2 | 82,2 | 3,99 | 778 ms |
| M2M-100 418M | 484M | 51,0 | 48,3 | 21,8 | 27,2 | 81,5 | 4,18 | 1.526 ms |
| OPUS-MT mul-mul | 250M | 49,8 | 47,1 | 20,3 | 25,4 | 79,0 | 5,16 | 793 ms |

El tiempo CPU es la media por frase sobre una frase FLORES por dirección, ejecutada de una en una en un portátil Apple M-series; versorMT se midió en fp32 PyTorch sin cuantizar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 45M de parámetros, los pesos en fp32 ocupan aproximadamente 180 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para aceleración, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente. Se documenta soporte para GPU de Apple mediante MLX.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en CPU de portátil (128 ms por frase en un Apple M-series).
- Opciones de despliegue: PyTorch (fp32), ExecuTorch con XNNPACK para CPU, ExecuTorch con MLX para GPU de Apple, y ruNNtime para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 128 ms por frase en CPU de portátil Apple M-series en fp32; 15 veces más rápido que NLLB-200 600M (1.954 ms) en la misma máquina. No se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF (FLORES-200) | Licencia | Disponibilidad |
|:---|---:|---:|---:|:---|:---|
| versorMT-EU10 | 45M | 512 tokens | 52,9 | Apache 2.0 | Hugging Face, ExecuTorch, navegador |
| NLLB-200 distilled 600M | 615M | 512 tokens | 53,1 | CC-BY-NC 4.0 | Hugging Face |
| SMaLL-100 | 333M | 512 tokens | 51,8 | MIT | Hugging Face |
| M2M-100 418M | 484M | 512 tokens | 51,0 | MIT | Hugging Face |
| OPUS-MT mul-mul | 250M | 512 tokens | 49,8 | CC-BY 4.0 | Hugging Face |

versorMT-EU10 ofrece una calidad cercana a NLLB-200 600M con una fracción del tamaño y del tiempo de inferencia, y con licencia Apache 2.0 permisiva para uso comercial, a diferencia de la licencia no comercial de NLLB.

## Limitaciones y advertencias

- Cobertura lingüística restringida a 10 idiomas europeos; no soporta otros idiomas ni variantes regionales.
- El entrenamiento se basa en traducciones generadas por un profesor de 9B parámetros (destilación), lo que puede propagar errores y sesgos del profesor.
- Riesgo de alucinación y de omisiones en pasajes largos, especialmente cerca del límite de 512 tokens.
- No se documentan evaluaciones de sesgos demográficos, de género ni de dominio; el modelo podría reflejar sesgos presentes en Wikipedia, HPLT 3.0 y Europarl.
- El rendimiento en dominios especializados (medicina, legal, técnico) no está evaluado; los benchmarks se limitan a FLORES-200, un corpus de noticias y textos generales.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datos de entrenamiento subyacentes (Wikipedia, HPLT, Europarl, Tatoeba) si redistribuye derivados.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso; el modelo está especializado exclusivamente en traducción.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/versorMT-EU10
- GitHub: https://github.com/software-mansion-labs/versorMT-EU10
- Demo (Space): https://huggingface.co/spaces/software-mansion/versorMT-EU10-runntime
- NLLB-200 distilled 600M: https://huggingface.co/facebook/nllb-200-distilled-600M
- SMaLL-100: https://huggingface.co/alirezamsh/small100
- M2M-100 418M: https://huggingface.co/facebook/m2m100_418M
- OPUS-MT mul-mul: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-mul-mul
