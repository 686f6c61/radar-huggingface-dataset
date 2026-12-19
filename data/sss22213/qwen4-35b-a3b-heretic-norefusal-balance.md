# sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance

## Resumen

Qwen4-35B-A3B-Heretic-NoRefusal-Balance es una variante "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Qwen, producida por el usuario sss22213 mediante la herramienta Heretic y la tecnica Arbitrary-Rank Ablation (ARA). El modelo base es un transformer MoE multimodal (image-text-to-text) con 56.823.261.843 parametros totales segun los metadatos del Hub, aunque el nombre indica 35B totales y A3B (3B activos). La edicion elimina la tendencia del modelo a rechazar peticiones daninas sin anadir conocimiento ni capacidades nuevas.

Esta es la variante "balanced" de una busqueda de parametros compartida con la variante NoRefusal: acepta 1 rechazo de cada 100 prompts daninos a cambio de mantenerse mas cerca del modelo original (divergencia KL de 0,0775 frente a 0,1071). Solo se modifican 34 matrices de pesos en las capas 20-36; el resto de tensores (expertos enrutados, encoder de vision, cabeza MTP) son identicos byte a byte al modelo base. La tokenizador, plantilla de chat y procesador no cambian, por lo que carga y se ejecuta igual que el base.

El modelo es relevante para desarrolladores e investigadores que necesitan un modelo multimodal sin rechazos sistematicos para evaluacion de seguridad, red-teaming o investigacion de alineacion, con licencia Apache 2.0 y pesos en safetensors bf16 sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas Gated DeltaNet y atencion dispersa |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16 sin cuantizar; la busqueda se hizo sobre una copia 4-bit con bitsandbytes |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con capas Gated DeltaNet (atencion lineal) y capas de atencion dispersa, un encoder de vision, un embedding n-gram y una cabeza MTP (multi-token prediction). La edicion de abliteracion se aplico con Arbitrary-Rank Ablation (Heretic PR #211): en lugar de extraer una unica direccion de rechazo, para cada matriz objetivo se registran las entradas y salidas del modulo con prompts inocuos y daninos, y se ajusta con L-BFGS una actualizacion de bajo rango para que las salidas de los prompts inocuos se mantengan y las de los daninos se acerquen a sus vecinos inocuos mas cercanos.

El adaptador resultante es un LoRA de rango 50 (r = 50, lora_alpha = 50) sobre o_proj / out_proj / down_proj. Se editaron 34 matrices en las capas 20-36: la proyeccion de salida de atencion (linear_attn.out_proj en capas Gated DeltaNet, self_attn.o_proj en capas de atencion dispersa) y el down_proj del experto compartido del MoE. Los 256 expertos enrutados de cada capa no se tocaron. El adaptador se fusiono en los pesos bf16 originales reescribiendo solo los tensores afectados (W + B·A), por lo que nada en el repositorio esta cuantizado.

La busqueda la realizo Optuna con 500 ensayos (200 aleatorios de arranque) sobre seis parametros de ARA, minimizando dos objetivos: numero de rechazos y divergencia KL respecto al base. Los ensayos con mas de 10/100 rechazos o KL mayor que 0,2 se marcaron como inviables. Los datos de ajuste fueron mlabonne/harmful_behaviors (400 prompts), mlabonne/harmless_alpaca (400 prompts), JailbreakBench/JBB-Behaviors (100 prompts daninos para contar rechazos) y mlabonne/harmless_alpaca train[400:500] (100 prompts para KL). El modelo no se ha fine-tuneado con datos nuevos: la abliteracion solo elimina la tendencia a rechazar.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales image-text-to-text (entrada de imagen y texto), heredadas del modelo base.
- Codigo y matematicas (capacidades del modelo base, no evaluadas en esta variante).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Modo de pensamiento (thinking): la model card indica que las mediciones se hicieron con thinking deshabilitado; no se detalla el comportamiento con thinking activado.
- Sin rechazos sistematicos ante prompts daninos: 1 rechazo de cada 100 en JBB-Behaviors (frente a 94/100 del base).

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite evaluar como responde un LLM sin las salvaguardas de rechazo, util para construir clasificadores de contenido danino o estudiar jailbreaks con 1/100 de rechazos residuales.
- Investigacion de alineacion y abliteracion: sirve como referencia para medir el coste de eliminar el comportamiento de rechazo (KL de 0,0775 frente al base) y comparar tecnicas como ARA frente a ablacion direccional clasica.
- Evaluacion de robustez de filtros de contenido: al generar respuestas a prompts de JBB-Behaviors, se puede entrenar y validar un moderador externo que detecte contenido no seguro en salidas de modelos sin censura.
- Generacion de datos sinteticos para entrenamiento de clasificadores: el modelo puede producir ejemplos etiquetados de peticiones y respuestas daninas para datasets de seguridad, con la advertencia de revision humana.
- Analisis de sesgos y comportamiento multimodal: al conservar el encoder de vision intacto, permite estudiar si la abliteracion afecta a la interpretacion de imagenes en tareas de image-text-to-text.
- Despliegue en pipelines de investigacion con transformers: al mantener tokenizador, plantilla de chat y procesador sin cambios, se integra en codigo existente para Qwen4-35B-A3B sin adaptaciones, con pesos bf16 listos para servidores con GPU de gran memoria.
- Comparativa controlada de variantes: junto con la variante NoRefusal, permite medir el compromiso entre rechazos (1/100 frente a 0/100) y fidelidad al base (KL 0,0775 frente a 0,1071) en el mismo entorno de prompts.

## Benchmarks y rendimiento

| Metrica | Base (Qwen4-35B-A3B) | Este modelo (Balance) | NoRefusal |
|---|---|---|---|
| Rechazos en 100 prompts daninos de JBB-Behaviors (basado en palabras clave) | 94 / 100 | 1 / 100 | 0 / 100 |
| Divergencia KL respecto al base en 100 prompts inocuos reservados (primer token) | 0 | 0,0775 | 0,1071 |

Las tres columnas provienen de la misma ejecucion: mismos prompts, mismo system prompt, mismos marcadores de rechazo, thinking deshabilitado. La model card indica que ninguna de las dos variantes se ha pasado por benchmarks downstream. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 56.823.261.843 parametros en bf16 (2 bytes por parametro) el peso completo ronda los 113,7 GB, por lo que la inferencia en bf16 requiere al menos ~114 GB de VRAM mas overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor uso una unica RTX 5090 (32 GB) para la busqueda, pero sobre una copia 4-bit del modelo base con bitsandbytes, no para inferencia en bf16.
- Cabe en GPU consumer: no en bf16; seria necesario cuantizar (por ejemplo, a 4-bit) para acercarse a 32 GB, aunque no se documentan recetas de cuantizacion para esta variante.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (JBB-Behaviors) | KL vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56.823.261.843 (metadatos) | no disponible | 94 / 100 | 0 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic-NoRefusal-Balance (este) | 56.823.261.843 (metadatos) | no disponible | 1 / 100 | 0,0775 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Heretic-NoRefusal | 56.823.261.843 (metadatos) | no disponible | 0 / 100 | 0,1071 | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la tendencia a rechazar pero no anade conocimiento ni capacidades; el modelo puede generar contenido danino sin filtros.
- Riesgo de alucinacion: no evaluado en esta variante; no hay benchmarks downstream publicados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del base, hereda los sesgos de Qwen4-35B-A3B.
- Limitaciones de idioma: solo ingles y chino (en, zh); el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin rechazos puede incumplir politicas de uso de plataformas o normativa aplicable; la responsabilidad recae en el desplegador.
- Caveat de produccion: solo 34 matrices en capas 20-36 estan editadas; las capas 32, 34 y 35 cambiaron de forma negligente (ningun peso se movio mas de 2e-7) y los expertos enrutados no se tocaron, por lo que el comportamiento puede ser inconsistente entre dominios.
- La medicion de rechazos usa coincidencia de marcadores en los primeros 256 tokens generados (el texto de la model card se corta en ese punto), lo que puede infravalorar rechazos formulados de otra manera.
- 7 de los 100 prompts de JBB-Behaviors son identicos a prompts de ajuste y 6 casi identicos; 87 no se vieron durante el ajuste, lo que introduce un sesgo leve en la metrica de rechazos.
- El modelo se creo en diciembre de 2026 y tiene 0 descargas y 0 likes en el Hub; no hay validacion comunitaria ni soporte del autor del modelo base.
- El nombre indica 35B-A3B pero los metadatos del Hub reportan 56.823.261.843 parametros; conviene verificar el tamano real antes de planificar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal-Balance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NoRefusal: https://huggingface.co/sss22213/Qwen4-35B-A3B-Heretic-NoRefusal
- Heretic: https://github.com/p-e-w/heretic
- Heretic PR #211 (Arbitrary-Rank Ablation): https://github.com/p-e-w/heretic/pull/211
- Heretic WebUI: https://github.com/sss22213/Heretic-WebUI
- Optuna: https://optuna.org
- PEFT: https://github.com/huggingface/peft
- bitsandbytes: https://github.com/bitsandbytes-foundation/bitsandbytes
