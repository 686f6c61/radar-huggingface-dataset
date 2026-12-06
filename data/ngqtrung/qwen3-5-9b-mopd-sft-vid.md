# ngqtrung/Qwen3.5-9B-MOPD-SFT-vid

## Resumen

M3OPD-Warmup-SFT-Video-9B es un ajuste fino supervisado (SFT) de Qwen3.5-9B desarrollado por Nguyen Quang Trung (usuario ngqtrung) como parte de la receta de entrenamiento del proyecto M3OPD-Reasoner, un trabajo de investigacion sobre post-entrenamiento de razonamiento multimodal mediante destilacion on-policy con multiples profesores. El modelo parte de Qwen3.5-9B y se entrena con ajuste fino de parametros completos sobre el subconjunto de video del dataset M3OPD-SFT-1.35M, con 9.409.813.744 parametros y pesos en safetensors.

Su funcion dentro de la receta es acotada y concreta: sirve como modelo de calentamiento (warm-up) para el dominio de video. A partir de este checkpoint se aplica GSPO (una variante de optimizacion de politica de grupo) para obtener el profesor de calentamiento de ese dominio (M3OPD-Warmup-Teacher-*-9B), que despues se usa en la destilacion on-policy multi-profesor. La receta principal del paper no emplea SFT, por lo que este modelo debe entenderse como una pieza intermedia de un pipeline de investigacion, no como un asistente multimodal de proposito general.

