# zha-chicken/yanwai-v9

## Resumen

Yanwai v9 (言外 v9) es un modelo neuronal de clasificación de texto en chino centrado en pragmática y detección de hostilidad, desarrollado por el usuario zha-chicken. Se construye mediante destilación de conocimiento (born-again KD) sobre el modelo base hfl/chinese-roberta-wwm-ext-large y predice de forma conjunta cuatro dimensiones desacopladas: emoción subyacente en 7 clases, sarcasmo/ironía, hostilidad implícita y hostilidad superficial. Está pensado para protección en tiempo real en mensajería instantánea y para la seguridad de comunidades infantiles y juveniles, como relojes inteligentes para niños.

El modelo se presenta como el escalón superior de una familia de cinco variantes (v9, lite, mini, tiny) y está orientado a inferencia en GPU o servidor. Cuenta con 349.128.060 parámetros reales según los pesos en safetensors (la model card indica 346,6M con 24 capas y dimensión oculta 1024) y una longitud de contexto no especificada. Su relevancia radica en abordar la detección de abuso encubierto —manipulación, falso empático, gaslighting, insultos homófonos— sin reglas regex y sin fuga de datos de test.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el repositorio ocupa 1,4 GB. El modelo solo soporta chino y su pipeline es text-classification con código personalizado (custom_code), lo que exige trust_remote_code en la carga.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa, 24 capas, h=1024) con cabeceras de clasificación múltiple y codificador fonético dual |
| Parámetros totales | 349.128.060 (safetensors); 346,6M según model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT8 ONNX (mencionado para la familia; el modelo v9 completo se recomienda en GPU) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportación ONNX mencionada en la familia |

## Arquitectura y entrenamiento

El modelo parte de hfl/chinese-roberta-wwm-ext-large, un encoder RoBERTa de 24 capas con dimensión oculta 1024, y se ajusta mediante destilación de conocimiento "born-again" con dos profesores a partes iguales (0,50/0,50). Incorpora un codificador fonético secuencial de mandarín con invariancia a la confusión f↔h del mandarín meridional, además de una cabecera "reply-pure" para desacoplar la hostilidad superficial de la implícita. Los buffers de búsqueda fonética están embebidos en el propio safetensors, de modo que la inferencia no requiere pypinyin ni el repositorio de entrenamiento.

