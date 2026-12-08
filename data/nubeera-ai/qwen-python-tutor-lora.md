# nubeera-ai/qwen-python-tutor-lora

## Resumen

nubeera-ai/qwen-python-tutor-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por NubeEra Technologies Pvt. Ltd. sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. Se trata de un ajuste fino ligero orientado a la tutoria de codigo en Python, entrenado sobre el dataset iamtarun/python_code_instructions_18k_alpaca, que contiene instrucciones y respuestas sobre programacion en Python. El adaptador se distribuye en formato safetensors mediante la libreria PEFT y ocupa 0,5 GB en el repositorio.

El modelo hereda del base Qwen2.5-Coder-1.5B-Instruct su arquitectura transformer decoder-only de 1.500 millones de parametros, su ventana de contexto de 32.768 tokens y su capacidad de generacion de codigo. El adaptador anade un ajuste especifico para tareas de ensenanza y explicacion de Python, aunque la model card no documenta hiperparametros de entrenamiento, resultados de evaluacion ni detalles del procedimiento.

La relevancia de esta ficha es doble: por un lado, ilustra el patron habitual de adaptadores LoRA de bajo coste sobre modelos de codigo pequenos; por otro, sirve como ejemplo de publicacion con documentacion incompleta, ya que la propia model card mantiene la mayoria de secciones como "More Information Needed". El autor declarado es Mujahed Hussaini y el modelo se comparte desde la organizacion NubeEra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser un adaptador PEFT, admite combinacion con cuantizaciones del base (4-bit, 8-bit) via bitsandbytes, aunque no esta documentado |
| Idiomas soportados | Ingles (segun la model card); el base soporta multiples idiomas, pero el adaptador no documenta cobertura |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base emplea atencion con query-key normalization y fue entrenado por Alibaba Qwen con un pipeline que incluye preentrenamiento en grandes volumenes de codigo y ajuste supervisado posterior. El adaptador LoRA congela los pesos del base e inyecta matrices de baja dimension en las capas de atencion y proyeccion, lo que permite ajustar el comportamiento con un coste computacional reducido.

El entrenamiento del adaptador utiliza el dataset iamtarun/python_code_instructions_18k_alpaca, compuesto por aproximadamente 18.000 pares de instruccion-respuesta sobre codigo Python en formato Alpaca. La model card no especifica el numero de tokens, la composicion exacta del dataset, la presencia de RLHF o DPO, ni los hiperparametros de entrenamiento (rango del LoRA, alpha, tasa de aprendizaje, numero de epocas). Tampoco se documenta si se aplico enmascaramiento de perdida solo en la respuesta ni si se uso precision mixta bf16 o fp16. La unica referencia tecnica concreta es la version de PEFT utilizada: 0.22.0.

## Capacidades

