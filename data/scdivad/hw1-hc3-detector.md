# scdivad/hw1-hc3-detector

## Resumen

El modelo `scdivad/hw1-hc3-detector` es un clasificador binario de texto disenado para distinguir entre respuestas generadas por humanos y respuestas generadas por inteligencias artificiales. Lo desarrolla el usuario scdivad como parte de un trabajo academico (el prefijo "hw1" sugiere una primera tarea de un curso) y se publica en Hugging Face bajo la libreria transformers. Se trata de un fine-tuning del encoder `sentence-transformers/all-MiniLM-L6-v2`, un transformer BERT-like de 22,7 millones de parametros, adaptado a la tarea de clasificacion de secuencias.

El problema que aborda es la deteccion de texto sintetico, un area de creciente interes tanto para la moderacion de contenido como para la integridad academica y la verificacion editorial. El modelo se entrena sobre el dataset HC3 (Hello-SimpleAI/HC3), un corpus que empareja respuestas humanas y respuestas de ChatGPT sobre las mismas preguntas, lo que permite un aprendizaje supervisado directo de las diferencias estilisticas entre ambas fuentes.

La relevancia actual del modelo es limitada: cuenta con 8 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas soportados, y su model card es extremadamente escueta. Su interes es principalmente como referencia de un fine-tuning eficiente sobre un encoder pequeno, con una mejora sustancial de accuracy reportada (de 0,8449 en la linea base a 0,9876 tras el ajuste fino).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-like (MiniLM), fine-tuning para clasificacion de secuencias |
| Parametros totales | 22.713.986 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base MiniLM soporta 256 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Dataset de entrenamiento | Hello-SimpleAI/HC3 |
| Tamano del repositorio | 0,1 GB |
| Tarea | text-classification (deteccion binaria humano/IA) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de tipo BERT, concretamente el MiniLM de sentence-transformers, que cuenta con 22,7 millones de parametros y esta optimizado para eficiencia en inferencia. Sobre esta base se anade una cabeza de clasificacion de secuencias y se realiza un fine-tuning supervisado sobre el dataset HC3, que contiene pares de respuestas humanas y generadas por ChatGPT a preguntas de diversos dominios (preguntas abiertas, QA, etc.).

La model card unicamente reporta resultados de evaluacion: una linea base con embeddings congelados y regresion logistica alcanza 0,8449 de accuracy en test, mientras que el modelo fine-tuneado llega a 0,9876. No se especifican detalles sobre el numero de tokens de entrenamiento, la composicion exacta del split, el uso de RLHF/DPO (poco probable en un encoder de clasificacion) ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se documenta el proceso de preprocesado, la longitud maxima de secuencia empleada ni la estrategia de congelacion de capas.

## Capacidades

- Clasificacion binaria de texto: distingue entre texto generado por humanos y texto generado por IA.
- Deteccion de texto sintetico en respuestas a preguntas, segun el dominio cubierto por HC3.
- Inferencia eficiente gracias al reducido tamano del encoder (22,7 M de parametros).
- Compatible con pipelines de `transformers` para `text-classification`.
- Compatible con Text Embeddings Inference (TEI) y endpoints, segun los tags del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Moderacion de contenido en foros y plataformas: el clasificador puede filtrar respuestas sospechosas de ser generadas por IA antes de su publicacion, usando la salida binaria del modelo como senal de revision.
- Integridad academica: analisis de respuestas de alumnos en entornos de evaluacion remota para detectar posibles respuestas generadas por asistentes conversacionales, siempre como indicio y no como prueba definitiva.
- Verificacion editorial: triaje de comentarios o articulos enviados por colaboradores para senalar contenido potencialmente sintetico antes de la revision humana.
- Investigacion sobre deteccion de IA: uso como linea base reproducible sobre HC3 para comparar con detectores mas grandes o con enfoques zero-shot.
- Filtrado de datasets: limpieza de corpus recolectados de la web para separar texto humano de texto generado por modelos, reduciendo contaminacion en datos de entrenamiento.
- Clasificacion por lotes en pipelines de datos: al ser un encoder pequeno, puede procesar grandes volumenes de texto en CPU o GPU modestas dentro de un pipeline de preprocesado.
- Prototipado rapido: punto de partida para experimentos de deteccion en dominios especificos mediante reentrenamiento sobre datos propios.

## Benchmarks y rendimiento

| Modelo | Test accuracy |
|---|---|
| Baseline (embeddings congelados + regresion logistica) | 0,8449 |
| Fine-tuned (este modelo) | 0,9876 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 M de parametros, aproximadamente 91 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares; incluso en Raspberry Pi o entornos sin GPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (TEI), endpoints de Hugging Face; llama.cpp y Ollama no aplican directamente al ser un encoder de clasificacion, aunque podrian convertirse a GGUF con herramientas de conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scdivad/hw1-hc3-detector | 22,7 M | no disponible | no disponible | Hugging Face (8 descargas) | Fine-tuning sobre MiniLM, accuracy 0,9876 en HC3 |
| Hello-SimpleAI/chatgpt-detector-roberta | no disponible | no disponible | no disponible | Hugging Face | Detector basado en RoBERTa sobre el mismo dataset HC3 |
| OpenAI RoBERTa-based detector (GPT-2 output detector) | 125 M (RoBERTa base) | 512 tokens | MIT (segun repositorio original) | GitHub / Hugging Face | Detector clasico entrenado sobre salidas de GPT-2 |

La comparativa se limita a detectores publicos de la misma categoria; no se dispone de datos de rendimiento comparables en la informacion proporcionada para los modelos alternativos.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial esta permitido; debe contactarse con el autor antes de usarlo en produccion.
- No se declaran idiomas soportados; el entrenamiento sobre HC3 (mayoritariamente en ingles) sugiere un rendimiento limitado en castellano u otros idiomas.
- Riesgo de alucinacion y falsos positivos: como todo detector de texto IA, puede clasificar erróneamente texto humano como sintetico, especialmente en estilos formales o muy estructurados.
- Sesgo de dominio: el modelo se entrena sobre respuestas de ChatGPT en HC3; su rendimiento puede degradarse frente a texto generado por otros modelos (Claude, Llama, Gemini) o en dominios no representados.
- Longitud de contexto limitada por el modelo base MiniLM (habitualmente 256 tokens); textos mas largos requeriran truncamiento o segmentacion.
- El modelo tiene un uso muy reducido (8 descargas) y no ha sido validado de forma independiente; no debe usarse como unica evidencia en decisiones de integridad academica o moderacion.
- No se documentan sesgos demograficos ni linguisticos especificos, pero al ser un fine-tuning sobre un corpus concreto, hereda los sesgos de dicho corpus.
- La fecha de creacion indicada (2026-09-29) es posterior a la fecha actual de consulta, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/scdivad/hw1-hc3-detector
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
