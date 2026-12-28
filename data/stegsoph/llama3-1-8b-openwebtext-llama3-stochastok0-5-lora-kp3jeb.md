# stegsoph/llama3.1-8b-openwebtext-llama3-stochastok0.5-lora-kp3jeb

## Resumen

`stegsoph/llama3.1-8b-openwebtext-llama3-stochastok0.5-lora-kp3jeb` es un adaptador LoRA publicado por Sophie Steger y colaboradores (Steger, Li, Ennadir, Sims, Solin, Pernkopf y Trapp) para el modelo base `meta-llama/Llama-3.1-8B`. Forma parte del trabajo de investigacion "Stochasticity in Tokenization Improves Robustness" (arXiv:2604.16037), cuyo objetivo es evaluar si la estocasticidad introducida en la tokenizacion (StochasTok) mejora la robustez de los modelos de lenguaje frente a perturbaciones.

El adaptador se ha entrenado sobre el corpus OpenWebText aplicando tokenizacion StochasTok con una tasa de division (split rate) α = 0.5. No es un modelo autonomo: requiere cargar el base model Llama 3.1 8B y superponer los pesos LoRA mediante la libreria `peft`. El repositorio ocupa 0,1 GB, lo que corresponde unicamente a los tensores del adaptador, no al modelo completo.

Es relevante ahora por su caracter experimental: sirve como referencia reproducible para investigar como afecta la aleatoriedad en la segmentacion de tokens a la robustez del modelo en generacion de texto. Su escaso uso (9 descargas, 0 likes en el momento de la consulta) indica que es un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Llama 3.1 8B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el base model es Llama 3.1 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base model Llama 3.1 8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PEFT adapter); requiere Transformers + PEFT |

## Arquitectura y entrenamiento

El adaptador se monta sobre `meta-llama/Llama-3.1-8B`, un transformer decoder-only de 8 mil millones de parametros propiedad de Meta. El adaptador emplea Low-Rank Adaptation (LoRA), una tecnica de ajuste eficiente que congela los pesos del modelo base e inserta matrices de bajo rango entrenables, reduciendo drasticamente el numero de parametros actualizados y el espacio de almacenamiento (0,1 GB en el repo frente a los pesos completos del base model).

El entrenamiento se realizo sobre OpenWebText con tokenizacion StochasTok a α = 0,5. Segun el titulo del articulo, el objetivo es estudiar como la estocasticidad en la tokenizacion influye en la robustez del modelo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de hiperparametros LoRA (rango, alpha, dropout, modulos objetivo) ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El codigo de entrenamiento y evaluacion esta en el repositorio de GitHub del proyecto.

## Capacidades

- Generacion de texto autoregresiva condicionada por prompt, como se ilustra en el ejemplo de uso de la model card (`model.generate` con sampling, `temperature`, `top_k`, `top_p`).
- Hereda las capacidades generales de Llama 3.1 8B: comprension y generacion de texto, razonamiento, codigo y matematicas en el nivel propio del base model, aunque el adaptador fue entrenado especificamente en el dominio de OpenWebText.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: heredadas del base model, no documentadas explicitamente para el adaptador.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion disponible.

## Casos de uso

- **Investigacion en robustez frente a tokenizacion**: comparar este adaptador con adaptadores entrenados con tokenizacion estandar o con otros valores de α para medir el efecto de StochasTok en tareas de generacion de texto. El adaptador esta disenado como artefacto de reproduccion del experimento de arXiv:2604.16037.
- **Evaluacion de perturbaciones en la entrada**: usar el modelo para probar la estabilidad de las predicciones cuando la segmentation de tokens varia, replicando la metodologia del paper.
- **Ablation studies con fines academicos**: dado que el adaptador fija α = 0,5, sirve como una condicion controlada en una bateria de experimentos con otros valores de α o con modelos base de distintos tamanos.
- **Punto de partida para LoRA sobre Llama 3.1 8B**: desarrolladores que necesiten un ejemplo de adaptador PEFT pequeno (0,1 GB) y con codigo de carga reproducible pueden usar la receta de la model card como plantilla.
- **Generacion de texto de dominio web**: al haberse entrenado sobre OpenWebText, el adaptador puede generar continuaciones estilisticamente cercanas al registro web (articulos, entradas de foro) en tareas exploratorias, aunque sin garantias de calidad de produccion.
- **Docencia y laboratorios de LLM**: el tamano reducido del adaptador y la simplicidad del script de inferencia lo hacen util para practicas sobre PEFT, tokenizacion y evaluacion de LLMs en entornos academicos.
- **Reproduccion de resultados**: el repositorio de GitHub asociado incluye codigo de entrenamiento y evaluacion, lo que permite verificar las conclusiones del paper de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni ninguna otra metrica numerica; el paper de referencia (arXiv:2604.16037) podria contener evaluaciones, pero no se ha dispuesto de su contenido para esta ficha.

