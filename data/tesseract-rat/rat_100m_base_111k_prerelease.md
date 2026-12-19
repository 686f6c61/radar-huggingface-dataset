# tesseract-rat/RAT_100M_base_111k_prerelease

## Resumen

RAT 100M base (111k prerelease) es un checkpoint base experimental del estudiante Tesseract-1 / WereRAT, desarrollado por el usuario tesseract-rat. Se trata de un modelo de lenguaje de aproximadamente 100 millones de parametros que emplea una arquitectura poco convencional: un tronco RAT de valores complejos (complex-valued RAT trunk) con 9 capas, 768 canales complejos, 48 cabezas y bloque de 2048, combinado con un embedding de tokens y una cabeza de salida reales congelados tomados del modelo profesor SmolLM2-135M.

El checkpoint corresponde al paso 111.000 de un presupuesto de entrenamiento de 1.500 millones de tokens (aproximadamente 458 millones de tokens consumidos) y se distribuye como un artefacto de destilacion de investigacion en formato `.pt` de PyTorch, no como un modelo conversacional ni como GGUF. Su relevancia es fundamentalmente metodologica: permite inspeccionar el pipeline de destilacion y la arquitectura WereRAT antes de que la linea SFT/GGUF este lista, y no esta pensado para uso en produccion.

