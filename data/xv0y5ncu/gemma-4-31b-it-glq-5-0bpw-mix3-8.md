# xv0y5ncu/Gemma-4-31B-it-GLQ-5.0bpw-mix3-8

## Resumen

Gemma-4-31B-it-GLQ-5.0bpw-mix3-8 es una cuantizacion de precision mixta del modelo google/gemma-4-31B-it, publicada por el usuario xv0y5ncu en Hugging Face. Emplea el esquema GLQ (E8 lattice quantization) con un presupuesto medio de 5,0 bits por peso (bpw) y un rango de asignacion de 3 a 8 bits por capa, lo que reduce el peso en disco de aproximadamente 62 GB en bf16 a unos 24 GB.

El objetivo es hacer viable la inferencia de un modelo de 31B en una unica GPU de 24-32 GB, donde el modelo base en bf16 necesita tres o mas GPU. Segun el autor, los pesos ocupan unos 16,5 GiB en GPU frente a 57,9 GiB en bf16, y el modelo conserva el comportamiento del base dentro del ruido estadistico de las evaluaciones realizadas. La cuantizacion es una obra derivada y mantiene la licencia Apache 2.0 del modelo original.

La ficha describe la cuantizacion y su modelo base, incluyendo requisitos de despliegue, benchmarks comparativos frente a bf16 y limitaciones conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), decodificador de texto; el modelo base incluye torres de vision y audio no cuantizadas |
| Parametros totales | 31B (modelo base); 12.027.607.404 parametros de pesos completos en los metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan presupuestos de hasta 64k tokens en modo thinking) |
| Tipos de cuantizacion | GLQ 5,0 bpw de precision mixta (rango 3-8 bits por capa), E8 lattice, RHT, LDLQ |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer de 31B parametros con capacidades multimodales (texto, vision y audio) segun la model card. Esta publicacion es exclusivamente una cuantizacion de los pesos del decodificador de texto; las torres de vision y audio no estan cuantizadas y deben deshabilitarse en vLLM mediante `limit_mm_per_prompt` con valores 0.

El metodo GLQ combina varias tecnicas: un codebook de shells de la retícula E8 con 65.536 entradas en bloques de 8 dimensiones, una transformada de Hadamard aleatorizada (RHT) para rotar entradas y salidas, retroalimentacion LDLQ basada en descomposicion LDL por bloques durante la codificacion, cuantizacion residual en N etapas para capas de 3 bpw o mas, y asignacion de precision mixta mediante un proxy de sensibilidad derivado de la traza del Hessiano con ganancia decreciente. El presupuesto de bits se concentra en las capas mas sensibles: q/k/v en las capas tempranas del decodificador y per_layer_projection en las tardias. El asignador es greedy con rendimientos decrecientes (proxy_loss × 4^-(b-min_bpw)).

No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat.
- Modo thinking (razonamiento extendido) activable mediante `enable_thinking=True` en la plantilla de chat; el autor recomienda `max_new_tokens=16384` para tareas de razonamiento matematico.
- Razonamiento matematico y de conocimiento general, evidenciado en los benchmarks MMLU-Pro y AIME-2024/AIME-2026.
- Capacidades multimodales del modelo base (vision y audio) presentes en la arquitectura, pero no cuantizadas y deshabilitadas en el despliegue recomendado con vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (`en`).

## Casos de uso

- Despliegue de un modelo de 31B en una unica GPU de 24-32 GB: la cuantizacion reduce los pesos a unos 16,5 GiB, lo que permite ejecutar el modelo en tarjetas como RTX 4090 o RTX PRO 6000 donde bf16 no cabe.
- Razonamiento matematico en produccion: el modo thinking con presupuestos de hasta 64k tokens permite resolver problemas de competicion (AIME) y aritmetica compleja, con una calidad indistinguible del base en las evaluaciones del autor.
- Evaluacion de conocimiento general: MMLU-Pro con modo thinking y contexto de 16k tokens ofrece una alternativa cuantizada para tareas de QA y razonamiento de dominio general.
- Servicio de chat conversacional en ingles: la plantilla de chat y el pipeline text-generation permiten integrarlo en aplicaciones de atencion al usuario con vLLM como servidor.
- Investigacion sobre cuantizacion: el modelo sirve como referencia reproducible para estudiar el impacto de GLQ (E8 lattice, RHT, LDLQ) frente a bf16 con el mismo harness de evaluacion.
- Liberacion de VRAM para contexto largo: al reducir los pesos de 57,9 a 16,5 GiB, el margen restante puede dedicarse a cache KV y ventanas de contexto mayores en tareas de razonamiento.
- Integracion en pipelines de transformers: el modelo se carga con `AutoModelForCausalLM` y el paquete `glq` registra la configuracion de cuantizacion, lo que facilita su uso en scripts de evaluacion personalizados.

