# VRGayathri/adaption_safe_first_aid_india

## Resumen

`adaption_safe_first_aid_india` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-2B` mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs. Su objetivo es especializar un modelo de 2.000 millones de parametros en el dominio de primeros auxilios y seguridad sanitaria en el contexto de India, a partir de un conjunto de datos adaptado de 768 filas con distribucion 100% medica.

El adaptador se publica como pesos LoRA en formato safetensors (FP32, sin cuantizar) con rango 32 y alpha 64, aplicados a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo base completo.

Su relevancia es limitada pero concreta: es un ejemplo de adaptacion de bajo coste de un modelo pequeno para una tarea de dominio sanitario en un idioma de bajos recursos como el tamil, con una evaluacion publicada de tasa de victoria del 21% frente al modelo base en el dominio medico. No obstante, la ausencia de benchmarks estandar, de descargas y de likes indica que se trata de un artefacto experimental de un unico autor, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3.5-2B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 2B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-2B, no especificada) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (en) y tamil (ta) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3.5-2B`, un modelo transformer decoder-only de 2.000 millones de parametros. El entrenamiento se realizo con SFT en precision mixta BF16, manteniendo los pesos entrenables de LoRA como maestros en FP32 y guardando el adaptador directamente en FP32 sin cuantizacion. La configuracion LoRA emplea rango 32, alpha 64, dropout 0,05 y aplica adaptadores a las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`).

Hiperparametros de entrenamiento: 3 epocas, tasa de aprendizaje 1e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,1, weight decay 0,01, max grad norm 1, `train_on_inputs` desactivado, batch size "max" y 5 evaluaciones intermedias. El conjunto de datos consta de 768 filas con formato de chat y distribucion 100% medica. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. No se menciona RLHF ni DPO; el metodo es exclusivamente SFT.

## Capacidades

- Generacion de texto en ingles y tamil orientada al dominio de primeros auxilios y seguridad sanitaria en India.
- Respuesta a instrucciones en formato de chat (el dataset de entrenamiento usa `data_format: chat`).
- Especializacion medica de dominio acotado (100% de los datos de entrenamiento son medicos).
- Capacidades heredadas del modelo base Qwen3.5-2B no verificadas en la informacion disponible (razonamiento, codigo, matematicas, tool calling, agentes, vision, modo thinking): no disponible.
- No se documenta soporte explicito de tool calling, function calling, agentes ni multi-step reasoning en la model card.
- No se documenta soporte multimodal (vision, audio) en la model card.

## Casos de uso

- Asistente de primeros auxilios en ingles y tamil: el adaptador puede responder consultas basicas sobre reanimacion, heridas, quemaduras o intoxicaciones en el contexto sanitario indio, aprovechando el ajuste sobre 768 ejemplos medicos adaptados.
- Triaje informativo en aplicaciones de salud rural: integrado en una app movil o chatbot de bajo coste, el modelo de 2B puede ofrecer orientacion inicial en tamil a usuarios con acceso limitado a personal sanitario.
- Formacion y simulacros: generacion de escenarios y preguntas de primeros auxilios para personal no sanitario, con respuestas en el idioma local.
- Soporte a teleasistencia de baja latencia: al ser un adaptador sobre un modelo de 2B, puede desplegarse en hardware modesto para prefiltrar consultas antes de escalar a un profesional.
- Traduccion y adaptacion de material sanitario: generacion de contenido divulgativo bilingue (en/ta) sobre seguridad y primeros auxilios.
- Prototipado de investigacion en adaptacion de dominio: sirve como referencia reproducible de un pipeline SFT+LoRA con AutoScientist para experimentos con modelos pequenos y datasets reducidos.

## Benchmarks y rendimiento

La model card publica una unica metrica de evaluacion: tasa de victoria frente al modelo base en el dominio medico.

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| medical | 21% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La tasa de victoria del 21% es inferior al 50%, lo que sugiere que el adaptador no supera de forma consistente al modelo base en la evaluacion realizada; no se detalla el protocolo de evaluacion ni el tamano de la muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 2B en BF16 se situa en torno a 4-5 GB, y el adaptador LoRA anade un sobrecoste minimo (el repositorio del adaptador ocupa 0,1 GB).
- GPU recomendadas: no especificadas en la informacion disponible. Un modelo de 2B es compatible con GPU consumer de gama media-alta (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y con GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en GPU con 6 GB o mas de VRAM, aunque no se confirma en la model card.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()` para fusionar el adaptador y acelerar la inferencia. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_safe_first_aid_india (este) | Adaptador LoRA sobre 2B | No disponible | 21% win rate vs. base en dominio medico | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible en la informacion | Referencia base | No disponible en la informacion | Hugging Face |
| Otros adaptadores LoRA medicos sobre modelos 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria. La unica comparacion documentada es frente al propio modelo base, con un 21% de tasa de victoria en el dominio medico.

## Limitaciones y advertencias

- Tasa de victoria del 21% frente al modelo base en la evaluacion publicada: el adaptador puede degradar el rendimiento respecto al base en el dominio evaluado, por lo que no debe asumirse una mejora.
- Dataset de entrenamiento muy reducido (768 filas) y con distribucion 100% medica: riesgo alto de sobreajuste y de baja generalizacion fuera del dominio.
- Riesgo de alucinacion en contenido sanitario: un modelo de 2B ajustado con datos limitados puede generar informacion medica incorrecta o peligrosa; no debe usarse como sustituto de atencion medica profesional.
- Cobertura linguistica limitada a ingles y tamil; no se documenta el rendimiento en otras lenguas de India.
- Licencia "other": las condiciones exactas de uso comercial no estan especificadas en la informacion disponible y deben consultarse antes de cualquier despliegue en produccion.
- Sin descargas ni likes en Hugging Face: el artefacto no ha sido validado por la comunidad y carece de evidencia de uso real.
- No se documentan benchmarks estandar ni protocolo detallado de evaluacion, lo que dificulta la comparacion objetiva con otros modelos.
- Capacidades del modelo base (tool calling, agentes, modo thinking, vision) no verificadas tras la adaptacion.
- El adaptador se guarda en FP32, lo que incrementa ligeramente el tamano frente a una version cuantizada, aunque el repositorio es pequeno (0,1 GB).

## Enlaces

- Hugging Face: https://huggingface.co/VRGayathri/adaption_safe_first_aid_india
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