El modelo solo soporta ingles, no sigue instrucciones, no dispone de filtro de seguridad y se encuentra subentrenado (no convergido), con una perdida de entropia cruzada de validacion de aproximadamente 4,32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WereRAT: tronco RAT de valores complejos, 9 capas, 768 canales complejos, 48 cabezas, bloque 2048; embedding y cabeza de tokens reales congelados del profesor |
| Parametros totales | ~100M (denominacion del modelo; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (bloque de entrenamiento; comportamiento en contexto largo no validado) |
| Tipos de cuantizacion | no disponible (exportacion en `.pt`; no hay GGUF ni cuantizaciones publicadas para este checkpoint) |
| Idiomas soportados | Ingles (en) |
| Licencia | tessa-research-preview (licencia `other`; terminos de redistribucion no finales) |
| Formato de pesos | PyTorch `.pt` (~292 MB), diccionario `torch.save` con `model_state_dict`, `hijack_config` y metadatos del profesor |

## Arquitectura y entrenamiento

WereRAT es una arquitectura hibrida de investigacion en la que el tronco principal opera en el dominio complejo (RAT, complex-valued RAT trunk) con 9 capas, 768 canales complejos, 48 cabezas de atencion y un tamano de bloque de 2048. El embedding de tokens y la cabeza de salida son reales y permanecen congelados, heredados del modelo profesor `HuggingFaceTB/SmolLM2-135M`. El tokenizador es el de SmolLM2, con un vocabulario de 49.152 tokens.

El entrenamiento es una destilacion del profesor congelado SmolLM2-135M, combinando destilacion de estados ocultos (hidden-state distillation) y perdida de entropia cruzada (CE). El presupuesto total es de 1.500 millones de tokens con un planificador de tasa de aprendizaje WSD (warmup-stable-decay). Este checkpoint se encuentra en el paso 111.000, tras consumir aproximadamente 458 millones de tokens, y no ha convergido; la perdida CE de validacion es de aproximadamente 4,32. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto por continuacion (modelo base, no instruccional): completa secuencias a partir de un prefijo.
- No soporta instrucciones, chat ni formato de dialogo: carece de ajuste SFT en esta version.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso estructurado.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de razonamiento (etiquetas think), vision, audio ni otras modalidades.
- No incluye filtro de seguridad ni mecanismos de moderacion.

## Casos de uso

- Inspeccion del pipeline de destilacion: el checkpoint permite verificar que el exportador `.pt` (con `model_state_dict` y `hijack_config`) se carga correctamente mediante el loader de HIJACK antes de entrenar la linea SFT/GGUF.
- Investigacion sobre arquitecturas de valores complejos: sirve como banco de pruebas para estudiar el comportamiento de un tronco RAT complejo frente a transformers reales de tamano equivalente en tareas de continuacion de texto.
- Reproduccion de experimentos de destilacion: investigadores que quieran replicar la destilacion desde SmolLM2-135M con el mismo planificador WSD y el mismo presupuesto de tokens pueden partir de este checkpoint como referencia intermedia.
- Validacion de conversiones a llama.cpp: el fork `ml-lab/llama.cpp` puede usarse para probar la conversion de este `.pt` a formatos ejecutables y comparar la fidelidad numerica de la conversion.
- Estudio de subentrenamiento: con una CE de validacion de ~4,32 y comportamiento incoherente, el checkpoint es util para analizar curvas de aprendizaje y diagnosticar infraentrenamiento en modelos pequenos.
- Pruebas de carga y latencia en el loader HIJACK: permite medir tiempos de carga, uso de memoria y throughput del loader con un artefacto de ~292 MB antes de escalar a checkpoints mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de entropia cruzada de validacion, aproximadamente 4,32, en el paso 111.000.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~100M de parametros y pesos en `.pt` de ~292 MB, la inferencia en precision nativa requeriria del orden de 1 a 2 GB de VRAM incluyendo activaciones y overhead del runtime.
- GPU recomendadas: no se especifican; por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas.
- Cabe en GPU consumer: si, siempre que el loader HIJACK soporte el dispositivo; el modelo se distribuye como `.pt` y no como GGUF.
- Opciones de despliegue: el loader de HIJACK (`ml-lab/hijack`) o el fork `ml-lab/llama.cpp`; no es compatible con llama.cpp estandar, Ollama, LM Studio, vLLM ni TGI en su forma actual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAT 100M base 111k prerelease | ~100M | 2048 | Tronco RAT complejo, destilado de SmolLM2-135M | tessa-research-preview | `.pt` via HIJACK / fork llama.cpp |
| SmolLM2-135M | 135M | 8192 | Transformer decoder estandar | Apache 2.0 | safetensors, GGUF, ampliamente soportado |
| Qwen2.5-0.5B | ~500M | 32768 | Transformer decoder | Apache 2.0 | safetensors, GGUF, vLLM, Ollama |

La comparacion con SmolLM2-135M es directa porque es el profesor congelado del que se destila este checkpoint: RAT 100M hereda su tokenizador (49.152 tokens) y sus embeddings, pero sustituye el tronco por una arquitectura RAT compleja y se encuentra en un estado de entrenamiento muy temprano (458M de tokens frente a los billones de tokens tipicos de SmolLM2). Qwen2.5-0.5B se incluye como referencia de un modelo pequeno con soporte de herramientas y contexto largo, aunque su tamano es cinco veces mayor.

## Limitaciones y advertencias

- Modelo base subentrenado y no convergido: se esperan repeticiones, incoherencias y continuaciones sin sentido; no sigue instrucciones.
- No es un modelo de chat ni un asistente: no debe usarse como oraculo ni en produccion.
- Sin filtro de seguridad: puede generar contenido inapropiado sin moderacion.
- Contexto de entrenamiento de 2048 tokens; el comportamiento en contextos mas largos no esta validado.
- Solo ingles; no se ha evaluado el rendimiento en otros idiomas.
- Licencia `tessa-research-preview` con terminos de redistribucion no finales: es necesario contactar con el propietario antes de replicar el modelo o usarlo comercialmente.
- Formato `.pt` no estandar: no carga en llama.cpp estandar, Ollama, LM Studio ni otros runtimes habituales; requiere el loader HIJACK o el fork de llama.cpp.
- Artefacto de destilacion de investigacion con profesor congelado; los sesgos del profesor SmolLM2-135M pueden heredarse en el estudiante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/RAT_100M_base_111k_prerelease
- Coleccion de previews: https://huggingface.co/collections/tesseract-rat/preview
- Proyecto HIJACK: https://git.pvlb.dev/ml-lab/hijack
- Fork de llama.cpp: https://git.pvlb.dev/ml-lab/llama.cpp
- Checkpoint SFT/GGUF de preview: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease
- Modelo profesor: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
