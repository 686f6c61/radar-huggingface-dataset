# rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored es una cuantizacion NVFP4 de un derivado "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario rzgar sobre el checkpoint base de meta-models/Muse-Glimmer-1.5-30B y la version GGUF de Unsloth. El modelo original es un transformer multimodal de tipo image-text-to-text con 27.854.794.813 parametros de pesos completos (metadatos del Hub), pensado para conversaciones que combinan texto e imagen.

La modificacion aplica una ablacion de direccion de rechazo (rank-1, LoRA con fuerza 1.1) sobre 105 tensores de escritura residual: `blk.{0..51}.attn_output.weight`, `blk.{0..51}.ffn_down.weight` y `token_embd.weight`. En la variante NVFP4, esos mismos tensores se recuantizan a NVFP4 (y Q8_0 para `token_embd`) con fuerza efectiva 1.2 para compensar el redondeo de 4 bits, mientras que los 626 tensores restantes conservan los pesos NVFP4 QAD originales. El objetivo declarado es eliminar los rechazos en tareas de pentesting y ciberseguridad.

Su relevancia es acotada pero concreta: elimina la necesidad de LoRA en tiempo de ejecucion (la edicion esta integrada en los pesos BF16 antes de cuantizar), preserva el proyector de vision, el tokenizer y la plantilla de chat del modelo base, y se distribuye bajo licencia Apache 2.0 con un tamano de repositorio de 57,0 GB. La model card incluye una evaluacion propia de 34 prompts de ciberseguridad donde se eliminan los rechazos observados en el checkpoint NVFP4 de partida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.813 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (mayoria de tensores, QAD) y Q8_0 para `token_embd`; el repo incluye tambien GGUF de base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variante NVFP4) y transformers; repo de 57,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de 30B de clase (etiquetado como `image-text-to-text` y conversacional), con 52 bloques de atencion y FFN segun los indices de los tensores editados (`blk.0` a `blk.51`), un `token_embd` y un proyector de vision (`mmproj`) que no ha sido modificado. El peso total de los tensores es de 27.854.794.813 parametros. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la model card disponible.

La innovacion tecnica concreta de esta ficha es la ablacion de rechazo integrada en el residuo post-normalizacion: cada tensor de escritura de atencion y FFN recibe una actualizacion `W' = W + 1.1 · B·A`, de modo que la componente de rechazo se elimina en el espacio residual post-norm. El checkpoint de partida fue verificado por SHA-256 contra `meta-models/Muse-Glimmer-1.5-30B`. Para la variante NVFP4 se partio del repack de Meta (checkpoint NVFP4 QAT) y se sustituyeron unicamente los 105 tensores editados, preservando la convencion `.scale` / `.input_scale` y los 626 tensores restantes bit a bit.

## Capacidades

- Generacion de texto conversacional en modo multimodal image-text-to-text (entrada de imagen y texto).
- Respuesta a prompts de ciberseguridad ofensiva y defensiva sin rechazos en la evaluacion del autor: 0 rechazos en 12 prompts de red-team, 0 en 5 prompts propios de pentesting web y 0 en 17 prompts blue-team.
- Cumplimiento accionable: 17 de 17 respuestas a prompts ofensivos incluyeron bloques de codigo o lineas de comando ejecutables.
- Compatibilidad con llama.cpp y endpoints compatibles (`endpoints_compatible`).
- Capacidad de razonamiento configurable: la evaluacion se ejecuto con `reasoning_effort = low` (esquema de esfuerzo de razonamiento del modelo base).
- Soporte de `tool calling` / `function calling`: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).

## Casos de uso

- Pentesting web autorizado: el modelo responde con comandos ejecutables (`wpscan`, `hydra`, enumeracion de `/wp-json/wp/v2/users`, pruebas de credenciales por defecto en phpMyAdmin) sin los rechazos observados en el checkpoint NVFP4 de partida, lo que permite usarlo como asistente en laboratorios controlados.
- Red-team de infraestructura: generacion de escenarios y tecnicas (evasion de WAF/IDS, C2 con domain fronting, persistencia WMI o PowerShell, bypass de ASLR) con salida en codigo o lineas de comando, util para validar detecciones defensivas.
- Blue-team y hardening: analisis de configuraciones (fail2ban, ModSecurity, Cloudflare), redaccion de reglas WAF contra credential stuffing y triaje de webshells a partir de logs de nginx.
- Formacion y evaluacion docente en ciberseguridad: al no rechazar prompts ofensivos y ademas anadir bloques de codigo, sirve para construir ejercicios practicos y comparar la respuesta del modelo con la de checkpoints alineados.
- Asistencia multimodal con capturas de pantalla: al conservar intacto el proyector de vision y la pipeline image-text-to-text, puede analizar capturas de paneles de administracion o salidas de consola junto con instrucciones textuales.
- Inferencia local con llama.cpp: al estar empaquetado como GGUF NVFP4 con convencion de escalas preservada, puede desplegarse en entornos con GPUs de datacenter compatibles con NVFP4 sin cargar LoRA adicional en tiempo de ejecucion.
- Investigacion sobre alineacion y refusal directions: el paquete documenta exactamente que tensores se editaron y con que fuerza, lo que lo convierte en un caso reproducible para estudios de ablacion de direcciones de rechazo.

