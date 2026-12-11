# tranthebinh123/Qwen2-VL-2B-Instruct

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`, una versión cuantizada en 4 bits del modelo Qwen2-VL-2B-Instruct de Alibaba. El adaptador ha sido publicado por el usuario `tranthebinh123` y el repositorio ocupa 0,2 GB, lo que confirma que se trata de pesos delta LoRA y no de un modelo completo. La model card está practicamente vacía: no documenta datos de entrenamiento, hiperparámetros, idiomas, licencia ni evaluación.

El modelo base Qwen2-VL-2B-Instruct es un transformer multimodal (texto e imagen) de la familia Qwen2-VL, con aproximadamente 2.000 millones de parámetros y una ventana de contexto nativa de 32.768 tokens que, mediante configuración, puede extenderse. Es relevante porque permite ejecutar tareas de visión-lenguaje en hardware de consumo, y este adaptador concreto representa un ejemplo de ajuste fino ligero sobre esa base.

La ficha se ha elaborado a partir de los metadatos del repositorio y del conocimiento público del modelo base. Cualquier dato no confirmado por la información disponible se marca explicitamente como "no disponible". No se debe asumir que el adaptador hereda todas las capacidades documentadas del modelo base, ya que el ajuste fino puede haber alterado su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2-VL (vision-lenguaje); el adaptador modifica capas del modelo base |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2-VL-2B-Instruct tiene ~2.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base soporta 32.768 tokens nativos |
| Tipos de cuantizacion | El modelo base referenciado esta cuantizado en 4 bits (bnb-4bit, formato Unsloth); el adaptador LoRA se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT 0.22.0) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la del modelo base Qwen2-VL-2B-Instruct, un transformer multimodal con encoder de visión y mecanismo de atención con positional encoding dinámico para resolución variable de imágenes y vídeo. El adaptador se ha entrenado con la libreria TRL (SFT) sobre una base cuantizada en 4 bits gestionada por Unsloth, una configuración habitual para ajuste fino con requisitos reducidos de VRAM.

No hay información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, la duración del entrenamiento ni los hiperparámetros utilizados (rango LoRA, alpha, tasa de aprendizaje, épocas). Tampoco se documenta si hubo etapas de RLHF o DPO. La model card es la plantilla por defecto de Hugging Face sin rellenar, por lo que todos los apartados de entrenamiento figuran como "[More Information Needed]".

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2-VL-2B-Instruct.
- Procesamiento de imágenes y vídeo como entrada (capacidad del modelo base; no verificada tras el ajuste fino).
- Razonamiento multimodal básico: descripción de imágenes, respuesta a preguntas visuales y extracción de información de documentos.
- Capacidad multilingüe del modelo base (chino e inglés principalmente, con soporte parcial de otros idiomas); el adaptador no documenta idiomas.
- Soporte de tool calling y function calling: no disponible en la información del adaptador; el modelo base Qwen2-VL incluye soporte de agentes y razonamiento multi-paso.
- Modo thinking: no disponible.
- No se ha verificado ninguna capacidad específica adquirida mediante este ajuste fino concreto.

## Casos de uso

- Prototipado de asistentes visuales: el adaptador puede cargarse sobre el modelo base cuantizado en 4 bits para experimentar con ajuste fino de tareas de visión-lenguaje en una sola GPU de consumo, ideal para pruebas de concepto en investigación.
- Clasificación y descripción de imágenes en lotes pequeños: al heredar el encoder visual del modelo base, puede emplearse para etiquetar o describir imágenes en pipelines internos, siempre que se valide el comportamiento tras el ajuste.
- Extracción de información de documentos escaneados: preguntas sobre recibos, formularios o capturas, aprovechando la capacidad de resolución variable de Qwen2-VL.
- Ajuste fino adicional sobre tareas de dominio: al ser un adaptador LoRA, sirve como punto de partida para entrenamientos incrementales con PEFT y Unsloth, reduciendo el coste frente a reentrenar el modelo completo.
- Investigación sobre SFT ligero: útil como ejemplo reproducible de un pipeline TRL + Unsloth + PEFT para estudiar el impacto del ajuste fino en modelos multimodales pequeños.
- Despliegue en entornos con VRAM limitada: combinado con el base en 4 bits, el conjunto puede ejecutarse en GPUs de 8-16 GB para demos interactivas o herramientas internas.
- Evaluación comparativa de adaptadores: sirve para medir la degradación o mejora que introduce un ajuste fino concreto frente al modelo base en tareas de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye ninguna tabla de evaluación, y el autor no documenta métricas de MMLU, HumanEval, GSM8K ni de tareas multimodales como MMMU o DocVQA.

## Requisitos de hardware

- VRAM estimada: el adaptador en safetensors ocupa 0,2 GB; el modelo base cuantizado en 4 bits requiere aproximadamente 2-3 GB de VRAM para los pesos, más overhead de activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 no son necesarias para un modelo de 2B.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más, especialmente con el base en 4 bits.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; llama.cpp y Ollama no soportan directamente adaptadores PEFT sobre un base multimodal sin conversión previa a GGUF; vLLM soporta LoRA con configuración adicional, aunque la compatibilidad con Qwen2-VL debe verificarse; TGI no está confirmado para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (tranthebinh123) | ~2B (base) + LoRA | 32.768 (base) | Texto + imagen | No disponible | Hugging Face, 0 descargas |
| Qwen2-VL-2B-Instruct (Alibaba) | ~2B | 32.768 | Texto + imagen | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Qwen2-VL-7B-Instruct (Alibaba) | ~7B | 32.768 | Texto + imagen | Apache 2.0 | Hugging Face |
| LLaVA-1.5-7B | ~7B | 4.096 | Texto + imagen | LLaMA 2 (uso comercial restringido) | Hugging Face |

La comparación con el modelo base es la más relevante: este adaptador no aporta mejoras documentadas y su licencia no está declarada, mientras que el base Qwen2-VL-2B-Instruct se distribuye bajo Apache 2.0. Para producción, el modelo base original es la opción recomendada salvo que se conozca el propósito exacto del ajuste.

## Limitaciones y advertencias

- La model card está vacía: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto, lo que impide auditar el adaptador.
- Licencia no declarada: no se puede asumir uso comercial permitido; el adaptador podría heredar la licencia Apache 2.0 del base, pero esto no está confirmado por el autor.
- Riesgo de alucinación: inherente a los modelos de 2B parámetros, especialmente en tareas de razonamiento complejo y descripción de imágenes ambiguas.
- El ajuste fino SFT sin evaluación puede haber degradado capacidades del modelo base (olvido catastrófico), incluyendo el soporte multilingüe o de tool calling.
- El adaptador depende de un base cuantizado en 4 bits concreto (unsloth-bnb-4bit); cargarlo sobre otra versión del base puede fallar o producir resultados distintos.
- Sin datos de evaluación, no se recomienda su uso en producción sin una validación exhaustiva en el dominio objetivo.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación del repositorio (2026-12-11) es posterior a la fecha actual en muchos entornos; verificar la integridad de los metadatos antes de confiar en ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tranthebinh123/Qwen2-VL-2B-Instruct
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Modelo original Qwen2-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Paper de Qwen2-VL: https://arxiv.org/abs/2409.12191
- Repositorio Qwen2-VL en GitHub: https://github.com/QwenLM/Qwen2-VL
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
