# peterwisu/Llama3.2_3B_INCT_projector_stage1

## Resumen

Llama3.2_3B_INCT_projector_stage1 es un checkpoint de la etapa 1 de alineacion del modelo de inyeccion en contexto (IN-CT), publicado por el usuario peterwisu como parte del estudio "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). El modelo combina el LLM meta-llama/Llama-3.2-3B-Instruct con el codificador visual google/siglip2-so400m-patch16-384 siguiendo el diseno LLaVA: las caracteristicas visuales se proyectan mediante un conector y se concatenan con el texto en la entrada del transformer.

El repositorio contiene unicamente el fichero `mm_projector.bin`, un MLP de 2 capas que mapea las caracteristicas de SigLIP2 al espacio de entrada del LLM. No es un modelo completo: ni el LLM ni el codificador visual estan incluidos. Es el punto de partida para la etapa 2 de entrenamiento supervisado, en la que se entrenan conjuntamente el codificador visual, los modulos nuevos y el LLM.

Su relevancia es metodologica y de investigacion: permite reproducir la etapa de alineacion sobre el dataset LLaVA-Pretrain (558K) y sirve como base para los modelos finales Llama3.2_3B_INCT_700K y Llama3.2_3B_INCT_noOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inyeccion en contexto (IN-CT): proyector MLP de 2 capas + Llama-3.2-3B-Instruct + SigLIP2-so400m-patch16-384 (diseno tipo LLaVA) |
| Parametros totales | No disponible (el repositorio solo contiene `mm_projector.bin`; LLM base de 3B y SigLIP2 SO400M como componentes externos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (depende del LLM base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 Community License (el codificador visual SigLIP2 es Apache 2.0) |
| Formato de pesos | `mm_projector.bin` (conector del proyector); el resto de pesos no esta incluido |

## Arquitectura y entrenamiento

La arquitectura IN-CT (in-context injection) proyecta las caracteristicas visuales mediante un conector MLP de 2 capas y las concatena con el texto en la entrada, de modo que ambas modalidades atraviesan juntas los bloques transformer del LLM. Es el paradigma de diseno LLaVA, en contraste con los otros dos paradigmas comparados en el estudio (LW-AT y LW-GC). El LLM base es meta-llama/Llama-3.2-3B-Instruct y el codificador visual es google/siglip2-so400m-patch16-384; ambos permanecen congelados durante la etapa 1.

El entrenamiento de la etapa 1 actualiza unicamente los modulos nuevos sobre el dataset LLaVA pretraining data (558K, `blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. La etapa 2, no incluida en este repositorio, entrena conjuntamente codificador visual, modulos nuevos y LLM con datos LLaVA-NeXT (700K / noOCR) o LLaVA-OneVision. No se informa de datos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto a partir de imagenes y texto (`image-text-to-text`) una vez completada la etapa 2 sobre este proyector; por si solo el checkpoint no es inferible como modelo completo.
- Capacidades del LLM base Llama-3.2-3B-Instruct: generacion de texto, razonamiento, codigo y matematicas.
- Soporte de conversacion multi-turno e instrucciones del LLM base.
- Capacidades multilingues limitadas al LLM base; el repositorio declara unicamente ingles.
- Capacidades especiales de vision (VQA, descripcion de imagenes, razonamiento visual) solo tras la etapa 2; no disponibles en este checkpoint.
- No se documentan tool calling, function calling ni modo thinking especificos del proyecto.

## Casos de uso

- Punto de partida para reproducir la etapa 2 de entrenamiento supervisado: descargar `mm_projector.bin` y ejecutar `stage2_sft.sh` con Llama-3.2-3B-Instruct y datos LLaVA-NeXT o OneVision.
- Investigacion comparativa de paradigmas de integracion visual: base controlada para comparar IN-CT frente a LW-AT y LW-GC con el mismo LLM y codificador.
- Experimentos de ablation sobre datos de instruccion: entrenar variantes 700K y noOCR desde el mismo proyector alineado.
- Desarrollo de prototipos VLM academicos de 3B: alineacion a bajo coste sobre 558K pares imagen-texto antes de la etapa de instruccion.
- Evaluacion de transferencia del conector SigLIP2 a Llama-3.2: analisis de como las caracteristicas visuales evolucionan dentro de los bloques del LLM, segun la metodologia del paper.
- Base para fine-tuning multimodal de dominio especifico: reutilizar la alineacion etapa 1 y adaptar la etapa 2 a datos propios en formato LLaVA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible para este checkpoint (no es un modelo completo; solo contiene el proyector).
- Para la etapa 2 completa con Llama-3.2-3B-Instruct y SigLIP2 SO400M: no se especifica en la model card; remite al apartado Training del repositorio de GitHub.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan; el flujo indicado es Apptainer (`train.sif`) con el repositorio `hidden_evo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | LLM base | Codificador visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3.2_3B_INCT_projector_stage1 | Conector etapa 1 (IN-CT) | Llama-3.2-3B-Instruct | SigLIP2-so400m-patch16-384 | Llama 3.2 Community | Hugging Face, 0 descargas |
| Llama3.2_3B_INCT_700K | Modelo etapa 2 | Llama-3.2-3B-Instruct | SigLIP2-so400m-patch16-384 | No disponible | Hugging Face (coleccion del autor) |
| Llama3.2_3B_INCT_noOCR | Modelo etapa 2 (sin OCR) | Llama-3.2-3B-Instruct | No disponible | No disponible | Hugging Face (coleccion del autor) |
| LLaVA-1.5-7B | VLM completo | Vicuna/LLaMA | CLIP ViT-L/14 | LLaMA (según variante) | Disponible publicamente |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo `mm_projector.bin`: no es un modelo completo ni puede usarse directamente para inferencia.
- Entrenado unicamente en ingles; no hay evidencia de capacidades multilingues.
- Alineado con el dataset LLaVA-Pretrain (558K) en plantilla `plain`; el rendimiento final depende de la etapa 2.
- Riesgo de alucinacion heredado del LLM base y de la calidad de la proyeccion visual; no evaluado en la informacion disponible.
- Licencia Llama 3.2 Community: restricciones de uso comercial y cumplimiento de la Acceptable Use Policy; el codificador SigLIP2 es Apache 2.0.
- El paper esta anunciado como "coming soon"; no hay resultados de benchmarks verificables en el repositorio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Llama3.2_3B_INCT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Modelo etapa 2 (700K): https://huggingface.co/peterwisu/Llama3.2_3B_INCT_700K
- Modelo etapa 2 (noOCR): https://huggingface.co/peterwisu/Llama3.2_3B_INCT_noOCR
- LLM base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
