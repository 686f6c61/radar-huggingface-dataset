# tiptoghosh/SmolVLM-500M-VeriSight-DPO

## Resumen

SmolVLM-500M-VeriSight-DPO es un modelo vision-lenguaje (VLM) de 507 millones de parametros derivado de HuggingFaceTB/SmolVLM-500M-Instruct mediante ajuste fino con Optimizacion Directa de Preferencias multimodal (DPO) y regularizacion NLL. Lo desarrolla el usuario independiente tiptoghosh y su objetivo concreto es mitigar las alucinaciones visuales del modelo base en tareas de conteo de objetos, relaciones espaciales, OCR de documentos y atributos de objetos.

La relevancia del modelo radica en su enfoque de alineacion: en lugar de reentrenar el modelo con SFT clasico, utiliza pares de preferencia con negativos duros verificados por NLI y emparejados en longitud, lo que evita que el modelo aprenda a preferir respuestas mas largas. Sobre el split de test de 300 pares, la precision de preferencia por pares sube del 84,33 % al 96,67 %, y la tasa de alucinacion en formato libre baja del 15,67 % al 10,33 %. La mejora mas llamativa se da en el conteo de objetos, donde la alucinacion cae del 38,95 % al 15,79 %.

El modelo conserva la arquitectura del SmolVLM original (encoder visual SigLIP congelado y un modelo de lenguaje pequeno) y se distribuye en safetensors con licencia Apache 2.0. Su tamano reducido permite entrenamiento e inferencia en una unica GPU de consumo, lo que lo hace accesible para experimentacion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en SmolVLM (encoder visual SigLIP + modelo de lenguaje transformer pequeno, familia Idefics3) |
| Parametros totales | 507.482.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolVLM-500M-Instruct, que combina un encoder visual SigLIP con un modelo de lenguaje de aproximadamente 500 millones de parametros y un proyector que conecta ambas modalidades. En este ajuste fino el encoder visual permanece congelado y solo se adapta el modelo de texto mediante LoRA aplicado a todas las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con r=16, alpha=32 y dropout de 0,05 en precision bfloat16. Los adaptadores se fusionan posteriormente en pesos standalone en bfloat16.

El entrenamiento usa el DPOTrainer de TRL con beta=0,1, funcion de perdida combinada sigmoid + sft con pesos [1,0; 0,2] para evitar el desplazamiento de verosimilitud hacia respuestas concisas, learning rate 5e-5 con schedule coseno, 15 pasos de warmup, batch efectivo de 16 y 2 epocas sobre una unica NVIDIA RTX 5060 Ti de 16 GB. El dataset tiptoghosh/verisight-dpo-3k contiene 2.411 pares de entrenamiento, 300 de validacion y 300 de test, construidos con negativos duros verificados por NLI y emparejados en longitud, cubriendo cuatro categorias de perturbacion: conteo, relaciones espaciales, OCR y atributos.

## Capacidades

- Generacion de texto a partir de imagenes: descripcion, respuesta a preguntas visuales y conversacion multi-turno con imagenes.
- Conteo de objetos con menor tendencia a la sobreestimacion que el modelo base (alucinacion en conteo reducida del 38,95 % al 15,79 %).
- Razonamiento espacial sobre relaciones entre objetos en la imagen (precision de preferencia del 97,01 % en el split de test).
- OCR y lectura de documentos: mantiene el 100 % de precision de preferencia en la categoria ocr, aunque introduce un 4,92 % de alucinacion en formato libre en esa categoria.
- Verificacion de afirmaciones visuales: puede evaluar si una frase describe correctamente la imagen.
- Capacidades multilingues limitadas al ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Modo thinking: no disponible.

## Casos de uso

- Verificacion de afirmaciones sobre imagenes: dado un par imagen-texto, el modelo puede determinar si la descripcion es correcta, util en pipelines de moderacion de contenido o validacion de metadatos generados automaticamente.
- Anotacion asistida de datasets visuales: el modelo puede preetiquetar conteos y relaciones espaciales en imagenes con una tasa de alucinacion reducida, sirviendo como primer paso antes de revision humana.
- Control de calidad en catalogos de producto: comprobar que las descripciones de imagenes de producto (numero de unidades, atributos, texto visible) coinciden con la fotografia.
- Extraccion de informacion de documentos escaneados: lectura de texto en imagenes con soporte de OCR, adecuado para digitalizacion ligera en dispositivos con pocos recursos.
- Asistencia a personas con discapacidad visual: descripcion de escenas con enfasis en conteo y posicion de objetos, donde el modelo base fallaba con frecuencia.
- Prototipado e investigacion en alineacion multimodal: por su tamano (507 M) y su licencia Apache 2.0, sirve como banco de pruebas para experimentos de DPO y mitigacion de alucinaciones en una sola GPU de consumo.
- Despliegue en el borde: su tamano permite ejecucion en hardware modesto para tareas de vision-lenguaje en tiempo casi real.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de tiptoghosh/verisight-dpo-3k (N=300), con decodificacion determinista y puntuacion NLI semantica mediante DeBERTa-v3-base-mnli-fever-anli.

