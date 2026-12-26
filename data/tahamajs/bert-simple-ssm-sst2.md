# tahamajs/bert-simple-ssm-sst2

## Resumen

`tahamajs/bert-simple-ssm-sst2` es un checkpoint derivado de `google-bert/bert-base-uncased` (110 M de parametros) en el que los bloques de atencion softmax cuadratica de las 12 capas del transformer se han sustituido por el mecanismo `simple_ssm` de la libreria NeuralOps, con complejidad efectiva subcuadratica (O(N) o O(N log N)) frente a la O(N^2) de la multi-head attention estandar. El modelo se ha destilado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificacion binaria de sentimiento en ingles) mediante el protocolo de destilacion por representaciones cacheadas en disco de NeuralOps.

El rasgo mas distintivo del repositorio es su serializacion modular: solo se publican los pesos de atencion y la cabeza de clasificacion en FP16 (`attention_weights.safetensors`, unos 55 MB), mientras que los pesos base congelados de BERT se reconstruyen en tiempo de carga desde `bert-base-uncased` mediante el codigo remoto (`modeling_neuralops_bert.py`). Esto reduce la huella de descarga de ~450 MB a ~55 MB.

Su relevancia es fundamentalmente experimental: sirve como sonda reproducible para medir cuanto rendimiento se pierde al cambiar atencion cuadratica por un mecanismo SSM subcuadratico en un transformer preentrenado, no como un clasificador de sentimiento listo para produccion. La precision alcanzada en la validacion de SST-2 (872 muestras) es del 61,58 %, frente al 91,63 % del profesor `bert-base-uncased`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atencion sustituida por `simple_ssm` (mecanismo de estado, complejidad subcuadratica O(N) u O(N log N)) |
| Parametros totales | 110 M (base BERT-Base); checkpoint publicado: solo pesos de atencion y cabeza de clasificacion (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; los pesos publicados estan en FP16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, FP16) con codigo remoto (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

Se parte de `google-bert/bert-base-uncased` (encoder transformer de 12 capas, 110 M de parametros) y en todas las capas se reemplazan los bloques de self-attention quadraticos por el operador `simple_ssm` de NeuralOps, que modela la mezcla de tokens con una recurrencia de estado cuya complejidad efectiva es lineal o casi lineal en la longitud de secuencia. Los pesos base de BERT permanecen congelados: el repositorio solo almacena las matrices de atencion entrenadas y la cabeza de clasificacion binaria de SST-2.

El entrenamiento sigue el protocolo de destilacion de NeuralOps en dos fases (Stage 1: alineacion de subespacios ocultos; Stage 2: KL de logits mas entropia cruzada de la tarea), con el profesor cacheado offline para no consumir VRAM adicional por el modelo docente. Segun la model card, el proceso se ejecuto fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) durante 48,9 s, con 393 pasos de optimizacion, un throughput efectivo de 65 805,6 tokens/s y un pico de VRAM de 5432 MB. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de usar GLUE/SST-2.

## Capacidades

- Clasificacion binaria de texto en ingles (sentimiento positivo/negativo) sobre la tarea SST-2 de GLUE.
- Inferencia sobre secuencias cortas de texto en ingles, heredando el tokenizador WordPiece de `bert-base-uncased`.
- Carga modular: los pesos de atencion se aplican sobre los pesos base congelados de BERT en tiempo de carga.
- Evaluacion experimental de mecanismos de atencion subcuadraticos dentro de un transformer preentrenado.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento explicito ("thinking").
- Capacidad multilingue no disponible (solo ingles).

## Casos de uso

- Investigacion comparativa de mecanismos de atencion: usar el checkpoint como referencia para medir el coste en precision de sustituir la atencion cuadratica por `simple_ssm` frente al profesor BERT-Base (91,63 % -> 61,58 % en SST-2).
- Validacion reproducible de codigo de atencion subcuadratica: ejecutar la inferencia con `trust_remote_code=True` para comprobar que un operador SSM se integra correctamente en la pila de transformers de BERT.
- Pruebas de carga modular de pesos: verificar el flujo de cargar pesos de atencion en FP16 (~55 MB) sobre una base congelada de BERT reconstruida al vuelo desde el Hub.
- Prototipado de destilacion con cache offline de representaciones: reproducir el protocolo de la model card en una GPU consumer (RTX 3090, ~5,4 GB de pico de VRAM) como linea base para otros operadores de atencion de NeuralOps.
- Analisis de robustez de cabeza de clasificacion binaria: usar la cabeza entrenada para estudiar calibracion y entropia cruzada de validacion (0,7462 frente a 0,2428 del profesor) en datos SST-2.
- Base para experimentos de extrapolacion de longitud: al tener complejidad subcuadratica, permite probes de escalado de secuencia mas alla de los 512 tokens de BERT-Base (no validado en la model card), aun reconociendo su limitada precision actual.

