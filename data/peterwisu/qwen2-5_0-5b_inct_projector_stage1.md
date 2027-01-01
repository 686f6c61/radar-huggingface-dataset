# peterwisu/Qwen2.5_0.5B_INCT_projector_stage1

## Resumen

`Qwen2.5_0.5B_INCT_projector_stage1` es un checkpoint intermedio publicado por el usuario `peterwisu` como parte del estudio *How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms* (ICLR 2027). No es un modelo completo, sino únicamente el conector (`mm_projector.bin`) de la etapa 1 de alineación del paradigma IN-CT (*in-context injection*): una MLP de dos capas que proyecta las características de SigLIP2 al espacio de entrada del LLM Qwen2.5-0.5B-Instruct para que ambas modalidades se concatenen en la entrada y atraviesen juntas los bloques del transformer, al estilo LLaVA.

El modelo resuelve un problema de investigación: aislar y comparar cómo debe inyectarse la información visual en un LLM, liberando los pesos del projector congelados tras la fase de alineación para que la comunidad pueda reproducir la etapa 2 de SFT sobre este punto de partida. Es relevante para quien investiga arquitecturas VLM y quiere comparar paradigmas de integración (IN-CT frente a LW-AT y LW-GC) con un LLM pequeño y barato de 0,5 mil millones de parámetros.

El repositorio pesa 0.0 GB (solo contiene el conector), cuenta con 0 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia Apache 2.0. La arquitectura subyacente es un transformer decoder-only de Qwen2.5 con encoder de visión SigLIP2; el contexto y el resto de especificaciones del LLM no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conector MLP de 2 capas (projector) sobre transformer decoder-only Qwen2.5 + encoder de visión SigLIP2 (paradigma IN-CT) |
| Parámetros totales | no disponible (solo se distribuye `mm_projector.bin`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | `mm_projector.bin` (binario PyTorch; no se publican safetensors ni GGUF) |

Además, el modelo base del LLM es `Qwen/Qwen2.5-0.5B-Instruct` (congelado durante la etapa 1) y el encoder de visión es `google/siglip2-so400m-patch16-384` (también congelado). La relación declarada con el modelo base es `adapter`.

## Arquitectura y entrenamiento

El paradigma IN-CT proyecta las características visuales mediante un conector (MLP de dos capas) y las concatena con los tokens de texto en la entrada del LLM, de modo que ambos flujos atraviesan los bloques estándar del transformer. Es el diseño clásico de LLaVA y contrasta con los otros dos paradigmas evaluados en el paper, LW-AT y LW-GC. En la etapa 1 solo se entrenan los módulos nuevos (el projector), manteniendo congelados el LLM y el encoder de visión.

El entrenamiento de etapa 1 se realizó exclusivamente sobre los datos de preentrenamiento de LLaVA (558K ejemplos, `blip_laion_cc_sbu_558k.json` del dataset `liuhaotian/LLaVA-Pretrain`), usando la plantilla `plain`. No se indica número de tokens, composición detallada del dataset ni uso de RLHF o DPO en la información disponible. La etapa 2, que entrena conjuntamente encoder de visión, módulos nuevos y LLM, se ejecuta externamente con los scripts del repositorio `hidden_evo` y datos LLaVA-NeXT (700K / noOCR) o LLaVA-OneVision.

## Capacidades

- Generación de texto e imagen-a-texto en el pipeline declarado `image-text-to-text`.
- Alineación de características visuales de SigLIP2 al espacio de entrada del LLM mediante el projector de etapa 1.
- Punto de partida reproducible para la etapa 2 de SFT en el paradigma IN-CT.
- Capacidades de razonamiento, código, matemáticas, tool calling o agentes: no disponibles, al no distribuirse el LLM ni el encoder completos en este repositorio.
- Capacidades multilingües: solo inglés (`en`) según la model card.
- Capacidad especial: conector de integración visual para investigación comparativa de paradigmas VLM.

## Casos de uso

- Reproducción de la etapa 2 de IN-CT: usar `mm_projector.bin` como inicialización del projector y ejecutar `scripts/train/stage2_sft.sh` con el LLM Qwen2.5-0.5B-Instruct y datos LLaVA-NeXT 700K para obtener un VLM completo entrenado de forma reproducible.
- Investigación comparativa de paradigmas de integración visual: aprovechar este checkpoint como línea base IN-CT y compararlo con LW-AT y LW-GC bajo las mismas condiciones de datos y cómputo, aislando el efecto del diseño de inyección.
- Experimentos académicos con presupuesto reducido: el punto de partida de 0,5B permite iterar sobre datasets de instrucciones y configuraciones de entrenamiento con menos VRAM que VLM de 7B o superiores.
- Benchmarking de técnicas de alineación visual: entrenar el projector con subconjuntos del dataset de 558K y medir el impacto de la cantidad y calidad de datos en tareas image-text-to-text posteriores.
- Reproducibilidad de papers: sirve para verificar los resultados del estudio ICLR 2027 sin reentrenar desde cero, dado que los pesos de la etapa 1 están congelados y disponibles.
- Ablación de datos en etapa 2: comparar las tres variantes publicadas (700K, OV y noOCR) partiendo del mismo projector de etapa 1 para aislar el efecto de los datos de instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el projector aislado; para la etapa 2 con Qwen2.5-0.5B-Instruct y SigLIP2 so400m se requiere un presupuesto aproximado de 8-12 GB en precisión completa según la información del paper, que no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; el script de entrenamiento se ejecuta con Apptainer (`apptainer exec --nv`) y requiere una GPU NVIDIA con soporte CUDA.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el tamaño de los componentes (0,5B LLM + encoder SigLIP2 so400m) sugiere viabilidad en GPUs de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: el repositorio no distribuye un modelo ejecutable; el despliegue es vía entrenamiento en Apptainer con el código de `hidden_evo`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `peterwisu/Qwen2.5_0.5B_INCT_projector_stage1` | no disponible (solo projector) | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) | Checkpoint intermedio de etapa 1, no ejecutable por sí solo |
| `peterwisu/Qwen2.5_0.5B_INCT_700K` | no disponible | no disponible | apache-2.0 (según base) | Hugging Face | Etapa 2 completa con datos LLaVA-NeXT 700K |
| `peterwisu/Qwen2.5_0.5B_INCT_OV` | no disponible | no disponible | apache-2.0 (según base) | Hugging Face | Etapa 2 con datos LLaVA-OneVision |
| `peterwisu/Qwen2.5_0.5B_INCT_noOCR` | no disponible | no disponible | apache-2.0 (según base) | Hugging Face | Etapa 2 sin datos OCR |