| Metrica | Base (SmolVLM-500M-Instruct) | Post-DPO (VeriSight) | Delta |
|---|---:|---:|---:|
| Precision de preferencia por pares (longitud normalizada) | 84,33 % | 96,67 % | +12,34 % |
| Precision de preferencia por pares (log-prob total) | 86,67 % | 96,67 % | +10,00 % |
| Margen medio de log-prob (elegido - rechazado) | +0,6010 | +1,9532 | +1,3522 |
| Token F1 frente a ground truth | 0,4695 | 0,7468 | +0,2773 |
| Tasa de respuestas fundamentadas (entailment >= 0,70) | 62,67 % | 74,00 % | +11,33 % |
| Tasa de alucinacion en formato libre (contradiction >= 0,70) | 15,67 % | 10,33 % | -5,34 % |

Desglose por tipo de perturbacion:

| Tipo | Muestras | Pref. base | Pref. post-DPO | Aluc. base | Aluc. post-DPO |
|---|---:|---:|---:|---:|---:|
| count | 95 | 69,47 % | 93,68 % | 38,95 % | 15,79 % |
| spatial | 67 | 82,09 % | 97,01 % | 5,97 % | 5,97 % |
| attribute | 50 | 88,00 % | 98,00 % | 8,00 % | 10,00 % |
| ocr | 61 | 100,00 % | 100,00 % | 0,00 % | 4,92 % |
| existence | 17 | 100,00 % | 100,00 % | 5,88 % | 17,65 % |
| other | 10 | 100,00 % | 90,00 % | 10,00 % | 10,00 % |

No se han publicado resultados en benchmarks estandar externos (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 1-1,5 GB para los pesos (507 M de parametros), mas el coste de activaciones y cache del encoder visual.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; el modelo fue entrenado en una NVIDIA RTX 5060 Ti de 16 GB, que es sobradamente suficiente.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), vLLM si soporta la arquitectura Idefics3, llama.cpp/GGUF si se generan cuantizaciones (no publicadas por el autor), TGI y Ollama mediante conversion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| SmolVLM-500M-VeriSight-DPO | 507 M | no disponible | Apache 2.0 | VLM con DPO para mitigar alucinaciones |
| SmolVLM-500M-Instruct (base) | ~500 M | no disponible | Apache 2.0 | VLM instructivo generalista |
| SmolVLM2-256M / SmolVLM2-2.2B | 256 M / 2,2 B | no disponible | Apache 2.0 | Familia SmolVLM de segunda generacion |
| Qwen2-VL-2B-Instruct | ~2 B | 32 K (segun model card publica) | Apache 2.0 | VLM generalista multilingue |

La comparativa con Qwen2-VL-2B es orientativa: no se dispone de evaluaciones cruzadas en la informacion proporcionada. El modelo destaca frente al base por su reduccion de alucinaciones en conteo y espacial, pero no se han comparado sus resultados con alternativas de mayor tamano en benchmarks estandar.

## Limitaciones y advertencias

- El ajuste DPO se limita a cuatro categorias de perturbacion (conteo, espacial, OCR, atributos); puede no generalizar a otros tipos de alucinacion.
- Se observa un empeoramiento en la categoria existence (alucinacion del 5,88 % al 17,65 %) y en ocr (0 % al 4,92 %), por lo que el ajuste no es uniformemente beneficioso.
- El modelo solo soporta ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion residual: la tasa en formato libre es del 10,33 % segun la evaluacion del autor, no despreciable para produccion.
- La evaluacion se realizo unicamente sobre el split de test del dataset del propio autor, lo que puede introducir sesgo de seleccion; no hay validacion en benchmarks externos.
- El modelo base tiene 500 M de parametros, por lo que su capacidad de razonamiento complejo y conocimiento general es limitada en comparacion con VLMs de mayor tamano.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base SmolVLM-500M-Instruct y del dataset de entrenamiento.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que puede limitar el despliegue en hardware muy restringido.
- El autor es un desarrollador independiente; no hay garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiptoghosh/SmolVLM-500M-VeriSight-DPO
- Dataset de entrenamiento: https://huggingface.co/datasets/tiptoghosh/verisight-dpo-3k
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Modelo NLI usado en evaluacion: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli
- Repositorio TRL (DPOTrainer): https://github.com/huggingface/trl
