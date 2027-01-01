# peterwisu/Qwen2.5_7B_LWAT_projector_stage1

## Resumen

Qwen2.5_7B_LWAT_projector_stage1 es el checkpoint de etapa 1 (alineamiento) del paradigma de integracion visual LW-AT (layer-wise attention injection), publicado por el usuario peterwisu junto al paper "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027). En lugar de inyectar las caracteristicas visuales en la entrada del LLM, LW-AT proyecta las features con un conector propio por capa (28 conectores, uno por cada capa del LLM) y las inyecta en las claves y valores de la atencion ya existente.

El repositorio contiene unicamente el archivo `mm_projector.bin` (1,0 GB), es decir, los 28 conectores especificos de capa entrenados sobre el LLM congelado Qwen/Qwen2.5-7B-Instruct y el codificador visual congelado google/siglip2-so400m-patch16-384. No es un modelo completo utilizable en inferencia directa: es el punto de partida obligatorio de la etapa 2 de entrenamiento.

Su relevancia es metodologica: permite reproducir y extender el enfoque LW-AT aplicando SFT multimodal (LLaVA-NeXT 700K, LLaVA-OneVision) sobre una base de alineamiento comun, y comparar paradigmas de integracion visual (IN-CT, LW-AT, LW-GC) descritos en el paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conectores por capa (28 modulos) que proyectan features visuales a K/V de la atencion de cada capa del LLM Qwen2.5-7B-Instruct; codificador visual SigLIP2-so400m-patch16-384 congelado |
| Parametros totales | No disponible (el repo de 1,0 GB contiene solo `mm_projector.bin`; el LLM de 7B y el codificador visual no se distribuyen aqui) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del LLM base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (solo se libera el binario del projector; no hay pesos GGUF ni safetensors del modelo completo) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 (siguiendo la licencia de Qwen2.5-7B-Instruct; SigLIP2 tambien es Apache 2.0) |
| Formato de pesos | `mm_projector.bin` (binario propio del pipeline de entrenamiento LLaVA/LW-AT) |

## Arquitectura y entrenamiento

LW-AT es un paradigma de integracion vision-lenguaje en el que el LLM parte solo de texto y, en cada una de sus 28 capas, las caracteristicas visuales se proyectan mediante un conector especifico de esa capa y se inyectan directamente en las claves y valores de la atencion existente. El codificador visual es google/siglip2-so400m-patch16-384 y el LLM es Qwen/Qwen2.5-7B-Instruct; ambos permanecen congelados durante la etapa 1.

