# True2456/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-NVFP4

## Resumen

NVIDIA Nemotron 3.5 Super VL 120B-A12B es un modelo multimodal de tipo image-text-to-text desarrollado por NVIDIA, distribuido originalmente en formato NVFP4 y convertido aquí a MLX por el usuario True2456 para su ejecución en Apple Silicon. Se trata de un transformer de mezcla de expertos (MoE) con 121.511 millones de parámetros totales y 12.000 millones de parámetros activos por token (la designación A12B), lo que lo sitúa en la gama de modelos grandes con activación dispersa orientados a cargas multimodales.

La relevancia de esta ficha concreta es que no es el modelo original de NVIDIA, sino una conversión no oficial de solo formato: los pesos NVFP4 se conservan tal cual, los pesos FP8 por tensor se reempaquetan como MXFP8 con escalas de bloque unitarias y las activaciones no se cuantizan. No hay fine-tuning, poda ni fusión de pesos. El resultado ocupa aproximadamente 72 GB en disco (75,2 GB de repositorio) y está pensado para Macs con 128 GB de memoria unificada.

El modelo cubre generación de texto, razonamiento y comprensión de imágenes dentro de una única pila MoE, con soporte de decodificación especulativa mediante un drafter de predicción multi-token incluido en el subdirectorio `mtp/`. Su licencia es OpenMDW 1.1, que conviene revisar con detalle antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text; tag de arquitectura `nemotron_h_omni` |
| Parametros totales | 121.511.070.726 (121,5 B) |
| Parametros activos | 12 B (designación A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y sus dos escalas, conservados del original); FP8 por tensor reempaquetado como MXFP8 con escalas de bloque unitarias; activaciones sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors en formato MLX; repositorio de 75,2 GB, ~72 GB de pesos |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 121,5 B de parámetros totales y 12 B activos, etiquetado en el repositorio como `nemotron_h_omni`, lo que sugiere una pila multimodal unificada para texto e imagen dentro de la familia Nemotron H. El pipeline declarado es `image-text-to-text`, de modo que el modelo acepta entradas de imagen y texto y produce texto. Al ser una conversión de formato, esta ficha no aporta información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de datos ni si hubo RLHF o DPO: esos detalles pertenecen a la model card original de NVIDIA, referenciada en `NVIDIA_README.md` dentro del repositorio.

La innovación técnica relevante en esta distribución es la preservación exacta de la cuantización original: los pesos NVFP4 mantienen sus dos escalas sin recuantizar, y los pesos FP8 por tensor se almacenan como MXFP8 con escalas de bloque unitarias conservando la escala original en `weight_scale_2`. Además, el subdirectorio `mtp/` contiene un drafter de predicción multi-token para decodificación especulativa, opcional pero útil para reducir latencia. La conversión no altera el modelo en sí, solo el contenedor de almacenamiento.

## Capacidades

- Generación de texto conversacional en formato multi-turno (`conversational`).
- Comprensión de imágenes y respuesta en texto (image-text-to-text).
- Razonamiento y matemáticas: capacidad esperable en un MoE de 121 B, aunque no se documentan evaluaciones en la información disponible.
- Generación de código: no confirmada explícitamente en la información proporcionada.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repositorio está vacío).
- Decodificación especulativa mediante drafter MTP opcional.
- Ejecución en Apple Silicon vía MLX, con la salvedad del parche necesario en el cargador NVFP4 de mlx-vlm.

## Casos de uso

- Análisis de documentos con imágenes en local: un Mac con 128 GB puede cargar los ~72 GB de pesos y procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto, sin depender de la nube.
- Asistentes conversacionales multimodales en estación de trabajo: el formato `conversational` y el pipeline image-text-to-text permiten construir un chat que recibe imágenes y mantiene el hilo de la conversación.
- Prototipado e investigación en Apple Silicon: útil para equipos que quieren evaluar un MoE multimodal de 121 B sin acceso a GPUs NVIDIA, aprovechando la memoria unificada del Mac.
- Generación asistida de descripciones técnicas de imágenes: el modelo puede producir texto descriptivo o explicativo a partir de una imagen de entrada, adecuado para documentación interna.
- Reducción de latencia en inferencia local: activando el drafter `mtp/` se puede aplicar decodificación especulativa para acelerar la generación en el mismo hardware.
- Evaluación comparativa de cuantizaciones: al conservar NVFP4 y MXFP8 sin recuantizar, sirve como referencia para medir el impacto del formato de almacenamiento frente al modelo original de NVIDIA.
- Despliegue de un asistente visual interno sin exposición de datos: al ejecutarse íntegramente en local, encaja en entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, y la información proporcionada no remite a resultados numéricos del modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: ~72 GB de pesos, por lo que se necesita un Mac con más de esa cantidad de memoria unificada; 128 GB se describe como un ajuste cómodo.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB o superior. No aplica el desglose por A100/H100/RTX 4090 porque el formato es MLX y está orientado a Apple Silicon.
- ¿Cabe en GPU de consumo? No en el sentido habitual: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB). Solo es viable en configuraciones Apple de gama alta con memoria unificada suficiente.
- Opciones de despliegue: MLX y mlx-vlm (requiere un parche en el cargador NVFP4 para aplicar la escala global en capas MXFP8; el parche no se incluye en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con el drafter `mtp/` es la única palanca de rendimiento documentada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Nemotron 3.5 Super VL 120B-A12B, MLX NVFP4) | 121,5 B / 12 B | no disponible | MLX safetensors, NVFP4/MXFP8 | OpenMDW 1.1 | Hugging Face, conversión no oficial |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4 (original) | 121,5 B / 12 B | no disponible | NVFP4 | OpenMDW 1.1 | Hugging Face, oficial de NVIDIA |
| Alternativas de la misma categoría (otros MoE multimodales de ~100 B) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el modelo original de NVIDIA: misma arquitectura, mismos parámetros y misma licencia, con la diferencia de que la versión oficial está pensada para GPUs NVIDIA y esta conversión para Apple Silicon. No se dispone de datos de benchmarks para comparar el rendimiento entre ambas.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por NVIDIA; el autor es True2456 y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Requiere un parche manual en mlx-vlm para aplicar la escala global en capas MXFP8; sin él, la inferencia puede ser incorrecta. El parche no se incluye.
- Solo viable en hardware Apple Silicon con memoria unificada muy alta; no es desplegable en GPUs de consumo convencionales.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingüe sin evaluarlo.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin verificarla en la model card original.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas en esta conversión.
- Sesgos, explicabilidad, privacidad y seguridad: las notas correspondientes están en `NVIDIA_README.md`, no en esta model card; hay que consultarlas antes de producción.
- Licencia OpenMDW 1.1: es una licencia con condiciones propias; hay que revisar el texto completo en el enlace oficial antes de cualquier uso comercial.
- Tool calling, agentes y generación de código no están confirmados en la información disponible; no conviene asumirlos en un diseño de producción.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/True2456/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-MLX-NVFP4
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Model card original de NVIDIA: incluida en el repositorio como `NVIDIA_README.md`