## Requisitos de hardware

- **VRAM estimada**: no disponible para el adaptador de forma aislada, ya que requiere cargar full el base model Llama 3.1 8B. Como orientacion general para un modelo de 8B en los formatos habituales: ~16 GB en bfloat16/float16 (el ejemplo de la model card usa `torch.bfloat16`), ~8-10 GB en 8 bits y ~5-6 GB en 4 bits. Los anteriores son valores tipicos para Llama 3.1 8B, no cifras publicadas en la model card.
- **GPU recomendadas**: el ejemplo de la model card funciona en cualquier GPU CUDA con soporte bfloat16 o float16 via `device_map="auto"`. Para bfloat16 completo se recomienda A100 40 GB, H100 80 GB o una RTX 4090 24 GB; para cuantizacion 4 bits, GPUs consumer de 8 GB o mas.
- **Consumer GPU**: si, siempre que se cuantice el base model o se disponga de una GPU de 16-24 GB (RTX 4080, RTX 4090). Sin cuantizacion, una GPU consumer de 8-12 GB no es suficiente.
- **Opciones de despliegue**: Transformers + PEFT (mostrado en la model card); el adaptador se puede fusionar con el base model (`merge_and_unload()`) para servir con vLLM o TGI. No hay GGUF publicado del adaptador, por lo que llama.cpp/Ollama requeriria fusionar y convertir manualmente.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la model card no incluye metricas ni caracteristicas especificas comparables. A modo orientativo, se compara con otros artefactos de la misma categoria (adaptadores LoRA sobre Llama 3.1 8B o modelos base de 8B):

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `stegsoph/llama3.1-8b-openwebtext-llama3-stochastok0.5-lora-kp3jeb` | Llama 3.1 8B | Adaptador LoRA (~0,1 GB) | Heredado del base model | No disponible | Hugging Face (9 descargas) | Experimental, StochasTok α = 0,5, OpenWebText |
| `meta-llama/Llama-3.1-8B` | — | 8B | No disponible en la informacion proporcionada | Llama 3.1 Community License | Hugging Face | Base model de referencia |
| Otros adaptadores LoRA sobre Llama 3.1 8B | Llama 3.1 8B | ~0,1 GB tipicamente | Heredado del base model | Variable | Hugging Face | No disponible comparativa concreta |

No disponible mayor detalle sobre la licencia y las condiciones de uso de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia no disponible**: la model card no indica licencia del adaptador. El uso comercial queda sujeto, como minimo, a la licencia del base model Llama 3.1 de Meta, cuyas condiciones no se reproducen aqui y deben verificarse antes de cualquier despliegue.
- **Artefacto experimental**: el adaptador se ha entrenado como parte de un estudio de investigacion, con solo 9 descargas y 0 likes en el momento de la consulta. No hay evidencia de validacion en produccion.
- **Riesgo de alucinacion**: al no haberse publicado evaluaciones, se desconoce su tasa de alucinacion; hereda los riesgos propios de Llama 3.1 8B y puede presentar sesgos derivados de OpenWebText.
- **Dependencia del base model**: no funciona de forma autonoma; requiere descargar `meta-llama/Llama-3.1-8B` y aceptar sus terminos en Hugging Face.
- **Idiomas no documentados**: no se especifica que idiomas ha visto el adaptador; alli donde el base model es multilingue, el adaptador podria haber degradado o enfocado su comportamiento hacia ingles por el corpus OpenWebText.
- **Contexto no documentado**: la model card no indica la ventana de contexto efectiva del adaptador; conviene asumir la del base model pero sin garantias especificas.
- **Hiperparametros LoRA no publicados**: no se detalla la configuracion (rango, alpha, modulos) en la model card; habria que consultar el repositorio de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stegsoph/llama3.1-8b-openwebtext-llama3-stochastok0.5-lora-kp3jeb
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Articulo (arXiv): https://arxiv.org/abs/2604.16037
- Repositorio de codigo: https://github.com/stegsoph/stochastic-tokenisation-robustness
