# qwegnai/Ling-3.2-air-hq8g32-shvq3g64

## Resumen

Ling-3.2-air es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por inclusionAI, con arquitectura `bailing_moe_v3_vl` de mezcla de expertos (MoE). El paquete analizado, `qwegnai/Ling-3.2-air-hq8g32-shvq3g64`, es una cuantizacion nativa del modelo base `inclusionAI/Ling-3.2-air` creada por el usuario qwegnai para su motor de inferencia Qwegn, un runtime en Swift 6.2 y Metal 4 orientado a Apple Silicon.

El modelo cuenta con 124.000 millones de parametros totales y 5.500 millones activos por token, con una longitud de contexto nativa de 262.144 tokens. La cuantizacion mixta `HQ8_G32 + SHVQ3_G64` comprime los pesos a 52,23 GiB (3,41 bits por parametro), lo que permite mantener el modelo completamente residente en un Mac de 128 GB de memoria unificada. Es relevante porque demuestra que un MoE multimodal de gran escala puede ejecutarse integramente en hardware de consumo de Apple con velocidades de decodificacion superiores a 100 tok/s mediante decodificacion especulativa NextN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3_vl` (MoE multimodal con KDA y MLA) |
| Parametros totales | 124 B |
| Parametros activos | 5,5 B por token |
| Longitud de contexto | 262.144 tokens (`rope_theta = 6.000.000`) |
| Tipos de cuantizacion | `HQ8_G32` (8,50 bpw), `SHVQ3_G64` (3,25 bpw), `BF16`, `F32`; media de 3,41 bits por parametro |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `QWP1` (contenedor propio de Qwegn; no es safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `bailing_moe_v3_vl` con 42 capas de tronco: 35 capas KDA de rango completo (`no_kda_lora`, `conv_k=4`, `kda_lower_bound=-5`) y 7 capas MLA con RoPE desacoplado y Direct-Q (KV latente de 512D, 32 cabezas, 128D NoPE mas 64D RoPE intercalado). Dispone de 2 capas densas de 6144 y 40 capas MoE con limitacion de grupo (512 expertos enrutados con top-8 mas 1 compartido de 768, `n_group=8`, `topk_group=4`, con clamp SwiGLU por capa en L35-41). Incluye una capa NextN MTP (L42) para decodificacion especulativa y un ViT de 27 capas y 1152D con 16 cabezas, proyeccion lineal GELU de 2 capas y VideoRoPE 3D `[8, 12, 12]`. La dimension oculta es 2560 y el vocabulario de 157.184 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable del paquete es la cuantizacion mixta: los expertos enrutados usan `SHVQ3_G64` (cuantizacion vectorial esferica con transformada de Hadamard) a 3,25 bpw, mientras que las proyecciones densas, KDA, MLA, `lm_head`, NextN y ViT usan `HQ8_G32` a 8,50 bpw, con embeddings, normas y routers en BF16/F32.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de vision mediante ViT de 27 capas con VideoRoPE 3D, lo que sugiere soporte de video ademas de imagen.
- Contexto largo nativo de 262.144 tokens, con recall verificado de 3/3 agujas a 16,9K, 67,0K y 137,4K tokens.
- Decodificacion especulativa mediante capa NextN MTP (`mtp=1`), con hasta 1,98 tokens por paso.
- Capacidades agenticas: 64/88 (72,7%) en evaluacion agentica segun la model card.
- Generacion de codigo: 79/100 en Code-100, 45/50 en HumanEval y 34/50 en MBPP.
- Soporte de cache de prefijo caliente con latencia de 7 ms.
- Capacidad de batching (`B=4` y `B=8`) con decodificacion sumada de hasta 205,4 tok/s.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o articulos de hasta 262.144 tokens combinando texto e imagenes, gracias a su contexto nativo y al recall verificado a 137,4K tokens.
- Asistente local en Mac de 128 GB: al residir al 100% en memoria unificada con 52,23 GiB de pesos, permite ejecutar un MoE de 124B en un portatil o sobremesa Apple sin depender de la nube.
- Generacion de codigo asistida: con 79/100 en Code-100 y 45/50 en HumanEval, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo locales.
- Procesamiento de video e imagen: el ViT con VideoRoPE 3D permite tareas de descripcion de video, analisis de fotogramas y respuesta a preguntas visuales.
- Servidor de inferencia local con cache de prefijo: la latencia de 7 ms en cache caliente lo hace apto para aplicaciones conversacionales con prompts repetidos, como agentes con system prompt fijo.
- Evaluacion de agentes multi-paso: con un 72,7% en tareas agenticas, puede usarse como nucleo de agentes que requieren planificacion y uso de contexto largo.
- Investigacion sobre cuantizacion extrema: el paquete sirve como referencia reproducible para estudiar el impacto de SHVQ3 a 3,25 bpw en expertos MoE frente a cuantizaciones uniformes.

## Benchmarks y rendimiento

Los datos de la model card corresponden al motor Qwegn v0.52.0+ sobre un Apple M5 Max de 128 GB con GPU de 40 nucleos.

| Metrica | Resultado |
|---|---|
| Prefill CLI (7,4K) | 3.204,1 tok/s |
| Prefill `llmprobe` (4,1K / 32,9K / 65,5K) | 3.128 / 1.774 / 1.135 tok/s |
| TTFT en frio / cache caliente | 87 ms / 7 ms (540,1x) |
| Decodificacion estandar (CLI `mtp=0`) | 80,10 tok/s |
| Decodificacion especulativa (CLI `mtp=1` / serve) | 103,12 / 105,4 tok/s |
| Decodificacion especulativa `llmprobe` (predecible) | 118,5 tok/s (1,98 tok/paso) |
| Batching `B=4` / `B=8` | 151,0 / 205,4 tok/s (decodeSum) |
| Conformidad API | 291/291 (100%) |
| Capacidad | 37/37 (100%, strong) |
| Fidelidad | 36/36 (100%) |
| Agentico | 64/88 (72,7%) |
| Code-100 | 79/100 (HumanEval 45/50, MBPP 34/50) |
| Core-10 | 10/10 (100%) |
| Recall 3 agujas (16,9K / 67,0K / 137,4K) | 3/3 en las tres profundidades |
| Paridad con oraculo PyTorch FP16 | < 5e-3 de diferencia maxima absoluta |

No hay comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM o memoria unificada: 49,22 GiB de pesos en configuracion CLI sin vision; 50,42 GiB con NextN `mtp=1`; 54,96 GiB en modo servidor con ViT y 4 GiB de cache. Se recomienda un Mac con 128 GB de memoria unificada para residencia total.
- GPU recomendadas: Apple M5 Max de 40 nucleos (medido). El runtime Qwegn es exclusivo de Apple Silicon con Metal 4, por lo que no se soportan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Mac con 128 GB de memoria unificada; no hay datos para Mac de 64 GB (los pesos solos ocupan 49-50 GiB, por lo que 64 GB seria muy justo o insuficiente con cache KV).
- Opciones de despliegue: exclusivamente Qwegn (v0.52.0+ recomendado, v0.36.0+ minimo). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa el contenedor `QWP1`.
- Cache KV: modos `q4` (2.800 B/token), `q8` (4.508 B/token) y `f16` (8.064 B/token).
- Latencia y throughput: prefill de hasta 3.204 tok/s, decodificacion de 80-118 tok/s segun modo, TTFT de 87 ms en frio y 7 ms con cache caliente.
- Asignaciones en estado estacionario: 0 durante la inferencia segun la model card.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `inclusionAI/Ling-3.2-air` seria la referencia natural, pero no se han incluido sus especificaciones ni resultados de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- El paquete solo carga en el motor Qwegn; no es un safetensors, GGUF ni MLX, por lo que no puede usarse con las herramientas de inferencia habituales.
- Dependencia exclusiva de Apple Silicon con Metal 4: no hay soporte para GPU NVIDIA, AMD ni CPU generica.
- La cuantizacion SHVQ3 a 3,25 bpw en los expertos enrutados puede introducir degradacion en tareas sensibles a precision, aunque la model card reporta paridad con oraculo FP16 por debajo de 5e-3 en las pruebas realizadas.
- Los benchmarks publicados son del propio autor del paquete y del motor Qwegn, no evaluaciones independientes.
- No se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingue concreto.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia MIT del paquete permite uso comercial, pero conviene verificar la licencia del modelo base `inclusionAI/Ling-3.2-air` de forma independiente.
- El numero de descargas (37) y likes (1) es bajo, lo que sugiere poca validacion por parte de la comunidad.
- El repo ocupa 56,1 GB, lo que exige espacio en disco considerable ademas de la memoria unificada.
- La fecha de creacion (noviembre de 2026) y actualizacion (diciembre de 2026) son posteriores a la fecha actual, lo que puede indicar metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Ling-3.2-air-hq8g32-shvq3g64
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Motor Qwegn: https://github.com/qwegnai/qwegn
