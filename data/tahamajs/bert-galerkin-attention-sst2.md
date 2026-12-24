# tahamajs/bert-galerkin-attention-sst2

## Resumen
`tahamajs/bert-galerkin-attention-sst2` es un checkpoint de clasificación de sentimiento (SST-2) creado por Taha Majlesi sobre `google-bert/bert-base-uncased`. La particularidad es que sustituye los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo denominado `galerkin_attention`, integrado en la librería NeuralOps y orientado a complejidad subcuadrática ($O(N)$ o $O(N \log N)$) frente al $O(N^2)$ estándar. El modelo base mantiene 110 millones de parámetros; el repositorio publica solo los pesos de atención y la cabeza de clasificación en FP16 (~55 MB) mediante la convención `attention_only_fp16`.

El entrenamiento se realizó con el protocolo "NeuralOps Cached Representation Distillation", que alinea representaciones de forma offline y evita reservar VRAM para el modelo profesor. La ejecución se llevó a cabo en una NVIDIA GeForce RTX 3090 de 24 GB durante 50,9 s y 225 pasos de optimización, con un pico de 13.512 MB de VRAM y un throughput de 36.208,7 tokens/s. El resultado reportado es 84,63 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor BERT-base y el 43,58 % del estudiante antes de destilación.

Su relevancia es metodológica más que de rendimiento: demuestra que se puede sustituir el mecanismo de atención en todas las capas mediante pesos modulares de ~55 MB, sin redistribuir los 450 MB del modelo base congelado, y documenta el coste y la brecha de calidad del proceso de destilación. No obstante, el resultado queda 7 puntos por debajo del profesor y el alcance se limita a clasificación binaria de sentimiento en inglés, por lo que debe evaluarse como una prueba de concepto de integración de atención subcuadrática y no como un clasificador de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT, 12 capas, con atencion `galerkin_attention` sustituyendo atencion softmax cuadratica |
| Parametros totales | 110M en el modelo base (BERT-base); pesos del repositorio: solo atencion + cabeza de clasificacion, ~55 MB en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de `bert-base-uncased`, no documentada en la model card) |
| Tipos de cuantizacion | FP16 en el repositorio (`attention_only_fp16`); no se documentan cuantizaciones adicionales |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`), cargados mediante shim de codigo remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento
El modelo parte de `bert-base-uncased` y reemplaza la atención estándar de cada una de las 12 capas por el mecanismo `galerkin_attention` de la librería NeuralOps, con complejidad operativa efectiva $O(N)$ o $O(N \log N)$. Los pesos base se mantienen congelados y se inicializan en tiempo de carga desde el modelo original de Hugging Face, mientras que el repositorio almacena únicamente los pesos de atención entrenados y la cabeza de clasificación en FP16. Este diseño reduce la descarga a ~55 MB frente a los ~450 MB de un checkpoint completo y exige `trust_remote_code=True` para ejecutar el código remoto que reconstruye el modelo.

El entrenamiento siguió el protocolo NeuralOps Cached Representation Distillation en dos etapas: alineación de subespacios ocultos (Stage 1) y ajuste con divergencia KL sobre logits más entropía cruzada de la tarea (Stage 2). Se realizaron 225 pasos en 50,9 s sobre una RTX 3090, con caché offline de representaciones del profesor para eliminar su coste de VRAM. El dataset es SST-2 dentro del benchmark GLUE (clasificación binaria de sentimiento en inglés). La model card no detalla el número de tokens de entrenamiento, la composición completa del corpus ni el uso de RLHF o DPO.

## Capacidades
- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos breves, tarea SST-2 de GLUE.
- Inferencia directa con `AutoModelForSequenceClassification` y `trust_remote_code=True`, y también mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert`.
- Carga modular: reconstrucción sobre BERT-base congelado aplicando solo los pesos de atención destilados.
- Atención subcuadrática como capacidades de eficiencia: la model card declara complejidad $O(N)$ o $O(N \log N)$ frente a $O(N^2)$.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento.
- Monolingüe en inglés; no se declaran capacidades multilingües adicionales.

