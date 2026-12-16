# VCLab-PolyU/SA-MoD

## Resumen

SA-MoD (Sparsity-Adaptive Mixture-of-Depth) es un framework de post-entrenamiento de una sola etapa desarrollado por VCLab-PolyU que convierte el modelo base Qwen/Qwen3.5-4B en un vision-language model (VLM) eficiente mediante enrutamiento adaptativo al contenido de tokens visuales capa a capa. El repositorio publica tres checkpoints: dos para imagen (retencion objetivo del 5 % y del 25 % de tokens visuales) y uno para video (retencion del 10 %).

La propuesta tecnica combina un mecanismo de umbralizacion parametrizado, RouterNorm y regularizacion consciente de densidad, todo bajo destilacion on-policy con Online Hidden-State Alignment (OHiSA). El objetivo es reducir el coste computacional de los VLM sin degradar el rendimiento, algo relevante ahora que los modelos multimodales de 4B parametros se despliegan en produccion con presupuestos de latencia y VRAM ajustados.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la libreria transformers y con endpoints. El repositorio ocupa 31,1 GB e incluye los tres checkpoints como subcarpetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model sobre Qwen3.5-4B con Mixture-of-Depth (enrutamiento adaptativo de tokens visuales por capa) |
| Parametros totales | 4B (heredados del modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es un MoE clasico; el enrutamiento es de profundidad por token visual) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SA-MoD parte de Qwen/Qwen3.5-4B y aplica un esquema de Mixture-of-Depth sobre los tokens visuales: en lugar de procesar todos los tokens de imagen o video en todas las capas, el modelo aprende a enrutar dinamicamente cada token visual a traves de un subconjunto de capas segun su contenido. El entrenamiento se realiza en una unica etapa de post-entrenamiento con una transicion progresiva de denso a disperso, apoyada en tres componentes: Parameterized Thresholding Mechanism (umbral adaptativo para decidir que tokens se omiten), RouterNorm (normalizacion del router para estabilizar el enrutamiento) y Density-aware Regularization (penalizacion que controla la tasa de retencion efectiva).

El proceso se supervisa con On-Policy Distillation y Online Hidden-State Alignment (OHiSA), que alinean los estados ocultos del estudiante disperso con los del modelo denso durante la generacion. Los datos de entrenamiento son SA-MoD-Image-25K para los checkpoints de imagen y SA-MoD-Video-16K para el de video, ambos publicados en Hugging Face. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline image-text-to-text) y a video en el checkpoint correspondiente.
- Razonamiento multimodal y respuesta a preguntas visuales (VQA) sobre el modelo base Qwen3.5-4B.
- Enrutamiento adaptativo de tokens visuales con tasas de retencion configurables por checkpoint (5 %, 10 % y 25 %), lo que permite ajustar el compromiso entre coste y precision.
- Procesamiento de video en el checkpoint Qwen3.5-4B-SAMoD-Video-R10 con retencion del 10 % de tokens visuales.
- Capacidades heredadas del modelo base Qwen3.5-4B (generacion de texto, codigo, matematicas y multilingueismo), aunque no se detallan explicitamente en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con imagenes adjuntas: el checkpoint Image-R25 mantiene el 25 % de los tokens visuales, suficiente para interpretar capturas de pantalla o fotos de producto en conversaciones multi-turno con un coste de inferencia reducido frente al modelo denso.
- Analisis de documentos escaneados en pipelines de back office: el checkpoint Image-R05 (5 % de retencion) es adecuado para clasificacion y extraccion de campos en documentos donde el texto domina y el detalle visual es secundario.
- Moderacion de contenido visual a escala: con retencion del 5 % el modelo puede procesar grandes volumenes de imagenes en lotes con menor huella de VRAM, filtrando casos que luego se revisan con el checkpoint denso o con R25.
- Analisis de video para vigilancia o monitorizacion industrial: el checkpoint Video-R10 procesa frames reteniendo solo el 10 % de tokens visuales, lo que hace viable la inferencia sobre clips en GPUs de gama media.
- Asistente de accesibilidad que describe imagenes y videos: el checkpoint R25 ofrece un equilibrio razonable entre fidelidad descriptiva y latencia para aplicaciones interactivas.
- Evaluacion comparativa de eficiencia en investigacion: los tres checkpoints permiten medir el impacto de la tasa de retencion sobre benchmarks VLM sin reentrenar, util para estudiar el compromiso precision-coste en Mixture-of-Depth.
- Despliegue en endpoints compatibles: el tag endpoints_compatible indica que los pesos pueden servirse en infraestructura de inferencia gestionada sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo de 4B parametros en bfloat16 requiere aproximadamente 8-9 GB de VRAM solo para pesos, mas la cache KV y los tokens visuales; en cuantizacion de 8 bits rondaria 5-6 GB y en 4 bits unos 3-4 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer de gama alta (RTX 4090, RTX 3090) en bfloat16 y en GPUs de datacenter (A100, H100) para servir en produccion.
- Cabe en GPU consumer: probablemente si en RTX 4090/3090 con bfloat16 o cuantizacion, aunque no esta confirmado en la documentacion.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. El beneficio de SA-MoD es precisamente reducir el coste de procesar tokens visuales, pero no se publican cifras de speedup en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SA-MoD (Qwen3.5-4B-SAMoD) | 4B | no disponible | VLM con Mixture-of-Depth y retencion adaptativa de tokens visuales | Apache 2.0 | Hugging Face (VCLab-PolyU/SA-MoD) |
| Qwen3.5-4B (modelo base) | 4B | no disponible | VLM denso de referencia | Apache 2.0 (segun el modelo base) | Hugging Face (Qwen/Qwen3.5-4B) |
| Alternativas VLM de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es contra el propio Qwen3.5-4B denso, del que SA-MoD es un post-entrenamiento; no se dispone de datos de rendimiento para cuantificar la diferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base Qwen3.5-4B, es previsible que arrastre los sesgos de este, pero no se documentan.
- Riesgo de alucinacion: no cuantificado. La retencion agresiva de tokens visuales (5 %) puede degradar la fidelidad en tareas que requieren detalle fino, aunque no se aportan datos al respecto.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo depende de codigo de entrenamiento y evaluacion publicado en el repositorio GitHub del autor; la carga puede requerir versiones especificas de transformers compatibles con qwen3_5. No hay variantes cuantizadas oficiales ni datos de latencia publicados. El numero de descargas es 0 en el momento de la consulta, lo que indica un modelo recien publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/VCLab-PolyU/SA-MoD
- Paper en arXiv: https://arxiv.org/abs/2611.36226
- Paper en Hugging Face: https://huggingface.co/papers/2611.36226
- Repositorio GitHub: https://github.com/PolyU-VCLab/SA-MoD
- Dataset de entrenamiento: https://huggingface.co/datasets/VCLab-PolyU/SA-MoD-41K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
