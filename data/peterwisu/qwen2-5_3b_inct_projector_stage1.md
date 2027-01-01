# peterwisu/Qwen2.5_3B_INCT_projector_stage1

## Resumen

`peterwisu/Qwen2.5_3B_INCT_projector_stage1` es un checkpoint de la fase 1 (alineamiento) de un modelo de vision-lenguaje (VLM) construido sobre `Qwen/Qwen2.5-3B-Instruct` como LLM y `google/siglip2-so400m-patch16-384` como codificador visual. Lo publica el autor `peterwisu` como parte del estudio comparativo de paradigmas de integracion de vision en modelos de lenguaje presentado en ICLR 2027 (paper arXiv 2606.20077), que compara tres esquemas: in-context injection (IN-CT), lightweight attention (LW-AT) y lightweight gated concatenation (LW-GC). Este repositorio corresponde al paradigma IN-CT, es decir, el esquema clasico tipo LLaVA en el que las caracteristicas visuales se proyectan con un conector y se concatenan con el texto en la entrada del transformer.

El repositorio no contiene un modelo completo: solo incluye `mm_projector.bin`, un MLP de dos capas que mapea las caracteristicas de SigLIP2 al espacio de entrada del LLM. Durante la fase 1 tanto el LLM como el codificador visual permanecen congelados y solo se entrena el conector sobre los 558K pares imagen-texto del dataset LLaVA-Pretrain. Es, por tanto, un punto de partida para la fase 2 (SFT multimodal) y no un artefacto listo para inferencia directa.

