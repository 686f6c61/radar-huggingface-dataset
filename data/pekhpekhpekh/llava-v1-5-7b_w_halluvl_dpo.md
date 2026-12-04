# PekhPekhPekh/llava-v1.5-7b_w_halluvl_dpo

## Resumen

llava-v1.5-7b_w_halluvl_dpo es un ajuste fino del modelo vision-lenguaje LLaVA-1.5-7B, desarrollado por el usuario PekhPekhPekh a partir del trabajo recogido en el articulo de NeurIPS 2026 *When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs*. El objetivo concreto es reducir las alucinaciones inducidas por el propio prompt: casos en los que el texto de la pregunta empuja al modelo a ignorar la imagen y responder segun lo que el usuario sugiere, en lugar de atenerse a la evidencia visual.

El modelo parte de la arquitectura LLaVA-1.5 (un codificador visual CLIP ViT-L/14-336 conectado a un LLM de 7B mediante un proyector lineal) y aplica un ajuste DPO con LoRA sobre el componente de lenguaje, usando 20.000 pares de preferencia generados por el propio LLaVA-1.5-7B y ponderados por informatividad. Los pesos LoRA se fusionan en el modelo completo, de modo que el resultado es un checkpoint denso de 7.062.904.832 parametros (unos 14,1 GB en safetensors).

Es relevante porque aborda un fallo sistemico de los LVLM en produccion: la tendencia a confirmar premisas falsas planteadas en la pregunta. El modelo conserva el formato original de LLaVA, por lo que requiere el codebase de Haotian Liu y no es cargable directamente con `LlavaForConditionalGeneration` de transformers. La licencia heredada es Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-1.5 (CLIP ViT-L/14-336 + proyector lineal + LLM de 7B tipo Llama) |
| Parametros totales | 7.062.904.832 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de LLaVA-1.5, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en el formato original de LLaVA) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 |
| Formato de pesos | safetensors (checkpoint LLaVA original, no compatible con transformers estandar) |

## Arquitectura y entrenamiento

La base es LLaVA-1.5-7B: un codificador visual CLIP ViT-L/14 a resolucion 336 px, un proyector lineal que mapea los tokens visuales al espacio del LLM y un modelo de lenguaje de 7B. Sobre esta base se aplica un ajuste DPO con β = 0,1 usando LoRA sobre el LLM con rango 128, alpha 256, tamano de lote 16, tasa de aprendizaje 2e-6 y una epoca. Los pesos LoRA se fusionan posteriormente en el modelo completo, por lo que la inferencia no requiere adaptadores adicionales.

El dataset de preferencia consta de 20.000 pares generados por el propio LLaVA-1.5-7B y centrados en alucinaciones inducidas por prompt. La innovacion metodologica es la ponderacion por informatividad: cada par se pondera segun la brecha semantica entre la respuesta elegida y la rechazada, de modo que los pares mas discriminativos contribuyen mas a la perdida DPO (variante HalluVL-DPO<sub>w</sub>, weighted). No se documentan en la model card el numero de tokens de entrenamiento del modelo base ni la composicion completa del dataset original de LLaVA-1.5.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text): descripcion, respuesta a preguntas visuales y dialogos multi-turno con imagenes.
- Razonamiento visual basico y respuesta a preguntas sobre escenas, objetos, atributos y relaciones.
- Menor tasa de alucinacion inducida por prompt en comparacion con el LLaVA-1.5-7B original, segun la motivacion del ajuste.
- Soporte de conversacion en el formato de plantilla de LLaVA (conv_mode).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso.
- Capacidades multilingues: no documentadas (el modelo base LLaVA-1.5 esta predominantemente entrenado en ingles).
- No dispone de modo thinking, vision multiple, audio ni otras modalidades adicionales.

## Casos de uso

