# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Qwen3.5-9B-Base-GGUF es la versión cuantizada en formato GGUF del modelo base Qwen3.5-9B-Base, publicada por Xylolabs para su uso con llama.cpp. El modelo original lo desarrolla el equipo Qwen (Alibaba) y forma parte de la familia Qwen3.5, una generación que integra fusión temprana de tokens multimodales, eficiencia arquitectónica y aprendizaje por refuerzo a mayor escala. Esta conversión concreta elimina el codificador de visión y ofrece únicamente la torre de lenguaje en cuantización Q4_K_M.

El modelo cuenta con 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) y se distribuye como un único fichero GGUF de 5,780 GB. Está pensado como modelo base, es decir, preentrenado sin ajuste instructivo, por lo que su uso previsto son tareas de continuación de texto, fine-tuning, experimentación con aprendizaje en contexto y desarrollo e investigación, no la interacción directa en conversación.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 9B en GPUs de consumo con 24 GB de VRAM manteniendo una ventana de contexto de 32K, con pérdidas de calidad medidas frente a los pesos BF16 (KL de 0,0245 en WikiText-2 y concordancia top-1 del 92,3 %). La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con fusión temprana (torre de lenguaje; el codificador de visión se omite en esta conversión) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantización | Q4_K_M (única incluida en el repo) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `Qwen3.5-9B-Base-Q4_K_M.gguf`, 5,780 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura transformer con fusión temprana de tokens multimodales, un enfoque que entrena conjuntamente modalidades desde etapas iniciales y que, según la model card original, alcanza paridad cross-generacional con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, código, agentes y comprensión visual. La familia Qwen3.5 incorpora además avances en eficiencia arquitectónica y escala de aprendizaje por refuerzo. Esta conversión GGUF omite el codificador de visión, por lo que solo conserva la torre de lenguaje.

El modelo es de tipo base (preentrenado), sin ajuste instructivo ni alineación conversacional publicada. La model card original indica que los tokens de control (etiquetas im_start e im_end) fueron entrenados para permitir PEFT estilo LoRA eficiente con la plantilla de chat oficial, lo que reduce la necesidad de reentrenar embeddings, una optimización relevante dada la mayor amplitud del vocabulario de Qwen3.5. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y continuación de secuencias (modelo base, no instructivo).
- Razonamiento y código heredados del preentrenamiento de Qwen3.5, según las capacidades declaradas de la familia.
- Capacidades de agentes y comprensión visual en el modelo original; esta conversión GGUF omite el codificador de visión, por lo que no procesa imágenes.
- Soporte multilingüe limitado a inglés y coreano según los metadatos del repo.
- Compatibilidad con la plantilla de chat oficial mediante tokens de control, lo que facilita el ajuste fino con LoRA.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.

## Casos de uso