## Benchmarks y rendimiento

Evaluacion emparejada frente al base en bf16 sobre vLLM 0.23.0, una RTX PRO 6000, modo thinking y el mismo harness (mismos items con shuffle fijo y mismo muestreo). Son pass@1 de una sola muestra con n pequeno, por lo que son indicativos.

| Benchmark | n | bf16 | GLQ 5.0 bpw |
|---|---|---|---|
| MMLU-Pro (thinking, 16k) | 60 | 86,7 % (52/60) | 90,0 % (54/60) |
| AIME-2024 (thinking, 32k) | 30 | 86,7 % (26/30) | 90,0 % (27/30) |
| AIME-2026 (thinking, 64k) | 30 | 90,0 % (27/30) | 83,3 % (25/30) |

Las diferencias caen dentro del ruido de una sola muestra y varian en ambas direcciones (GLQ por delante en MMLU-Pro y AIME-2024, bf16 por delante en AIME-2026). No hubo truncamientos en ninguna de las tres evaluaciones. El autor no reclama paridad ni perdida de calidad mas alla de "indistinguible con este n".

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16,5 GiB de pesos en GPU (GLQ 5,0 bpw) frente a 57,9 GiB en bf16; el autor indica que el modelo cabe en una GPU de 24-32 GB incluyendo cache KV (24 GB de pesos mas cache KV en el ejemplo de instalacion).
- GPU recomendadas: RTX PRO 6000 (medida por el autor), GPU de 24-32 GB en general como RTX 4090; en bf16 el base requiere 3 o mas GPU.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas como la RTX 4090, segun la estimacion del autor.
- Opciones de despliegue: vLLM 0.23.0 o superior con `quantization="glq"` y `limit_mm_per_prompt` a 0 para modo solo texto; transformers con el paquete `glq` registrando la configuracion; el kernel CUDA personalizado se compila JIT en el primer uso (unos 30 s). Requiere torch>=2.0, transformers>=5.0 y CUDA 12.x; se recomienda fijar transformers entre 5.13.1 y 5.15 (excluida) porque 5.15.0 rompe la carga de gemma-4 en vLLM.
- Latencia y throughput: no disponibles; el autor senala que en GPU grandes donde bf16 ya cabe, bf16 decodifica mas rapido y la ventaja de GLQ es la huella de memoria, no la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (bf16) | 31B | no disponible | Apache 2.0 | Hugging Face | MMLU-Pro 86,7 %; AIME-2024 86,7 %; AIME-2026 90,0 % (n=60/30/30) |
| xv0y5ncu/Gemma-4-31B-it-GLQ-5.0bpw-mix3-8 | 31B (12.027.607.404 parametros de pesos) | no disponible | Apache 2.0 | Hugging Face | MMLU-Pro 90,0 %; AIME-2024 90,0 %; AIME-2026 83,3 % (mismo n) |
| Alternativas cuantizadas de gemma-4-31B (GGUF, AWQ, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa disponible es unicamente con el modelo base en bf16; no se han encontrado datos de otras cuantizaciones en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`en`); no hay datos de rendimiento en otros idiomas.
- Las torres de vision y audio no estan cuantizadas y deben deshabilitarse en vLLM; el despliegue recomendado es solo texto.
- Los benchmarks tienen n muy pequeno (30-60 items) y una sola muestra; las diferencias frente a bf16 no son concluyentes.
- Riesgo de alucinacion: no se han publicado datos especificos para esta cuantizacion; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La cuantizacion no cambia la licencia (Apache 2.0), pero el autor remite a la licencia de Gemma 4 en ai.google.dev/gemma/docs/gemma_4_license para los terminos del modelo base.
- Requiere fijar transformers por debajo de 5.15: la version 5.15.0 mueve gemma-4 a una configuracion por capa y rompe la carga en vLLM (afecta tambien al bf16 original).
- En scripts con vLLM es obligatorio el guard `if __name__ == "__main__"` por el metodo de arranque "spawn" de multiprocessing tras inicializar CUDA.
- El paquete `glq` y su kernel CUDA se compilan en el primer uso; se necesita CUDA 12.x.
- En GPU grandes donde bf16 ya cabe, GLQ no ofrece ventaja de velocidad, solo de huella de memoria.
- El modelo tiene 0 likes y 198 descargas en el momento de la consulta; es una publicacion de terceros, no oficial de Google.

## Enlaces

- Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-31B-it-GLQ-5.0bpw-mix3-8
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