La model card indica `feature_version=10`, cero reglas regex de hostilidad y cero fuga de datos de test (verificado con un script de auditoría de leakage). No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset. El modelo predice cuatro dimensiones en contextos `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.

## Capacidades

- Clasificación de emoción subyacente en 7 clases: neutral, joy, sadness, anger, fear, disgust, surprise.
- Detección de sarcasmo e ironía contextual en respuestas, hilos sociales, ironía de internet china y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, falso empático con pivote concesivo, cumplidos con doble filo, agresión pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos directos, amenazas, abreviaturas de insultos en pinyin/ASCII (cnm, nmsl, sb) y abuso camuflado con homófonos o emojis.
- Procesamiento de contexto conversacional multi-turno mediante los campos `reply`, `previous` y `context`.
- Capacidad multilingüe: no disponible (solo chino).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: modo de desambiguación en la misma frase, invariancia fonética del mandarín meridional y demo WASM local en navegador.

## Casos de uso

- Moderación en mensajería instantánea: el modelo clasifica respuestas en contextos de diálogo (`domain="dialogue"`) para detectar hostilidad implícita y superficial en conversaciones multi-turno, usando el mensaje previo como contexto.
- Seguridad infantil en relojes inteligentes y comunidades juveniles: permite filtrar abuso encubierto y exclusión escolar en mensajes cortos, un escenario para el que el autor declara haberlo diseñado.
- Detección de ciberacoso en redes sociales: procesa hilos sociales (`domain="social"`) y detecta acoso implícito, con resultados declarados de 0,7832 en ciberacoso implícito sobre SCCD.
- Detección de insultos camuflados con homófonos y emojis: el codificador fonético permite identificar abuso ofuscado mediante homófonos o abreviaturas pinyin, útil en plataformas con filtros léxicos evadibles.
- Análisis de ironía y sarcasmo en foros y comentarios: la dimensión de sarcasmo contextual sirve para estudios de pragmática y para moderación de comunidades donde la ironía se usa como agresión velada.
- Análisis de eventos narrativos: en `domain="event"` detecta falso empático y victim blaming en textos narrativos, aplicable a revisión de contenido y análisis de discurso.
- Filtrado previo en pipelines de moderación: puede actuar como clasificador de primera etapa en servidores GPU antes de revisiones humanas, dado su tamaño de 349M y su naturaleza end-to-end sin reglas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación zero-shot sobre benchmarks externos):

| Benchmark | Métrica | Resultado |
|---|---|---|
| SCCD social_thread | AUC | 0,8727 |
| SCCD social_thread | AP | 0,7032 |
| SCCD social_thread | BestF1 | 0,6694 |
| SCCD social_thread | Ciberacoso implícito | 0,7832 |
| ToxiCloakCN homo_full | AUC | 0,8398 |
| ToxiCloakCN homo_full (select+cal) | AUC | 0,8541 |
| ToxiCloakCN base | AUC | 0,9291 |
| ToxiCloakCN homo_kw | AUC | 0,8789 |
| ToxiCloakCN emoji_kw | AUC | 0,9083 |
| Tsinghua COLD test (5.323 zero-shot) | any AUC | 0,7835 |
| Tsinghua COLD test | FPR | 5,47% |
| Tsinghua COLD test | Precision | 78,5% |
| Tsinghua COLD test | surf AUC | 0,8080 |
| Suite H (22 pares) | ROC AUC | 1,000 (22/22, 0 FP) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 349M parámetros en fp32 se estiman aproximadamente 1,4 GB de pesos, y en fp16 alrededor de 0,7 GB, más memoria de activaciones.
- GPU recomendadas: el autor lo orienta a GPU de servidor o cloud; no se especifican modelos concretos.
- ¿Cabe en GPU consumer? Sí, previsiblemente en GPUs consumer con al menos 4-8 GB de VRAM, aunque el autor recomienda GPU/servidor para esta variante.
- Opciones de despliegue: transformers (4.x y 5.x) con trust_remote_code; exportación ONNX mencionada para la familia; no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para la variante v9 completa; la familia lite/tiny reporta 6,1-20,4 ms y 1,17-2,83 ms en CPU de 4 hilos con INT8 ONNX, respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto | SCCD social | COLD any AUC | Licencia |
|---|---|---|---|---|---|---|
| yanwai-v9 | 349,1M | RoBERTa 24L | No disponible | 0,8727 | 0,7835 | Apache 2.0 |
| yanwai-v9-lite | 118,4M | MacBERT 12L (KD) | No disponible | 0,8718 | 0,7802 | Apache 2.0 |
| yanwai-v9-mini | 56,6M | RBT4 4L (KD) | No disponible | 0,8495 | 0,7561 | Apache 2.0 |
| yanwai-v9-tiny | 14,3M | MiniRBT 6L (KD) | No disponible | 0,8172 | 0,7356 | Apache 2.0 |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no hay capacidades multilingües declaradas.
- Es un modelo discriminativo de clasificación, no generativo: no genera texto ni código.
- Requiere trust_remote_code y código personalizado, lo que implica revisar el código del repositorio antes de usarlo en producción.
- La longitud de contexto no está especificada, lo que dificulta planificar entradas largas.
- Riesgo de sesgos y de falsos positivos/negativos inherente a la moderación automática; las métricas declaradas son del propio autor y no han sido verificadas de forma independiente.
- Los benchmarks se presentan como zero-shot, pero la verificación de no solapamiento depende de un script del propio autor.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene validar el comportamiento en el dominio concreto antes de desplegarlo.
- El modelo está orientado a GPU/servidor; para CPU o edge el autor remite a las variantes lite, mini y tiny.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Demo WASM en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
- Variante lite: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Variante mini: https://huggingface.co/zha-chicken/yanwai-v9-mini
- Variante tiny: https://huggingface.co/zha-chicken/yanwai-v9-tiny