- Fine-tuning con LoRA: el modelo base incluye tokens de control entrenados para PEFT con la plantilla oficial, lo que permite adaptarlo a dominios concretos sin reentrenar embeddings pese al vocabulario ampliado.
- Experimentación con aprendizaje en contexto: al ser un modelo base, es adecuado para estudiar cómo el contexto de 32K influye en la continuación y el razonamiento few-shot.
- Generación de texto en local: con 5,8 GB en Q4_K_M cabe en GPUs de 24 GB y permite prototipado de generación de texto sin infraestructura en la nube.
- Investigación en eficiencia de cuantización: la model card publica métricas de KL y concordancia top-1 frente a BF16, útil para estudiar el impacto de Q4_K_M en tareas downstream.
- Desarrollo de asistentes de código en pipelines internos: partiendo del base, se puede ajustar para autocompletado o generación de código y desplegar con llama.cpp en estaciones de trabajo.
- Evaluación comparativa de cuantizaciones: el repo incluye comparaciones con las cuantizaciones de mradermacher y de llama.cpp, lo que sirve para seleccionar el equilibrio tamaño/calidad en producción.
- Despliegue en hardware unificado: la tabla de hardware contempla DGX Spark y Mac Studio con memoria unificada, lo que facilita entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización frente a los pesos BF16 del propio GGUF, medidas con WikiText-2 en llama.cpp:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q4_K_M (Xylolabs) | 5,780 GB | 0,024531 | 92,309 % | 0,027924 | 92,255 % |
| mradermacher Q4_K_M | 5,629 GB | 0,024543 | 92,324 % | 0,028096 | 92,225 % |
| mradermacher Q5_K_M | 6,468 GB | 0,006595 | 95,804 % | 0,008443 | 95,686 % |
| mradermacher Q6_K | 7,359 GB | 0,002687 | 97,162 % | 0,003131 | 97,225 % |
| llama.cpp Q3_K_M | 4,738 GB | 0,078980 | 86,701 % | 0,094162 | 86,127 % |
| llama.cpp Q4_K_M | 5,780 GB | 0,024531 | 92,309 % | 0,027924 | 92,255 % |
| llama.cpp Q5_K_M | 6,643 GB | 0,006598 | 95,755 % | 0,008458 | 95,824 % |
| llama.cpp Q6_K | 7,559 GB | 0,002685 | 97,147 % | 0,003170 | 97,147 % |
| llama.cpp Q8_0 | 9,786 GB | 0,000625 | 98,578 % | 0,000815 | 98,500 % |

No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,8 GB solo para los pesos en Q4_K_M; con contexto de 32K hay que sumar la caché KV, por lo que se recomienda al menos 8-10 GB libres en la práctica.
- GPU recomendadas según la model card: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con 24 GB, y en RTX 5090 con 32 GB, todas con contexto de 32K según la tabla del autor.
- Hardware de memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card o posterior), mediante `llama-completion` con `-no-cnv` para continuación de texto. El modelo base original es compatible con Transformers, vLLM y SGLang, pero esta conversión GGUF está pensada para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3.5-9B-Base-GGUF (este) | 9,2B | 32K | Q4_K_M | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B-Base | 9,2B | no disponible | BF16 (Transformers) | Apache 2.0 | Hugging Face, safetensors |
| mradermacher Qwen3.5-9B-Base GGUF | 9,2B | no disponible | Q4_K_M, Q5_K_M, Q6_K | Apache 2.0 | Hugging Face, GGUF |
| llama.cpp Qwen3.5-9B-Base GGUF | 9,2B | no disponible | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 | Apache 2.0 | Hugging Face, GGUF |

La comparativa se limita a las variantes de cuantización del mismo modelo base, ya que la información disponible no incluye modelos alternativos de otros desarrolladores. En términos de fidelidad, Q8_0 de llama.cpp es la opción más cercana a BF16 (top-1 del 98,6 %), mientras que Q4_K_M de Xylolabs iguala prácticamente a la de llama.cpp en tamaño y métricas.

## Limitaciones y advertencias

- Es un modelo base, no instructivo: no está alineado para conversación ni sigue instrucciones de forma fiable sin ajuste previo.
- El codificador de visión se ha omitido en esta conversión, por lo que no procesa imágenes pese a que la familia Qwen3.5 sea multimodal.
- Idiomas soportados limitados a inglés y coreano según los metadatos; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a un modelo preentrenado sin alineación; no se han publicado evaluaciones de sesgo ni de seguridad.
- La cuantización Q4_K_M introduce una pérdida medible frente a BF16 (KL de 0,0245 y top-1 del 92,3 % en WikiText-2); para tareas sensibles conviene valorar Q6_K u Q8_0.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar la release original de Qwen3.5-9B-Base y revisar los términos del modelo base.
- Solo se ofrece una cuantización en el repo, lo que limita el ajuste fino entre tamaño y calidad.
- No hay información sobre tool calling, function calling ni soporte de agentes específico para esta conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card upstream (commit referenciado): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF/blob/main/LICENSE
