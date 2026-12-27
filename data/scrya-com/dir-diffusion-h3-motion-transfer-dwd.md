# scrya-com/dir-diffusion-h3-motion-transfer-dwd

## Resumen

`dir-diffusion-h3-motion-transfer-dwd` (nombre interno: MiniMax-H3 Zero-VAE TARA-H3 Motion Transfer LoRA v0.1) es un adaptador LoRA de transferencia de movimiento para generacion de video, derivado de MiniMaxAI/MiniMax-H3 y publicado por el usuario scrya-com. Su objetivo es trasladar transiciones de pose entre identidades distintas (cross-identity) usando el codificador de condicionamiento TARA-H3 en modo `content` y un cabezal de decodificacion pixel-space DWD (`pi-H3 1.5`, 2 pasos) en lugar de VAE, lo que elimina el cuello de botella del VAE durante el bucle de entrenamiento y evaluacion.

El checkpoint es de investigacion (v0.1) y muy ligero en entrenamiento: 120 pasos, LoRA de rango 32 sobre 184 capas de los bloques 0 a 45, con los bloques 46 a 49 congelados de forma deliberada para no descalibrar el decoder DWD. El repositorio pesa 0.3 GB (solo pesos del adaptador y artefactos de evaluacion) y depende del stack base MiniMax-H3 mas el adaptador DWD, ambos en int8 con `convrot`.