La etapa 1 (este checkpoint) entrena exclusivamente los modulos nuevos sobre los datos de preentrenamiento de LLaVA (liuhaotian/LLaVA-Pretrain, 558K muestras, fichero `blip_laion_cc_sbu_558k.json`) con la plantilla `plain`. No se indica en la model card el uso de RLHF o DPO, ni el numero de tokens de entrenamiento. La etapa 2, documentada en el repositorio GitHub, entrena de forma conjunta el codificador visual, los modulos nuevos y el LLM con datos de instrucciones en formato LLaVA (700K / noOCR de LLaVA-NeXT o LLaVA-OneVision).

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`) una vez completada la etapa 2; el checkpoint liberado por si solo no produce inferencia multimodal funcional.
- Integracion de caracteristicas visuales en las capas de atencion del LLM mediante 28 conectores especificos de capa.
- Capacidades heredadas del LLM base Qwen2.5-7B-Instruct (generacion de texto, razonamiento, codigo, matematicas, tool calling), aunque la model card no verifica su preservacion tras la inyeccion visual.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma especifica para este checkpoint.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Capacidad especial: plantilla `plain` para la etapa 1 y plantilla `qwen_1_5` para la etapa 2.

## Casos de uso

- Reproduccion de la etapa 1 de alineamiento LW-AT: el `mm_projector.bin` se carga como `PROJECTOR` en `scripts/train/stage2_sft.sh` para entrenar el SFT multimodal sobre Qwen2.5-7B-Instruct y SigLIP2.
- Investigacion comparativa de paradigmas de integracion visual: sirve como base comun para comparar IN-CT, LW-AT y LW-GC dentro del estudio del paper.
- Entrenamiento de variantes de etapa 2 con distintos conjuntos de datos: el repositorio cita tres checkpoints derivados (Qwen2.5_7B_LWAT_700K, Qwen2.5_7B_LWAT_700K_2ep y Qwen2.5_7B_LWAT_noOCR), lo que permite evaluar el efecto del dataset de instrucciones.
- Experimentos de ablation sobre el numero y la distribucion de conectores por capa: al estar aislados en un unico binario, los 28 modulos se pueden analizar y modificar de forma independiente.
- Desarrollo de sistemas VLM (image-text-to-text) en ingles: tras la etapa 2 el modelo puede atender tareas de descripcion, VQA o dialogo sobre imagenes, aunque este checkpoint concreto no es desplegable.
- Formacion y evaluacion interna: util para validar pipelines de entrenamiento multimodal con LLM congelado antes de invertir en el coste de la etapa 2 completa.
- Integracion en pipelines de investigacion con Apptainer: el repositorio proporciona `apptainer/train.def` para construir el contenedor `train.sif` y ejecutar el entrenamiento en entornos GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable; este repositorio solo contiene el projector (1,0 GB) y no es un modelo completo. La inferencia tras la etapa 2 requiere cargar Qwen2.5-7B-Instruct (7B) mas el codificador SigLIP2-so400m.
- GPU recomendadas: la model card remite a la seccion Training del repositorio GitHub para los ajustes de GPU y batch, sin especificar modelos concretos en la informacion proporcionada.
- Cabida en GPU de consumo: no disponible; la etapa 2 entrena conjuntamente el vision encoder, los modulos nuevos y el LLM, lo que previsiblemente excede una GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: entrenamiento con Apptainer (`apptainer build train.sif apptainer/train.def` y `apptainer exec --nv ../train.sif bash scripts/train/stage2_sft.sh`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5_7B_LWAT_projector_stage1 | Solo projector (28 conectores); LLM 7B base no incluido | No disponible | Sin benchmarks publicados en la informacion | Apache 2.0 | Hugging Face (checkpoint de etapa 1) |
| Qwen2.5_7B_LWAT_700K | LLM 7B + conectores (etapa 2) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5_7B_LWAT_700K_2ep | LLM 7B + conectores (etapa 2, 2 epocas) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen2.5_7B_LWAT_noOCR | LLM 7B + conectores (etapa 2, sin OCR) | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo completo: sin Qwen2.5-7B-Instruct ni el codificador SigLIP2 no se puede ejecutar inferencia multimodal; solo sirve como inicializacion de la etapa 2.
- Los benchmarks y evaluaciones del paper no estan publicados en la informacion disponible; no se puede cuantificar su rendimiento frente a otros VLM.
- Idioma limitado al ingles segun la etiqueta de la model card; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion y sesgos: no documentados para este checkpoint; heredados en parte de los datos LLaVA-Pretrain (BLIP Laion CC/SBU) y de Qwen2.5-7B-Instruct.
- Cadena de dependencias estricta: el script de etapa 2 exige que `LLM=Qwen/Qwen2.5-7B-Instruct` coincida exactamente con el LLM usado en la etapa 1; usar otro LLM invalida los conectores.
- Licencia Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones de las licencias de los modelos y datos base (Qwen2.5-7B-Instruct, SigLIP2, LLaVA-Pretrain).
- El checkpoint pertenece a un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_7B_LWAT_projector_stage1
- Paper: https://arxiv.org/abs/2606.20077
- Project page: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Checkpoints derivados: https://huggingface.co/peterwisu/Qwen2.5_7B_LWAT_700K , https://huggingface.co/peterwisu/Qwen2.5_7B_LWAT_700K_2ep , https://huggingface.co/peterwisu/Qwen2.5_7B_LWAT_noOCR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain/blob/main/blip_laion_cc_sbu_558k.json