Su relevancia es metodologica: sirve como referencia reproducible para comparar como entra la informacion visual al modelo de lenguaje, y permite reentrenar la fase 2 con distintos conjuntos de instrucciones (LLaVA-NeXT 700K, noOCR, LLaVA-OneVision) partiendo de un alineamiento identico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: LLM Qwen2.5-3B-Instruct + codificador SigLIP2-so400m-patch16-384 + conector MLP de 2 capas (IN-CT) |
| Parametros totales | No disponible (el repo solo contiene el conector `mm_projector.bin`; el LLM base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del LLM base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Qwen Research License (uso no comercial), etiquetada como `other` en Hugging Face |
| Formato de pesos | `mm_projector.bin` (binario PyTorch del conector); el repo no incluye pesos del LLM ni del encoder |

Otros datos relevantes: tamano del repositorio 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2027-01-01.

## Arquitectura y entrenamiento

El modelo sigue el paradigma IN-CT descrito en el paper: un conector MLP de dos capas proyecta las caracteristicas de `google/siglip2-so400m-patch16-384` al espacio de embeddings de `Qwen/Qwen2.5-3B-Instruct`, y los tokens visuales resultantes se concatenan con los tokens de texto en la entrada del LLM, de modo que ambos atraviesan conjuntamente los bloques transformer estandar. Este diseno replica el esquema de LLaVA y se contrasta en el estudio con los paradigmas LW-AT y LW-GC.

La fase 1 aqui publicada entrena unicamente los modulos nuevos (el conector) con el LLM y el codificador visual congelados, sobre los 558K pares imagen-texto del dataset `liuhaotian/LLaVA-Pretrain` (`blip_laion_cc_sbu_558k.json`) usando la plantilla `plain`. La fase 2, documentada en el repositorio de codigo, entrena conjuntamente codificador visual, modulos nuevos y LLM sobre datos de instrucciones en formato LLaVA (LLaVA-NeXT 700K, variante noOCR o LLaVA-OneVision). No se detalla en la informacion disponible si hubo RLHF o DPO especificos para esta variante multimodal, ni el numero de tokens de entrenamiento mas alla del tamano del dataset citado.

## Capacidades

- No es un modelo autonomo utilizable: solo contiene el conector de alineamiento, no el LLM ni el codificador visual.
- Tras completar la fase 2, la arquitectura habilita tareas de imagen-a-texto (pipeline `image-text-to-text`).
- Generacion de texto y razonamiento heredados del LLM base Qwen2.5-3B-Instruct una vez integrado el conector.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada para la variante multimodal.
- Multilingue: limitado a ingles segun la model card (`en`).
- Capacidad especial: es un checkpoint de alineamiento intermedio, pensado como inicializacion reproducible para la fase 2; no incluye modo thinking ni capacidades de audio.

## Casos de uso

- Investigacion en paradigmas de integracion de vision: usar este conector como control IN-CT al comparar LW-AT y LW-GC bajo identico protocolo de fase 1 (mismo LLM, mismo encoder, mismo dataset de 558K), obteniendo una linea base limpia para medir el efecto del paradigma en la fase 2.
- Reentrenamiento de la fase 2 con datos propios: partir de este conector alineado y lanzar `stage2_sft.sh` con un conjunto de instrucciones multimodal propio en formato LLaVA, reduciendo el coste frente a entrenar desde cero.
- Reproduccion de resultados del paper: entrenar la fase 2 sobre LLaVA-NeXT 700K, noOCR o LLaVA-OneVision con los scripts de `hidden_evo` y verificar las cifras publicadas.
- Ablaciones sobre recetas de datos: mantener fijo el conector de fase 1 y variar unicamente el dataset de SFT para aislar el impacto de la composicion de instrucciones (por ejemplo, con y sin OCR).
- Docencia y evaluacion tecnica: servir como ejemplo minimo y auditado de como se alinea un encoder SigLIP2 con un LLM de 3B mediante un MLP de dos capas y plantilla de conversacion `qwen_1_5`.
- Base para prototipos de bajo coste: tras la fase 2, desplegar un VLM de 3B para tareas de descripcion de imagenes o VQA simple en entornos con VRAM reducida, dado el tamano del LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible directamente, ya que el repo no incluye un modelo ejecutable; el LLM base Qwen2.5-3B-Instruct requiere aproximadamente 6-7 GB en FP16 y del orden de 2-3 GB en cuantizacion de 4 bits, a lo que se sumaria el codificador SigLIP2-so400m.
- GPU recomendadas: no disponible en la model card para esta variante; para la fase 2 remite a la seccion Training del repositorio GitHub.
- Cabe en GPU de consumo: previsiblemente si tras la fase 2 (LLM de 3B), aunque no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: el repositorio proporciona un contenedor Apptainer (`apptainer/train.def`) y scripts de entrenamiento; no se documentan opciones de inferencia con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | LLM base | Encoder visual | Etapa publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `peterwisu/Qwen2.5_3B_INCT_projector_stage1` | Qwen2.5-3B-Instruct (congelado) | SigLIP2-so400m-patch16-384 (congelado) | Solo conector de fase 1 (`mm_projector.bin`) | Qwen Research (no comercial) | Hugging Face, 0 descargas |
| `peterwisu/Qwen2.5_3B_INCT_700K` | Qwen2.5-3B-Instruct | SigLIP2-so400m-patch16-384 | Fase 2 con LLaVA-NeXT 700K | Qwen Research | Hugging Face |
| `peterwisu/Qwen2.5_3B_INCT_OV` | Qwen2.5-3B-Instruct | SigLIP2-so400m-patch16-384 | Fase 2 con LLaVA-OneVision | Qwen Research | Hugging Face |
| `peterwisu/Qwen2.5_3B_INCT_noOCR` | Qwen2.5-3B-Instruct | SigLIP2-so400m-patch16-384 | Fase 2 sin OCR | Qwen Research | Hugging Face |

Comparar con alternativas externas de la misma categoria (VLM de ~3B como PaliGemma, InternVL o SmolVLM) no es posible con los datos proporcionados: no hay cifras de rendimiento ni especificaciones detalladas de este checkpoint para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo utilizable directamente: sin el LLM y el codificador visual no puede ejecutarse inferencia; requiere completar la fase 2.
- Licencia Qwen Research: uso exclusivamente no comercial; cualquier despliegue comercial con Qwen2.5-3B-Instruct exige revisar los terminos de Qwen.
- Idioma limitado al ingles segun la model card; el comportamiento multilingue del LLM base no garantiza alineamiento visual en otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento con datos LLaVA-Pretrain (pares imagen-texto generados) puede introducir sesgos en las descripciones generadas.
- Sesgos conocidos: no documentados; heredables en parte de los datos de pretraining LLaVA (LAION/CC/SBU).
- Repositorio con 0 descargas y publicado el mismo dia de la consulta: sin validacion comunitaria ni evidencia de uso en produccion.
- La seccion de benchmarks esta ausente y el paper figura como "coming soon" en la model card, por lo que las afirmaciones metodologicas no pueden verificarse contra resultados publicados en el propio repositorio.
- El conector esta acoplado a la plantilla `qwen_1_5` y al LLM Qwen2.5-3B-Instruct; usarlo con otro modelo base o plantilla invalida el alineamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_3B_INCT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- LLM base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del LLM base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
- Checkpoints de fase 2: https://huggingface.co/peterwisu/Qwen2.5_3B_INCT_700K, https://huggingface.co/peterwisu/Qwen2.5_3B_INCT_OV, https://huggingface.co/peterwisu/Qwen2.5_3B_INCT_noOCR