Es relevante ahora porque demuestra un pipeline completo de transferencia de movimiento sin VAE (latentes H3 pre-calculados de entrada, salida pixel-space DWD) sobre una arquitectura de video de ultima generacion, con metricas reproducibles de similitud latente y flicker en transiciones held-out. Su principal restriccion es de licencia: hereda la MiniMax H3 Community License, que prohibe uso y redistribucion en los territorios excluidos (UE, Reino Unido, Corea del Sur y EE. UU.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32.0) sobre MiniMax-H3; condicionamiento TARA-H3 en modo `content`; decodificacion pixel-space con pi-H3 1.5 DWD (2 pasos); sin VAE en el bucle |
| Parametros totales | No disponible (el adaptador cubre 184 capas; el modelo base MiniMax-H3 no se detalla en la informacion) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (ventana de video de 7 frames latentes = 22 frames pixel a 512x768, ~0.9 s) |
| Tipos de cuantizacion | Stack base y adaptador DWD en int8 con `convrot`; el LoRA se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License (`license: other`); uso y redistribucion solo fuera de UE, Reino Unido, Corea del Sur y EE. UU. |
| Formato de pesos | safetensors (formato diffusers para el LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32.0 aplicado sobre las proyecciones `attn.qkv_proj`, `attn.out_proj`, `mlp.fc1` y `mlp.fc2` de los bloques 0 a 45 (184 capas en total) del modelo base MiniMax-H3. Los bloques 46 a 49 se congelan explicitamente (`frozen_leak=0`) para preservar la calibracion del decoder DWD de 2 pasos `pi-H3 1.5`. El stack base combina `minimax_h3_fl2va_pruned_int8_convrot.safetensors` y `pi_h3_1_5_2step_dwd_adapter_int8_convrot.safetensors`. El condicionamiento usa TARA-H3 con `mode="content"`, FlexAttention de coste O(S) durante el entrenamiento y un `cap` de 6.0.

El entrenamiento se realizo con el VAE fuera del bucle: se alimentan latentes H3 pre-calculados y se decodifica a pixel-space con el cabezal DWD `pi-H3`. El dataset consta de 200 pares dirigidos de transicion de pose entre identidades distintas (62 transiciones compartidas entre 5 personajes; 12 pares sobre 4 transiciones reservados como held-out), con 7 frames latentes (22 frames pixel a 512x768). Se entrenaron 120 pasos con `lr=1e-4` en una RTX 5090 (26.28 GB de VRAM pico, 7.13 s/paso), con una reduccion de `first20_mean_loss=0.75383` a `last20_mean_loss=0.04240`. No consta uso de RLHF, DPO ni datos adicionales fuera de esos pares.

## Capacidades

- Transferencia de movimiento entre identidades distintas (cross-identity) en clips cortos de transicion de pose (7 frames latentes, 22 frames pixel, ~0.9 s).
- Generacion de video condicionada por contenido mediante TARA-H3 en modo `content` con atencion FlexAttention O(S).
- Decodificacion pixel-space sin VAE mediante el cabezal DWD `pi-H3 1.5` de 2 pasos.
- Evaluacion de similitud latente respecto al objetivo (`lat_cos_target`) y estabilidad temporal (`flicker`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Capacidades de vision, audio o thinking mode no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en transferencia de movimiento: el adaptador sirve como punto de partida reproducible (120 pasos, loss y metricas held-out publicadas) para experimentar con transferencia de pose cross-identity sobre MiniMax-H3.
- Prototipos de animacion de personajes: permite probar transiciones de pose entre dos identidades (por ejemplo `golden->kimmy` o `clare->golden`) en clips de ~0.9 s antes de invertir en entrenamientos mas largos.
- Aceleracion de pipelines de video sin VAE: al decodificar en pixel-space con DWD (0.046-0.131 s por decodificacion segun los datos held-out), resulta adecuado para iteraciones rapidas en investigacion donde el VAE seria el cuello de botella.
- Evaluacion de decoders DWD: los bloques 46-49 congelados permiten estudiar el efecto de LoRAs sobre decoders pixel-space calibrados sin descalibrarlos.
- Generacion de demos de headshot cross-identity: la model card documenta un demo combinando `MT v2.0 fro99`, `TARA redistribute` y `pi-H3 1.5 2-step DWD`, util como referencia visual de calidad.
- Estudio de anclaje al frame 0: las limitaciones documentadas (anclaje fuerte a frame 0, transferencia debil de movimiento de piernas al final del clip) lo convierten en una base controlada para investigar augmentacion con `ref_image` de pose distinta y clips mas largos.
- No es adecuado para produccion sin reentrenamiento: es un checkpoint de investigacion v0.1 de 120 pasos, orientado a experimentacion, no a despliegue final.

## Benchmarks y rendimiento

Evaluacion zero-VAE DWD sobre 3 transiciones cross-identity held-out (datos de la model card):

| Transicion | `lat_cos_target` | `flicker` | `dwd_decode_s` |
|---|---|---|---|
| `arms_crossed_over_chest_lying__arms_crossed_stand:golden->kimmy` | 0.9873 | 0.00355 | 0.131 |
| `extended_side_lie__supine_one_leg_raise:golden->olive` | 0.9755 | 0.00450 | 0.047 |
| `one_hand_behind__crossed_ankles_recline:clare->golden` | 0.9798 | 0.00330 | 0.046 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, FVD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para entrenamiento: 26.28 GB pico en una RTX 5090 con 7.13 s/paso (LoRA rank 32, 120 pasos) usando latentes H3 pre-calculados y decodificacion DWD.
- VRAM para inferencia: no disponible de forma explicita; depende del modelo base MiniMax-H3 (pesos int8 con `convrot`) y del adaptador DWD, ambos requeridos.
- GPU recomendadas: RTX 5090 (referencia de entrenamiento); para inferencia se requiere una GPU con al menos la VRAM necesaria para cargar MiniMax-H3 en int8 mas el adaptador DWD (valor exacto no disponible).
- GPU consumer: el entrenamiento cabe en RTX 5090 segun los datos publicados; no hay datos para otras consumer GPU.
- Opciones de despliegue: scripts de `dir-diffusion` (rama `main`), `motion_transfer_dwd.py` con `--lora`; descarga con `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: `dwd_decode_s` de 0.046 a 0.131 s por decodificacion DWD en evaluacion held-out; tiempo de paso de entrenamiento 7.13 s/step.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `scrya-com/dir-diffusion-h3-motion-transfer-dwd` | LoRA rank 32 sobre MiniMax-H3 (184 capas) | 7 frames latentes (22 frames pixel, 512x768) | `lat_cos_target` 0.9755-0.9873, `flicker` 0.00330-0.00450 en 3 transiciones held-out | MiniMax H3 Community License (uso solo fuera de UE, UK, Corea del Sur y EE. UU.) | Hugging Face, repositorio de 0.3 GB |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| `pi-H3 1.5 2-step DWD` (adaptador) | No disponible | No disponible | Decodificacion pixel-space en 2 pasos; 0.046-0.131 s | No disponible | Requerido por este LoRA |

No se dispone de datos de modelos comparables adicionales de transferencia de movimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: derivado de MiniMax H3 bajo la MiniMax H3 Community License; el uso y la redistribucion solo se permiten fuera de los territorios excluidos (UE, Reino Unido, Corea del Sur y EE. UU.). No apto para espanos ni para despliegues en la UE.
- Checkpoint de investigacion (v0.1, 120 pasos): no es un modelo de produccion; la calidad esta acotada por el entrenamiento corto y el dataset reducido.
- Anclaje al frame 0: como `Subject f00` es igual a `Target f00` en estos clips de transicion de 0.9 s, el modelo se ancla fuertemente al primer frame y transfiere peor el movimiento de piernas y cuerpo al final del clip.
- Contraste reducido: la muestra `clare->golden` presenta un contraste ligeramente menor (`px_std=0.1874`).
- Longitud limitada: solo 7 frames latentes (22 frames pixel, ~0.9 s) a 512x768; no apto para clips largos.
- Dataset pequeño y con identidades limitadas: 200 pares sobre 5 personajes; el modelo puede generalizar mal a otras identidades o poses.
- Riesgo de alucinacion o artefactos visuales: no se documentan metricas de fidelidad semantica, sesgos sociales ni atributos demograficos del dataset.
- Idiomas y contexto textual: no disponible; el modelo es de video y no se documenta soporte multilingue.
- No se documentan sesgos conocidos ni pruebas de robustez en la informacion proporcionada.
- Dependencia de stack externo: requiere MiniMax-H3 en int8 (`convrot`), el adaptador DWD `pi-H3 1.5` y el repositorio `dir-diffusion`; el uso de los bloques 46-49 queda deshabilitado por diseno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scrya-com/dir-diffusion-h3-motion-transfer-dwd
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia incluida en el repositorio: `LICENSE` (MiniMax H3 Community License)
- Avisos legales: `NOTICE`
- Repositorio de codigo de inferencia: `dir-diffusion`, rama `main` (script `motion_transfer_dwd.py`, sin URL directa en la informacion disponible)
- Artefactos incluidos: `mt_tara_lora.safetensors`, `train_log.jsonl`, `eval_metrics.json`, `eval_contact_sheet.png`, `demo_contact_sheet.png`
- No se encontraron papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