Los modelos comparables del mismo espacio de trabajo son las otras variantes del proyecto `hidden_evo`, todas derivadas de este projector. No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre ellas ni frente a otros VLM de 0,5B.

## Limitaciones y advertencias

- No es un modelo completo: solo contiene `mm_projector.bin`; sin el LLM Qwen2.5-0.5B-Instruct y el encoder SigLIP2 no puede ejecutarse ni realizar inferencia image-text-to-text por sí mismo.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los posibles sesgos del LLM y del dataset LLaVA-Pretrain.
- Riesgo de alucinación: no cuantificado; cualquier aplicación debe validar salidas generadas tras la etapa 2.
- Idioma: soporte declarado únicamente en inglés (`en`); no se garantiza rendimiento en castellano u otros idiomas.
- Licencia: Apache 2.0 permisiva para uso comercial, sujeta también a la licencia de Qwen2.5-0.5B-Instruct y SigLIP2 (ambas Apache 2.0 según la model card).
- Estado del repositorio: 0 descargas, 0 likes y tamaño de 0.0 GB, lo que indica un artefacto de investigación recién publicado y sin validación comunitaria.
- Entrenamiento limitado: la etapa 1 solo entrena el projector sobre 558K ejemplos; las capacidades reales dependen completamente de la etapa 2 que el usuario debe ejecutar por su cuenta.
- Uso en producción: no recomendado sin entrenamiento de etapa 2, evaluación exhaustiva y verificación de licencias y requisitos de cumplimiento.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_0.5B_INCT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Project page: https://peterwisu.github.io/projects/hidden-evolution/
- Código: https://github.com/peterwisu/hidden_evo
- Colección de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Encoder de visión: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset de preentrenamiento: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Variante etapa 2 (700K): https://huggingface.co/peterwisu/Qwen2.5_0.5B_INCT_700K
- Variante etapa 2 (OV): https://huggingface.co/peterwisu/Qwen2.5_0.5B_INCT_OV
- Variante etapa 2 (noOCR): https://huggingface.co/peterwisu/Qwen2.5_0.5B_INCT_noOCR
