# Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD es una cuantización comunitaria del modelo DeepSeek-V4.1-Flash-1214 (modelo base de DeepSeek de 763B parámetros totales y unos 32B activos) empaquetada en un único contenedor de 251,94 GiB (270,54 GB) para el motor de inferencia Radiance, escrito en C++/HIP y orientado a GPU AMD RDNA4 (gfx1201). El autor del empaquetado es Pearcenator, y el repositorio está etiquetado como base de un pipeline image-text-to-text, con torre de visión ViT nativa de 32 capas.

El modelo resuelve el problema de servir un MoE de gran tamaño en hardware AMD de consumo/prosumidor: emplea cuantización multi-tasa Trellis GPTQ para los 384 expertos por capa (hasta 40 capas), INT8 rotado para la atención MLA dispersa YOCO-RCO, F32/BF16 para routers y normas, y un borrador DSpark de 3 etapas para decodificación especulativa. El contenedor está marcado como DEPRECATED por el propio autor, que recomienda migrar a sus builds V3 (2,48 bpw y 3,19 bpw) calibrados sobre el checkpoint FP8 nativo.

Es relevante ahora porque ilustra una tendencia práctica: la cuantización multi-rate calibrada por Hessianas (1214 Hessianas en este build) combinada con motores nativos ROCm/HIP para llevar modelos de 763B a configuraciones de 4× 32 GB con colocación en disco/RAM de grandes tablas de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA dispersa YOCO-RCO (40 capas: 20 self-attn + 20 YOCO KV-reuse), 384 expertos por capa top-8 + 1 compartido, Engram PLE de 2 capas, borrador DSpark de 3 etapas y torre de visión ViT nativa de 32 capas |
| Parametros totales | 763B (modelo base) |
| Parametros activos | ~32B (modelo base) |
| Longitud de contexto | Hasta 400.000 tokens según la configuración TP4 de 4× 32 GB incluida en `configs/tp4-4x32gb-400k.yaml` |
| Tipos de cuantizacion | Multi-rate Trellis GPTQ (u4, u3, u2) para expertos MoE; INT8 rotado (`i8a8h`, `fwht128`) para MLA, shared expert, compressor, indexer y `dspark.fc`; F32 para routers/normas/mHC; BF16 para torre de visión y proyecciones; `ggml iq4_nl` para la tabla Engram PLE (~103 GiB); `ggml q8_0` para embeddings y `lm_head` |
| Idiomas soportados | No disponible (no se especifica en la información proporcionada) |
| Licencia | MIT |
| Formato de pesos | Contenedor único Radiance `.rad` (`deepseek-v4.1-flash-1214-yoco-rco-u2fast.rad`, 251,94 GiB / 270.517.260.288 bytes) |

## Arquitectura y entrenamiento

El modelo base combina 40 capas de atención MLA dispersa con arquitectura YOCO (reutilización de KV: 20 capas self-attention y 20 capas de reutilización de KV), un MoE de 384 expertos por capa con top-8 y un experto compartido, y un módulo Engram PLE de 2 capas en las capas 1 y 14 con una tabla n-gram de ~103 GiB. Además, incorpora un borrador de bloques DSpark de 3 etapas (capas 40-42) con shortlist Markov de 32 candidatos para decodificación especulativa, y una torre ViT de 32 capas para entrada multimodal imagen-texto.

El empaquetado no reporta datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) porque la información disponible corresponde únicamente al contenedor cuantizado. El proceso de cuantización sí documenta calibración con 1214 Hessianas de activaciones, asignación por cohortes de sensibilidad (cohortes "hot/medium/cold", con u4/u3/u2 respectivamente y `fwht128` + escalas por fila F32), un perfil de activación por capa de 43 capas (`ds41-1214-live-expert-profile-43l.json`) para la colocación `expert_tiered`, y un chat template incompatible con etiquetas think activables y tool calling DSML. La verificación de calidad interna solo compara contra un contenedor Wave 0-2 previo (no contra los pesos nativos FP8), por lo que el KLD de referencia nativa está pendiente.

