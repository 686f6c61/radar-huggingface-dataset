# unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.05

## Resumen

`unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.05` es un ajuste fino (fine-tuning) completo del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un checkpoint experimental orientado al razonamiento, entrenado con Llama-Factory y derivado de un proceso que, por la nomenclatura del repositorio, combina SFT (supervised fine-tuning) con una variante de DPO (probablemente P-DPO, con beta=0.05 y learning rate 2e-7) sobre un conjunto de datos de aproximadamente 1.4k ejemplos.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original: 1.720.574.976 parámetros en pesos completos, formato safetensors y pipeline de text-generation. Su relevancia es limitada fuera del contexto de investigación: el repositorio tiene 0 descargas y 0 likes, el acceso está restringido (gated) y la licencia figura como "other" sin detalle adicional, lo que dificulta su uso en producción.

No se dispone de información sobre idiomas soportados, longitud de contexto ni detalles del dataset de entrenamiento en los metadatos proporcionados. El tamaño del repositorio (34.4 GB) es notablemente superior al esperado para un modelo de 1.7B en safetensors, lo que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se declaran GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | other (sin detalle adicional) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.7B parámetros. El ajuste se realizó con Llama-Factory en modalidad "full" (fine-tuning completo, no LoRA), según las etiquetas del repositorio. La nomenclatura del checkpoint (`reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.05`) indica una combinación de SFT sobre ~1.4k ejemplos con una fase de DPO (probablemente P-DPO) con beta=0.05 y learning rate 2e-7, partiendo de un checkpoint base (`cbase`).

No se han publicado detalles sobre el número total de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF adicional más allá del DPO implícito en el nombre. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El modelo se marca como `generated_from_trainer` y `conversational`, lo que indica que fue entrenado para formato de chat.

## Capacidades

- Generación de texto en formato conversacional (etiqueta `conversational`).
- Razonamiento: el nombre del repositorio sugiere entrenamiento orientado a tareas de razonamiento, aunque no se documentan capacidades específicas.
- Compatible con text-generation-inference y endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Experimentación en investigación sobre DPO y SFT: el checkpoint sirve como punto de partida para reproducir o comparar configuraciones de P-DPO con beta=0.05 y lr=2e-7 sobre Qwen3-1.7B.
- Evaluación de técnicas de alineación: útil para estudiar el efecto de combinar SFT con DPO en modelos pequeños de 1.7B parámetros.
- Generación de texto conversacional en entornos de prueba: puede desplegarse localmente con transformers para prototipos de chat, siempre que se acepte la licencia restringida.
- Benchmarking interno de razonamiento: como checkpoint de referencia en comparativas propias frente al Qwen3-1.7B base.
- Fine-tuning posterior: al ser un ajuste completo en safetensors, puede servir como base para nuevos ajustes con Llama-Factory.
- Docencia y formación: ejemplo práctico de pipeline completo de entrenamiento (SFT + DPO) con Llama-Factory sobre un modelo de 1.7B.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada con `results: []`, es decir, sin resultados de benchmarks publicados.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3.5-4 GB para los pesos (1.72B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 4-bit (si se generara GGUF): aproximadamente 1-1.5 GB.
- GPU recomendadas: cualquier GPU consumer con ≥6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en fp16; A100/H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, en RTX 3060 6GB o superiores en fp16; en GPUs de 4 GB solo con cuantización.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta `text-generation-inference`), endpoints de Hugging Face. No se declaran GGUF ni soporte explícito de llama.cpp/Ollama, aunque podrían generarse conversiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs1.4k... | 1.72B | No disponible | other (gated) | Restringida, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.72B | No disponible en esta ficha | Apache 2.0 (según el modelo base original) | Pública, ampliamente usada |
| Qwen3-1.7B ajustes comunitarios (SFT/DPO) | ~1.72B | Variable | Variable | Públicos en su mayoría |

El modelo comparable más directo es el Qwen/Qwen3-1.7B base, del que deriva. La diferencia principal es el ajuste SFT+DPO y la licencia "other" con acceso restringido, que limita su reutilización frente al base. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia "other" sin detalle: no se especifican restricciones de uso comercial; debe consultarse antes de cualquier despliegue en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora sobre el modelo base.
- Sin información de idiomas: no se puede garantizar soporte multilingüe.
- Sin información de contexto: se desconoce la ventana máxima efectiva tras el ajuste.
- Riesgo de alucinación: inherente a modelos de 1.7B parámetros sin datos de evaluación.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso real.
- Tamaño del repo (34.4 GB) muy superior al de los pesos: posible presencia de checkpoints intermedios que complican la descarga y el despliegue.
- Modelo experimental de investigación: no recomendado para producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.4k__plus__mc_cbase_lr2e-7_beta0.05
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Llama-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
