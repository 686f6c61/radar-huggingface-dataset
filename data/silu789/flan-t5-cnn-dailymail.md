# silu789/flan-t5-cnn-dailymail

## Resumen

flan-t5-cnn-dailymail es un ajuste fino de google/flan-t5-base realizado por el usuario silu789 para la tarea de resumen abstractivo de noticias en ingles. El modelo parte de la arquitectura T5 (encoder-decoder) con 247.577.856 parametros y se entrena sobre el dataset abisee/cnn_dailymail en su configuracion 3.0.0, empleando tokenizacion determinista por ventanas aleatorias y entrenamiento en precision mixta FP16 sobre una GPU Tesla T4.

El modelo resuelve la generacion de resumenes cortos de articulos periodisticos, con una ventana de contexto efectiva limitada a 512 tokens. Su relevancia es principalmente educativa y experimental: el autor documenta de forma transparente la configuracion de entrenamiento y los resultados en un subconjunto de solo 2000 ejemplos de entrenamiento y 1 epoca. Los resultados en el conjunto de test (100 articulos) muestran un rendimiento ligeramente inferior al modelo base sin ajustar en todas las metricas ROUGE, lo que sugiere que el ajuste fino no ha mejorado la tarea objetivo en este caso.

No se trata de un modelo de proposito general ni de un lanzamiento oficial de Google: es un experimento de ajuste fino reproducible, con licencia Apache 2.0 heredada del modelo base, y con cero descargas e interacciones en el momento de la consulta. Resulta util como referencia de configuracion de entrenamiento y como ejemplo de evaluacion honesta de resultados negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder) |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (limite del modelo base; articulos mas largos se dividen en fragmentos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de T5 en frameworks de inferencia) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/flan-t5-base, una arquitectura T5 encoder-decoder con atencion completa y mecanismo de text-to-text. El entrenamiento se realizo sobre el dataset abisee/cnn_dailymail config 3.0.0 (rev 96df5e6), con un subconjunto de 2000 ejemplos de entrenamiento, 100 de validacion y 100 de test (semilla 42). La tokenizacion emplea ventanas aleatorias deterministas, y el entrenamiento se ejecuto en una Tesla T4 con precision FP16, batch size 2 con 4 pasos de acumulacion (efectivo 8), learning rate 5e-05 y 1 epoca.

No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un ajuste fino supervisado estandar sobre el objetivo de resumen. La decodificacion en inferencia usa num_beams=4, no_repeat_ngram_size=3, repetition_penalty=1.2 y max_new_tokens=128. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de resumenes abstractivos de articulos periodisticos en ingles.
- Generacion de texto condicionada a una entrada (text-to-text) dentro de los limites del modelo base.
- Procesamiento de entradas de hasta 512 tokens; articulos mas largos se fragmentan en trozos independientes.
- Capacidad multilingue limitada al ingles (el modelo base flan-t5 tiene capacidades multilingues parciales, pero el ajuste y la evaluacion se centran en ingles).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Resumen de noticias en ingles para boletines internos: el modelo genera resumenes de hasta 128 tokens a partir de articulos de hasta 512 tokens, adecuado para titulares y entradillas de un boletin diario.
- Prototipado rapido de pipelines de resumen: al ser un ajuste fino pequeno (247M parametros) y con licencia Apache 2.0, sirve para validar arquitecturas de resumen antes de pasar a modelos mayores.
- Generacion de resumenes de articulos cortos en entornos con recursos limitados: cabe en GPUs de consumo y permite experimentacion en local sin infraestructura dedicada.
- Referencia educativa de ajuste fino: la model card documenta configuracion, hiperparametros y metricas, lo que lo hace util para aprender el flujo completo de fine-tuning de T5 en Colab.
- Evaluacion comparativa de tecnicas de tokenizacion: el uso de ventanas aleatorias deterministas permite estudiar el efecto de la fragmentacion en la calidad del resumen.
- Generacion de resumenes en procesos de curaduria de contenido: util como primer paso de filtrado de articulos largos, siempre con revision humana posterior dado el riesgo de alucinacion en fragmentos con poco contexto.

## Benchmarks y rendimiento

Resultados en el conjunto de test retenido (100 articulos) segun la model card:

| Metrica | Baseline (flan-t5-base) | Fine-tuned |
|---|---:|---:|
| ROUGE-1 | 0.3798 | 0.3718 |
| ROUGE-2 | 0.1684 | 0.1635 |
| ROUGE-L | 0.2515 | 0.2457 |
| ROUGE-Lsum | 0.3199 | 0.3106 |
| Articulos con trigramas repetidos | 35 | 36 |
| Articulos con frases duplicadas | 0 | 0 |

El ajuste fino no supera al modelo base en ninguna metrica ROUGE en este conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB para los pesos (247M parametros), mas overhead de activaciones; en la practica cabe en GPUs con 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento documentado se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y frameworks compatibles con T5 como vLLM o TGI (sujeto a soporte de la arquitectura T5 en cada version).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| silu789/flan-t5-cnn-dailymail | 247M | 512 tokens | Resumen (en) | apache-2.0 | Hugging Face |
| google/flan-t5-base | 247M | 512 tokens | Text-to-text general | apache-2.0 | Hugging Face |
| google/pegasus-cnn_dailymail | ~568M | 1024 tokens | Resumen (en) | apache-2.0 | Hugging Face |
| facebook/bart-large-cnn | ~406M | 1024 tokens | Resumen (en) | apache-2.0 | Hugging Face |

Los modelos pegasus-cnn_dailymail y bart-large-cnn estan especificamente entrenados para resumen de noticias con ventanas de contexto mayores y, segun sus model cards publicas, obtienen mejores resultados ROUGE en CNN/DailyMail; no se dispone de una comparacion directa en el mismo subconjunto de evaluacion.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en todas las metricas ROUGE del conjunto de test documentado.
- Los articulos de mas de 512 tokens se dividen en fragmentos independientes; los limites entre fragmentos pueden repetir hechos o alucinar en pasajes con poco contexto.
- ROUGE mide solapamiento lexico, no correccion factual; se requiere revision humana antes de cualquier uso en produccion o de alto riesgo.
- Entrenado con solo 2000 ejemplos y 1 epoca, lo que limita la generalizacion.
- Idioma limitado al ingles.
- Riesgo de sesgos heredados del dataset CNN/DailyMail y del modelo base flan-t5.
- Riesgo de alucinacion en resumenes de articulos largos o con contexto fragmentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor advierte explicitamente contra uso en produccion sin revision humana.
- Cero descargas y validacion comunitaria practicamente nula en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silu789/flan-t5-cnn-dailymail
- Modelo base: https://huggingface.co/google/flan-t5-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
- Paper de T5 (Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer): https://arxiv.org/abs/1910.10683
- Paper de FLAN-T5 (Scaling Instruction-Finetuned Language Models): https://arxiv.org/abs/2210.11416
