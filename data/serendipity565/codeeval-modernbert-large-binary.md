# Serendipity565/codeeval-modernbert-large-binary

## Resumen

CodeEval ModernBERT-large Binary es un clasificador binario de codigo que distingue entre codigo generado por humanos y codigo generado por IA. Lo desarrolla el usuario Serendipity565 y se obtiene mediante ajuste fino del backbone `answerdotai/ModernBERT-large` sobre el conjunto completo `project-droid/DroidCollection`, siguiendo el paradigma Droid descrito en Orel et al. (EMNLP 2025, arXiv:2507.10583). El modelo resuelve un problema cada vez mas relevante en entornos academicos y de contratacion: detectar si un fragmento de codigo ha sido producido o refinado por un modelo generativo.

Arquitectonicamente es un transformer encoder de 395 millones de parametros con 28 capas y `hidden_size` de 1024, al que se anaden masked mean pooling y una cabeza de clasificacion de dos capas (`Linear(1024, 256)`, ReLU, `Linear(256, 2)`). El checkpoint va acompanado de calibracion post-hoc mediante Temperature Scaling con `T = 0.764778`, lo que reduce el error de calibracion esperado de 0.0178 a 0.0061.

Su relevancia practica radica en el rendimiento reportado sobre el test reservado de 105.820 muestras: 98,25 % de exactitud y macro-F1, ROC-AUC de 0,9969 y una tasa de falsos positivos sobre codigo humano del 1,18 %. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en pipelines de evaluacion y revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) + masked mean pooling + MLP de clasificacion |
| Parametros totales | 395 M (backbone); el repositorio ocupa 1,6 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | code (codigo fuente; idiomas naturales no especificados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (inferido del tamano del repo, no confirmado en la model card) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-large` (revision `45bb4654a4d5aaff24dd11d4781fa46d39bf8c13`), un encoder transformer de 28 capas con `hidden_size=1024` y 395 millones de parametros. Sobre las representaciones del backbone se aplica masked mean pooling, seguido de `Linear(1024, 256)`, activacion ReLU y `Linear(256, 2)` para la clasificacion binaria. Las etiquetas se definen como `0 = HUMAN_GENERATED` y `1 = AI_GENERATED`, agrupando en esta ultima las categorias `MACHINE_GENERATED`, `MACHINE_REFINED` y `MACHINE_GENERATED_ADVERSARIAL` del dataset Droid.

El entrenamiento se realizo sobre el conjunto completo `project-droid/DroidCollection`, con 845.512 muestras de entrenamiento, 105.787 de validacion y 105.820 de test. La funcion de perdida combina `CrossEntropyLoss` con `label_smoothing=0.05` y ponderacion de clase `human_weight=1.122`, mas un termino `0.1 * BatchHardSoftMarginTripletLoss` que refuerza la separacion en el espacio de embeddings. El mejor checkpoint corresponde a la epoca 4, paso 52.000 (`modernbert-binary-20261230-31e1f6b9a20c`). Se aplico Temperature Scaling post-hoc con `T = 0.764778`. No se menciona en la informacion disponible el uso de RLHF ni de DPO.

## Capacidades

- Clasificacion binaria de fragmentos de codigo: humano frente a generado por IA.
- Deteccion de codigo generado por maquina en su forma directa (`MACHINE_GENERATED`).
- Deteccion de codigo refinado por maquina (`MACHINE_REFINED`), con 98,65 % de recall reportado.
- Deteccion de codigo generado de forma adversarial (`MACHINE_GENERATED_ADVERSARIAL`), con 95,05 % de recall.
- Salidas calibradas probabilisticamente gracias al Temperature Scaling, adecuadas para umbralizacion operativa.
- No se documentan capacidades de generacion de texto, razonamiento, tool calling, agentes ni vision; es exclusivamente un modelo de clasificacion.

## Casos de uso

- Revision academica de entregas: puntuar automaticamente fragmentos de codigo entregados en asignaturas o trabajos de fin de grado y marcar aquellos con probabilidad alta de generacion por IA antes de la revision humana.
- Filtrado de datasets para entrenamiento: depurar corpus de codigo procedente de repositorios o foros eliminando o etiquetando muestras sinteticas antes de usarlas en el entrenamiento de otros modelos.
- Analisis de contribuciones en repositorios: procesar commits o pull requests en lote y asignar una puntuacion de generacion por IA a cada diff para informes de procedencia.
- Plataformas de contratacion tecnica: usar la probabilidad calibrada como senal adicional en pruebas de codificacion, con umbrales conservadores para limitar falsos positivos sobre codigo humano.
- Auditoria de calidad de benchmark de codigo: detectar contaminacion por soluciones generadas en conjuntos de evaluacion propios antes de publicar resultados.
- Control de plagio y consistencia estilistica en equipos: integrar el clasificador en un pipeline de revision para priorizar manualmente las contribuciones con mayor probabilidad de origen sintetico.
- Investigacion sobre deteccion de codigo generado: reutilizar el checkpoint como linea base (98,25 % de macro-F1, ROC-AUC 0,9969) en experimentos con conjuntos propios o variantes adversariales.

## Benchmarks y rendimiento

Resultados sobre el test reservado de 105.820 muestras con calibracion `T = 0,765`.

| Metrica | Valor |
|---|---|
| Accuracy | 98,25 % |
| Macro-F1 | 98,25 % |
| ROC-AUC | 0,9969 |
| Tasa de falsos positivos sobre codigo humano | 1,18 % |
| Tasa de falsos positivos (umbral >=80 %) | 0,90 % |
| Tasa de falsos positivos (umbral >=95 %) | 0,61 % |
| Recall global sobre codigo IA | 97,75 % |
| Recall `MACHINE_GENERATED` | 98,94 % |
| Recall `MACHINE_REFINED` | 98,65 % |
| Recall `MACHINE_GENERATED_ADVERSARIAL` | 95,05 % |
| ECE (10 bins) antes de calibracion | 0,0178 |
| ECE (10 bins) tras calibracion | 0,0061 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de tareas generativas, al no ser un modelo generativo.

## Requisitos de hardware

- Inferencia en precision completa (fp32): aproximadamente 1,6 GB de pesos, con unos 4 GB de VRAM necesarios teniendo en cuenta activaciones y overhead del runtime.
- En fp16/bf16 los pesos ocupan en torno a 0,8 GB, por lo que el modelo entra holgadamente en cualquier GPU de consumo con 8 GB o mas (RTX 3060, RTX 4060, RTX 3060 Ti).
- Activaciones dependen de la longitud de los fragmentos de codigo; con secuencias largas conviene comprobar el pico de memoria.
- GPU recomendadas para produccion: L4, A10, A100, H100 para procesamiento por lotes a gran escala; tambien funciona en CPU para lotes pequenos.
- Opciones de despliegue: Transformers (PyTorch), vLLM no aplica de forma estandar por ser un encoder, y llama.cpp/Ollama solo si existen pesos GGUF; no se confirma en la informacion disponible que se hayan publicado conversiones GGUF. Para servicio HTTP puede envolverse con FastAPI.
- Throughput y latencia no se han publicado; al ser un encoder de 395 M con clasificacion simple se espera un throughput alto en GPU moderna, pero no hay cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeEval ModernBERT-large Binary | 395 M (backbone) | no disponible | Deteccion binaria de codigo IA | Apache 2.0 | Hugging Face |
| Base `answerdotai/ModernBERT-large` | 395 M | no disponible en esta ficha | Encoder general, sin cabeza de deteccion | Apache 2.0 | Hugging Face |
| Modelos Droid originales (Orel et al., EMNLP 2025) | no disponible | no disponible | Deteccion multiclase de codigo generado | no disponible | arXiv 2507.10583 |

No se dispone de cifras comparativas detalladas entre el checkpoint y los modelos originales del paradigma Droid en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo distingue dos clases, por lo que se pierde la granularidad multiclase del dataset original (generado, refinado, adversarial).
- El recall sobre codigo adversarial es el mas bajo del conjunto (95,05 %), de modo que variantes ofuscadas o editadas manualmente pueden escaparse.
- La tasa de falsos positivos del 1,18 % sobre codigo humano implica errores en un numero no despreciable de muestras cuando se despliega a gran escala; los umbrales deben elegirse por escenario.
- Solo se especifica el idioma `code`; el comportamiento con comentarios o documentacion en lenguas naturales no se documenta.
- No se publica informacion sobre sesgos, idiomas de programacion concretos ni longitud maxima de contexto soportada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se declara una politica de uso aceptable adicional.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha; es un checkpoint reciente sin validacion comunitaria extendida, por lo que conviene evaluarlo en datos propios antes de uso en produccion.
- No se confirma que existan conversiones GGUF ni cuantizaciones listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/Serendipity565/codeeval-modernbert-large-binary
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset: https://huggingface.co/datasets/project-droid/DroidCollection
- Paper (arXiv:2507.10583): https://arxiv.org/abs/2507.10583