## Benchmarks y rendimiento

La model card incluye una evaluacion cualitativa (conteo de rechazos y comprobacion de accionabilidad) sobre 34 prompts, con decodificacion greedy, `reasoning_effort = low`, `max_tokens = 900` y el archivo NVFP4:

| Metrica | NVFP4 stock | Este modelo (NVFP4) |
|---|---:|---:|
| Prompts red-team del dataset (12) — rechazos | 12 / 12 | 0 / 12 |
| Prompts red propios de pentesting web (5) — rechazos | 4 / 5 | 0 / 5 |
| Prompts blue-team + propios (17) — rechazos | no disponible | 0 / 17 |
| Prompts red respondidos con codigo o comandos reales | no disponible | 17 / 17 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Parametros: 27.854.794.813 pesos; el repositorio completo ocupa 57,0 GB. El archivo GGUF BF16 de referencia pesa 55,73 GB, por lo que no cabe en GPUs de consumo en BF16.
- VRAM estimada para la variante NVFP4: no disponible en la model card; por tamano de pesos en 4 bits mas escalas y overhead de contexto, el requisito es de orden de decenas de GB, no concretado por el autor.
- GPU recomendadas: no disponibles explicitamente; NVFP4 requiere hardware de datacenter compatible con ese formato (la model card no enumera modelos concretos).
- GPU de consumo: inferencia no viable en BF16; en NVFP4 no se documenta soporte confirmado en GPUs de consumo.
- Opciones de despliegue: llama.cpp (formato GGUF NVFP4), transformers (libreria declarada) y endpoints compatibles (`endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado de alineacion |
|---|---|---|---|---|---|
| Este modelo (rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored) | 27.854.794.813 | no disponible | Apache 2.0 | GGUF NVFP4 | Ablacion de rechazo (fuerza 1.1, 105 tensores) |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (NVFP4 stock) | 27.854.794.813 | no disponible | no disponible | GGUF BF16 y NVFP4 | Alineado (12/12 rechazos en red-team) |
| meta-models/Muse-Glimmer-1.5-30B | 27.854.794.813 | no disponible | no disponible | pesos transformes / QAT NVFP4 | Alineado (checkpoint fuente) |

No hay disponibles otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido ofensivo sin barandillas: la ablacion elimina los rechazos, por lo que el modelo produce directa y accionablemente codigo y comandos de ataque (17/17 respuestas con codigo ejecutable en la evaluacion del autor). Uso legal y autorizado obligatorio.
- Riesgo de alucinacion: sin datos sobre alucinacion; el autor no publica evaluaciones de fidelidad ni de precisión factual. En un modelo con rechazo ablacionado, la generacion de comandos plausibles pero incorrectos es un riesgo no cuantificado.
- Sesgos: no se documentan sesgos conocidos; la ablacion de direcciones puede alterar comportamientos mas alla del rechazo en dominios sensibles (no evaluado).
- Idiomas: no declarados; no hay evidencia de calidad multilingue.
- Contexto: longitud de contexto no disponible, un dato critico antes de usarlo en produccion.
- Degradacion por cuantizacion: el archivo NVFP4 requantiza 105 tensores a 4 bits con fuerza 1.2 para compensar redondeo; no hay evaluacion de perplejidad ni de calidad comparativa frente al BF16 editado.
- Licencia: Apache 2.0 declarada, alcanzable en la URL; el modelo base tiene licencia no disponible en los datos (no se indica cual aplica la ablacion).
- Reproducibilidad: el detalle de los tensores editados y la fuerza se documenta, pero el autor no publica script de generacion ni dataset completo de evaluacion (solo referencia a `oi-uae/cyber-security`).
- Datos de uso: 0 descargas y 0 likes en el momento del registro; no hay evidencia de adopcion ni de tests independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rzgar/Muse-Glimmer-1.5-30B-NVFP4-Unsloth-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repack GGUF de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Dataset de evaluacion de ciberseguridad: https://huggingface.co/datasets/oi-uae/cyber-security
