# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2

## Resumen

NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 es un modelo borrador (drafter) de decodificación especulativa de tipo DFlash-2, desarrollado por nxtlvltech, pensado para acelerar la inferencia del modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview. No es un modelo conversacional generalista: su función es proponer secuencias de tokens candidatos que el modelo objetivo verifica, reduciendo la latencia de generación sin degradar la calidad del resultado.

Con 709.260.544 parámetros (0,709B), arquitectura densa de 5 capas de decodificador, hidden_size de 3072, 24 cabezas de atención (8 KV), head_dim de 128, intermediate_size de 8192, block_size de 16 y sliding_window de 2048, el modelo se distribuye en safetensors BF16 (1,32 GiB) y en GGUF para llama.cpp (bf16, q8_0 y q4_k_m). Está entrenado sobre trayectorias on-policy con temperatura 1,0 y top_p 0,95, con trazas de razonamiento en su totalidad, en cinco dominios equilibrados: matemáticas, código, tool calling, chat y prosa.

Su relevancia actual radica en que permite desplegar decodificación especulativa multi-plataforma (Intel Arc, NVIDIA CUDA, Apple Metal, AMD ROCm, Vulkan y CPU) con pesos pequeños y licencia Apache 2.0, lo que facilita integrar aceleración de inferencia en entornos de producción sin depender de hardware propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: transformer denso de 5 capas de decodificador, 24 cabezas de atencion, 8 cabezas KV, head_dim 128, intermediate_size 8192, block_size 16, sliding_window 2048, conv grouped_causal (k=2, g=16), selector_rank 256, top_k 16, mask_token_id 999 |
| Parametros totales | 709.260.544 (0,709B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sliding_window de 2048 en el drafter) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (4,67 BPW) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (arch=dflash, 81 tensores) |

## Arquitectura y entrenamiento

El modelo es un drafter DFlash-2 de arquitectura densa con 5 capas de decodificador, hidden_size de 3072, 24 cabezas de atención y 8 cabezas KV (atención agrupada), head_dim de 128 e intermediate_size de 8192. Incorpora una ventana deslizante de 2048, una convolución grouped_causal con k=2 y g=16, un selector de rango 256 con top_k 16 y un mask_token_id de 999. Se condiciona en las capas del modelo objetivo con target_layer_ids [4, 12, 20, 28, 36] (indexadas desde 0 en config.json de Hugging Face; [5, 13, 21, 29, 37] indexadas desde 1 en los metadatos GGUF de llama.cpp), sobre un modelo objetivo de 40 capas y vocabulario de 262.144 (Tekken v15).

El entrenamiento se realizó sobre 48.000 trayectorias on-policy con temp=1,0 y top_p=0,95 (30,55M tokens totales, 23,76M de respuesta, 100% con trazas de razonamiento) repartidas en cinco dominios: matemáticas, código, tool calling, chat y prosa. Se pasó una auditoría de cero contaminación contra 174.177 prompts de evaluación retenidos y 5.876.030 8-gramas. El entrenamiento partió de un warm-start del V1 step1500, con 2 épocas, 4.000 pasos, batch efectivo de 24, learning rate 1e-4 con decaimiento coseno y dpal alpha de 0,35, ejecutado en 12 GPU Intel Arc Pro B70 (384 GiB de VRAM agregada, sin GPU NVIDIA y sin offload a CPU), con duración de 9 h 03 min 41 s y pico de asignación de 10,01 GiB. La puerta de paridad de captura (cap_on) reportó una coincidencia de argmax entre fp8_head y el motor de 0,9883, por encima del umbral de 0,95.

## Capacidades

- Generación de borradores para decodificación especulativa sobre el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview.
- Soporte de razonamiento en modo thinking: las trayectorias de entrenamiento incluyen trazas de razonamiento en su totalidad.
- Soporte de tool calling y function calling, presente como uno de los cinco dominios de entrenamiento.
- Capacidad multilingüe en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Integración con llama.cpp mediante arquitectura GGUF arch=dflash, con 81 tensores.
- Integración con el runtime B-Line (bline-server / xenithium-server) para Intel Arc Pro B70 y B60 mediante safetensors.
- Decodificación especulativa con árboles de profundidad variable (selector top_k 16, block_size 16).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Aceleración de inferencia en producción con llama.cpp: el drafter se carga junto al modelo objetivo en CUDA, Metal, ROCm, Vulkan, SYCL o CPU y propone cadenas de tokens que el modelo objetivo verifica, reduciendo la latencia por token generado en despliegues existentes.
- Servicio de chat multi-turno de baja latencia: al ser un drafter condicionado sobre el modelo objetivo, acelera la generación de respuestas conversacionales en los diez idiomas soportados sin alterar el contenido producido por el modelo principal.
- Generación de código asistida en IDE: el drafter acelera la producción de tokens en tareas de autocompletado y generación de fragmentos de código, aprovechando que el dominio de código forma parte del entrenamiento.
- Razonamiento matemático en modo thinking: las trazas de razonamiento presentes en el entrenamiento permiten acelerar la generación de cadenas de razonamiento largas en tareas matemáticas y de resolución de problemas.
- Pipelines de agentes con tool calling: el drafter acelera la generación de llamadas a herramientas y argumentos estructurados en flujos multi-paso, donde la latencia acumulada es crítica.
- Despliegue en hardware Intel Arc: mediante el formato safetensors y el runtime B-Line, el modelo se ejecuta de forma nativa en Intel Arc Pro B70 y B60, permitiendo aceleración especulativa en entornos sin GPU NVIDIA.
- Evaluación de técnicas de decodificación especulativa: investigadores pueden reproducir y comparar el comportamiento del drafter frente a otros esquemas de speculative decoding usando los GGUF publicados y los pesos verificados con SHA256SUMS.