## Benchmarks y rendimiento

Evaluacion sobre el split de validacion de GLUE SST-2 (872 muestras de clasificacion binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante `simple_ssm` pre-KD | Modelo destilado publicado | Delta |
|---|---|---|---|---|
| Precision SST-2 | 91,63 % | 50,00 % | 61,58 % | +11,58 puntos sobre pre-KD; -30,05 puntos frente al profesor |
| Entropia cruzada de validacion | 0,2428 | Sin calibrar | 0,7462 | Convergido segun la model card |

Telemetria de entrenamiento declarada en la model card: 48,9 s en RTX 3090, 393 pasos de optimizacion, 65 805,6 tokens/s, 5432 MB de VRAM pico. No hay otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparativas con otras sondas SSM en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por la arquitectura (BERT-Base 110 M, FP16), el modelo completo requiere tipicamente 1-2 GB de VRAM en inferencia por lotes pequenos, pero no esta medido.
- El equipo de entrenamiento reportado es una NVIDIA GeForce RTX 3090 (24 GB), con pico de 5432 MB durante la destilacion.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con >= 4 GB de VRAM (p. ej., RTX 3060, RTX 4070, RTX 4090), aunque no se han publicado mediciones de inferencia concretas.
- GPU profesional recomendadas: no disponible (no se han publicado pruebas en A100/H100).
- Opciones de despliegue: `neuralops` mediante `load_surgeried_model("tahamajs/bert-simple-ssm-sst2")` o `load_pretrained_bert(attention_type="simple_ssm", task="sequence-classification", hf_org="tahamajs")`, o Hugging Face Transformers con `AutoModelForSequenceClassification` y `trust_remote_code=True`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos no es GGUF y el modelo usa codigo remoto.
- Latencia y throughput inferidos: no disponibles. La model card solo publica throughput de entrenamiento (65 805,6 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Mecanismo de atencion | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-simple-ssm-sst2` | 110 M (base congelada) + ~55 MB de pesos de atencion | `simple_ssm` subcuadratico | 61,58 % | MIT | Hugging Face, codigo remoto |
| `google-bert/bert-base-uncased` | 110 M | Atencion cuadratica estandar | 91,63 % como profesor en esta evaluacion | Apache 2.0 | Hugging Face |
| Otras sondas de NeuralOps "attention zoo" | No disponible | `simple_ssm` y variantes subcuadraticas | No disponible | MIT (segun la licencia del repo NeuralOps) | GitHub / Hugging Face |
| Clasificadores SST-2 tipicos derivados de BERT-Base | 110 M | Atencion cuadratica estandar | No disponible en la informacion proporcionada | No disponible | Hugging Face |

## Limitaciones y advertencias

- Precision baja: 61,58 % en SST-2 frente al 91,63 % del profesor BERT-Base; una brecha de 30 puntos percentiles sobre el baseline, y solo 11,58 puntos por encima del azar (50 %). No es un modelo apto para produccion de clasificacion de sentimiento.
- Calibracion pobre: entropia cruzada de validacion de 0,7462 frente a 0,2428 del profesor, lo que implica logits poco fiables.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- Dependencia de codigo remoto (`trust_remote_code=True`) para cargar pesos modulares sobre BERT-Base; implica confiar en el codigo del repositorio y disponer de los pesos base de `bert-base-uncased`.
- Requiere `neuralops` o Transformers con shim de `modeling_neuralops_bert.py`; no hay conversion a GGUF ni soporte de runtimes de produccion como vLLM, TGI o llama.cpp documentados.
- No se ha medido la extrapolacion de longitud; la ventaja teorica O(N) u O(N log N) no esta validada empiricamente en esta ficha.
- El repositorio tiene 0.0 GB declarados en el Hub y 38 descargas, lo que sugiere un proyecto muy reciente y poco validado por terceros.
- Riesgo de sesgos y alucinacion: no aplica a alucinacion generativa porque solo produce dos logits de clasificacion; los sesgos linguisticos heredados de BERT-Base en ingles no se han auditado.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero la combinacion con pesos de `bert-base-uncased` (Apache 2.0) impone cumplir tambien la licencia base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-simple-ssm-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Organizacion Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigacion: https://hooshaai.substack.com/
- Cita alternativa indicada en la model card: https://huggingface.co/Hooshaai/bert-simple-ssm-sst2
