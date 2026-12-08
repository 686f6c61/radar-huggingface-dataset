# Pantheonmonilaum/EgoAfford-Sa2VA-finetuned

## Resumen

EgoAfford-Sa2VA-finetuned es un modelo de segmentación guiada por lenguaje especializado en *affordance grounding* en imágenes egocéntricas. Desarrollado por el usuario Pantheonmonilaum, parte de InternVL3-8B como backbone visión-lenguaje y de SAM2 Hiera-L como decodificador de máscaras, unidos mediante la interfaz de segmentación de Sa2VA. El modelo recibe una imagen en primera persona y una instrucción de acción en lenguaje natural, y devuelve máscaras de segmentación para tres roles funcionales: objeto directo, instrumento y destino.

El problema que resuelve es concreto: en robótica asistencial y análisis de vídeo egocéntrico, saber *qué* objeto se manipula no basta; hace falta identificar qué parte de la escena actúa como herramienta y dónde debe depositarse el objeto. EgoAfford produce esas tres máscaras de forma conjunta a partir de una sola frase de acción, lo que lo hace útil para planificación de manipulación y para anotación automática de datasets de affordances.

El checkpoint publicado contiene 1.455.718.469 parámetros en safetensors (5,8 GB de repositorio) y se distribuye con licencia Apache 2.0. Está afinado sobre 26.250 ejemplos reales y 13.706 sintéticos durante 40 épocas, seleccionando la época 18 por cIoU sobre un split de validación real fijo de 778 ejemplos. Es relevante ahora porque cubre un nicho poco poblado (segmentación por rol funcional en egocentría) con pesos abiertos y un pipeline de inferencia reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida visión-lenguaje (InternVL3-8B) + decodificador de máscaras SAM2 Hiera-L, con interfaz de segmentación Sa2VA |
| Parametros totales | 1.455.718.469 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión nativa) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (state dict nativo de Sa2VA, no exportable con `AutoModel.from_pretrained`) |

## Arquitectura y entrenamiento

El modelo combina tres piezas: un LLM multimodal InternVL3-8B que interpreta la imagen egocéntrica y la instrucción de acción, un conector visión-lenguaje que traduce las representaciones del LLM al espacio del segmentador, y un proyector SEG más el decodificador de máscaras de SAM2 Hiera-L que genera las máscaras finales. Sobre esta base se aplica un ajuste fino con LoRA en el LLM, junto con el entrenamiento de los embeddings de tokens, la cabeza de lenguaje, el conector visión-lenguaje, el proyector SEG y el decodificador de máscaras de SAM2. El checkpoint publicado incluye todos esos componentes entrenados y excluye metadatos del entrenador, estado del optimizador y rutas internas.

El entrenamiento usa inicialización a partir de componentes preentrenados, prompting de regla completa, supervisión por nombre de rol y caja, y objetivos de segmentación con emisión vacía (el modelo puede predecir máscara vacía cuando un rol no aplica). El conjunto consta de 26.250 ejemplos reales y 13.706 sintéticos, con 40 épocas totales; la época 18 se selecciona por cIoU sobre un split de validación real fijo de 778 ejemplos. No se documenta en la información disponible el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Segmentación guiada por lenguaje de tres roles funcionales: objeto directo, instrumento y destino, a partir de una instrucción de acción.
- Comprensión de instrucciones de acción en inglés para derivar la intención funcional sobre la escena.
- Procesamiento de imágenes egocéntricas (primera persona), el dominio para el que fue entrenado.
- Emisión de máscaras vacías cuando un rol no está presente, lo que evita falsos positivos en escenas sin instrumento o sin destino explícito.
- Integración con el pipeline de Sa2VA, lo que permite reutilizar su interfaz de segmentación.
- Capacidades multilingües: solo inglés declarado; el resto no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Planificación de manipulación robótica: dado un frame de una cámara montada en cabeza y la orden "mueve la taza a la bandeja", el modelo devuelve la máscara de la taza (objeto directo), la de la bandeja (destino) y la del instrumento si lo hubiera, información directamente consumible por un planificador de agarre y colocación.
- Anotación automática de datasets de affordances: el modelo puede preetiquetar máscaras por rol en grandes volúmenes de vídeo egocéntrico, reduciendo el coste de anotación manual antes de una revisión humana.
- Asistencia a personas con movilidad reducida: en un sistema de ayuda visual, el modelo identifica qué objeto debe usarse como herramienta y dónde colocarlo, permitiendo generar instrucciones o señales aumentadas en tiempo real.
- Análisis de vídeo de primeras personas para investigación en cognición: extraer máscaras de instrumento y destino permite estudiar cómo las personas seleccionan herramientas y planifican colocaciones en tareas cotidianas.
- Evaluación de políticas de imitación: el modelo sirve como módulo de percepción para comparar la intención inferida de una política con la acción ejecutada, usando las máscaras de rol como señal intermedia.
- Control de calidad en entornos industriales o de laboratorio: verificar que el operario usa el instrumento correcto y deposita el objeto en el destino previsto, con las máscaras como evidencia visual.
- Preentrenamiento o *curriculum* para modelos de manipulación: las máscaras por rol pueden usarse como supervisión auxiliar en el entrenamiento de políticas visuomotoras.

