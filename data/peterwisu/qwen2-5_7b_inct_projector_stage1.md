# peterwisu/Qwen2.5_7B_INCT_projector_stage1

## Resumen

`peterwisu/Qwen2.5_7B_INCT_projector_stage1` no es un modelo completo, sino un conjunto de pesos parciales: el conector visual (`mm_projector.bin`) de un proyecto de vision-language model (VLM) basado en Qwen2.5-7B-Instruct. Concretamente, es el resultado de la fase 1 (alineamiento) del paradigma de inyeccion en contexto (IN-CT), en el que las caracteristicas visuales, proyectadas por un MLP de dos capas, se concatenan con el texto en la entrada del transformer, al estilo de LLaVA.

El trabajo procede del articulo "How Should Vision Enter the Language Model? A Comparative Study of Vision Integration Paradigms" (ICLR 2027, arXiv:2606.20077) y compara tres formas de integrar vision en el LLM: IN-CT (inyeccion en contexto), LW-AT y LW-GC. Durante esta fase 1, tanto el LLM (Qwen2.5-7B-Instruct) como el codificador visual (SigLIP2-SO400M-patch16-384) permanecen congelados y solo se entrena el conector sobre el conjunto LLaVA-Pretrain de 558K pares imagen-texto.

Su relevancia es metodologica y de investigacion: sirve como punto de partida reproducible para la fase 2 (SFT multimodal) de los modelos `Qwen2.5_7B_INCT_700K` y `Qwen2.5_7B_INCT_noOCR`. No se puede usar directamente para inferencia, ya que el repositorio no incluye ni el LLM ni el codificador visual. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector MLP de 2 capas (proyector visual) sobre LLM transformer denso Qwen2.5-7B-Instruct + codificador SigLIP2-SO400M-patch16-384; paradigma IN-CT (concatenacion de features visuales y texto en la entrada, diseno LLaVA) |
| Parametros totales | No disponible para el conector; el LLM base tiene 7B (no incluido en el repo) |
| Parametros activos | No aplica (el LLM base no es MoE) |
| Longitud de contexto | No disponible en esta ficha; heredada de Qwen2.5-7B-Instruct (128K tokens segun especificaciones de Qwen2.5) |
| Tipos de cuantizacion | No disponible (solo se distribuye `mm_projector.bin`, no pesos cuantizados) |
| Idiomas soportados | Ingles (`en` segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario PyTorch (`mm_projector.bin`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El diseno IN-CT ("in-context injection") proyecta las representaciones del codificador SigLIP2 mediante un conector de dos capas (MLP) y las concatena con los embeddings de texto antes de entrar en los bloques del transformer de Qwen2.5-7B-Instruct, de modo que vision y texto se procesan conjuntamente a traves de la atencion estandar. La comparacion del articulo evalua este paradigma frente a LW-AT y LW-GC, dos alternativas de integracion "lightweight".

En la fase 1 de alineamiento, el LLM y el codificador visual estan congelados y solo se entrena el conector, con la plantilla `plain`, sobre el conjunto LLaVA-Pretrain (558K pares imagen-texto derivados de BLIP-LAION-CC-SBU). No se reporta RFHL/DPO ni detalles adicionales sobre hiperparametros en la informacion disponible. La fase 2 (SFT) descongela codificador, conector y LLM y se ejecuta con scripts del repositorio `hidden_evo` sobre datos LLaVA-NeXT (700K o noOCR) o LLaVA-OneVision.

## Capacidades

- Esta ficha corresponde a un checkpoint intermedio: no es ejecutable por si mismo para generacion de texto ni de imagenes.
- Una vez completada la fase 2, los modelos derivados (`Qwen2.5_7B_INCT_700K`, `Qwen2.5_7B_INCT_noOCR`) proporcionan capacidades de image-text-to-text: descripcion de imagenes y respuesta a preguntas visuales.
- Integracion multimodal por concatenacion de tokens visuales y de texto en la entrada del transformer (diseno tipo LLaVA).
- Idioma previsto: ingles.
- No se documentan capacidades de tool calling, agentes, modo "thinking" ni audio en la informacion proporcionada.

## Casos de uso

- Punto de partida para reproducir la fase 1 de un VLM con Qwen2.5-7B-Instruct y SigLIP2: permite repetir el entrenamiento del conector sobre LLaVA-Pretrain 558K y obtener el mismo estado inicial para la fase 2.
- Estudio comparativo de paradigmas de integracion visual: sirve como base IN-CT frente a LW-AT y LW-GC en experimentos controlados con el mismo LLM y el mismo codificador congelados.
- Ablaciones academicas sobre el conector: al ser unicamente el MLP de proyeccion, facilita aislar el efecto del conector en el rendimiento multimodal posterior.
- Desarrollo de pipelines de entrenamiento VLM: el repositorio ofrece scripts `stage2_sft.sh` y `stage2_sft_onevision.sh` y un contenedor Apptainer, utiles para montar un flujo de SFT multimodal reproducible.
- Base para especializacion por dominio tras la fase 2: al partir de un conector ya alineado, el coste de adaptar Qwen2.5-7B a tareas visuales concretas (documentos, OCR, OneVision) se reduce frente a entrenar desde cero.
- Investigacion sobre inyeccion temprana de vision: permite medir como afecta la concatenacion en la entrada a la atencion y a la evolucion oculta de las representaciones del LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa menos de 1 GB (solo `mm_projector.bin`); para la fase 2 se necesitan ademas los pesos de Qwen2.5-7B-Instruct (~15 GB en bf16) y SigLIP2-SO400M.
- VRAM para inferencia: no aplica a este checkpoint intermedio; para los modelos completos derivados (7B) la inferencia en bf16 ronda los 16-18 GB y en cuantizaciones de 4 bits aproximadamente 5-6 GB (estimacion generica para un 7B denso, no publicada en la ficha).
- VRAM para entrenamiento: la fase 2 descongela LLM, codificador y conector; la model card remite a la seccion Training del repositorio de GitHub para detalles de GPU y batch, sin cifras concretas en la informacion disponible.
- GPU recomendadas: no especificadas; por tamano de la fase 2, se esperan A100/H100 de 40-80 GB o GPUs de consumo con gran VRAM para inferencia.
- Opciones de despliegue: no aplica directamente; para los modelos completos derivados, el repositorio usa Apptainer y scripts de entrenamiento propios (LLaVA-NeXT). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5_7B_INCT_projector_stage1 | Solo conector MLP de 2 capas; base 7B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (`peterwisu`) |
| Qwen2.5_7B_INCT_700K | 7B (completo, fase 2) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (`peterwisu`) |
| Qwen2.5_7B_INCT_noOCR | 7B (completo, fase 2) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (`peterwisu`) |
| Qwen2.5-7B-Instruct | 7B denso | 128K tokens | No disponible | Apache 2.0 | Hugging Face (`Qwen`) |

Los tres checkpoints del proyecto comparten LLM base y codificador, por lo que la comparacion relevante es entre paradigmas IN-CT, LW-AT y LW-GC; los resultados numericos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: el repositorio solo contiene `mm_projector.bin`; sin Qwen2.5-7B-Instruct y SigLIP2 no hay inferencia posible.
- Requiere completar la fase 2 (SFT multimodal) para obtener un VLM funcional; los scripts y el contenedor Apptainer estan en `github.com/peterwisu/hidden_evo`.
- El tamano del repositorio es 0.0 GB y no una copia completa de los pesos; hay que descargar los pesos base por separado.
- La model card solo declara soporte en ingles; el rendimiento multilingue no esta documentado.
- Sin benchmarks publicados, no hay evidencia cuantitativa del rendimiento frente a alternativas.
- Riesgo de alucinacion y sesgos propios de Qwen2.5-7B-Instruct y de los datos LLaVA-Pretrain (BLIP-LAION-CC-SBU), no evaluados en esta ficha.
- Licencia Apache 2.0; el uso comercial esta permitido, pero debe cumplirse tambien la licencia de los modelos base (Qwen2.5-7B-Instruct y SigLIP2, ambas Apache 2.0).
- La referencia al articulo (ICLR 2027, arXiv:2606.20077) figura en la model card como "paper coming soon"; conviene verificar su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peterwisu/Qwen2.5_7B_INCT_projector_stage1
- Coleccion de checkpoints: https://huggingface.co/collections/peterwisu/how-should-vision-enter-the-language-model
- Checkpoint fase 2 (700K): https://huggingface.co/peterwisu/Qwen2.5_7B_INCT_700K
- Checkpoint fase 2 (noOCR): https://huggingface.co/peterwisu/Qwen2.5_7B_INCT_noOCR
- Modelo base LLM: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-384
- Dataset de pretraining: https://huggingface.co/datasets/liuhaotian/LLaVA-Pretrain
- Articulo (arXiv): https://arxiv.org/abs/2606.20077
- Pagina del proyecto: https://peterwisu.github.io/projects/hidden-evolution/
- Codigo: https://github.com/peterwisu/hidden_evo
