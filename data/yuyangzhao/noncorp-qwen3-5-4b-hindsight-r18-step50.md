# YuyangZhao/NonCorp-Qwen3.5-4B-Hindsight-r18-Step50

## Resumen

NonCorp-Qwen3.5-4B-Hindsight-r18-Step50 es un checkpoint de ajuste fino completo (full-parameter fine-tuning) derivado de Qwen/Qwen3.5-4B, publicado por el usuario YuyangZhao. Se trata de un artefacto intermedio de un experimento de aprendizaje por refuerzo orientado a la negociacion, concretamente el paso 50 del optimizador del experimento denominado "NonCorp Hindsight r18", en su variante de comprador (buyer checkpoint). No es un modelo final pulido para produccion, sino una instantanea de investigacion que documenta el estado del entrenamiento en un punto concreto.

El modelo hereda la arquitectura multimodal de Qwen3.5-4B (procesamiento de imagen y texto, pipeline image-text-to-text) y sus aproximadamente 5.170 millones de parametros en safetensors. El experimento emplea trayectorias de negociacion completadas para construir un banco de preguntas offline de modelado del oponente ("opponent modeling"), que se utiliza durante el aprendizaje por refuerzo. Este enfoque de "hindsight" sugiere el uso de informacion retrospectiva de las trayectorias para mejorar la senal de recompensa.

Su relevancia es fundamentalmente metodologica: ilustra una tecnica de RL aplicada a tareas de negociacion sobre un modelo base multimodal de tamano medio, con licencia Apache 2.0. Al tener cero descargas y cero likes en el momento de la consulta, y al ser un checkpoint intermedio (step 50), debe considerarse material de investigacion reproducible mas que un modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parametros totales | 5.174.964.736 (~5,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en safetensors; cuantizacion posterior posible via herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (export nativo de Hugging Face) + tokenizer |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto. Sobre esa base se aplico un ajuste fino completo (todos los parametros, no LoRA) dentro de un bucle de aprendizaje por refuerzo. El checkpoint corresponde al paso 50 del optimizador del experimento "NonCorp Hindsight r18", en su rama de comprador.

La innovacion metodologica descrita en la model card es la construccion de un banco de preguntas offline de modelado del oponente a partir de trayectorias de negociacion ya completadas (de ahi "hindsight"). Ese banco se emplea durante el RL, lo que sugiere un esquema de recompensa o evaluacion basado en predecir el comportamiento del oponente a partir de experiencias pasadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO adicional. El repositorio incluye un fichero SHA256SUMS con las sumas de verificacion de los siete ficheros nativos, y la SHA-256 de model.safetensors es db2b950016d9afd7722f98327a1001685537c982fb3ae55ccc1b4b6d8f3271d6.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun la arquitectura del modelo base.
- Comportamiento orientado a negociacion: el ajuste por RL se dirige a tareas de negociacion comprador-vendedor.
- Modelado del oponente: el entrenamiento "hindsight" busca que el modelo razone sobre el comportamiento del interlocutor.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible (probablemente heredado del base, pero no verificado).
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento (thinking): no confirmado para este checkpoint.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para negociacion: sirve como punto de control reproducible (step 50) para estudiar la evolucion del entrenamiento y comparar con checkpoints posteriores del mismo experimento.
- Analisis de modelado del oponente: permite evaluar como el modelo predice o anticipa las respuestas del interlocutor en escenarios de negociacion, gracias al banco de preguntas hindsight.
- Simulacion de agentes compradores: util para construir entornos de prueba donde un agente comprador negocia contra vendedores sinteticos y medir estrategias.
- Reproduccion de experimentos: al incluir SHA256SUMS y export nativo, facilita la verificacion de integridad y la replicacion de resultados en laboratorio.
- Punto de partida para ajuste posterior: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de inicializacion para nuevos experimentos de RL o SFT.
- Evaluacion comparativa de tecnicas de RL: util para contrastar el enfoque hindsight frente a otros esquemas de recompensa en tareas de negociacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp16/bf16): aproximadamente 10-11 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 16-24 GB.
- VRAM estimada con cuantizacion de 8 bits: en torno a 6-7 GB; con 4 bits: en torno a 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia en precision completa; RTX 4090 (24 GB) suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en tarjetas de 8 GB con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-Hindsight-r18-Step50 | ~5,17 mil millones | no disponible | Apache 2.0 | Hugging Face | Checkpoint intermedio de RL para negociacion |
| Qwen/Qwen3.5-4B (base) | ~4 mil millones (nominal) | no disponible | Apache 2.0 (segun base) | Hugging Face | Modelo base multimodal sin ajuste de negociacion |
| Alternativas de negociacion RL | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables directos en la informacion |

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 50), no un modelo final: su calidad puede ser inferior a la de checkpoints posteriores del mismo experimento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos, pero al derivar de un modelo base general puede heredar sesgos de este.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no especificados; el comportamiento multilingue no esta verificado.
- Longitud de contexto no disponible; no debe asumirse la del modelo base sin comprobacion.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B antes de uso comercial.
- Orientado a investigacion en negociacion; no se recomienda su uso en produccion sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-Hindsight-r18-Step50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision concreta del base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