## Benchmarks y rendimiento

Resultados publicados en la model card (época 18 seleccionada por cIoU sobre el split de validación real fijo de 778 ejemplos):

| Test | Muestras | cIoU (%) | gIoU (%) |
|---|---:|---:|---:|
| Real | 2.215 | 61,12 | 78,33 |
| Synthetic | 488 | 67,16 | 80,78 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño del state dict (5,8 GB) y los componentes base (InternVL3-8B + SAM2 Hiera-L), se requiere cargar además los pesos preentrenados de ambos componentes, por lo que el consumo real supera ampliamente el del checkpoint publicado.
- GPU recomendadas: no disponible en la documentación; por el tamaño de los componentes base, se espera necesitar GPU de datacenter (A100, H100) o GPUs consumer de gama alta con suficiente VRAM para el conjunto completo.
- ¿Cabe en GPU consumer? No disponible; depende de la VRAM total necesaria para InternVL3-8B + SAM2 Hiera-L + conectores.
- Opciones de despliegue: el repositorio proporciona un entrypoint de inferencia propio (`scripts/predict.py`) compatible con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el checkpoint no es un export estándar de `AutoModel.from_pretrained`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoAfford-Sa2VA-finetuned | 1.455.718.469 | no disponible | Segmentación por rol funcional en egocentría | apache-2.0 | Pesos abiertos en HF |
| Sa2VA (base) | no disponible | no disponible | Segmentación guiada por lenguaje genérica | según repositorio original | Código y pesos en GitHub/HF |
| InternVL3-8B | ~8B | no disponible | Visión-lenguaje general | según repositorio original | Pesos abiertos en HF |
| SAM2 Hiera-L | no disponible | no disponible | Segmentación de imágenes y vídeo | según repositorio original | Pesos abiertos |

No se dispone de una comparativa numérica de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado en inglés; no se declaran otros idiomas soportados.
- Dominio restringido a imágenes egocéntricas; el rendimiento en vistas en tercera persona no está documentado.
- El checkpoint es un state dict nativo de Sa2VA, no un export estándar; requiere el código de implementación de EgoAfford y los componentes preentrenados de InternVL3-8B y SAM2 Hiera-L, con revisiones concretas registradas.
- La instalación completa de dependencias desde cero no ha sido verificada; las comprobaciones se hicieron en una instalación aislada con dependencias binarias ya existentes.
- Riesgo de alucinación y de máscaras incorrectas en escenas ambiguas; la emisión vacía mitiga pero no elimina los falsos positivos.
- Sesgos conocidos: no disponibles en la documentación.
- Licencia Apache 2.0 permite uso comercial, pero los componentes originales (Sa2VA, InternVL3-8B, SAM2) conservan sus propios términos, que deben revisarse por separado.
- Los resultados de benchmarks corresponden a la época 18 seleccionada y a los splits indicados; no hay garantía de generalización a otros dominios.
- El modelo no está pensado como exportable directamente con `AutoModel.from_pretrained`, lo que complica su integración en stacks estándar de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pantheonmonilaum/EgoAfford-Sa2VA-finetuned
- Repositorio previo EgoLens: https://huggingface.co/Pantheonmonilaum/EgoLens
- Implementación EgoAfford Sa2VA: https://github.com/Pandenotium/EgoAfford-Sa2VA-finetuned
- Paper: https://arxiv.org/abs/2608.04533
- Proyecto: https://egoafford.github.io/
- Sa2VA (código original): https://github.com/bytedance/Sa2VA
- InternVL3-8B: https://huggingface.co/OpenGVLab/InternVL3-8B
- SAM2: https://github.com/facebookresearch/sam2
