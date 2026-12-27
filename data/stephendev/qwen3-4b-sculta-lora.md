# StephenDev/qwen3-4b-sculta-lora

## Resumen

`StephenDev/qwen3-4b-sculta-lora` es un ajuste fino del modelo Qwen3-4B Instruct 2507, desarrollado por el usuario StephenDev y publicado en Hugging Face el 19 de diciembre de 2026. Se trata de un modelo derivado del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`) y entrenado mediante SFT (supervised fine-tuning) con la librería TRL. Por su denominación ("sculta-lora") y sus etiquetas (`trl`, `sft`, `unsloth`), se trata de un adaptador LoRA o un modelo resultante de un ajuste LoRA sobre la base indicada, orientado a una tarea o dominio específico que el autor no documenta en la model card.

El modelo hereda la arquitectura y el tamaño de Qwen3-4B Instruct 2507: un transformer de aproximadamente 4.000 millones de parámetros con una ventana de contexto nativa de 262.144 tokens en la familia Qwen3. El repositorio ocupa 5,2 GB en formato safetensors y es compatible con endpoints de Hugging Face e `transformers`. No incluye información sobre el dataset de entrenamiento, la licencia explícita ni los idiomas soportados.

Su relevancia radica en ser un ejemplo de ajuste fino de bajo coste sobre un modelo base de 4B mediante Unsloth y TRL, una combinación habitual para adaptar modelos pequeños a dominios concretos con recursos limitados. Sin embargo, la ausencia de documentación sobre el propósito del ajuste, los datos utilizados y su licencia limita seriamente su evaluación y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B Instruct 2507) |
| Parametros totales | 4B (base Qwen3-4B Instruct 2507); tamaño exacto del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (modelo base Qwen3-4B); no confirmado tras el ajuste |
| Tipos de cuantizacion | Entrenado sobre base cuantizada en 4 bits (bnb-4bit); pesos publicados en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, una versión cuantizada en 4 bits (bitsandbytes) del Qwen3-4B Instruct 2507 optimizada por Unsloth para entrenamiento con memoria reducida. Sobre esa base se aplicó un ajuste fino supervisado (SFT) mediante TRL 1.20.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3, según la model card. El nombre del repositorio sugiere el uso de LoRA (posiblemente vía Unsloth), aunque la model card no detalla la configuración del adaptador ni si los pesos publicados son el adaptador o el modelo fusionado.

No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo etapas de RLHF, DPO o una fase de razonamiento, ni qué innovaciones técnicas adicionales se aplicaron. Tampoco se documenta el dominio o la tarea objetivo del ajuste "sculta", por lo que la única información fiable es la del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno heredada de Qwen3-4B Instruct 2507.
- Razonamiento en modo "pensamiento" (etiquetas think) propio de la familia Qwen3, aunque no se confirma que el ajuste lo haya preservado.
- Generación de código y matemáticas, capacidades estándar de Qwen3-4B Instruct.
- Soporte de tool calling y function calling: no confirmado tras el ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas tras el ajuste.
- Multilingüismo: no disponible; la model card no declara idiomas soportados.
- Capacidades específicas del ajuste "sculta": no disponibles; no se documentan en la model card.

## Casos de uso

- Prototipado de ajustes finos en dominios específicos: el modelo sirve como ejemplo reproducible de SFT con TRL y Unsloth sobre una base de 4B en 4 bits, útil para desarrolladores que quieran replicar la receta con su propio dataset.
- Clasificación o generación de texto en un nicho concreto ("sculta"): si el ajuste se orienta a un dominio especializado, puede emplearse como punto de partida para tareas de ese dominio, aunque no hay documentación que confirme su rendimiento.
- Experimentación académica con adaptadores LoRA de bajo coste: adecuado para investigar el impacto de SFT sobre modelos cuantizados en 4 bits con recursos de una sola GPU.
- Generación de texto en entornos con restricciones de memoria: al proceder de una base en 4 bits, puede desplegarse en GPUs consumer para tareas de generación general, siempre que se acepte la falta de garantías sobre el ajuste.
- Evaluación comparativa de adaptadores: útil como referencia en estudios sobre cómo los ajustes SFT alteran las capacidades del modelo base (razonamiento, código, tool calling).
- Integración en pipelines de Hugging Face Endpoints: el repositorio está marcado como `endpoints_compatible`, por lo que puede desplegarse fácilmente vía la plataforma de inferencia de Hugging Face para pruebas exploratorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB en cuantización FP16/BF16 para un modelo de 4B, o 4-6 GB en cuantización 4 bits (GGUF Q4 o bnb-4bit), según el formato final de los pesos del repositorio (5,2 GB en safetensors).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de producción; RTX 4090 o RTX 3090 para inferencia local en FP16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070 12 GB o superiores con cuantización 4 bits; en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama y Hugging Face Endpoints (marcado como compatible).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StephenDev/qwen3-4b-sculta-lora | 4B | 262.144 (base) | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | 262.144 | Benchmarks públicos de Qwen3-4B Instruct 2507 | Apache 2.0 (según el modelo base de Qwen) | Hugging Face |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | 4B (4 bits) | 262.144 | Equivalente al base en 4 bits | Apache 2.0 (según el modelo base) | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 131.072 | Benchmarks públicos de Llama 3.2 | Llama 3.2 Community License | Hugging Face |

La comparativa se basa en características conocidas de los modelos base; no hay datos de rendimiento del ajuste "sculta-lora" que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no documenta el propósito, el dataset ni la configuración del ajuste "sculta-lora"; no es posible saber qué capacidades del modelo base se han preservado o degradado.
- Licencia no disponible: no se puede confirmar la licencia del ajuste ni si permite uso comercial, lo que representa un riesgo legal en producción.
- Idiomas soportados no disponibles: no se confirma el multilingüismo del ajuste.
- Riesgo de alucinación y de degradación de capacidades (código, razonamiento, tool calling) tras el SFT no evaluado.
- Posible pérdida de comportamiento instructivo si el ajuste se realizó sobre un dataset pequeño o de dominio muy restringido.
- El modelo se entrenó sobre una base cuantizada en 4 bits; la calidad de los pesos finales puede ser inferior a la de un ajuste sobre la base en precisión completa.
- No hay resultados de benchmarks publicados, por lo que no se recomienda usar el modelo en producción sin una evaluación propia.
- Número de descargas del repositorio: 0; sin evidencia de adopción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/StephenDev/qwen3-4b-sculta-lora
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Qwen3 (documentación oficial): https://github.com/QwenLM/Qwen3
- Unsloth (librería de optimización): https://github.com/unslothai/unsloth
