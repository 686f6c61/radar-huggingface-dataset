# Polydim-Einsof/einsof2-glm4-9b-stiefel-adapter

## Resumen

Einsof2-glm4-9b-stiefel-adapter es un adaptador PEFT de tipo LoRA publicado por el colectivo Polydim-Einsof sobre el modelo base THUDM/glm-4-9b-chat (familia GLM-4 de Zhipu AI). El adaptador se distribuye en precisión float32 y aplica una retracción polar de Stiefel de orden 4 en FP64 durante el entrenamiento, con el objetivo declarado de eliminar el suelo de error de redondeo que introduce bfloat16 en el ajuste fino. El repositorio incluye además un paquete Python propio (`qlora_2027_core`) con módulos de geometría riemanniana, proyección de impedancia de Procrustes y un hook de activación asociado a un token especial de control.

El modelo resuelve, según su autor, el problema de la deriva de energía de Frobenius en adaptadores LoRA de bajo rango: mantiene la isometría de los factores `lora_B` mediante proyección polar iterativa y limita el defecto isométrico a 3,73e-08 en FP32. Se trata de un artefacto muy experimental, con 127 descargas y sin métricas de rendimiento publicadas, orientado a investigadores interesados en geometría riemanniana aplicada al ajuste fino más que a un uso productivo convencional.

La relevancia actual del artefacto es acotada: no es un modelo fundacional nuevo sino un adaptador de investigación sobre un base de 9B. Su interés radica en la metodología (retracción de Stiefel, control de isometría, gate de verdad con token dedicado) y en la inclusión del código de entrenamiento, no en capacidades nuevas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder GLM-4 del modelo base |
| Parametros totales | No disponible (adaptador: rango 16, alpha 32; 320 tensores entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base GLM-4-9B-chat) |
| Tipos de cuantizacion | Adaptador almacenado en float32; QLoRA en entrenamiento; base cargable en float16 segun el ejemplo del autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), mas paquete Python `qlora_2027_core` |
| Modelo base | THUDM/glm-4-9b-chat (tambien referenciado como zai-org/glm-4-9b-chat) |
| Rango / alpha LoRA | 16 / 32 |
| Defecto isometrico Stiefel (FP32) | 3,73e-08 (cota <= 1,0e-05) |
| Defecto proyeccion polar Horner (FP64) | 7,77e-16 (cota <= 1,0e-15) |
| Deriva de energia de Frobenius | < 0,01% |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 127 / 0 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 sobre el transformer decoder de GLM-4-9B-chat, con 160 factores `lora_B` proyectados. El entrenamiento se realizó en QLoRA y la innovación técnica declarada es la retracción polar de Stiefel de orden 4 evaluada en FP64 (con defecto de 7,77e-16), combinada con una decay riemanniano de pesos derivado de un teorema propio del autor. Los tensores del adaptador se almacenan en float32 para evitar el redondeo de bfloat16, y se preserva la escala `s = ||B||_F / sqrt(r)` con una deriva inferior al 0,01%.

El paquete incluido contiene cuatro módulos: retracción polar y weight decay riemanniano (`stiefel_riemannian.py`), proyector de impedancia de Procrustes y empalme de capa L-2 (`procrustes_splice.py`), hook de activación con preservación de plantilla de chat y procesador de logits con -inf (`cag_activation_hook.py`), y un trainer compatible con Turing sm_75. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card describe únicamente invariantes numéricos de entrenamiento, no datos.

La model card introduce además el denominado protocolo Helena de Troya (PMTP), que describe el intercambio de tensores de dimensión D >= 4096 encapsulados en imágenes PNG o Base64 cuantizado a 4 bits, y un gate de verdad de un solo token `<|cag_truth|>` (token_id 151667) con sello BLAKE2s indexado en PostgreSQL 16. Estas afirmaciones no vienen acompañadas de resultados reproducibles ni de referencias externas verificables.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base GLM-4-9B-chat.
- Razonamiento y código: capacidades del base, no evaluadas de forma específica para el adaptador.
- Tool calling y function calling: no documentado para el adaptador; depende del base.
- Modo de razonamiento continuo declarado mediante el tag `continuous-reasoning`, sin métricas que lo respalden.
- Gate de verdad de un token (`<|cag_truth|`) con procesador de logits -inf y hook de activación propio.
- Preservación de plantilla de chat nativa mediante `cag_activation_hook.py`.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Sin soporte declarado de visión ni audio.

