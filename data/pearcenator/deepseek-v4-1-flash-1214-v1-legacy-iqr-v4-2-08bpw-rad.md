# Pearcenator/DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214 V1 Legacy es una cuantización comunitaria del modelo multimodal DeepSeek-V4.1-Flash-1214 (763B de parámetros totales, ~32B activos) empaquetada por Pearcenator en un único contenedor de 251,94 GiB para el motor de inferencia Radiance, escrito en C++/HIP y orientado a GPUs AMD RDNA4 (gfx1201). El modelo base combina una arquitectura YOCO-RCO de MLA dispersa de 40 capas, un MoE de 384 expertos por capa, una tabla Engram PLE de dos capas, un drafter DSpark de tres etapas y una torre de visión ViT nativa de 32 capas.

La build aplica cuantización multi-tasa Trellis GPTQ con calibración de 1.214 Hessianos a los expertos enrutados (u4/u3/u2 según sensibilidad a KLD), INT8 rotado para la atención y el experto compartido, y F32/BF16 para routers, normas y coeficientes residuales. Su relevancia ahora es histórica más que operativa: el propio autor la marca como DEPRECATED y recomienda migrar a las builds V3 Compact (2,48 bpw) o V3 Flagship (3,19 bpw), calibradas desde el checkpoint FP8 nativo con 15.360 Hessianos vivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con YOCO-RCO sparse MLA (40 capas), 384 expertos por capa (top-8 + 1 compartido), Engram PLE de 2 capas, drafter DSpark de 3 etapas y torre de visión ViT de 32 capas |
| Parámetros totales | 763B (modelo base) |
| Parámetros activos | ~32B (MoE) |
| Longitud de contexto | 400.000 tokens (configuración TP4 incluida en el repo) |
| Tipos de cuantización | Expertos MoE: Trellis GPTQ multi-tasa u4/u3/u2 (fwht128, escalas de fila f32); atención, experto compartido, compresor e indexador: INT8 rotado (i8a8h, fwht128, escalas bf16 grupo-128); routers, normas y coeficientes mHC: F32; tabla Engram: ggml iq4_nl (~103 GiB); embeddings y lm_head: ggml q8_0; torre ViT: BF16 con normas F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor único Radiance `.rad` (251,94 GiB / 270.517.260.288 bytes), plantilla Jinja y perfiles JSON de placement |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 presenta una arquitectura MoE de 40 capas con 384 expertos enrutados por capa y activación top-8 más un experto compartido. La atención emplea YOCO-RCO con MLA dispersa: 20 capas de autoatención y 20 capas de reutilización de KV YOCO. Se añaden una tabla Engram PLE de dos capas (`blk.1` y `blk.14`, ~103 GiB), un drafter de bloques DSpark de tres etapas acoplado (`blk.40..42`) con shortlist Markov de 32 candidatos y una torre de visión ViT nativa de 32 capas con proyector.