- Moderacion de contenido visual con preguntas capciosas: el ajuste reduce la tendencia a confirmar premisas falsas del prompt, lo que resulta util para verificar si una imagen contiene realmente el objeto o atributo que un usuario afirma.
- Accesibilidad: descripcion de imagenes para personas con discapacidad visual, donde el modelo debe atenerse a lo visible y no a lo que el usuario sugiere.
- Auditoria de datasets de VQA: deteccion de pares pregunta-respuesta en los que la respuesta se apoya en el texto y no en la imagen, usando el modelo como referencia de comportamiento mas fiel a la evidencia visual.
- Investigacion en alucinaciones de LVLM: linea base ajustada con DPO para comparar tecnicas de mitigacion en experimentos academicos.
- Asistentes de analisis de documentos escaneados: responder preguntas sobre formularios o capturas evitando inventar campos que el usuario menciona pero que no aparecen.
- Verificacion en comercio electronico: comprobar si una fotografia de producto cumple los atributos declarados en la ficha, con menor riesgo de validar atributos inexistentes por sesgo del prompt.
- Pipelines de etiquetado asistido: preetiquetar imagenes con preguntas guiadas, donde la reduccion de alucinacion inducida mejora la calidad de las anotaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas con LLaVA-1.5-7B ni con otros LVLM en conjuntos como POPE, MMHal-Bench, VQA-v2 o MMMU.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 14-16 GB para los pesos, mas memoria para activaciones y cache KV; se recomienda al menos 24 GB para margen comodo.
- GPU recomendadas: A100 40/80 GB, H100 para lotes grandes; RTX 4090 (24 GB) suficiente para una sola peticion en fp16.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16; en GPUs de 16 GB requeriria cuantizacion, no documentada oficialmente para este checkpoint.
- Opciones de despliegue: el codebase de LLaVA (recomendado por el autor); no se garantiza compatibilidad con vLLM, TGI, llama.cpp u Ollama, ya que el checkpoint no sigue el formato de transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-v1.5-7b_w_halluvl_dpo | 7,06 B | no disponible | LLaVA-1.5 + DPO ponderado anti-alucinacion | Llama 2 | Hugging Face (3 descargas) |
| liuhaotian/llava-v1.5-7b | 7 B aprox. | no disponible | LLaVA-1.5 base | Llama 2 | Hugging Face (ampliamente usado) |
| LLaVA-1.6 (Mistral-7B / Vicuna-7B) | 7 B aprox. | mayor que 1.5 (no confirmado) | LLaVA de segunda generacion, mayor resolucion | Llama 2 / Apache 2.0 segun variante | Hugging Face |
| Qwen2-VL-7B | 7 B aprox. | no disponible | LVLM nativo con soporte multilingue | Apache 2.0 | Hugging Face |

La comparativa de rendimiento cuantitativo no esta disponible: no hay benchmarks publicados para este ajuste ni datos en la model card que permitan contrastar con las alternativas.

## Limitaciones y advertencias

- Alucinaciones: el ajuste reduce las inducidas por prompt, pero no elimina las alucinaciones visuales en general; el modelo sigue pudiendo describir objetos ausentes o atributos incorrectos.
- Sesgos: hereda los sesgos del dataset de entrenamiento de LLaVA-1.5 y del LLM base, no evaluados en la model card.
- Idioma: no se documentan idiomas soportados; el modelo base esta orientado al ingles y el rendimiento en castellano no esta verificado.
- Formato: no es cargable con `LlavaForConditionalGeneration` de transformers; requiere el codebase de LLaVA, lo que complica su integracion en stacks modernos de inferencia.
- Licencia Llama 2: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligaciones de atribucion y politica de uso aceptable); es necesario revisar los terminos antes de un despliegue en produccion.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas, por lo que el despliegue en hardware limitado requiere conversion manual.
- Madurez: repositorio con muy pocas descargas y sin validacion externa, lo que desaconseja su uso en produccion sin una evaluacion propia.
- Fecha de creacion del repositorio: 2026-12-01, coherente con la publicacion del paper en NeurIPS 2026; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PekhPekhPekh/llava-v1.5-7b_w_halluvl_dpo
- Modelo base LLaVA-1.5-7B: https://huggingface.co/liuhaotian/llava-v1.5-7b
- Codebase de LLaVA: https://github.com/haotian-liu/LLaVA
- Paper citado (NeurIPS 2026): *When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs*, Khayatan et al. (sin URL directa en la informacion disponible)