- Generacion de texto y codigo Python: el adaptador esta orientado a producir explicaciones y soluciones de programacion en Python, heredando la capacidad generativa del base Qwen2.5-Coder.
- Tutoria y explicacion de conceptos: el ajuste sobre instrucciones de codigo sugiere un enfasis en respuestas didacticas, aunque no hay evaluacion que lo confirme.
- Razonamiento sobre codigo: el base Qwen2.5-Coder-1.5B-Instruct soporta tareas de comprension, depuracion y generacion de fragmentos; el adaptador conserva estas capacidades.
- Soporte de tool calling y function calling: no documentado en el adaptador; el base Qwen2.5-Coder-Instruct incluye soporte de function calling, pero no se verifica que el adaptador lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: la model card declara solo ingles; el base soporta varios idiomas, pero el adaptador no documenta cobertura multilingue.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente de aprendizaje de Python en entornos educativos: el adaptador puede integrarse en un chatbot que responda dudas de sintaxis, estructuras de datos y algoritmos, aprovechando el ajuste sobre instrucciones de codigo y la ventana de 32.768 tokens del base para mantener contexto de conversaciones largas.
- Generacion de ejercicios y soluciones comentadas: util para plataformas de formacion que necesiten producir enunciados de practicas y explicaciones paso a paso, dado el enfasis del dataset en pares instruccion-respuesta.
- Revision de codigo en pull requests: el modelo puede analizar fragmentos de Python y sugerir mejoras o detectar errores comunes, aunque su tamano de 1.5B limita la profundidad del analisis en repositorios grandes.
- Documentacion automatica de funciones Python: generar docstrings y comentarios explicativos a partir de firmas de funciones, tarea alineada con el dataset de instrucciones de codigo.
- Soporte en notebooks y entornos interactivos: integracion como asistente local en Jupyter o VS Code para autocompletar y explicar celdas, con despliegue ligero gracias al tamano del base.
- Prototipado rapido de adaptadores LoRA: este repositorio sirve como plantilla para experimentar con PEFT sobre Qwen2.5-Coder, combinando el adaptador con cuantizacion 4-bit en GPUs de consumo.
- Filtrado y clasificacion de consultas de programacion: el modelo puede etiquetar preguntas de usuarios por tema o dificultad en un sistema de triaje de soporte tecnico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluacion alguna y las secciones de resultados y metricas permanecen como "More Information Needed". No deben atribuirse al adaptador las cifras del modelo base sin verificacion empirica.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16: aproximadamente 3 GB para los pesos; en 8-bit unos 1,5-2 GB; en 4-bit (bitsandbytes o GGUF Q4) alrededor de 1-1,5 GB, a lo que se suma el adaptador LoRA (0,5 GB en el repositorio).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM puede ejecutar el base en cuantizacion 4-bit; para fp16 se recomienda 8 GB o superior (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100 o H100 no son necesarias para este tamano, aunque permiten mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, vLLM con soporte de LoRA (multi-LoRA serving) y TGI con adaptadores PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la cuantizacion. Para un modelo de 1.5B en una RTX 4090 se espera una generacion de decenas de tokens por segundo, pero no hay medicion publicada para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nubeera-ai/qwen-python-tutor-lora | 1.5B (base) + adaptador LoRA | 32.768 tokens | Tutoria de Python | no disponible | Hugging Face (43 descargas) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 tokens | Codigo general e instrucciones | Apache 2.0 (segun el base) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | 32.768 tokens | Codigo general e instrucciones | Apache 2.0 (segun el base) | Hugging Face |
| deepseek-ai/deepseek-coder-1.3b-instruct | 1.3B | 16.384 tokens (segun el base) | Codigo e instrucciones | DeepSeek License | Hugging Face |

La comparacion directa con el base Qwen2.5-Coder-1.5B-Instruct es la mas relevante: el adaptador no aporta parametros nuevos significativos y su valor depende de si el ajuste mejora la tutoria de Python sin degradar las capacidades generales, algo que no se ha evaluado publicamente. Frente a alternativas de mayor tamano como Qwen2.5-Coder-7B, el adaptador ofrece menor coste de despliegue pero tambien menor capacidad de razonamiento.

## Limitaciones y advertencias

- Documentacion incompleta: la model card mantiene secciones enteras sin rellenar (uso, sesgos, evaluacion, hiperparametros, infraestructura), lo que impide auditar el entrenamiento.
- Licencia no declarada: no se especifica la licencia del adaptador ni se aclara la del modelo base; esto bloquea o condiciona su uso comercial hasta verificacion legal.
- Sesgos conocidos: no documentados; el dataset de instrucciones de Python puede reflejar sesgos de estilo, idioma y nivel de dificultad de sus autores.
- Riesgo de alucinacion: como todo modelo generativo de 1.5B, puede producir APIs inexistentes, imports erroneos o explicaciones plausibles pero incorrectas; requiere validacion del codigo generado.
- Limitaciones de contexto e idioma: la model card declara solo ingles; el rendimiento en castellano no esta verificado y el ajuste puede degradarlo.
- Tamano reducido: 1.5B parametros limita tareas de razonamiento complejo, refactorizacion de repositorios grandes o comprension de dependencias extensas.
- Sin evaluacion publicada: no hay benchmarks que confirmen que el adaptador mejora al base en tutoria de Python; podria incluso degradar capacidades generales por sobreajuste al dataset.
- Caveat de produccion: al ser un adaptador LoRA, requiere cargar el base Qwen2.5-Coder-1.5B-Instruct; para despliegue en llama.cpp u Ollama es necesario fusionar los pesos previamente.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/nubeera-ai/qwen-python-tutor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