## Capacidades

- Generación de texto y razonamiento con modo extendido activable mediante etiquetas think en el chat template.
- Tool calling y function calling en formato DSML (`<｜DSML｜function_calls>`).
- Entrada multimodal imagen-texto mediante torre ViT nativa de 32 capas (pipeline `image-text-to-text`, `0.91 s` de TTFT multimodal reportados).
- Decodificación especulativa mediante borrador DSpark de 3 etapas, con shortlist Markov de 32 candidatos.
- Atención con contexto largo hasta 400.000 tokens según la configuración TP4 incluida.
- Reutilización de KV entre capas (YOCO-RCO) para reducir memoria de atención en inferencia de contexto largo.
- Capacidades de agentes multivuelta derivadas de la ventana de contexto y del soporte de tool calling (no se reportan benchmarks específicos de agentes).
- Idioma: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware AMD RDNA4: servir un modelo de 763B con torre de visión en 4× 32 GB (128 GiB VRAM) usando Radiance TP4, con colocación en disco/RAM de la tabla Engram de ~103 GiB.
- Procesamiento de documentos extensos con visión: combinar OCR implícito vía la torre ViT con contexto de hasta 400.000 tokens para analizar expedientes completos en una sola pasada, aprovechando la reutilización KV YOCO.
- Atención al cliente multi-turno: el borrador DSpark y el modo de razonamiento activable permiten respuestas con trazas largas manteniendo 105,1 tok/s en el build Compact V3; en este V1 no se reporta throughput.
- Laboratorios de cuantización e investigación: el repositorio incluye los recibos `benchmarks/kld-wave3.json` y el perfil de activación de 43 capas, útiles para reproducir y comparar estrategias multi-rate de GPTQ con Hessianas.
- Evaluación de motores ROCm/HIP: el contenedor es un banco de pruebas realista para medir colocación tiered de expertos (95,3-96,1% de hit rate en VRAM), prefetch NVMe y `tp-wire`.
- Agentes con tool calling en producción interna: el chat template Minja incluye llamadas DSML y tokens de imagen escapados, adecuado para pipelines que alternen texto, imagen y herramientas.
- No se recomienda como build de producción: el propio autor lo marca como DEPRECATED y apunta a V3 Compact (2,48 bpw) o V3 Flagship (3,19 bpw).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo contiene `benchmarks/kld-wave3.json`, que compara el contenedor V1 (251,94 GiB) contra un contenedor Wave 0-2 previo (258,13 GiB), no contra los pesos nativos DeepSeek-V4.1-Flash-1214. El KLD de referencia nativa para V1 (2,08 bpw) y V2 (1,83 bpw) está en progreso.

Datos de rendimiento reportados para los builds V3 que sustituyen a este V1 (a título de referencia del autor):

| Build | bpw | Tamano | KLD (ref. nativa) | Decode | Prefill 64K |
|---|---|---|---|---|---|
| V3 Compact | 2,48 | 298,60 GB | 0,0266 (95,46% Top-1) | 105,1 tok/s ponderado | 6.745-6.818 tok/s a 210 W |
| V3 Flagship | 3,19 | 439,34 GB | 0,0126 (96,9% Top-1) | no disponible | no disponible |

## Requisitos de hardware

