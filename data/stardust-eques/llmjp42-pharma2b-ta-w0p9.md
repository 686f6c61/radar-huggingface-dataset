# stardust-eques/llmjp42-pharma2b-ta-w0p9

## Resumen
`stardust-eques/llmjp42-pharma2b-ta-w0p9` es un modelo de lengua de 8.590.200.832 parametros (unos 8,6 mil millones) obtenido mediante fusion de modelos (model merging) con la herramienta MergeKit, a partir de tres checkpoints: `llm-jp/llm-jp-4-8b-base`, `llm-jp/llm-jp-4.2-8b-thinking` y un modelo de continuacion de preentrenamiento de dominio farmaceutico (`stardust-eques/llmjp4-pharma2b-hf`). Lo publica el usuario `stardust-eques` y esta etiquetado como modelo experimental orientado a razonamiento farmaceutico y a servir de punto de partida para un SFT posterior.

La fusion combina el modelo base con un delta de razonamiento avanzado del checkpoint de tipo thinking y un delta de preentrenamiento de dominio farmaceutico, buscando preservar la densidad de tokens de razonamiento completos del checkpoint thinking. Es relevante como ejemplo de la tecnica de fusion sin ajuste adicional para agregar capacidades de dominio con poco coste, aunque se trata de una variante experimental sin evaluacion publicada ni datos de rendimiento clinico.

Tiene 8,590,200,832 parametros de pesos completos segun los metadatos del Hub, un tamano de repositorio de 17,2 GB y esta etiquetado para text-generation con la libreria transformers. No se ha declarado licencia ni lista de idiomas soportados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo, heredada de `llm-jp/llm-jp-4-8b-base` (arquitectura Llama en transformers), con pesos fusionados |
| Parametros totales | 8.590.200.832 (segun metadatos del Hub) |
| Parametros activos | No aplica; no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; solo se indica que los pesos se almacenan en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (destino de la fusion: FP32 para el calculo, BF16 para el almacenamiento) |

## Arquitectura y entrenamiento
El modelo no se ha entrenado desde cero en esta publicacion: se obtiene por fusion con MergeKit de tres checkpoints fijados a revisiones inmutables (`llm-jp-4-8b-base@eb7a6efc...`, `llm-jp-4.2-8b-thinking@50507747...` y `llmjp4-pharma2b-hf@dc49bd9a...`). El metodo empleado es `task_arithmetic` con `weight: 0.9`, `thinking_density: 1.0`, `cpt_density: 1.0` y `normalize: false`. El calculo de la delta se realiza en FP32 y el resultado se almacena en BF16.

El autor indica que la variante usa deltas de tarea normalizados, que la proteccion se aplica sobre la delta completa de razonamiento antes de la consensus de signos y que la normalizacion esta desactivada (variante experimental). Se asume un checkpoint comun de origen, advertencia explicita de que tener dimensiones de tensor iguales no prueba ate ancestry. Se conservan el tokenizer original del modelo de razonamiento, su chat template, los archivos Python personalizados y la configuracion de generacion. No se documenta el numero de tokens de preentrenamiento, la composicion del dataset del modelo base ni si hubo RLHF/DPO en las fuentes, ya que esos datos pertenecen a las model cards de los modelos originales de llm-jp.

