# rsaxena3011/adaption_seed_train_jsonl

## Resumen

`adaption_seed_train_jsonl` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Base`, publicado por el usuario `rsaxena3011` y generado con la plataforma AutoScientist de Adaption Labs. No es un modelo completo, sino un conjunto de pesos de bajo rango (r=32, alpha=64) que se fusionan sobre el base para especializarlo en una tarea muy concreta: clasificar mensajes SMS como estafa o seguros para usuarios noveles de UPI (sistema de pagos instantáneos indio) y explicar el razonamiento en inglés o hindi.

El adaptador se entrenó mediante SFT en formato chat sobre 1.494 filas de un dataset de dominio personal-finance (100% del corpus de entrenamiento; tecnología 0%), con 4 épocas, learning rate 2e-4 y precisión mixta BF16 con pesos maestros FP32. El repositorio ocupa 0,3 GB y las etiquetas declaran soporte para inglés e hindi.

Su relevancia es acotada pero interesante como ejemplo de adaptación ligera y de bajo coste para una tarea de seguridad financiera en un idioma de bajos recursos como el hindi. La evaluación reportada por Adaption es pequeña y en distribución (72 vs 28 frente al base en una comparación interna; 80% de win rate en personal-finance), por lo que debe interpretarse como una señal preliminar y no como una garantía de precisión en detección de fraude real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Base; r=32, alpha=64, dropout=0.05, módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-4B-Base tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se guarda en FP32; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | Inglés (en) e hindi (hi) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en FP32); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de la familia Qwen3. El entrenamiento fue SFT en formato chat con LoRA de rango 32 y alpha 64 sobre los módulos de proyección de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se usó BF16 en cómputo con pesos maestros FP32, guardando el adaptador directamente en FP32 sin cuantizar.

Hiperparámetros destacados: 4 épocas, batch size máximo, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,05, weight decay 0,01, max_grad_norm 1, `train_on_inputs=false` y 5 evaluaciones intermedias. El dataset de entrenamiento consta de 1.494 filas (de un corpus Adaption de 1.854 filas) con distribución 100% personal-finance y 0% tecnología. La tarea concreta es clasificación de SMS como scam o safe con explicación del razonamiento en inglés o hindi. No se documenta RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Clasificación binaria de mensajes SMS como estafa (scam) o seguros (safe) en el dominio de finanzas personales.
- Generación de explicaciones del razonamiento de la clasificación, en inglés o hindi.
- Conversación en formato chat (el adaptador se entrenó con `data_format: chat`).
- Especialización en el contexto de usuarios noveles de UPI (pagos instantáneos en India).
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni razonamiento multi-paso más allá de la explicación de la clasificación.
- Capacidad multilingüe limitada a inglés e hindi según las etiquetas del repositorio.

## Casos de uso

- Filtrado de SMS sospechosos en una app de banca o billetera UPI: el adaptador clasifica el mensaje como scam/safe y devuelve una explicación breve que la app puede mostrar al usuario antes de que pulse un enlace o comparta un OTP.
- Educación financiera para usuarios noveles: al recibir un SMS dudoso, el sistema muestra la explicación en hindi o inglés para enseñar al usuario qué señales delatan una estafa.
- Moderación en canales de atención al cliente: integrado en un pipeline que preprocesa mensajes entrantes y marca los que requieren revisión humana antes de responder.
- Prototipado rápido de clasificadores de fraude: al ser un LoRA de 0,3 GB sobre un base de 4B, permite iterar y desplegar en hardware modesto sin reentrenar el modelo completo.
- Investigación sobre adaptación ligera en idiomas de bajos recursos: sirve como caso de estudio reproducible de SFT con LoRA en hindi para tareas de seguridad financiera.
- Generación de datasets etiquetados: el adaptador puede usarse para preetiquetar grandes volúmenes de SMS y luego revisar manualmente solo los casos de baja confianza.
- Asistente de verificación en el momento de la transacción: antes de autorizar un pago UPI, el sistema consulta al adaptador sobre el último SMS recibido y advierte si coincide con patrones de estafa.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Win rate vs. modelo base (personal-finance) | 80% |
| Comparación interna Adaption (adaptado vs. base) | 72 vs. 28 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores provienen de evaluaciones internas de Adaption en conjuntos en distribución y deben tratarse como indicativas, no como métricas de fraude en producción.

## Requisitos de hardware

- VRAM estimada: el adaptador en FP32 ocupa ~0,3 GB; el base Qwen3-4B-Base en BF16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización 4-bit (GGUF/AWQ) puede bajar a ~3-4 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en BF16 con margen; RTX 3090/4080 también son suficientes para el base en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, 4080, 3090 e incluso en GPUs de 8 GB si se cuantiza el base a 4-bit.
- Opciones de despliegue: `transformers` + `peft` (con `merge_and_unload()` para fusionar el adaptador y acelerar la inferencia), vLLM, llama.cpp/Ollama (tras convertir el modelo fusionado a GGUF) y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rsaxena3011/adaption_seed_train_jsonl` | LoRA sobre Qwen3-4B-Base | Adaptador r=32 sobre ~4B | No disponible | other | Hugging Face |
| `Qwen/Qwen3-4B-Base` | Modelo base completo | ~4B | No disponible | Apache 2.0 (según el base) | Hugging Face |
| Otros LoRA de Adaption AutoScientist | Adaptadores LoRA sobre Qwen3 | Variables | No disponible | other | Hugging Face |

No se dispone de comparativas públicas frente a clasificadores de spam/scam específicos para UPI en hindi, por lo que la comparación se limita al modelo base y a otros adaptadores de la misma plataforma.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere cargar `Qwen/Qwen3-4B-Base` y fusionar o aplicar el LoRA.
- Puede pasar por alto estafas reales o marcar como fraudulentos mensajes legítimos; no debe usarse como única fuente para decisiones financieras.
- La evaluación reportada es pequeña y en distribución (72 vs 28 y 80% de win rate), sin validación externa ni en dominios fuera de personal-finance.
- El dataset de entrenamiento es 100% personal-finance y 0% tecnología, lo que limita la generalización a otros dominios.
- Soporte multilingüe restringido a inglés e hindi; no se documenta comportamiento en castellano ni en otros idiomas.
- Licencia "other": es necesario revisar los términos exactos antes de un uso comercial.
- Riesgo de alucinación en las explicaciones generadas: el razonamiento en lenguaje natural puede contener afirmaciones incorrectas sobre el mensaje clasificado.
- No se documenta longitud de contexto soportada, por lo que mensajes muy largos pueden truncarse o degradar la clasificación.
- Advertencia de seguridad del autor: verificar remitentes, enlaces y solicitudes de pago por canales oficiales y no compartir OTP, PIN ni contraseñas.

## Enlaces

- Hugging Face: https://huggingface.co/rsaxena3011/adaption_seed_train_jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai
