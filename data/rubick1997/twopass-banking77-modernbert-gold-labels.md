# Rubick1997/twopass-banking77-modernbert-gold-labels

## Resumen

El modelo `Rubick1997/twopass-banking77-modernbert-gold-labels` es un clasificador de intenciones de banca conversacional, resultado del ajuste fino de ModernBERT-base sobre el conjunto de datos Banking77. Lo desarrolla el usuario Rubick1997 como parte del experimento de destilación TwoPass, que mide el coste en precision, dinero y latencia de cada paso que se aleja de invocar un LLM por peticion. La version publicada aqui es la ejecucion de control: entrenada con las etiquetas originales (gold) de Banking77, no con etiquetas generadas por un LLM.

Se trata de un modelo encoder de 149,7 millones de parametros con una ventana de contexto de 8.192 tokens (propia de ModernBERT-base), aunque el entrenamiento limito la longitud maxima a 64 tokens por muestra, coherente con la naturaleza corta de las consultas bancarias. El modelo clasifica cada texto en una de las 77 intenciones de Banking77 y alcanza un 88,2% de accuracy y un macro-F1 de 0,882 en el split de test oficial (3.080 filas).

Su relevancia es doble: por un lado, ofrece una linea base solida y barata para clasificacion de intenciones en produccion (inferencia en ONNX fp16 via transformers.js, sin GPU dedicada); por otro, sirve como referencia reproducible para evaluar tecnicas de destilacion desde LLMs hacia modelos pequenos. La licencia Apache-2.0 facilita su reutilizacion comercial, con la salvedad de que los datos subyacentes (Banking77) son CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con attention linear y RoPE), ajustado para clasificacion de secuencias |
| Parametros totales | 149.664.077 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenado con max length 64 |
| Tipos de cuantizacion | fp32 y fp16 (ONNX); int8 dinamico incluido en el repo pero roto (1,5% de concordancia con PyTorch), por lo que no se recomienda |
| Idiomas soportados | no disponible (el dataset Banking77 es predominantemente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp16 para transformers.js) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer que incorpora mejoras sobre BERT clasico: atencion con interpolacion de posiciones rotatorias (RoPE) para soportar contextos largos, capas de atencion alternas con atencion linear y mayor eficiencia en GPU. Sobre esa base se anade una cabeza de clasificacion para las 77 intenciones de Banking77.

El ajuste fino se realizo sobre 3.000 filas del split de entrenamiento de Banking77, muestreadas de forma estratificada por intencion con semilla 2026 y excluyendo las filas reservadas para calibrar TwoPass y su rebanada de intervalo de confianza. Se entrenaron 10 epocas con parada temprana sobre un 10% del mismo conjunto (paciencia 2), learning rate 5e-5, batch de 32, longitud maxima de 64 y semilla 42. La precision de validacion frente a las etiquetas de entrenamiento fue del 87,7%, identica a la medida contra las etiquetas gold, lo que confirma que en esta ejecucion de control no hay discrepancia entre etiquetas de entrenamiento y referencia. No se aplico RLHF ni DPO; es un ajuste supervisado estandar de clasificacion.

## Capacidades

