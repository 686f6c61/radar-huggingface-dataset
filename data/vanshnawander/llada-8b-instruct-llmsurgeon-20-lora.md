# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20-LoRA

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-20-LoRA es un adaptador LoRA publicado por el usuario vanshnawander sobre el checkpoint podado vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20. El modelo subyacente pertenece a la familia LLaDA (Large Language Diffusion with mAsking), un modelo de difusión para lenguaje de 8B parámetros en lugar de un transformer autorregresivo clásico, en su variante Instruct. Sobre esa base se aplicó una poda estructural mediante LLM Surgeon (una técnica de pruning que elimina filas y columnas de pesos) y después un ajuste secuencial con LoRA.

El adaptador se entrenó de forma secuencial sobre tres conjuntos de datos en este orden: WikiText-2, C4 y Alpaca. Los factores LoRA se enmascararon para que las filas y columnas podadas permanezcan exactamente a cero, manteniendo la coherencia con el esquema de LoRA que usa el propio LLM Surgeon. El adaptador final se fusionó en el checkpoint podado, y los adaptadores intermedios y finales se distribuyen en el directorio `adapters/`.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks publicados en la información disponible. Su interés es experimental: documenta un pipeline reproducible de poda más ajuste LoRA sobre un modelo de difusión de lenguaje, con manifiesto de configuración y verificaciones de recarga y forward pass.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para lenguaje (LLaDA) con masking; no autorregresivo. El adaptador es LoRA sobre un checkpoint podado con LLM Surgeon |
| Parámetros totales | No disponible (el nombre sugiere base de 8B, pero el recuento no está verificado y el checkpoint está podado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 16,3 GB) |
| Modelo base | vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20 |
| Tags | safetensors, llada, llm-surgeon, lora, diffusion, pruning, custom_code |
| Requiere `trust_remote_code` | Sí |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura subyacente es LLaDA, un modelo de difusión para lenguaje que genera texto mediante un proceso de denoising con máscaras en lugar de decodificación autorregresiva token a token. El checkpoint base es la variante Instruct de 8B, que a su vez fue procesada con LLM Surgeon, una técnica de poda estructural que elimina filas y columnas de las matrices de pesos para reducir el tamaño del modelo. El resultado es el checkpoint `LLaDA-8B-Instruct-LLMSurgeon-20`, sobre el que se entrena este adaptador.

El entrenamiento del adaptador es secuencial sobre tres conjuntos de datos en orden WikiText-2, C4 y Alpaca, lo que combina datos de modelado de lenguaje general con datos de instrucciones. Los factores LoRA se enmascaran de forma que las filas y columnas podadas por LLM Surgeon queden exactamente a cero, evitando que el ajuste reintroduzca capacidad en las posiciones eliminadas. El adaptador final se fusiona en el checkpoint podado; los adaptadores intermedios y finales se guardan en `adapters/`, y la configuración y las revisiones de origen se registran en `finetune_manifest.json`. El autor indica que la verificación de recarga y forward pass fue superada. No se documentan el número de tokens de entrenamiento, la composición detallada de los datasets ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto mediante difusión con masking (no autorregresiva), heredada de la familia LLaDA.
- Ajuste de instrucciones: el adaptador se entrenó parcialmente sobre Alpaca, por lo que se orienta a seguir instrucciones, aunque no hay evaluación publicada que lo confirme.
- Modelado de lenguaje general: el entrenamiento sobre WikiText-2 y C4 apunta a mantener capacidades de continuación de texto.
- Capacidad de código, matemáticas, razonamiento multi-paso, tool calling y uso de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento explícito o etiquetas think: no disponible.
- Visión o audio: no disponible.
- Integración con `transformers` mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`.

## Casos de uso

- Investigación sobre poda estructural en modelos de difusión de lenguaje: el artefacto permite reproducir el pipeline LLM Surgeon más LoRA sobre LLaDA-8B-Instruct y comparar el efecto de la poda en la calidad de generación frente al modelo sin podar.
- Estudio de adaptadores LoRA enmascarados: sirve para analizar cómo el enmascaramiento de filas y columnas podadas afecta al entrenamiento y a la fusión del adaptador, un caso poco documentado en la literatura.
- Experimentos de ajuste secuencial multi-dataset: el orden WikiText-2, C4 y Alpaca permite estudiar el olvido catastrófico y la transferencia entre modelado de lenguaje e instrucciones en modelos de difusión.
- Reproducibilidad de experimentos: el manifiesto `finetune_manifest.json` y los adaptadores intermedios en `adapters/` facilitan la réplica de resultados en entornos de investigación.
- Evaluación comparativa de decodificación por difusión: útil para medir latencia y calidad de muestreo con distintos números de pasos de denoising frente a modelos autorregresivos de tamaño similar.
- Base para prototipos de generación de texto no autorregresiva: adecuado para explorar aplicaciones donde el muestreo paralelo por difusión aporta ventajas, como edición de texto o infilling con máscaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que las puntuaciones se publican por separado, pero no se incluyen en la model card ni en los metadatos consultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repo ocupa 16,3 GB en safetensors, lo que sugiere pesos en precisión de 16 bits para un modelo de aproximadamente 8B parámetros antes de la poda; el recuento de parámetros no está verificado y no se debe inferir el tamaño exacto de los pesos a partir de él.
- GPU recomendadas: no disponibles. Por tamaño de repo, un modelo de esta escala en 16 bits requeriría del orden de 16 GB de VRAM solo para pesos, más memoria para activaciones y caché; no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado. No hay información sobre cuantizaciones disponibles que permitan reducir la huella.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de difusión con código personalizado puede limitar su soporte en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-20-LoRA (este) | No verificado (base 8B podada) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| LLaDA-8B-Instruct (base original) | 8B (según nombre) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |
| LLaDA-8B-Instruct-LLMSurgeon-20 (checkpoint podado) | No verificado | No disponible | No disponible | No disponible | Hugging Face (referenciado como base) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas de la misma categoría (modelos de difusión de lenguaje de 8B o modelos autorregresivos equivalentes).

## Limitaciones y advertencias

- Licencia no declarada: no se especifican términos de uso, por lo que el uso comercial no está autorizado de forma explícita y requiere consultar con el autor o el modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la calidad tras la poda y el ajuste LoRA; el rendimiento real es desconocido.
- Modelo de difusión con código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y revisar su procedencia antes de usarlo en producción.
- Artefacto experimental con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso independientes.
- Idiomas no declarados: no se puede asumir soporte multilingüe ni un idioma principal concreto.
- Riesgo de alucinación: no evaluado; los modelos de difusión de lenguaje pueden presentar modos de fallo distintos a los autorregresivos, como incoherencias en el muestreo paralelo.
- Poda estructural: la eliminación de filas y columnas puede degradar capacidades de forma desigual; no hay análisis de qué habilidades se ven afectadas.
- Longitud de contexto desconocida: no se debe asumir una ventana concreta para aplicaciones de contexto largo.
- El recuento de parámetros no está verificado y no debe usarse para estimar VRAM ni tamaño de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20-LoRA
- Modelo base: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-20
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
