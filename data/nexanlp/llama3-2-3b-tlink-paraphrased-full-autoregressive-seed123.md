# NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed123

## Resumen

`NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed123` es un ajuste fino completo (full-parameter fine-tuning) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por NexaNLP. El modelo esta especializado en clasificacion de relaciones temporales sobre texto clinico: recibe una instruccion junto con un par de eventos o menciones y devuelve una de cuatro etiquetas (`BEFORE`, `AFTER`, `OTHER`, `NONE`).

El entrenamiento se realizo sobre dos conjuntos de datos derivados de TLINK (`fahmidiqbal/tlink_paraphrased_training` y `fahmidiqbal/tlink_paraphrased_gen_datasets`), con formulacion autoregresiva de la respuesta. El repositorio pesa 6,4 GB y contiene 3.212.749.824 parametros en formato safetensors, coherente con el modelo base Llama 3.2 3B Instruct. El autor indica que ni los datos originales ni el texto clinico en bruto se redistribuyen en el repositorio.

Su relevancia es acotada y practica: sirve como ejemplo reproducible de adaptacion de un modelo instructivo generalista de 3B a una tarea de extraccion estructurada en el dominio biomedico, con evaluacion separada en siete condiciones de test. No es un modelo de proposito general, sino una sonda especializada que conserva la arquitectura y la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, fine-tuning completo) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la model card; el repositorio publica safetensors en precision de entrenamiento |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base es multilingue) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamano del repo: 6,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica un ajuste fino de todos los parametros (full-parameter fine-tuning), no un adaptador LoRA. La tarea se plantea de forma autoregresiva: la entrada es el texto del dataset con instruccion y el objetivo es una de las cuatro etiquetas de relacion temporal (`BEFORE`, `AFTER`, `OTHER`, `NONE`). El nombre del repositorio incluye el sufijo `seed123`, lo que indica una ejecucion con semilla 123; no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

No se describen innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, arquitecturas hibridas, etc.). El autor remite a `training_summary.json` y al directorio `evaluation/` del repositorio para los detalles de entrenamiento y las siete condiciones de test separadas, pero esos ficheros no forman parte de la informacion proporcionada.

## Capacidades

- Clasificacion de relaciones temporales en texto clinico con cuatro etiquetas: `BEFORE`, `AFTER`, `OTHER` y `NONE`.
- Generacion de texto autoregresiva en formato conversacional, heredada del modelo base Instruct.
- Seguimiento de instrucciones en formato prompt, ya que el dataset de entrenamiento esta formulado "with-instruction".
- Capacidad multilingue potencial heredada de Llama 3.2, aunque no declarada ni evaluada en esta ficha.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo de pensamiento: no disponible / no documentado para este ajuste.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Extraccion de lineas temporales en informes clinicos: dado un par de eventos mencionados en una historia clinica, el modelo devuelve si uno precede, sigue, es otro tipo de relacion o no tiene relacion temporal con el otro, lo que permite construir grafos temporales de paciente.
- Anonimizacion y normalizacion de notas clinicas: usar la etiqueta temporal como paso previo para ordenar cronologicamente episodios antes de resumir o redactar un alta.
- Investigacion en NLP clinico: servir como baseline reproducible de un modelo de 3B ajustado a la tarea TLINK, comparando semillas y variantes de parafraseo del dataset.
- Sistemas de alerta clinica: ordenar eventos (ingresos, administraciones de farmacos, pruebas) para detectar secuencias anomalas, aprovechando que la salida es una etiqueta cerrada y facil de validar.
- Integracion en pipelines de anotacion semiautomatica: el modelo propone la etiqueta temporal y un revisor humano la confirma, reduciendo el coste de anotacion en corpus biomedicos.
- Evaluacion de robustez a parafraseo: al haberse entrenado sobre datos parafraseados, permite estudiar como varia la precision de un LLM pequeno ante reformulaciones del mismo par de eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un directorio `evaluation/` con siete condiciones de test separadas, pero los valores numericos no estan incluidos en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6-8 GB solo para pesos, mas overhead de contexto y activaciones; en la practica, 12-16 GB para comodidad.
- En cuantizacion de 8 bits: en torno a 4-5 GB de VRAM; en 4 bits: en torno a 2,5-3,5 GB.
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, A10, L4, A100, H100). Cabe en GPU de consumo como RTX 3060 de 12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: al ser un Llama 3.2 3B estandar en safetensors, es compatible con vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y transformers. No se documentan configuraciones especificas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed123 | 3,21B | no disponible | Clasificacion temporal clinica (TLINK) | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en esta ficha | Instrucciones generales | llama3.2 | Hugging Face (modelo base) |
| Llama 3.2 1B Instruct | 1,24B | no disponible en esta ficha | Instrucciones generales | llama3.2 | Hugging Face |
| Otros ajustes TLINK sobre Llama 3.2 | no disponible | no disponible | Clasificacion temporal clinica | llama3.2 | no disponible |

La comparativa se limita al modelo base y a la familia Llama 3.2; no se dispone de datos de rendimiento de ajustes TLINK alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una tarea cerrada de cuatro etiquetas; su uso fuera de la clasificacion temporal clinica degradara la calidad de forma previsible.
- No se han publicado metricas de evaluacion en la informacion disponible, por lo que no es posible estimar su precision real frente al modelo base.
- Riesgo de alucinacion: aunque la salida esperada es una etiqueta cerrada, el modelo puede generar texto libre si el prompt no restringe el formato; se recomienda validacion estricta de la salida.
- Sesgos: al entrenarse sobre un dataset clinico concreto (`fahmidiqbal/tlink_paraphrased_*`), puede heredar sesgos de dominio, de idioma y de distribucion de etiquetas del corpus; no se documenta analisis de sesgo.
- La model card no declara idiomas soportados; el comportamiento en castellano no esta verificado.
- Restricciones de licencia: la licencia llama3.2 (Llama 3.2 Community License) impone condiciones de uso comercial, atribucion y politicas de uso aceptable; es necesario revisar el texto completo antes de desplegar en produccion.
- El autor indica que no redistribuye los datos originales ni el texto clinico en bruto, lo que limita la reproducibilidad completa del entrenamiento.
- El repositorio tiene 32 descargas y 0 likes, lo que sugiere un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-tlink-paraphrased-full-autoregressive-seed123
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/tlink_paraphrased_training
- Dataset de generacion: https://huggingface.co/datasets/fahmidiqbal/tlink_paraphrased_gen_datasets
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