- Clasificacion de texto en 77 intenciones bancarias (consultas sobre tarjetas, transferencias, cargos, bloqueos, etc.).
- Inferencia en navegador y Node.js mediante transformers.js con pesos ONNX fp16.
- Concordancia casi perfecta entre PyTorch y ONNX: 100,0% de acuerdo top-1 en 200 filas reservadas tanto en fp32 como en fp16.
- Clasificacion de una sola etiqueta por entrada (top-1 con probabilidades por clase).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades generativas, de vision ni de audio.
- Capacidad multilingue no documentada; el dataset de origen es en ingles.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Enrutamiento de consultas en atencion al cliente bancaria: clasificar el mensaje entrante en una de las 77 intenciones para dirigirlo al flujo o agente adecuado, con 88,2% de accuracy sobre el test oficial y latencia de milisegundos en ONNX fp16.
- Preprocesado en pipelines de LLM: usar el clasificador como primer filtro barato y reservar la llamada al LLM solo para intenciones ambiguas o de baja confianza, reduciendo coste por peticion (precisamente el escenario que motiva el experimento TwoPass).
- Clasificacion en el cliente (navegador) con transformers.js: al cargar el modelo ONNX fp16 en el navegador, se pueden etiquetar consultas sin enviar texto a un servidor, util para prototipos de privacidad.
- Etiquetado y enriquecimiento de historicos de tickets: procesar en lote conversaciones archivadas para poblar un campo de intencion y habilitar analitica posterior.
- Linea base reproducible para investigacion en destilacion: comparar la ejecucion de control (etiquetas gold) con las ejecuciones etiquetadas por LLM para medir la perdida de precision atribuible al etiquetado automatico.
- Evaluacion de cuantizacion en produccion: el modelo documenta explicitamente que int8 dinamico lo rompe (1,5% de concordancia), lo que sirve como caso de estudio de que no toda cuantizacion es viable en encoders finos.
- Deteccion de intenciones en asistentes de voz o chat de banca movil: con entradas cortas (max 64 tokens) y un modelo de 149M, cabe en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Banking77 test split (3.080 filas) | Accuracy | 88,2% |
| Banking77 test split (3.080 filas) | Macro-F1 | 0,882 |
| Validacion interna (10% del set de entrenamiento) | Accuracy vs etiquetas de entrenamiento | 87,7% |
| Validacion interna (10% del set de entrenamiento) | Accuracy vs gold | 87,7% |
| Concordancia ONNX vs PyTorch (200 filas) | Top-1 fp32 | 100,0% |
| Concordancia ONNX vs PyTorch (200 filas) | Top-1 fp16 | 100,0% |
| Concordancia ONNX vs PyTorch (200 filas) | Top-1 int8 dinamico | 1,5% |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 600 MB en fp16 (299 MB de pesos mas activaciones y overhead) y alrededor de 1,2 GB en fp32; el repo ocupa 0,9 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090 o A100 queda sobredimensionada para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers.js (recomendado por el autor, con `dtype: 'fp16'`), ONNX Runtime, PyTorch nativo; tambien es compatible con frameworks de serving de encoders como TGI o vLLM, aunque no se documenta configuracion especifica.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder de 149M con entradas de hasta 64 tokens, se espera latencia de pocos milisegundos en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.
- Advertencia: no usar cuantizacion int8 dinamica, ya que degrada el modelo a un 1,5% de concordancia con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rubick1997/twopass-banking77-modernbert-gold-labels | 149,7M | 8.192 (entrenado a 64) | 88,2% accuracy / 0,882 macro-F1 | Apache-2.0 | Hugging Face, ONNX incluido |
| ModernBERT-base sin ajustar | 149M | 8.192 | no disponible (no es clasificador de intenciones sin fine-tuning) | Apache-2.0 | Hugging Face |
| BERT-base ajustado a Banking77 (referencia habitual) | ~110M | 512 | no disponible en esta informacion | Apache-2.0 | Hugging Face |
| LLM generico invocado por peticion (escenario TwoPass) | variable | variable | no disponible | variable | APIs comerciales |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El autor indica explicitamente que el uso previsto es investigacion y evaluacion de los niveles de TwoPass, y que no debe emplearse para tomar decisiones sobre clientes reales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: un 11,8% de error en test implica que aproximadamente una de cada ocho consultas se etiqueta mal.
- La cuantizacion int8 dinamica rompe el modelo (1,5% de concordancia); hay que cargar fp16 o fp32.
- El modelo se entreno solo con 3.000 filas, un subconjunto pequeno del dataset; el rendimiento puede degradarse en dominios o estilos de lenguaje alejados de Banking77.
- Idiomas soportados no documentados; el dataset es en ingles, por lo que el uso en castellano no esta validado.
- Entrenado con longitud maxima de 64 tokens; entradas mas largas se truncan y pueden perder informacion relevante.
- Licencia Apache-2.0 para los pesos, pero el dataset Banking77 es CC-BY-4.0 (PolyAI), lo que impone obligaciones de atribucion si se redistribuyen datos derivados.
- Modelo con 8 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa independiente.
- No incluye capacidades de generacion, tool calling ni agentes; usarlo fuera de clasificacion de intenciones no es adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rubick1997/twopass-banking77-modernbert-gold-labels
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Repositorio TwoPass (referenciado en la model card, ruta `bench/distill/distill-rows.json`): no disponible como URL directa en la informacion proporcionada
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