- VRAM en TP4: 128 GiB (4× 32 GB) según `configs/tp4-4x32gb-400k.yaml`, con 192-256 GiB de RAM del sistema y NVMe para la tabla Engram (~103 GiB).
- GPU objetivo: AMD RDNA4 (gfx1201). No se reporta compatibilidad con NVIDIA en la información disponible.
- Colocación: expertos MoE en `expert_tiered` (128 GiB VRAM + 80 GiB RAM fijada, 95,3-96,1% de hit rate en VRAM), torre ViT en RAM (se carga solo en peticiones con imagen), Engram en disco o RAM según configuración (`ngram-placement: disk|ram`), `output` fragmentado en VRAM y embeddings en RAM.
- Memoria recomendada: 256 GiB de RAM para fijar completamente la tabla Engram.
- Latencia multimodal: 0,91 s de TTFT reportados para la torre de visión.
- Despliegue: motor Radiance (C++/HIP) mediante la imagen `ghcr.io/pearcenator/radiance-tp4-lab:latest` y el repositorio [Pearcenator/RadianceTP4-Lab](https://github.com/Pearcenator/RadianceTP4-Lab). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Decodificación: `tp-wire: exact`; el borrador DSpark se fija al 100% en VRAM con `expert-pin-top: 0.0245` (96/96 unidades).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Hardware | Estado |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD (este) | 763B totales, ~32B activos | Hasta 400K (config TP4) | Trellis GPTQ multi-rate 2,08 bpw, 251,94 GiB | MIT | AMD RDNA4, 4× 32 GB | DEPRECATED por el autor |
| DeepSeek-V4.1-Flash-1214-Compact-IQR-2.48bpw-Radiance | 763B, ~32B activos | No disponible en la informacion | 2,48 bpw, 298,60 GB | MIT (el repo padre indica MIT) | AMD RDNA4, Radiance | Recomendado como uso diario |
| DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance | 763B, ~32B activos | No disponible en la informacion | 3,19 bpw, 439,34 GB | MIT (el repo padre indica MIT) | AMD RDNA4, Radiance | Recomendado como tope de precision |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 763B, ~32B activos | No disponible en la informacion | FP8 nativo | MIT | Infraestructura multi-GPU | Fuente oficial |

## Limitaciones y advertencias

- El contenedor está marcado como DEPRECATED por el autor; se mantiene solo como referencia histórica y recomienda migrar a los builds V3 calibrados sobre FP8 nativo.
- La validación de calidad no compara contra los pesos nativos de DeepSeek-V4.1-Flash-1214: el KLD reportado solo es una diferencia entre contenedores cuantizados, y el KLD de referencia nativa está pendiente.
- La cuantización a 2,08 bpw con cohortes u2 en la cola fría de expertos implica mayor pérdida de precisión que los builds 2,48 bpw y 3,19 bpw.
- Licencia MIT en el contenedor, pero conviene verificar los términos del modelo base y de los pesos cuantizados antes de uso comercial.
- Dependencia exclusiva del motor Radiance (C++/HIP) y de GPU AMD gfx1201; no hay soporte documentado para ecosistemas NVIDIA ni para vLLM, llama.cpp u Ollama.
- La tabla Engram ocupa ~103 GiB y debe residir en NVMe o RAM; sin 256 GiB de RAM ni disco rápido el rendimiento puede degradarse de forma notable.
- No hay identificadores de idiomas declarados ni evaluación de sesgos o alucinación en la información disponible.
- El chat template Minja requiere manejo correcto de tokens de imagen escapados y del etiquetado think; un tratamiento incorrecto puede afectar a las llamadas de herramientas.
- El contexto de 400.000 tokens está condicionado a la configuración TP4 de 4× 32 GB; no se confirma en configuraciones menores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQR-V4-2.08bpw-RAD
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build V3 Compact (2,48 bpw): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-Compact-IQR-2.48bpw-Radiance
- Build V3 Flagship (3,19 bpw): https://huggingface.co/Pearcenator/DeepSeek-V4.1-Flash-1214-IQ3R-4R-3.19bpw-Radiance
- Motor Radiance TP4 Lab: https://github.com/Pearcenator/RadianceTP4-Lab
- Configuraciones: https://github.com/Pearcenator/RadianceTP4-Lab/tree/main/configs
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen de contenedor: `ghcr.io/pearcenator/radiance-tp4-lab:latest`
