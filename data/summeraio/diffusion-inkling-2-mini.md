# summerAIO/Diffusion-Inkling-2-mini

## Resumen

Diffusion-Inkling-2-mini es un ajuste fino (finetune) de investigación del modelo Inkling 2 Mini de Thinking Machines Lab, publicado por el usuario summerAIO. Se trata de una adaptación que convierte el modelo base en un generador de texto por difusión de bloques (block-diffusion) con denoising enmascarado, en lugar de la generación autorregresiva convencional. El autor ha fusionado en el checkpoint completo los pesos del LoRA de proyección de consultas (query-projection) y ha añadido pesos de convolución con mirada hacia delante (forward-looking convolution) aprendidos.

El modelo tiene 26.386.732.032 parámetros totales (unos 26,4 mil millones) y se distribuye en formato BF16 Safetensors con algunos tensores en FP32, ocupando aproximadamente 52,8 GB en el repositorio. Está orientado a generación de texto conversacional en inglés y japonés, y se publica bajo licencia Apache 2.0.

Su relevancia radica en explorar una alternativa a la decodificación autorregresiva: el runner incluido genera texto rellenando máscaras dentro de bloques de tokens (por defecto 128, configurable entre 1 y 512), lo que abre la puerta a experimentación con paradigmas de difusión aplicados a modelos de lenguaje de tamano medio. Es un modelo de nicho, pensado para investigación más que para producción directa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-diffusion con masked-denoising (adaptación de Inkling 2 Mini) |
| Parametros totales | 26.386.732.032 (~26,4 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 con algunos FP32) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, algunos tensores FP32), tokenizer incluido |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini de Thinking Machines Lab y se adapta mediante un finetune que fusiona un LoRA de proyección de consultas en el checkpoint completo. Sobre esa base se incorporan pesos de convolución con mirada hacia delante, que permiten a cada posición del bloque referenciar posiciones futuras dentro del propio bloque. El paradigma de generación es block-diffusion con denoising enmascarado: el runner rellena progresivamente las máscaras de cada bloque de tokens hasta completar la secuencia.

El autor referencia el método DiCALM (arXiv:2611.33919) como inspiración técnica. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El runner por defecto usa bloques de 128 tokens y admite tamanos de 1 a 512; el propio autor advierte que bloques más grandes y umbrales de confianza más bajos pueden degradar la calidad de salida.

## Capacidades

- Generación de texto conversacional en inglés y japonés mediante difusión de bloques con denoising enmascarado.
- Relleno iterativo de máscaras dentro de bloques de tokens (block size configurable entre 1 y 512, por defecto 128).
- Generación condicionada por un prompt textual a través del runner incluido (`run_diffusion.py`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre generación por difusión: el modelo sirve como banco de pruebas para estudiar decodificación no autorregresiva en modelos de lenguaje de ~26B, comparando calidad y latencia frente a la generación token a token.
- Experimentación con tamanos de bloque: al permitir bloques de 1 a 512 tokens, se puede analizar el compromiso entre paralelismo de generación y coherencia del texto resultante en tareas controladas.
- Generación de texto en inglés y japonés: adecuado para prototipos bilingües donde se quiera evaluar la calidad del denoising enmascarado en ambos idiomas.
- Estudio de técnicas de fusión de LoRA: al estar el LoRA de proyección de consultas ya fusionado, sirve para reproducir y analizar el efecto de esa fusión sobre el checkpoint base.
- Reproducción de resultados de investigación: el runner y los requisitos están incluidos en el repositorio, lo que facilita replicar experimentos en un entorno CUDA con ~52 GB de pesos.
- Base para nuevos finetunes de difusión: al ser Apache 2.0 y estar en Safetensors, puede servir como punto de partida para adaptaciones posteriores dentro del ámbito de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que se necesita una GPU CUDA con espacio para aproximadamente 52 GB de pesos más buffers de ejecución; en la práctica, esto implica del orden de 55-60 GB de VRAM en BF16, aunque no se especifica una cifra exacta.
- GPU recomendadas: no se listan modelos concretos; por capacidad de memoria encajarían GPUs de 80 GB (A100 80GB, H100) o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? No con los pesos en BF16 tal como se publican; no se ofrecen cuantizaciones que permitan reducir la huella.
- Opciones de despliegue: el repositorio incluye un runner propio (`run_diffusion.py`) y un `requirements.txt`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffusion-Inkling-2-mini | ~26,4B | no disponible | Block-diffusion (masked denoising) | Apache 2.0 | Hugging Face (summerAIO) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Thinking Machines Lab) |
| Alternativas de ~26B autorregresivas | no disponible | no disponible | Autorregresivo | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un modelo de investigación: el propio autor lo describe como una adaptación independiente, no como un producto listo para producción.
- Calidad dependiente de la configuración: bloques más grandes y umbrales de confianza más bajos degradan la salida según advierte el autor.
- Huella de memoria elevada: ~52 GB de pesos en BF16 más buffers, lo que excluye GPUs de consumo sin cuantización adicional (no se ofrecen versiones cuantizadas).
- Cobertura lingüística limitada a inglés y japonés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; al ser un modelo de difusión, la coherencia global puede diferir de la de modelos autorregresivos.
- Sesgos: no se documentan análisis de sesgos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base remite a la Model Acceptable Use Policy de Thinking Machines Lab, que conviene revisar antes de un uso productivo.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con prompts largos.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/summerAIO/Diffusion-Inkling-2-mini
- Modelo base (Thinking Machines Lab — Inkling 2 Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia del método (DiCALM): https://arxiv.org/abs/2611.33919
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia del repositorio: https://huggingface.co/summerAIO/Diffusion-Inkling-2-mini/blob/main/LICENSE
- Aviso NOTICE del repositorio: https://huggingface.co/summerAIO/Diffusion-Inkling-2-mini/blob/main/NOTICE
