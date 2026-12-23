# williamli0623/llf-metaworld-gemma4-e4b-loras

## Resumen

`williamli0623/llf-metaworld-gemma4-e4b-loras` es un repositorio de 24 adaptadores LoRA (PEFT) entrenados sobre el modelo base `google/gemma-4-E4B-it`. Los adaptadores provienen del trabajo del equipo CommE5069 Team 19 titulado "One Feedback Program, Three Uses: Action-Withholding Guidance, Distillation, and RL in Meta-World", y estan orientados a tareas de control y planificacion en entornos de simulacion tipo Meta-World y LLF-Bench.

El repositorio se organiza en dos bloques: 20 adaptadores obtenidos mediante RL online con GRPO (carpeta `rl/`) y 4 adaptadores de destilacion/SFT sin texto (carpeta `sft/`). Cada adaptador modifica 258 modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) con rango 16 y alpha 32 en la mayoria de casos, salvo el adaptador combinado SFT→RL de rango 32 y alpha 64.

Es relevante porque documenta un caso practico de aplicacion de RL con GRPO sobre un modelo multimodal pequeno (familia Gemma 4 E4B) para generar politicas de accion en entornos simulados, con diagnosticos de extraccion verificables (`metadata.json` por subcarpeta) y sin destilacion de APIs propietarias. El repo ocupa 1,7 GB y esta distribuido bajo los terminos de licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer multimodal Gemma 4 E4B |
| Parametros totales | No disponible (depende del modelo base; los adaptadores son LoRA de rango 16/32) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (adaptadores en `adapter_model.safetensors`); el modelo base admite las cuantizaciones soportadas por Gemma 4 E4B |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre `google/gemma-4-E4B-it` (revision `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`), un modelo multimodal de la familia Gemma 4. Cada LoRA cubre 258 modulos lineales de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). La mayoria usa rango 16 y alpha 32; el adaptador combinado `rl/llf8-e4b-grpo-sft2rl-none` usa rango 32 y alpha 64 y se extrae directamente contra el modelo base, por lo que se carga en un solo paso sin apilar antes el adaptador SFT.

El entrenamiento combina tres usos de un mismo programa de feedback: guia por retencion de accion, destilacion de politicas sin texto y RL online episodico con GRPO. Los adaptadores `rl/` se obtuvieron con GRPO sobre dos suites (Clean LLF-8 y MT3) y distintas variantes de feedback (`facts` con shaping, `hn_prog`, `static_only`, `hint`, `hn`, `none`) y semillas (42, 102, 202). Los adaptadores `sft/` se extrajeron de salidas BF16 fusionadas mediante SVD truncada exacta, con error estandar entre 3,5e-5 y 3,7e-5 (por debajo de 1 ULP de BF16) y una relacion de salto en valores singulares de 3,5x a 4,3x en r=16. Los datos de entrenamiento provienen de un programa de feedback calibrado con juego propio, expertos scriptados, profesores de pesos abiertos (incluido `Qwen3.8-27B-FP8`) y RL GRPO online; no se distribuyen checkpoints destilados de APIs propietarias.

## Capacidades

