# ronke21/rlcl-gemma-4-12B-it-igbo-s123

## Resumen

`ronke21/rlcl-gemma-4-12B-it-igbo-s123` es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-12B-it`, publicado por el usuario ronke21 en Hugging Face. El identificador sugiere que se trata de un experimento de *Reinforcement Learning with Contrastive Learning* (RLCL) orientado a mitigar el olvido catastrófico (*forgetting*) tras un ajuste específico para el idioma igbo, con un adaptador LoRA ya fusionado en los pesos finales (`lora-merged`).

El modelo conserva la arquitectura y el pipeline del modelo base: `gemma4_unified`, con capacidad de entrada imagen-texto y salida de texto (`image-text-to-text`). Cuenta con aproximadamente 11.959.730.224 parámetros (unos 12 B) y un repositorio de 24 GB en formato safetensors, compatible con `transformers` y con endpoints de inferencia.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero *likes* en el momento de la consulta, sin model card pública con detalles de entrenamiento, benchmarks ni licencia declarada. Su interés principal radica en documentar la técnica RLCL aplicada a la retención de capacidades multilingües en modelos Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (transformer multimodal, imagen-texto a texto) |
| Parametros totales | 11.959.730.224 (~12 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el identificador sugiere igbo como idioma objetivo del ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | `google/gemma-4-12B-it` |
| Pipeline | `image-text-to-text` |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Tamano del repositorio | 24.0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-12B-it`, etiquetada en el Hub como `gemma4_unified`. Se trata de un transformer multimodal con codificador de imagen y decodificador de texto, disenado para tareas de imagen-texto a texto. No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni longitud de contexto del modelo base en la informacion proporcionada.

En cuanto al entrenamiento, la unica informacion disponible son las etiquetas del repositorio: `rlcl`, `forgetting` y `lora-merged`. Esto sugiere que el ajuste se realizo mediante LoRA sobre el modelo base, con una etapa de aprendizaje por refuerzo (RLCL) disenada para reducir el olvido de capacidades previas al especializar el modelo en igbo (sufijo `s123`, probablemente semilla o configuracion del experimento). Los adaptadores LoRA fueron fusionados en los pesos finales, por lo que el checkpoint se distribuye como un modelo denso completo. No se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional (`conversational`), heredada del modelo instruct base.
- Procesamiento de imagenes y texto combinados (`image-text-to-text`), con codificador visual integrado.
- Capacidad multilingue potencial, con especializacion declarada en igbo segun el identificador del repositorio.
- Soporte de *tool calling* / *function calling*: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo *thinking* explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre olvido catastrofico: el modelo sirve como artefacto de referencia para estudiar si la tecnica RLCL con LoRA fusionado preserva las capacidades del base Gemma 4 tras un ajuste de dominio. Se compararia contra el base y contra un fine-tune sin RLCL.
- Procesamiento de lengua igbo: generacion y comprension de texto en igbo, un idioma de bajos recursos, en tareas de traduccion, resumen o respuesta a preguntas, aprovechando el ajuste especifico.
- Descripcion de imagenes en igbo: al conservar el pipeline `image-text-to-text`, podria emplearse para generar descripciones o respuestas sobre imagenes en dicho idioma.
- Evaluacion de retencion multilingue: util para medir la degradacion de rendimiento en otros idiomas tras el ajuste, dado el tag `forgetting`.
- Reproducibilidad de experimentos RLCL: el checkpoint permite replicar y auditar la metodologia descrita en el identificador del repositorio.
- Prototipado academico: uso en entornos de investigacion con acceso controlado para validar hipotesis sobre regularizacion durante el fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 40-48 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: en torno a 12-14 GB, aunque no se han publicado pesos cuantizados oficiales.
- VRAM estimada en cuantizacion 4 bits: en torno a 7-9 GB, requiriendo conversion manual a GGUF o AWQ.
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16; RTX 4090 (24 GB) queda al limite y probablemente requiera cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizacion 4-8 bits; no en BF16.
- Opciones de despliegue: `transformers`, endpoints compatibles del Hub; vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura `gemma4_unified`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ronke21/rlcl-gemma-4-12B-it-igbo-s123` | ~12 B | no disponible | no disponible | gated, 0 descargas |
| `google/gemma-4-12B-it` (base) | ~12 B | no disponible | Gemma (terminos de Google) | publico |
| Fine-tunes de Gemma 3 12B para idiomas de bajos recursos | ~12 B | 128k (tipico en Gemma 3) | Gemma | publicos en el Hub |

La comparacion con alternativas especificas de ajuste RLCL para igbo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide validar las afirmaciones implicitas en el identificador.
- Licencia no declarada: el uso comercial es incierto; ademas, al derivar de Gemma 4, estan sujetas las condiciones de uso de Google, que deben aceptarse al tratarse de un repositorio gated.
- Riesgo de olvido no verificado: aunque el tag `forgetting` sugiere que se abordo, no hay evidencia publica de que las capacidades del base se preserven.
- Especializacion estrecha: el ajuste en igbo puede degradar el rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; sin evaluacion publica no puede cuantificarse.
- Cero adopcion: 0 descargas y 0 likes indican que no ha sido validado por la comunidad.
- Compatibilidad de despliegue incierta: la arquitectura `gemma4_unified` puede no estar soportada aun por todos los runners (vLLM, llama.cpp, TGI).

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-4-12B-it-igbo-s123
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Perfil del autor: https://huggingface.co/ronke21
