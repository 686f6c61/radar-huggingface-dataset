# sathwikreddy0400/SPIRO-LLaVA-1.5-13B

## Resumen

SPIRO-LLaVA-1.5-13B es un adaptador LoRA sobre el modelo vision-lenguaje `llava-hf/llava-1.5-13b-hf`, desarrollado por Sathwik Reddy y colaboradores. El adaptador se entrena con SPIRO (Probe-Guided Reinforcement Learning for Vision-Language Models), un metodo de aprendizaje por refuerzo cuyo objetivo es reducir las alucinaciones en descripciones detalladas de imagenes. La propuesta central es que la recompensa del RL proviene exclusivamente de pequeñas sondas (probes) entrenadas sobre los estados ocultos del modelo base congelado, sin emplear un modelo juez, un detector de objetos ni anotaciones de referencia durante el RL.

El modelo base LLaVA-1.5-13B es un transformer multimodal con un codificador visual (CLIP ViT-L/14-336) conectado a un LLM de 13.000 millones de parametros mediante un proyector lineal. El adaptador LoRA modifica unicamente las proyecciones query, key, value y output del modelo de lenguaje; el codificador visual permanece intacto. El entrenamiento se realiza con GRPO sobre imagenes de COCO train2014 sin etiquetas.

Es relevante porque aborda uno de los problemas mas persistentes de los modelos vision-lenguaje: la generacion de afirmaciones sobre objetos o atributos ausentes en la imagen. Al derivar la senal de recompensa de sondas internas, el metodo evita la dependencia de modelos juez externos, que introducen coste, latencia y sesgos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLaVA-1.5): codificador visual CLIP ViT-L/14-336 + proyector lineal + LLM de 13B; adaptador LoRA sobre el LLM |
| Parametros totales | 13.000 millones (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (presupuesto de generacion de 200 tokens durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones habituales de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`; checkpoint de recompensa: `reward_probe.pt`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaVA-1.5-13B, un modelo que combina un codificador visual CLIP ViT-L/14-336 con un LLM de 13B a traves de un proyector lineal. El LoRA tiene rango 16 y alpha 32, y se inserta en las proyecciones query, key, value y output del modelo de lenguaje; el codificador visual no se modifica. El repositorio incluye tambien `reward_probe.pt`, que contiene las sondas de claim, objeto y alucinacion (cabezas MLP sobre la capa 30), su calibracion y los parametros de recompensa.

El entrenamiento con SPIRO sigue estos pasos. Primero, cada caption se divide en tramos de cinco tokens y cada tramo se representa por la media de sus estados ocultos en la capa 30 del modelo base congelado. Se entrenan tres cabezas MLP offline sobre 8.000 captions muestreados del modelo base para 1.000 imagenes de COCO train2014: la sonda de claim (si el tramo nombra por primera vez una categoria de objeto COCO), la sonda de objeto (si ese objeto esta ausente en la imagen, con etiquetas de las anotaciones COCO) y la sonda de alucinacion (si un juez GPT-5.1 marco el tramo como alucinado). La recompensa combina estas sondas con los parametros tau = 0,1, theta = 0,45, lambda = 0,1 y tau_r = 0,35, y cada caption se compara solo con los demas captions muestreados para la misma imagen, todos recortados a la misma longitud.

El RL se realiza con GRPO (TRL 0.29, 300 pasos), con 4 imagenes por paso y 8 captions muestreados por imagen (temperatura 1,0, top-p 0,95), presupuesto de 200 tokens de completion, learning rate 2e-5 y coeficiente KL de 0,04. Cada ejecucion ve 1.200 imagenes sin etiquetar de COCO train2014. La semilla de entrenamiento es 43.

## Capacidades

- Generacion de descripciones detalladas de imagenes (image captioning) en ingles, con reduccion de alucinaciones respecto al modelo base.
- Comprension de imagen y texto (pipeline image-text-to-text).
- Generacion de texto condicionada por imagen mediante el LLM de 13B subyacente.
- Razonamiento multimodal de un solo turno segun el formato de chat de LLaVA-1.5.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles (idioma declarado en la model card).
- No se documenta modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Descripcion automatica de imagenes para accesibilidad: el adaptador genera descripciones detalladas en ingles con menor tasa de objetos inexistentes, lo que reduce el riesgo de describir elementos ausentes a usuarios con discapacidad visual.
- Etiquetado y curacion de datasets de imagen: se puede usar para preanotar captions de imagenes y filtrar posteriormente las que contengan afirmaciones no respaldadas por la imagen, gracias al enfoque anti-alucinacion.
- Moderacion de contenido visual asistida: el modelo puede describir el contenido de una imagen para revision humana, con menor probabilidad de inventar objetos que el modelo base.
- Analisis de imagenes en comercio electronico: generacion de descripciones de producto a partir de fotografias, con menor riesgo de mencionar atributos o accesorios inexistentes.
- Investigacion en vision-lenguaje: sirve como referencia reproducible para estudiar RL guiado por sondas sobre estados ocultos, ya que el repositorio incluye el checkpoint de recompensa y el codigo asociado.
- Prototipado de asistentes visuales en ingles: integrable con `transformers` y `peft` para experimentar con descripciones de imagen en pipelines de investigacion, dado su tamano moderado (13B) y su formato de adaptador ligero.
- Evaluacion comparativa de alucinaciones: util para medir la tasa de afirmaciones no respaldadas frente al LLaVA-1.5-13B original en tareas de captioning detallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,1 GB; el modelo base LLaVA-1.5-13B requiere cargarse completo en memoria.
- En bfloat16, el modelo base de 13B necesita del orden de 26 GB de VRAM solo para pesos, mas el codificador visual y las activaciones; se recomienda al menos 40 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o varias GPU con `device_map="auto"`.
- En GPU de consumo: posible con cuantizacion del modelo base (8 bits o 4 bits) en tarjetas de 24 GB como la RTX 4090, aunque no se documenta soporte especifico del adaptador con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (probado con `transformers==5.5.0` y `peft==0.18.1`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque anti-alucinacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPIRO-LLaVA-1.5-13B | 13B (base) + LoRA r=16 | no disponible | RL con sondas internas (GRPO) | Llama 2 Community License | Hugging Face (adaptador) |
| LLaVA-1.5-13B (base) | 13B | no disponible | No especifico | Llama 2 Community License | Hugging Face |
| Otros adaptadores anti-alucinacion para LLaVA | 13B (base) + LoRA | no disponible | Variable (a menudo con juez externo) | segun adaptador | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y enfoque metodologico.

## Limitaciones y advertencias

- El adaptador reduce las alucinaciones en descripciones detalladas de imagenes, pero no las elimina por completo.
- Entrenado y evaluado unicamente en ingles y en tarea de descripcion de imagenes; su comportamiento en otros idiomas o tareas multimodales no esta documentado.
- El entrenamiento y la evaluacion usan el prompt "Describe this image in detail."; otros prompts pueden degradar el comportamiento.
- La senal de recompensa depende de sondas calibradas sobre categorias de objeto COCO y de un juez GPT-5.1 para la sonda de alucinacion, lo que puede introducir sesgos hacia el vocabulario y las categorias de COCO.
- Riesgo de alucinacion residual y de sesgos heredados del modelo base LLaVA-1.5-13B y de los datos de entrenamiento.
- La licencia Llama 2 Community License impone restricciones para uso comercial (incluido el requisito de cumplir la politica de uso aceptable de Meta) y obliga a mantener los avisos de atribucion.
- El repositorio es un adaptador LoRA: requiere descargar el modelo base (`llava-hf/llava-1.5-13b-hf`) para su uso, con el coste de almacenamiento y VRAM asociado.
- No se documentan garantias de robustez en produccion ni evaluaciones fuera del conjunto COCO.

## Enlaces

- Hugging Face: https://huggingface.co/sathwikreddy0400/SPIRO-LLaVA-1.5-13B
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf
- Codigo del metodo SPIRO: https://github.com/vishnusathwikreddy/SPIRO
- Paper (referencia en model card): Reddy et al., "Probe-Guided Reinforcement Learning for Vision-Language Models", arXiv preprint, 2026 (sin enlace directo en la informacion proporcionada)
