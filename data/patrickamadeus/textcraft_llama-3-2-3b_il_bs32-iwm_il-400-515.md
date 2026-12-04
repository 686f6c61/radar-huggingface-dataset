# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio: los pesos corresponden al paso 400 de un programa de entrenamiento de 515 pasos, dentro de un experimento denominado `imagined-experience` alojado en el repositorio de GitHub del autor. No es, por tanto, un modelo final ni un lanzamiento oficial, sino un artefacto de investigación reproducible.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los tensores en safetensors y una ventana de contexto de 128.000 tokens (característica de la familia Llama 3.2). El ajuste se realizó con un tamaño de batch de 32 (`bs32`) y la nomenclatura sugiere una variante de entrenamiento identificada como `IL` con inicialización `iwm`, aunque los detalles concretos no están documentados en la model card.

Su relevancia es limitada y muy específica: sirve como referencia para reproducir el experimento del autor, para estudiar el efecto de un ajuste fino parcial sobre Llama 3.2 3B Instruct, o como punto de partida para quien quiera continuar el entrenamiento. No cuenta con descargas ni likes, no tiene pipeline declarado y no se han publicado resultados de evaluación, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.606.752.256 parámetros. El modelo base emplea un tokenizador de 128.256 entradas y una ventana de contexto de 128.000 tokens. El ajuste fino parte de los pesos Instruct ya alineados de Meta.

El checkpoint corresponde al paso 400 de un programa de 515 pasos, con batch de 32 y una variante de entrenamiento identificada como `IL` (inicialización `iwm`). El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna innovación técnica adicional. Tampoco se especifica si se congelaron capas o se entrenó el modelo completo.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Llama 3.2 3B Instruct (no verificados en este checkpoint).
- Razonamiento de propósito general y respuesta a instrucciones, al partir de un modelo Instruct.
- Generación de código y matemáticas básicas, capacidades propias del modelo base.
- Soporte de tool calling y function calling heredado de Llama 3.2 Instruct (no validado tras el ajuste).
- Capacidades multilingües del modelo base (oficialmente ocho idiomas: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), sin garantía tras el fine-tune.
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) en este checkpoint.

## Casos de uso

- Reproducción de experimentos: sirve para replicar el entrenamiento `imagined-experience` del autor usando la configuración en `resume/` y comparar el paso 400 con el checkpoint final.
- Estudio del efecto del fine-tune parcial: permite analizar cómo evoluciona el comportamiento de Llama 3.2 3B Instruct a lo largo de un schedule de 515 pasos comparando checkpoints intermedios.
- Punto de partida para ajuste adicional: al ser un checkpoint intermedio, puede usarse como inicialización para continuar el entrenamiento con otro dataset o hiperparámetros.
- Evaluación académica de alineación: útil para medir deriva de comportamiento respecto al modelo Instruct original en tareas de instrucciones.
- Generación de texto en entornos de investigación: con 3,6B parámetros cabe en GPUs de consumo y permite prototipado rápido de pipelines de generación.
- Base para experimentos de cuantización: los pesos safetensors pueden convertirse a GGUF o AWQ para estudiar el impacto de la cuantización en un modelo ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 10-12 GB para contextos moderados.
- VRAM en cuantización 8 bits: unos 4-5 GB; en 4 bits (GGUF Q4_K_M): unos 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y contextos largos; RTX 4090, RTX 3090, RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización 4 u 8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con `accelerate`.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL (este) | 3,6B | 128k (heredado) | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face, modelo oficial |

La comparación de rendimiento no está disponible para este checkpoint al no haberse publicado evaluaciones.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 400 de 515, por lo que no representa el resultado final del entrenamiento y puede presentar comportamiento inestable.
- Sin evaluación publicada: no hay benchmarks, por lo que se desconoce si el ajuste degrada las capacidades del modelo base.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; el ajuste fino puede incrementarlo si el dataset de entrenamiento es limitado.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset de ajuste, que no se especifica.
- Idiomas: no se declaran idiomas soportados para este checkpoint; el multilingüismo del modelo base no está garantizado tras el fine-tune.
- Licencia llama3.2: uso comercial permitido bajo los términos de la Llama 3.2 Community License, con obligaciones de atribución y restricciones de uso (por ejemplo, no entrenar modelos competidores con sus salidas).
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de verificación externa.
- Reproducibilidad dependiente de `resume/`: sin ese directorio no es posible replicar exactamente el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.400.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