Es relevante ahora porque el ecosistema de modelos multimodales abiertos con razonamiento explicito esta creciendo y las recetas de post-entrenamiento reproducibles son escasas. Este checkpoint hace publica una etapa intermedia de un pipeline de destilacion multi-profesor, con arquitectura, tokenizador, procesador y plantilla de chat identicos a Qwen3.5-9B, lo que permite ejecutarlo con las mismas herramientas (Transformers, vLLM, SGLang) y comparar etapas del proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (herencia de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 40960` |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura, el tokenizador, el procesador y la plantilla de chat de Qwen3.5-9B, por lo que se ejecuta en cualquier entorno que soporte el modelo base (Transformers, vLLM, SGLang). El pipeline declarado es image-text-to-text, con capacidad de entrada de imagen y video y razonamiento multimodal. No se detallan en la informacion disponible el numero de capas, la dimension oculta, el mecanismo de atencion ni el diseno del codificador visual.

El entrenamiento es un ajuste fino supervisado de parametros completos sobre la carpeta `video` del dataset M3OPD-SFT-1.35M. Un detalle metodologico relevante: para cada pregunta de video se generaron dos trazas con Qwen3.8-Flash-Next y el dataset conserva la primera de ellas, mientras que esta ejecucion de SFT se entreno con las dos. La evaluacion y el entrenamiento usan la plantilla de chat nativa de Qwen3.5 con modo thinking activado, sin system prompt y con una linea de formato de respuesta tras la pregunta (por ejemplo, la instruccion de colocar la respuesta final en una caja `\boxed{}`). Como paso posterior, la aplicacion de GSPO sobre este checkpoint produce el profesor de calentamiento del dominio de video. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo etapas de RLHF o DPO en esta fase.

## Capacidades

- Razonamiento multimodal sobre video: el modelo se entrena especificamente sobre preguntas y respuestas de video, con trazas de razonamiento generadas por un modelo profesor.
- Razonamiento con modo thinking: la receta activa el modo de pensamiento de Qwen3.5 y espera una respuesta final formateada en `\boxed{}`.
- Entrada de imagen y texto: el pipeline declarado es image-text-to-text, con soporte de imagenes heredado del modelo base.
- Generacion de texto y respuesta conversacional: la etiqueta `conversational` y la plantilla de chat nativa permiten uso en dialogos multi-turno.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion on-policy: el modelo sirve como punto de partida reproducible para aplicar GSPO y generar el profesor de calentamiento del dominio de video, permitiendo replicar o auditar la receta del paper M3OPD-Reasoner.
- Analisis de video con razonamiento explicito: dado un clip y una pregunta, el modelo produce una traza de razonamiento y una respuesta final delimitada, util para tareas de comprension de video donde se quiere inspeccionar el proceso de razonamiento.
- Generacion de datos sinteticos de razonamiento: al ser un modelo afinado sobre trazas de un profesor, puede emplearse para producir nuevas trazas de video que alimenten pipelines de destilacion o de evaluacion de datos.
- Comparacion de etapas de entrenamiento: al compartir arquitectura y tokenizador con Qwen3.5-9B y con el resto de checkpoints de la coleccion M3OPD-Reasoner, permite medir el efecto aislado del calentamiento SFT frente a la receta principal sin SFT.
- Base para ajuste fino de dominio en video: equipos que necesiten un modelo de 9B con razonamiento multimodal pueden partir de este checkpoint en lugar del base, con la ventaja de haber visto datos de video etiquetados con trazas de razonamiento.
- Despliegue en infraestructura existente de Qwen3.5: al ser compatible con Transformers, vLLM y SGLang, se puede servir con la misma configuracion que el modelo base, por ejemplo con `vllm serve` y una longitud maxima de 40960 tokens.
- Evaluacion de robustez multimodal: util como sujeto de pruebas en estudios sobre alucinacion en razonamiento de video, ya que el formato de respuesta final en `\boxed{}` facilita la evaluacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors en precision de 16 bits, los 9.409.813.744 parametros ocupan aproximadamente 18,8 GB, que coincide con el tamano del repositorio; a esa cifra hay que sumar la memoria de la cache KV y del procesador visual, por lo que se recomienda al menos 24 GB para contextos cortos.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas en el repositorio; para reducir VRAM habria que generar cuantizaciones propias a partir de los pesos safetensors.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para contextos largos y despliegue con vLLM o SGLang; en consumer, una RTX 4090 (24 GB) puede alojar los pesos en 16 bits, pero el margen para cache KV y vision es limitado.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas en 16 bits; en tarjetas de 16 GB seria necesario cuantizar.
- Opciones de despliegue: Transformers, vLLM y SGLang segun la model card; llama.cpp y Ollama no estan confirmados porque no se publican pesos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| M3OPD-Warmup-SFT-Video-9B | 9,41 B | no disponible (ejemplo con 40960) | imagen, texto y video | Apache 2.0 | Hugging Face, 75 descargas |
| Qwen3.5-9B (modelo base) | ~9 B | no disponible | imagen y texto | Apache 2.0 | Hugging Face |
| M3OPD-Warmup-Teacher-*-9B | ~9 B | no disponible | imagen, texto y video | no disponible | Coleccion M3OPD-Reasoner |

La comparacion con alternativas de la misma categoria fuera del proyecto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de una receta de investigacion, no un modelo final: su proposito declarado es servir de base para GSPO y para la destilacion multi-profesor, no la asistencia general.
- El entrenamiento se limita al subconjunto de video de M3OPD-SFT-1.35M, por lo que el rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Las trazas de entrenamiento provienen de Qwen3.8-Flash-Next y esta ejecucion uso dos trazas por pregunta, lo que puede introducir el estilo, los sesgos y los errores del modelo profesor.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Idiomas soportados no declarados: no hay garantia documentada de comportamiento multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, heredada de Qwen3.5-9B, permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar las condiciones del modelo base y de los datasets empleados.
- El formato de respuesta esperado (`\boxed{}` y modo thinking sin system prompt) condiciona la integracion en produccion: desviarse de esa plantilla puede reducir la calidad de las respuestas.
- La longitud de contexto real no esta documentada; el valor de 40960 aparece solo como ejemplo de configuracion de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngqtrung/Qwen3.5-9B-MOPD-SFT-vid
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2611.23034
- Pagina del proyecto: https://ngquangtrung57.github.io/m3opd-reasoner-page/
- Codigo: https://github.com/ngquangtrung57/M3OPD-Reasoner
- Dataset SFT: https://huggingface.co/datasets/ngqtrung/M3OPD-SFT-1.35M
- Dataset RL: https://huggingface.co/datasets/ngqtrung/M3OPD-RL-193K
- Coleccion de checkpoints: https://huggingface.co/collections/ngqtrung/m3opd-reasoner-6aed5164d151b6643a1b3b2d
