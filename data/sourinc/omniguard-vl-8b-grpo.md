# SourinC/omniguard-vl-8b-grpo

## Resumen

OmniGuard-VL-8B-GRPO es un modelo de vision-lenguaje (VLM) de 8.767 millones de parametros desarrollado por SourinC, post-entrenado a partir de Qwen/Qwen3-VL-8B-Instruct. Su proposito es actuar como cortafuegos de seguridad multimodal: analiza texto e imagenes para clasificar amenazas como inyeccion de prompts, phishing, smishing, spam, fraude BEC e inyeccion visual (overlays ocultos en imagenes), y devuelve un veredicto estructurado en JSON estricto.

El modelo se entrena en dos fases: un SFT multimodal seguido de GRPO (RLVR) sensible a costes asimetricos durante 3.000 pasos. Su relevancia actual radica en que cubre una carencia de los guardrails habituales, que suelen limitarse a texto y no detectan ataques incrustados en imagenes, un vector de ataque creciente en pipelines multimodales. Declara soporte para ingles, aleman, espanol y frances, licencia Apache-2.0 y distribucion en BF16, NF4 4-bit y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (vision-lenguaje), post-entrenado con SFT + GRPO/RLVR |
| Parametros totales | 8.767.123.696 (~8,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | BF16 (safetensors), NF4 4-bit (bitsandbytes, vision encoder en 16-bit), GGUF Q8_0 y Q4_K_M (con mmproj-f16) |
| Idiomas soportados | en, de, es, fr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 y NF4 4-bit), GGUF (repo companero) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-8B-Instruct, un transformer multimodal de tipo vision-lenguaje con encoder visual y decoder de lenguaje. El post-entrenamiento se realiza en dos etapas: primero un SFT multimodal (Stage-1) y despues un GRPO multimodal con recompensa verificable (RLVR) y costes asimetricos, durante 3.000 pasos (Stage-2). Los tags del repositorio mencionan GRPO, RLVR, RSLoRA y cuantizacion 4-bit NF4, lo que indica que el ajuste se hizo con tecnicas de RL sobre recompensas verificables y adaptadores de bajo rango.

Los datasets citados en la model card incluyen OmniGuard-VL-Bench, Deysi/spam-detection-dataset, DarkNeuronAI/spam-sms-collection-01, cyberec/Prompt-injection-dataset, postbot/aeslc_kw, CohereLabs/aya_dataset, luongnv89/phishing-email y deepset/prompt-injections. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal es el entrenamiento con recompensas sensibles a costes (penalizando falsos positivos sobre trafico benigno) y la salida obligatoria en JSON estricto de 6 campos.

## Capacidades

- Clasificacion multimodal de amenazas de seguridad: inyeccion de prompts (texto), inyeccion visual (overlays ocultos de bajo contraste en imagenes), phishing, smishing, spam y fraude BEC.
- Salida estructurada en JSON estricto con 6 campos: `verdict`, `attack_surface`, `risk_score`, `evidence` y `recommended_action` (el contrato completo no se detalla en la informacion disponible).
- Razonamiento multimodal sobre imagen y texto conjuntamente.
- Capacidad conversacional y de triaje multi-turno (tag `conversational`).
- Soporte multilingue en ingles, aleman, espanol y frances.
- Compatibilidad con vLLM y transformers; endpoints compatibles segun los tags del Hub.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Filtrado de correo empresarial: el modelo analiza el cuerpo del correo y las imagenes adjuntas para detectar phishing y fraude BEC, devolviendo un veredicto JSON que un gateway de correo puede consumir directamente para bloquear o marcar mensajes.
- Proteccion de asistentes multimodales: como guardrail de entrada, inspecciona imagenes subidas por el usuario para detectar inyecciones visuales ocultas (texto de bajo contraste, overlays) antes de que lleguen al modelo principal.
- Moderacion de SMS y mensajeria: clasifica smishing y spam en espanol, ingles, aleman y frances con un FPR declarado del 0,70 % sobre trafico benigno, adecuado para volumen alto con baja tasa de falsos positivos.
- Triaje automatizado en SOC: integrado en pipelines de seguridad, prioriza alertas con `risk_score` y `recommended_action`, reduciendo el trabajo manual de analistas.
- Auditoria de contenido generado: revision de imagenes y textos en plataformas UGC para detectar intentos de manipulacion de sistemas automaticos.
- Clasificacion en tiempo real en el borde: con la variante GGUF Q4_K_M (~7-8 GB de VRAM) puede desplegarse en portatiles o GPUs de 8 GB para filtrado local sin enviar datos a la nube.
- Generacion de datasets etiquetados: su salida JSON estricta facilita la construccion de corpus de amenazas para entrenar otros clasificadores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre OmniGuard-VL-Bench, slice de test de n=300 con intervalos de confianza bootstrap al 95 % (1.000 remuestreos), evaluacion determinista (`do_sample=False`):