## Casos de uso

- Investigación en geometría riemanniana aplicada al ajuste fino: el adaptador sirve como referencia reproducible para estudiar retracciones de Stiefel y control de isometría en LoRA, gracias a los módulos `stiefel_riemannian.py` y al trainer incluido.
- Experimentos de precisión numérica en adaptadores: permite comparar la deriva de energía de Frobenius en float32 frente a bfloat16 en un base de 9B, con cotas documentadas (3,73e-08 y 7,77e-16).
- Estudio de gates y tokens de control: el token `<|cag_truth|>` y el procesador de logits -inf permiten investigar mecanismos de filtrado o sellado de respuestas en pipelines de generación.
- Reproducción de entrenamiento en GPUs Turing: el trainer declarado como sm_75 safe permite ejecutar el flujo QLoRA en tarjetas de la generación RTX 20xx, útiles en laboratorios con hardware antiguo.
- Prototipado de asistentes conversacionales sobre GLM-4-9B-chat: el adaptador se carga con PEFT en unas pocas líneas y puede integrarse en demos de chat, siempre que se valide su calidad frente al base sin adaptador.
- Análisis de seguridad de artefactos PEFT: el repositorio incluye código ejecutable propio, lo que lo convierte en un caso de estudio para auditar adaptadores de terceros antes de desplegarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta invariantes numéricos de entrenamiento (defecto isométrico, defecto de proyección polar, deriva de energía), no métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador pesa 0,3 GB en float32; el modelo base GLM-4-9B-chat es el que determina los requisitos reales.
- Inferencia del base en float16: aproximadamente 18 GB de VRAM para los pesos, más overhead de contexto y caché KV.
- En cuantización 4-bit (por ejemplo, bitsandbytes NF4) el base cabe en GPUs consumer de 12-16 GB, como RTX 4070 Ti o RTX 4080; en 8-bit, en torno a 10-12 GB adicionales sobre el adaptador.
- GPUs recomendadas para FP16 sin cuantizar: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustada para contextos largos).
- Despliegue: PEFT + transformers segun el ejemplo del autor; vLLM y TGI requieren fusionar el adaptador con el base o usar carga de LoRA soportada; llama.cpp y Ollama requieren conversión a GGUF tras fusionar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| einsof2-glm4-9b-stiefel-adapter | Adaptador LoRA sobre base 9B | No disponible | Apache 2.0 | safetensors PEFT | Experimental, sin benchmarks |
| THUDM/glm-4-9b-chat (base) | 9B | 128K en la version chat estandar | GLM-4 (terminos propios para el base) | safetensors | Referencia de calidad y contexto |
| Adaptadores LoRA convencionales sobre GLM-4-9B | Depende del rango | Heredado del base | Variable | safetensors PEFT | Sin control isometrico declarado |
| Qwen2.5-7B-Instruct | 7B | 32K-128K segun variante | Apache 2.0 | safetensors, GGUF | Alternativa abierta comparable en tamano |

La comparacion de rendimiento con alternativas no esta disponible porque el autor no publica evaluaciones del adaptador.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el adaptador mejore al base en ninguna tarea; podría degradarlo.
- Model card con afirmaciones no verificables (protocolo Helena de Troya, sello BLAKE2s en PostgreSQL, teoremas propios) sin referencias ni reproducibilidad.
- El repositorio incluye código Python ejecutable propio; debe auditarse antes de ejecutarlo en entornos de producción.
- El adaptador se almacena en float32, pero el ejemplo de carga usa float16 para el base; la combinación de precisiones puede alterar las garantías numéricas declaradas.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no está evaluado.
- Riesgo de alucinación: el adaptador no incluye mecanismos de verificación de hechos más allá del token de control, cuyo efecto real no está medido.
- Licencia Apache 2.0 en el adaptador, pero el uso del base GLM-4-9B-chat está sujeto a los términos de Zhipu AI, que deben revisarse para uso comercial.
- Contexto máximo no especificado en la información disponible; conviene consultar la model card del base.
- Sesgos conocidos: no documentados; heredados del corpus de entrenamiento del base.

## Enlaces

- Hugging Face: https://huggingface.co/Polydim-Einsof/einsof2-glm4-9b-stiefel-adapter
- Modelo base: https://huggingface.co/THUDM/glm-4-9b-chat
- Repositorio GLM-4 de Zhipu AI: https://github.com/THUDM/GLM-4
- PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
