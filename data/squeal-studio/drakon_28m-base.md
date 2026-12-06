# Squeal-Studio/drakon_28m-base

## Resumen

drakon_28m-base es un modelo de lenguaje compacto preentrenado desde cero sobre texto en ruso por Squeal-Studio. Con aproximadamente 28,5 millones de parámetros (39,2 millones contando embeddings y cabezas de salida segun el recuento de safetensors), esta disenado como banco de pruebas para una arquitectura hibrida propia denominada Drakon, que combina convoluciones causales depthwise, capas MinGRU y atencion causal completa con RoPE. Solo uno de cada tres bloques contiene atencion, lo que reduce el coste cuadratico tipico de los transformers puros.

El modelo es un base model: unicamente ha pasado por preentrenamiento, sin ajuste por instrucciones ni alineamiento. Su ventana de contexto es de 1024 tokens y emplea un tokenizador BPE propio con un vocabulario de 24.001 entradas. Resulta relevante para quienes investigan arquitecturas recurrentes-convolucionales eficientes y quieren comparar el comportamiento de una pila hibrida frente a un transformer clasico del mismo orden de magnitud, con un coste de entrenamiento e inferencia muy bajo.

El autor lo presenta explicitamente como un modelo de investigacion y experimental, con una version ajustada por instrucciones (SFT) en desarrollo. Su licencia Apache 2.0 facilita el uso comercial y la modificacion, aunque su tamano y su naturaleza de prototipo limitan seriamente la calidad en tareas complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drakon: Depthwise Causal Conv + MinGRU + atencion causal completa con RoPE (hibrida) |
| Parametros totales | ~28,5 M segun model card; 39.233.600 segun safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via herramientas de terceros) |
| Idiomas soportados | ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere trust_remote_code) |

Detalles internos de la arquitectura: hidden_size 448, 12 capas, 8 cabezas de atencion, patron de bloques [ConvMinGRU, ConvMinGRU, Attention] x 4, kernel de convolucion 4, ffn_ratio 2.0, dropout 0.1, normalizacion RMSNorm pre-norm. Tokenizador BPE propio con vocab_size 24.001.

## Arquitectura y entrenamiento

La arquitectura Drakon intercala bloques ConvMinGRU (convolucion causal depthwise seguida de MinGRU) con bloques de atencion causal completa, en proporcion 2:1. De las 12 capas, 8 son ConvMinGRU y 4 son atencion, lo que reduce el coste computacional y de memoria frente a un transformer denso equivalente. La normalizacion es RMSNorm en configuracion pre-norm y las posiciones se codifican con RoPE. MinGRU es una variante paralelizable de GRU que permite entrenar modelos recurrentes de forma eficiente en secuencia.

El preentrenamiento se realizo sobre unos 10 GB de texto en ruso (aproximadamente 5,5 millones de documentos, 1,5 mil millones de tokens unicos y 3 mil millones de tokens totales en 2 epocas). Las fuentes incluyen cultura_ru_edu, fineweb2_ru, Wikipedia, taiga_proza, Habr, noticias rusas y OpenSubtitles. El pipeline de preprocesamiento aplica normalizacion Unicode NFKC, filtrado por ratio de caracteres cirilicos, filtrado de repeticiones degeneradas, filtrado por ratio de digitos y puntuacion, chunking a nivel de parrafo, agrupacion de enunciados cortos y deduplicacion exacta (SHA-256) y aproximada (MinHash/LSH). Se entreno en fp16 con batch efectivo de 128, learning rate 4e-4 con schedule coseno y warmup de 1500 pasos, weight decay 0.01, max grad norm 1.0 y semilla 42, durante 22.924 pasos.

## Capacidades

- Generacion de texto en ruso: continuacion de prompts, redaccion de parrafos y texto narrativo o descriptivo.
- Modelado de lenguaje base: util para experimentos de perplexity y evaluacion de arquitecturas.
- Capacidad multilingue: limitada al ruso; no se documenta soporte de otros idiomas.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible; el modelo no esta ajustado por instrucciones.
- Modo thinking, vision o audio: no disponible.
- Codigo y matematicas: no evaluado de forma especifica; su tamano hace esperable un rendimiento muy limitado.

## Casos de uso

- Investigacion de arquitecturas hibridas: sirve como referencia reproducible para comparar pilas ConvMinGRU + atencion frente a transformers puros de ~30 M de parametros en tareas de modelado de lenguaje en ruso.
- Experimentos de eficiencia computacional: su bajo coste permite entrenar variantes y medir el impacto del patron de intercalado de atencion (por ejemplo, cambiar attention_every_n_layers) en perplexity y throughput.
- Generacion de texto creativo en ruso: con temperatura y repetition penalty adecuadas puede producir parrafos narrativos coherentes a corto plazo, util para demos y prototipos.
- Docencia y divulgacion: ejemplo didactico de pipeline completo de preentrenamiento (tokenizador BPE propio, deduplicacion, schedule coseno) en un modelo que cabe en cualquier GPU consumer.
- Fine-tuning ligero: base para experimentos de SFT o LoRA en dominios concretos en ruso, dado su reducido tamano y licencia permisiva.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo pequeno, permite medir el efecto de cuantizaciones agresivas en perplexity con bajo coste de computo.
- Generacion de texto asistida en entornos con recursos minimos: prototipos de autocompletado o continuacion de texto en ruso donde no sea viable desplegar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta la evolucion de la perdida de evaluacion y la perplexity durante el entrenamiento:

| Paso | Eval loss | Perplexity |
|---|---|---|
| 5.000 | 3,4508 | 31,5 |
| 10.000 | 3,2175 | 25,0 |
| 15.000 | 3,1293 | 22,9 |
| 22.924 | 3,0893 | 22,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 80 MB de pesos mas overhead de activaciones y cache); en cuantizacion de 8 bits o 4 bits, decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3060, RTX 4090, e incluso en CPU con latencia aceptable.
- Opciones de despliegue: transformers con trust_remote_code (metodo documentado por el autor); al ser una arquitectura con codigo custom, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada y no se documenta.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera un throughput alto y latencias de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Idiomas |
|---|---|---|---|---|---|
| drakon_28m-base | ~28,5 M (39,2 M en safetensors) | 1024 | Hibrida Conv + MinGRU + atencion | Apache 2.0 | Ruso |
| Modelos transformer densos de ~30 M (por ejemplo, variantes pequenas de GPT-2 o destilaciones) | ~30-40 M | 512-1024 | Transformer | Variable | Generalmente ingles |
| Modelos recurrentes pequenos tipo RWKV o Mamba de escala similar | ~30-50 M | Variable | SSM / RNN | Variable | Variable |

No se dispone de resultados de benchmarks comparativos publicados en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni mantiene formato conversacional; la version SFT esta en desarrollo.
- Arquitectura en fase de prototipo segun el propio autor, con posibles asperezas de implementacion y compatibilidad limitada con ecosistemas de inferencia estandar.
- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo entrenado en ruso; el rendimiento en castellano u otros idiomas sera practicamente nulo.
- Riesgo elevado de alucinacion y de perdida de coherencia en generaciones largas, como muestran los ejemplos de la model card.
- Sesgos desconocidos: no se documenta ninguna evaluacion de sesgos ni de seguridad.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no es adecuado para aplicaciones en produccion que requieran fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squeal-Studio/drakon_28m-base
- Perfil del autor: https://huggingface.co/Squeal-Studio