## Benchmarks y rendimiento

Métricas de entrenamiento (media de los últimos 100 pasos) comparando V1 (step1500, 12K) con V2 (pasos 3901-4000, 48K):

| Metrica | V1 (step1500, 12K) | V2 (media 3901-4000, 48K) | V2 step4000 | Mejora (media) |
|---|---:|---:|---:|---:|
| sel_len (longitud de cadena greedy) | 2,447 | 3,258 | 4,145 | +33,1% |
| oracle (techo del arbol top-16) | 4,119 | 5,521 | 6,650 | +34,0% |
| r16 (media de 15 posiciones) | 44,71% | 54,00% | 59,70% | +9,29 pts |
| walk | 2,108 | 2,503 | 2,929 | +18,7% |
| pos1 (top-1 / top-16) | 58,5% / 86,4% | 66,08% / 91,55% | no disponible | +7,6 / +5,2 pts |
| pos2 (top-1 / top-16) | 39,1% / 71,7% | 48,86% / 79,71% | no disponible | +9,8 / +8,0 pts |
| pos3 (top-1 / top-16) | no disponible | 38,20% / 71,00% | no disponible | no disponible |
| pos4 (top-1 / top-16) | no disponible | 30,80% / 64,24% | no disponible | no disponible |
| pos5 (top-1 / top-16) | 17,5% / 47,5% | 25,36% / 58,72% | no disponible | +7,9 / +11,2 pts |
| pos6..12 sel_pref_acc | no disponible | 75,5% – 79,0% | no disponible | no disponible |

La model card menciona benchmarks en vivo del motor B-Line v1.4.4 con muestreo estocástico (temp=1,0, top_p=0,95, Thinking ON, Copy Lookup OFF) sobre 10 prompts retenidos de cinco dominios (2× Math, 2× Code, 2× Tool, 2× Prose, 2× Chat, max_tokens=512), pero la tabla de resultados está truncada en la información disponible y no se pueden extraer las cifras de tok/s.

## Requisitos de hardware

- VRAM estimada para el drafter: 1,32 GiB en BF16 (safetensors), 1,34 GiB en GGUF BF16, 737,42 MiB en Q8_0 y 413,22 MiB en Q4_K_M.
- VRAM adicional necesaria para el modelo objetivo (mistralai/NemoChonk-Nano-95B-A7B-Preview, 95B totales y 7B activos según nomenclatura): no disponible en la información proporcionada.
- GPU recomendadas: el entrenamiento se realizó en 12× Intel Arc Pro B70 (384 GiB agregados, pico de 10,01 GiB por dispositivo). El drafter se ejecuta en Intel Arc Pro B70/B60 mediante B-Line y en NVIDIA CUDA, Apple Silicon Metal, AMD ROCm, Vulkan, Intel SYCL y CPU mediante llama.cpp.
- Cabe en GPU de consumo: sí, el drafter por sí solo ocupa menos de 1,5 GiB en BF16 y unos 413 MiB en Q4_K_M, pero el requisito real de VRAM lo marca el modelo objetivo.
- Opciones de despliegue: llama.cpp (arch=dflash), B-Line v1.4.4 (bline-server / xenithium-server), endpoints compatibles.
- Latencia y throughput estimados: no disponible (la tabla de benchmarks en vivo está truncada en la información proporcionada).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos, 40 capas, vocabulario Tekken v15 de 262.144 tokens), pero no se han publicado comparativas directas con otros drafters especulativos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 (drafter) | 0,709B | sliding_window 2048 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (objetivo) | 95B totales / 7B activos | no disponible | no disponible | Hugging Face |
| Otros drafters especulativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview para funcionar; no genera respuestas finales por sí mismo.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible, pero al entrenarse sobre trayectorias on-policy de cinco dominios, su comportamiento está sesgado hacia esos dominios (matemáticas, código, tool calling, chat y prosa).
- Riesgo de alucinación: inherente al mecanismo de borrador; el modelo objetivo verifica las propuestas, pero la tasa de aceptación afecta al rendimiento y no a la corrección final.
- Limitaciones de contexto: el drafter usa sliding_window de 2048 y block_size de 16; el contexto efectivo depende del modelo objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base.
- Caveats para producción: la tabla de benchmarks en vivo del motor B-Line v1.4.4 está truncada en la información disponible; verificar el rendimiento real en el hardware objetivo antes de desplegar. El modelo está entrenado con trazas de razonamiento en su totalidad, lo que puede condicionar su comportamiento en prompts sin modo thinking.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- B-Line v1.4.4 (release): https://github.com/nxtlvlyt/b-line/releases/tag/v1.4.4
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Imagen de portada: https://raw.githubusercontent.com/nxtlvlyt/b-line/main/docs/images/nemo-b70-hero.png
- Documentación de condiciones de release: docs/RELEASE-CONDITIONS.md (en el repositorio B-Line)