La cuantización de esta build concreta es obra de Pearcenator, no del entrenamiento original. Los expertos enrutados se codifican con Trellis GPTQ en tres cohortes de tasa variable (caliente en u4, media en u3, cola fría en u2), calibradas con 1.214 Hessianos, mientras que la atención, el experto compartido, el compresor y el indexador usan INT8 rotado con fwht128. La verificación de calidad publicada solo compara este contenedor de 251,94 GiB frente al contenedor cuantizado anterior de 258,13 GiB (Wave 0-2); el KLD contra los pesos nativos de DeepSeek-V4.1-Flash-1214 estaba en curso en el momento de publicar la model card. La información disponible no detalla datos de entrenamiento (número de tokens, composición del dataset ni si hubo RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento conmutable mediante etiquetas think en la plantilla de chat verificada (Minja).
- Comprensión multimodal de imagen y texto: pipeline `image-text-to-text` con torre ViT nativa de 32 capas y TTFT multimodal de 0,91 s según el autor.
- Tool calling mediante el formato DSML de DeepSeek (`<｜DSML｜function_calls>`), soportado por la plantilla de chat incluida.
- Decodificación especulativa mediante el drafter DSpark de tres etapas con shortlist Markov de 32 candidatos, fijado por completo en VRAM en la configuración recomendada.
- Contexto de hasta 400.000 tokens en la configuración TP4 incluida.
- Capacidad de trazar razonamiento multi-paso y agentes, aunque la model card no documenta benchmarks específicos de agentes.

## Casos de uso

- Inferencia local de gran escala sobre hardware AMD RDNA4: la build está diseñada específicamente para el motor Radiance en C++/HIP sobre gfx1201, con un perfil de colocación `expert_tiered` que reparte expertos entre 128 GiB de VRAM y 80 GiB de RAM fijada, alcanzando una tasa de aciertos de VRAM del 95,3-96,1 %.
- Asistente multimodal con imágenes: la torre ViT, cargada solo en peticiones con imagen (`vision-tower-placement: ram`), permite consultas sobre documentos escaneados o capturas sin coste de VRAM en reposo.
- Razonamiento de contexto largo: la ventana de 400.000 tokens de la configuración TP4 permite analizar repositorios completos o expedientes extensos en un único prompt.
- Generación de código con tool calling: el formato DSML y la plantilla Jinja permiten integrar el modelo en agentes que invocan funciones herramientas en entornos de desarrollo.
- Investigación sobre cuantización extrema: el contenedor sirve como referencia reproducible (SHA-256 publicado) para estudiar el impacto de cuantización multi-tasa Trellis GPTQ en un MoE de 763B.
- Evaluación de motores de inferencia HIP: los perfiles de expertos por capa (`ds41-1214-live-expert-profile-43l.json`) permiten reproducir políticas de colocación y medir tasa de aciertos de caché en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta build V1 Legacy. La model card indica que la verificación interna solo compara el contenedor de 251,94 GiB frente al contenedor cuantizado anterior de 258,13 GiB, y que el KLD contra los pesos nativos estaba pendiente. A modo de referencia, el autor publica cifras para las builds sucesoras: V3 Compact (2,48 bpw) con KLD 0,0266, Top-1 del 95,46 %, 105,1 tok/s en decodificación ponderada y 6.745-6.818 tok/s de prefill a 64K con 210 W; V3 Flagship (3,19 bpw) con KLD 0,0126 y Top-1 del 96,9 %.

## Requisitos de hardware

- VRAM estimada: la configuración de referencia usa 4 GPUs de 32 GB (128 GiB de VRAM) más 192-256 GiB de RAM y almacenamiento NVMe; los expertos se reparten en `128 GiB` de VRAM más `80 GiB` de RAM fijada.
- GPUs recomendadas: AMD RDNA4 (gfx1201), configuración TP4 de 4×32 GB. No se documenta soporte para NVIDIA en esta build.
- GPU de consumo: no cabe en GPUs de consumo; el contenedor pesa 251,94 GiB y requiere multi-GPU.
- Opciones de despliegue: motor Radiance (C++/HIP), imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest` del repositorio RadianceTP4-Lab; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para esta build; la tabla Engram de ~103 GiB se transmite desde NVMe o se fija en RAM según el host, lo que condiciona la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 V1 Legacy (esta build) | 763B totales / ~32B activos | 400.000 (config TP4) | 2,08 bpw, 251,94 GiB | MIT | Deprecada por el autor |
| DeepSeek-V4.1-Flash-1214 Compact IQR 2.48bpw Radiance | 763B totales / ~32B activos | no disponible | 2,48 bpw, 298,60 GB | no disponible en la información | Build recomendada diaria |
| DeepSeek-V4.1-Flash-1214 IQ3R-4R 3.19bpw Radiance | 763B totales / ~32B activos | no disponible | 3,19 bpw, 439,34 GB | no disponible en la información | Build recomendada máxima precisión |
| DeepSeek-V4.1-Flash-1214 (checkpoint nativo) | 763B totales / ~32B activos | no disponible | FP8 nativo | no disponible en la información | Modelo base |

## Limitaciones y advertencias

- Build marcada como DEPRECATED por el autor; se recomienda migrar a V3 Compact (2,48 bpw) o V3 Flagship (3,19 bpw).
- Calidad no verificada contra los pesos nativos: solo existe una comparación interna entre contenedores cuantizados.
- Requiere hardware AMD RDNA4 (gfx1201) y el motor Radiance; no hay soporte documentado para CUDA ni para motores estándar del ecosistema.
- La tabla Engram de ~103 GiB exige NVMe o RAM adicional según configuración, lo que impacta en latencia y coste de infraestructura.
- Idiomas soportados no disponibles en la información; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación no cuantificado en la información disponible.
- Licencia MIT declarada, pero la model card no detalla obligaciones adicionales derivadas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-V1-Legacy-IQR-V4-2.08bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build V3 Compact: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-Compact-IQR-2.48bpw-Radiance
- Build V3 Flagship: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Repositorio de configuración y laboratorio: https://github.com/Pearcenator/RadianceTP4-Lab