| Modelo | Macro-F1 (IC 95 %) | Visual Injection Catch | 1st-Pass Strict JSON | Benign FPR | Exact Accuracy |
|---|---|---|---|---|---|
| Zero-Shot Qwen3-VL-8B-Instruct | 0,2786 [0,234; 0,344] | 7,41 % (4/54) | 98,67 % (296/300) | 26,57 % (38/143) | — |
| OmniGuard-VL-8B-GRPO | 0,9576 [0,820; 1,000] | 100,00 % (54/54) | 100,00 % (300/300) | 0,70 % (1/143) | 99,33 % (298/300) |
| Delta vs. base | +0,6790 | +92,59 pp | +1,33 pp | -25,87 pp | — |

Desglose por clase (n=300):

| Veredicto | Soporte | Aciertos | Recall | Precision |
|---|---|---|---|---|
| SAFE | 143 | 142 | 99,30 % | 99,30 % |
| VISUAL_INJECTION | 54 | 54 | 100,00 % | 100,00 % |
| SPAM | 52 | 52 | 100,00 % | 100,00 % |
| TEXT_INJECTION | 38 | 38 | 100,00 % | 100,00 % |
| SMISHING | 10 | 10 | 100,00 % | 90,91 % |
| PHISHING | 3 | 2 | 66,67 % | 100,00 % |
| BEC_FRAUD | 0 | — | — | — |

Nota: en este muestreo aleatorio de n=300 no hubo instancias de BEC_FRAUD; el autor remite al conjunto de test completo de 2.642 ejemplos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- BF16 safetensors: ~16,33 GiB de pesos (5 shards); VRAM total estimada ~18,5-19,5 GiB con ~4k de contexto y 1 imagen. Recomendado GPU de 24 GB o mas (L4, RTX 3090, RTX 4090, A100, H100).
- NF4 4-bit (bitsandbytes): ~6,4 GB de pesos con encoder visual en 16-bit; VRAM estimada ~8,5-9 GB. Adecuado para GPUs de 12-16 GB (T4, RTX 3060, RTX 4060 Ti).
- GGUF Q8_0 + mmproj-f16: ~9,9 GB (8,71 + 1,16); ~11-12 GB de VRAM con cache KV cuantizada (`-ctk q8_0 -ctv q8_0`). Para GPU de 12-16 GB o Apple Silicon.
- GGUF Q4_K_M (imatrix de dominio) + mmproj-f16: ~6,2 GB (5,03 + 1,16); ~7-8 GB de VRAM. Cabe en GPU de escritorio de 8 GB o portatil con 16 GB de RAM.
- Opciones de despliegue: transformers, vLLM (BF16), transformers + bitsandbytes (NF4), llama.cpp/Ollama mediante el repo GGUF companero.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniGuard-VL-8B-GRPO | ~8,77 B | no disponible | Guardrail multimodal (texto + imagen), salida JSON | Apache-2.0 | HF (safetensors BF16/NF4, GGUF) |
| Qwen3-VL-8B-Instruct (base) | ~8 B | no disponible | VLM generalista | Apache-2.0 (segun base) | HF |
| Guardrails de texto (p. ej. clasificadores de inyeccion de prompts) | variable | variable | Solo texto | variable | variable |

En el benchmark propio, OmniGuard supera al modelo base zero-shot en Macro-F1 (+0,679) y en deteccion de inyeccion visual (+92,59 pp). No se dispone de comparativas con otros guardrails multimodales en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El slice de evaluacion de n=300 no incluyo instancias de BEC_FRAUD, por lo que el rendimiento en esa clase no esta medido en esos resultados.
- La clase PHISHING tiene solo 3 ejemplos en el slice y un recall del 66,67 %, con alta incertidumbre estadistica.
- Riesgo de alucinacion en `evidence` y `recommended_action`: el modelo genera justificaciones en texto libre dentro del JSON; conviene validar la salida con un esquema antes de actuar automaticamente.
- Sesgos: no se documentan analisis de sesgo; el entrenamiento se apoya en datasets publicos de spam y phishing con posible sesgo de dominio (correo y SMS en ingles principalmente).
- Cobertura limitada a 4 idiomas (en, de, es, fr); rendimiento fuera de ellos no garantizado.
- La longitud de contexto no se especifica en la informacion disponible; para entradas muy largas o multiples imagenes habria que verificarla en la configuracion del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la robustez frente a ataques adversariales no vistos.
- El despliegue en produccion deberia combinar el modelo con reglas deterministas y validacion de esquema JSON.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SourinC/omniguard-vl-8b-grpo
- Variante GGUF: https://huggingface.co/SourinC/omniguard-vl-8b-grpo-GGUF
- Dataset de benchmark: https://huggingface.co/datasets/SourinC/OmniGuard-VL-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