- Generacion de acciones y politicas para tareas de manipulacion en Meta-World y LLF-Bench (32 tareas en los adaptadores SFT).
- Razonamiento multi-paso en entornos episodicos, con variantes de feedback que incluyen planes estaticos (`hn_prog`), pistas (`hint`) y senales de exito binarias.
- Aprendizaje por refuerzo online con GRPO sobre el modelo base, con adaptadores especificos por semilla y por brazo de feedback.
- Destilacion de politicas sin texto a partir de profesores scriptados y de pesos abiertos.
- Capacidades multimodales heredadas del modelo base Gemma 4 E4B (no detalladas en la informacion disponible).
- Soporte de carga via `peft` + `transformers` y despliegue con `vllm` mediante `--enable-lora`.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion en RL para control robotico simulado: usar los adaptadores `rl/llf8-e4b-grpo-*` como puntos de partida para reproducir experimentos de GRPO con distintas variantes de feedback (facts, hint, hn, none) sobre Clean LLF-8 y comparar curvas de recompensa.
- Evaluacion de tecnicas de destilacion sin texto: cargar los adaptadores `sft/gemma-4-e4b-expert32-lora` o `sft/gemma-4-e4b-teacher27b-lora` para medir la fidelidad de la destilacion frente a profesores scriptados o de pesos abiertos en las 32 tareas de Meta-World.
- Estudio de extraccion LoRA por SVD truncada: los diagnosticos de `metadata.json` (error estandar y relacion de salto de valores singulares) permiten validar pipelines de extraccion de adaptadores a partir de modelos fusionados en BF16.
- Benchmarking de politicas en LLF-Bench: emplear los adaptadores por semilla (42, 102, 202) para analizar varianza entre semillas y robustez del entrenamiento GRPO.
- Integracion en pipelines de evaluacion con vLLM: descargar una subcarpeta concreta con `snapshot_download(..., allow_patterns=...)` y servirla con `--enable-lora --lora-modules` para comparar variantes de feedback en produccion de inferencia.
- Reproducibilidad academica: el repositorio documenta autor, equipo, trabajo asociado y revision exacta del modelo base, lo que facilita replicar los experimentos en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resumenes de evaluacion final y los diagnosticos de extraccion por adaptador se almacenan en el `metadata.json` de cada subcarpeta, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los adaptadores LoRA en BF16 son ligeros (rango 16/32 sobre 258 modulos), pero el modelo base Gemma 4 E4B en BF16 requiere aproximadamente 8-9 GB de VRAM solo para pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano del modelo base, cabria en GPUs consumer de gama alta (RTX 4090, 24 GB) en BF16 y en GPUs de datacenter (A100, H100) para entrenamiento o lotes grandes.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 y similares con cuantizacion o BF16 ajustado, aunque no se documenta en la ficha.
- Opciones de despliegue: `peft` + `transformers` (ejemplo incluido en la model card con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`) y `vllm` con `--enable-lora --lora-modules`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `williamli0623/llf-metaworld-gemma4-e4b-loras` | LoRA sobre Gemma 4 E4B | No disponible | RL GRPO + destilacion en Meta-World/LLF-Bench | Gemma Terms of Use | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-E4B-it` (modelo base) | Familia E4B | No disponible | Modelo multimodal generalista | Gemma Terms of Use | Hugging Face |
| Adaptadores LoRA de RL para entornos simulados (otros) | No disponible | No disponible | RL sobre modelos abiertos | Variable | No disponible |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas concretas; la comparativa se limita al modelo base y a la categoria general de adaptadores LoRA para RL en simulacion.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de validacion por terceros.
- Los adaptadores estan especializados en Meta-World y LLF-Bench; su uso fuera de esos entornos no esta documentado.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y de redistribucion que deben revisarse antes de desplegar en produccion.
- Los adaptadores son derivados del modelo base; los sesgos y riesgos de alucinacion del base Gemma 4 E4B se heredan.
- No se documentan idiomas soportados ni longitud de contexto; no se debe asumir comportamiento multilingue.
- El adaptador `rl/llf8-e4b-grpo-sft2rl-none` requiere rango 32 y alpha 64 y se carga directamente sobre el base; mezclarlo con otros adaptadores puede no ser trivial.
- Los diagnosticos de extraccion (`metadata.json`) son la unica fuente de verificacion; no hay benchmarks publicados que confirmen el rendimiento.
- El repo pesa 1,7 GB por acumulacion de 24 adaptadores; conviene descargar solo la subcarpeta necesaria con `allow_patterns`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/williamli0623/llf-metaworld-gemma4-e4b-loras
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma Terms of Use: https://ai.google.dev/gemma/terms
