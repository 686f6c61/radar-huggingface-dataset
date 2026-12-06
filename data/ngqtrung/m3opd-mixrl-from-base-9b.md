# ngqtrung/M3OPD-MixRL-From-Base-9B

## Resumen

M3OPD-MixRL-From-Base-9B es un modelo multimodal de razonamiento desarrollado por Nguyen Quang Trung y colaboradores (autoria academica vinculada a la publicacion arXiv:2611.23034), publicado bajo el identificador ngqtrung en Hugging Face. Se trata de un ajuste fino del modelo base Qwen3.5-9B que combina destilacion on-policy multi-profesor y aprendizaje por refuerzo para tareas de razonamiento que involucran imagen y texto.

El modelo forma parte del recetario M3OPD-Reasoner, un conjunto de checkpoints que documenta un pipeline de post-entrenamiento abierto para razonamiento multimodal. Esta variante concreta es una linea base (baseline) del articulo: parte directamente de Qwen3.5-9B y aplica GSPO (una variante de optimizacion por politica) sobre el conjunto completo de prompts de M3OPD-RL-193K, sin etapa de SFT previa. El autor la presenta explicitamente como referencia comparativa, no como el modelo principal de la receta.

Con 9.409.813.744 parametros totales y un repositorio de 18,8 GB en formato safetensors, hereda la arquitectura, tokenizador, procesador y plantilla de chat de Qwen3.5-9B, por lo que puede ejecutarse en cualquier stack compatible con dicho modelo (Transformers, vLLM, SGLang). Su licencia Apache 2.0 facilita el uso comercial, aunque su relevancia practica es principalmente experimental dentro del ecosistema de investigacion en destilacion y RL multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.5-9B); pipeline image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa --max-model-len 40960 |
| Tipos de cuantizacion | no disponible (repo en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de aproximadamente 9.400 millones de parametros que procesa entradas de imagen y texto. La receta de post-entrenamiento de M3OPD-Reasoner combina destilacion on-policy con multiples profesores (multi-teacher on-policy distillation) y aprendizaje por refuerzo. En esta variante concreta, denominada MixRL from Base, se omite la etapa de SFT: se aplica GSPO directamente sobre Qwen3.5-9B usando todos los prompts del dataset M3OPD-RL-193K, con los hiperparametros de GSPO de los profesores de dominio.

Los datos de entrenamiento asociados son M3OPD-SFT-1.35M (1,35 millones de ejemplos de SFT, no usados en esta variante) y M3OPD-RL-193K (193 mil prompts de RL, usados en su totalidad). El entrenamiento y la evaluacion emplean la plantilla de chat nativa de Qwen3.5 con el modo de razonamiento activado, sin prompt de sistema y con una linea de formato de respuesta que solicita la respuesta final dentro de una caja (por ejemplo, `Put your final answer within \boxed{}.`). No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni detalles de RLHF/DPO mas alla del uso de GSPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento paso a paso con modo de razonamiento (thinking) activado por defecto en la plantilla de chat.
- Resolucion de problemas que requieren combinar informacion visual y textual.
- Formato de respuesta estructurado mediante instrucciones como `\boxed{}`.
- Compatibilidad con tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada de forma explicita.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio): vision confirmada por el pipeline image-text-to-text; audio no disponible.

## Casos de uso

- Investigacion en post-entrenamiento: sirve como linea base para comparar recetas de RL sin SFT frente a pipelines con SFT y destilacion multi-profesor, usando los checkpoints de la coleccion M3OPD-Reasoner.
- Razonamiento sobre documentos escaneados: el modelo puede recibir una imagen de un documento y generar una respuesta razonada en texto, util para prototipos de extraccion y analisis documental.
- Preguntas y respuestas sobre imagenes: al heredar el pipeline image-text-to-text de Qwen3.5, puede emplearse en tareas de VQA para prototipos academicos y demos.
- Evaluacion de destilacion on-policy: permite medir el impacto de aplicar GSPO directamente sobre el modelo base en los 193 mil prompts de M3OPD-RL-193K.
- Despliegue en infraestructura existente de Qwen3.5: al compartir arquitectura y tokenizador, se puede servir con vLLM o SGLang sin adaptaciones, usando `--max-model-len 40960` como en el ejemplo del autor.
- Reproduccion de experimentos: combinado con los datasets M3OPD-SFT-1.35M y M3OPD-RL-193K, permite reproducir o extender los resultados del articulo arXiv:2611.23034.
- Generacion de razonamiento con formato controlado: la instruccion de respuesta final en `\boxed{}` facilita la evaluacion automatica en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 9.400 millones de parametros en safetensors ocupa aproximadamente 18,8 GB en precision de 16 bits, por lo que requiere al menos 20-24 GB de VRAM para cargar los pesos, mas memoria adicional para el contexto y las imagenes.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar GPUs de 24 GB o mas (RTX 4090, A10G, L4 en configuraciones ajustadas) y GPUs de datacenter (A100, H100) para contextos largos o mayor throughput.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en 16 bits con contexto moderado; en GPUs de 16 GB requeriria cuantizacion, que no esta publicada en el repositorio.
- Opciones de despliegue: Transformers, vLLM (`vllm serve ngqtrung/M3OPD-MixRL-From-Base-9B --max-model-len 40960`) y SGLang, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| M3OPD-MixRL-From-Base-9B | 9,41 B | no disponible (ejemplo con 40960) | Apache 2.0 | Linea base de RL sin SFT sobre Qwen3.5-9B |
| Qwen3.5-9B (modelo base) | ~9 B | no disponible | Apache 2.0 (heredada) | Modelo base sin post-entrenamiento M3OPD |
| Otros checkpoints M3OPD-Reasoner | no disponible | no disponible | Apache 2.0 | Variantes de la misma receta (con SFT, destilacion multi-profesor) |

La comparacion con alternativas de otros autores no esta disponible en la informacion proporcionada. La referencia mas directa es el propio modelo base Qwen3.5-9B y los demas checkpoints de la coleccion M3OPD-Reasoner.

## Limitaciones y advertencias

- Es una linea base experimental, no el modelo principal de la receta; el autor lo indica explicitamente. No debe tratarse como un modelo listo para produccion sin evaluacion propia.
- Ausencia de etapa SFT: al entrenar solo con GSPO desde el modelo base, el formato de salida y la estabilidad pueden ser inferiores a los de variantes con SFT.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar Qwen3.5-9B, puede reproducir sesgos de su modelo base.
- Riesgo de alucinacion: no cuantificado; en tareas multimodales y de razonamiento el riesgo existe y no hay evaluacion publicada en la ficha.
- Limitaciones de contexto e idioma: la longitud de contexto no se declara en la model card y los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-9B.
- Requiere modo de razonamiento activado y el formato de respuesta con `\boxed{}` para reproducir el comportamiento de entrenamiento; usarlo de otra forma puede degradar los resultados.
- No hay variantes cuantizadas publicadas en el repositorio, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/M3OPD-MixRL-From-Base-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Articulo: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion M3OPD-Reasoner: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
