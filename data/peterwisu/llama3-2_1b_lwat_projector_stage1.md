# peterwisu/Llama3.2_1B_LWAT_projector_stage1

## Resumen

`peterwisu/Llama3.2_1B_LWAT_projector_stage1` es el checkpoint de la fase 1 (alineamiento) del modelo de inyección visual por capas (LW-AT, layer-wise attention injection) construido sobre `meta-llama/Llama-3.2-1B-Instruct`, publicado por el autor peterwisu como parte del estudio "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). No es un modelo completo: el repositorio contiene únicamente `mm_projector.bin`, es decir, los 16 conectores específicos de capa (uno por cada capa del LLM) que proyectan las características visuales a las claves y valores de la atención existente.

El problema que aborda es el de la integración de visión en modelos de lenguaje de forma no intrusiva: el LLM parte de texto puro y, en cada capa, las características del codificador visual se proyectan con un conector propio y se inyectan en las claves y valores de la atención. El codificador visual es `google/siglip2-so400m-patch16-384` y el LLM es `Llama-3.2-1B-Instruct`, ambos congelados durante esta primera fase.

Su relevancia radica en que es el punto de partida oficial para entrenar la fase 2 (SFT multimodal) con datos LLaVA-NeXT (700K / noOCR) o LLaVA-OneVision, y de él derivan los modelos completos `Llama3.2_1B_LWAT_700K`, `Llama3.2_1B_LWAT_700K_2ep` y `Llama3.2_1B_LWAT_noOCR`. El tamaño del repositorio es de 0,2 GB y la licencia es Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con conectores de proyección visual específicos por capa (LW-AT) |
| Parametros totales | No disponible (el repo solo contiene `mm_projector.bin`; el LLM base tiene 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | `mm_projector.bin` (binario; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo aplica el paradigma LW-AT (layer-wise attention injection): el LLM trabaja inicialmente solo con texto y, en cada una de sus 16 capas, las características visuales se proyectan mediante un conector propio de esa capa y se inyectan en las claves y valores de la atención existente. Esta arquitectura se compara en el paper con otros paradigmas de integración visual (IN-CT y LW-GC). El codificador visual es `google/siglip2-so400m-patch16-384`, congelado durante esta fase.

El entrenamiento de la fase 1 se realizó únicamente sobre los módulos nuevos (los 16 conectores), con el LLM y el codificador visual congelados, usando el conjunto de preentrenamiento de LLaVA (558K, `blip_laion_cc_sbu_558k.json`) y la plantilla `plain`. No se indica en la información disponible si hubo RLHF, DPO u otras fases de ajuste en este checkpoint.

## Capacidades

- No es un modelo autónomo: solo contiene los conectores de proyección visual, por lo que no genera texto ni procesa imágenes por sí mismo.
- Actúa como inicialización de la fase 2 de entrenamiento multimodal (SFT).
- Una vez integrado con el LLM y el codificador visual y entrenada la fase 2, el pipeline es `image-text-to-text` (visión-lenguaje).
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en esta información.
- Capacidades multilingües: solo inglés (`en`) según la model card.

## Casos de uso

- Investigación en integración de visión en LLMs: usar este checkpoint como punto de partida reproducible para comparar el paradigma LW-AT frente a IN-CT y LW-GC bajo las mismas condiciones de datos y entrenamiento.
- Reproducción del paper: ejecutar la fase 2 con `scripts/train/stage2_sft.sh` (datos LLaVA-NeXT 700K / noOCR) o `scripts/train/stage2_sft_onevision.sh` (LLaVA-OneVision) para obtener modelos completos comparables a los publicados.
- Desarrollo de VLM de bajo coste: entrenar un modelo visión-lenguaje de 1B parámetros sobre Llama 3.2, adecuado para entornos con recursos limitados una vez completada la fase 2.
- Ablaciones sobre datos de instrucción: partir de este proyector para evaluar el efecto de distintos datasets (700K, noOCR, OneVision) en el rendimiento multimodal.
- Base para experimentos de alineamiento: analizar cómo la inyección por capas afecta a la representación de las características visuales en cada nivel del transformer.
- Integración en pipelines de investigación con Apptainer: el flujo de entrenamiento está empaquetado en `train.sif`, lo que facilita la reproducibilidad en clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica directamente (el checkpoint es solo `mm_projector.bin`, 0,2 GB); para la fase 2 completa con Llama 3.2 1B y SigLIP2 so400m se requiere VRAM no disponible en la información proporcionada.
- GPU recomendadas: no disponible. El flujo de entrenamiento usa Apptainer con `--nv`, lo que implica GPU NVIDIA.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: el repositorio está orientado a entrenamiento con el código de `github.com/peterwisu/hidden_evo` (Apptainer). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `peterwisu/Llama3.2_1B_LWAT_projector_stage1` | Solo conectores (LLM base 1B) | No disponible | llama3.2 | Hugging Face |
| `peterwisu/Llama3.2_1B_LWAT_700K` | Modelo completo sobre Llama 3.2 1B | No disponible | llama3.2 | Hugging Face |
| `peterwisu/Llama3.2_1B_LWAT_700K_2ep` | Modelo completo sobre Llama 3.2 1B | No disponible | llama3.2 | Hugging Face |
| `peterwisu/Llama3.2_1B_LWAT_noOCR` | Modelo completo sobre Llama 3.2 1B | No disponible | llama3.2 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable de forma independiente: sin el LLM y el codificador visual no puede procesar entradas ni generar salidas.
- Solo contiene `mm_projector.bin`; los pesos del LLM y del codificador visual no están incluidos en el repositorio.
- Idiomas: únicamente inglés según la model card.
- Licencia: Llama 3.2 Community License, con Acceptable Use Policy; el uso comercial está sujeto a las condiciones de dicha licencia. El codificador SigLIP2 es Apache 2.0.
- El LLM base debe ser exactamente `meta-llama/Llama-3.2-1B-Instruct` para que los conectores sean compatibles.
- Riesgo de alucinación y sesgos: no evaluados en esta información; al tratarse de un checkpoint de alineamiento sin SFT, no se han medido capacidades generativas.
- La fecha del paper (ICLR 2027) y la referencia `arxiv:2606.20077` figuran tal cual en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Llama3.2_1B_LWAT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Project page: https://peterwisu.github.io/projects/hidden-evolution/
- Código: https://github.com/peterwisu/hidden_evo
- Colección de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo base LLM: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset de preentrenamiento: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
- Modelos derivados: https://huggingface.co/peterwisu/Llama3.2_1B_LWAT_700K, https://huggingface.co/peterwisu/Llama3.2_1B_LWAT_700K_2ep, https://huggingface.co/peterwisu/Llama3.2_1B_LWAT_noOCR