## Capacidades
- Generacion de texto en contexto conversacional (etiqueta `text-generation`).
- Razonamiento de tipo "thinking" heredado del checkpoint `llm-jp-4.2-8b-thinking`, incluyendo la preservation de su chat template y su tokenizer para emitir etiquetas think durante la generacion.
- Continuacion de preentrenamiento en dominio farmaceutico a traves del delta de `llmjp4-pharma2b-hf`.
- Adecuado como base para un ajuste superfino (SFT) posterior en tareas de razonamiento farmaceutico, segun la propia model card.
- Compatibilidad con text-generation-inference y endpoints compatibles (etiquetas `text-generation-inference` y `endpoints_compatible`).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Prototipado de asistentes en farmacia hospitalaria: usar el modelo como base no afinada para generar explicaciones sobre interacciones medicamentosas y dosis, aprovechando la fusion con el delta de dominio farmaceutico antes de pasar a un SFT con datos revisados.
- Generacion de borradores para fichas tecnicas de medicamentos: el checkpoint puede completar descripciones estructuradas a partir de un fragmento de informe tecnico, facilitando la redaccion inicial que luego revisa un farmaceutico.
- Construccion de datasets sinteticos de razonamiento clinico: el modelo puede generar cadenas de razonamiento con etiquetas think que sirvan como datos de entrenamiento para otros modelos o para revisar un corpus farmaceutico.
- Evaluacion comparativa de tecnicas de fusion: replicar la configuracion `task_arithmetic` con `weight: 0.9` y distinta `thinking_density` para comparar el impacto de la fusion en el razonamiento, como experimento de investigacion reproducible.
- Educacion y formacion: generar preguntas y respuestas comentadas sobre farmacologia a partir de apuntes, con la salvedad de que el resultado no debe usarse como consejo clinico sin validacion humana.
- Integracion en pipelines de extraccion de informacion: procesar notas de ensayos clinicos o informes regulatorios para preetiquetar entidades relevantes antes de un sistema de extraccion supervisado.
- Punto de partida para un asistente conversacional en un chatbot interno de una farmaceutica: se beneficia del chat template del modelo thinking y sirve como base para un SFT posterior con el dataset interno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 17-18 GB solo para los pesos (8,59.000 millones de parametros a 2 bytes), mas overhead de cache KV, alrededor de 20-24 GB en configuraciones normales. El repositorio ocupa 17,2 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 9-10 GB de pesos mas overhead; en 4 bits, aproximadamente 5-6 GB (no se enpaquetan archivos GGUF en la publicacion, habria que generarlos).
- GPU recomendadas: A100 40 GB/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB o dos RTX 4090 en paralelo. Una sola RTX 4090 (24 GB) cubre BF16 con margen ajustado si se limita la longitud de contexto.
- En consumer GPU: si, en BF16 en RTX 4090/3090 con contexto corto; en GPUs de 12-16 GB es necesario cuantizar a 8/4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta del repo), vLLM, llama.cpp o Ollama tras convertir los pesos al formato GGUF. Al mantener archivos Python personalizados, conviene comprobar que las herramientas de terceros los cargan.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stardust-eques/llmjp42-pharma2b-ta-w0p9` | 8.590.200.832 | No disponible | No publicados | No disponible | Hugging Face, transformers |
| `llm-jp/llm-jp-4-8b-base` | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| `llm-jp/llm-jp-4.2-8b-thinking` | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| `stardust-eques/llmjp4-pharma2b-hf` | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |

El modelo es, en la practica, una recombinacion de los tres anteriores; la comparativa con alternativas de terceros del mismo tamano no esta documentada en la publicacion, por lo que no se ofrece tabla comparativa adicional.

## Limitaciones y advertencias
- Advertencia explicita del autor: modelo experimental no evaluado para uso clinico y sin ninguna afirmacion de rendimiento clinico. No debe utilizarse para decisiones sobre pacientes.
- No se ha publicado ninguna evaluacion de benchmarks, por lo que se desconocen sus capacidades reales frente a los modelos de origen.
- La fusion asume un checkpoint comun de ancestro; el autor avisa de que tener dimensiones de tensor iguales no demuestra esa ascendencia, lo que puede introducir degradaciones no detectadas.
- Licencia no disponible en la model card: no puede asumirse permiso de uso comercial y se deben consultar las licencias de los tres modelos de origen.
- Idiomas no declarados; probablemente hereda el sesgo hacia japones e ingles de llm-jp, pero no esta verificado.
- Riesgo de alucinacion en contenido farmaceutico y clinico, agravado porque el dominio farmaceutico se ha inyectado por fusion de deltas y no por un ajuste supervisado verificado.
- La variante experimenta desactiva la normalizacion de deltas, lo que puede amplificar la magnitud de los pesos fusionados y afectar a la estabilidad numerica.
- Antes de desplegarse, requiere cuantizar para GPUs de consumo (la publicacion solo trae pesos BF16) y validar la carga de los archivos Python personalizados en marcos de inferencia distintos de transformers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/stardust-eques/llmjp42-pharma2b-ta-w0p9
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4-8b-base
- Modelo thinking: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Modelo de continuacion de preentrenamiento farmaceutico: https://huggingface.co/stardust-eques/llmjp4-pharma2b-hf
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web.