## Casos de uso
- Clasificación de opiniones en inglés en prototipos: aplicar el modelo a reseñas cortas de productos o servicios para separar positivas de negativas durante la evaluación de una arquitectura de atención subcuadrática.
- Investigación comparativa de mecanismos de atención: servir de checkpoint de referencia frente a BERT-base estándar en experimentos que midan la brecha de calidad al sustituir la atención softmax.
- Pipe­lines de destilación con huella reducida: reutilizar el protocolo de destilación cacheada para producir variantes de atención especializada sin cargar el profesor en GPU, útil en entornos con una sola tarjeta de 24 GB.
- Pruebas de integración con la librería NeuralOps: validar la carga modular de pesos `attention_only_fp16` y la API `load_pretrained_bert` antes de escalar a modelos mayores del zoo.
- Clasificación de sentimiento en entornos con restricciones de disco o red: con ~55 MB de descarga y reconstrucción sobre BERT-base congelado, es adecuado para demos reproducibles y entornos CI con almacenamiento limitado.
- Análisis de escalado en secuencias largas: usado como base para experimentos que comparen consumo de memoria de la atención galerkin frente a atención cuadrática en lotes de entrada prolongados.

## Benchmarks y rendimiento

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilacion | Modelo destilado | Delta |
|---|:---:|:---:|:---:|:---:|
| Accuracy GLUE SST-2 (validacion, 872 muestras) | 91,63 % | 43,58 % | 84,63 % | +41,06 puntos |
| Entropia cruzada de validacion | 0,2428 | no calibrada | 0,4392 | convergido |

Telemetría de entrenamiento reportada: RTX 3090 de 24 GB, 50,9 s, 225 pasos, 36.208,7 tokens/s, pico de 13.512 MB de VRAM. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas.

## Requisitos de hardware
- Inferencia en FP16 con el modelo reconstruido (BERT-base completo + atención sustituida): se estima un consumo en torno a 1-2 GB de VRAM para lotes pequeños, coherente con un modelo de 110M parámetros; no se proporciona medida específica de inferencia en la model card.
- GPU recomendadas: el entrenamiento y la destilación se ejecutaron en una RTX 3090 (24 GB); no se documentan pruebas en A100, H100 ni otras tarjetas.
- Compatibilidad con GPU de consumo: sí; el pico de entrenamiento reportado es de 13.512 MB, por lo que cabe en tarjetas de 16 GB o superiores y en tarjetas de 8-12 GB con lotes reducidos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` y `trust_remote_code=True`, o la API `neuralops.hub` (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors de atención no es compatible con GGUF sin conversión adicional.
- Latencia y throughput: solo se reporta el throughput de entrenamiento (36.208,7 tokens/s en RTX 3090); no hay cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-galerkin-attention-sst2` | 110M (base), pesos de atencion ~55 MB | no disponible | 84,63 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `google-bert/bert-base-uncased` (fine-tune SST-2, profesor) | 110M | 512 tokens (BERT-base) | 91,63 % | Apache 2.0 | Hugging Face |
| BERT-base con fine-tune estándar SST-2 | 110M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de sentimiento SST-2 en inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el propio profesor: el estudiante con `galerkin_attention` pierde 7,00 puntos de accuracy y duplica aproximadamente la entropía cruzada de validación (0,4392 frente a 0,2428), lo que indica una degradación cuantificable pese a la mejora en complejidad asintótica de atención.

## Limitaciones y advertencias
- Brecha de calidad frente al profesor: 84,63 % frente a 91,63 % en SST-2; la model card clasifica el resultado como "Strong (>=80 %)", pero no es equivalente al modelo base.
- Alcance restringido: solo clasificación binaria de sentimiento en inglés; no debe esperarse buen comportamiento en otras tareas, dominios o idiomas.
- El estudiante pre-destilación obtenía 43,58 %, lo que muestra que la destilación es determinante y que una mala configuración de entrenamiento degrada el modelo por debajo del azar cercano.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; debe auditarse el shim `modeling_neuralops_bert.py` antes de usarlo en producción.
- El repositorio no contiene los pesos base completos: la reconstrucción depende de descargar `bert-base-uncased` y de la librería NeuralOps; un fallo en esa dependencia deja el modelo inoperativo.
- No se documentan sesgos, evaluación adversarial, robustez fuera de dominio ni calibración; la entropía cruzada de 0,4392 frente a 0,2428 del profesor sugiere confianza menor en las predicciones.
- Licencia MIT, favorable para uso comercial, pero la model card no incluye avisos de responsabilidad ni limitaciones adicionales; el uso en producción debería acompañarse de una evaluación propia en el dominio objetivo.
- La carburación (card) muestra enlaces y citas inconsistentes (referencias a una organización "Hooshaai" distinta del autor del repositorio), lo que conviene verificar antes de citar el trabajo.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/bert-galerkin-attention-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del repositorio: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organizacion Hoosha AI en Hugging Face (referenciada en la model card): https://huggingface.co/Hooshaai
- GitHub de Hoosha AI (referenciado en la model card): https://github.com/Hooshaai
- Blog de investigacion (referenciado en la model card): https://hooshaai.substack.com
