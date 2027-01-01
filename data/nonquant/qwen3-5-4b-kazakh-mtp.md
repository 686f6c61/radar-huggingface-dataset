# NonQuant/Qwen3.5-4B-Kazakh-MTP

## Resumen

Qwen3.5-4B-Kazakh-MTP es un derivado del modelo kazajo `issai/Qwen3.5-4B-Kazakh` al que el autor, NonQuant, ha añadido una cabeza de predicción multitoken («multi-token-prediction», MTP) para habilitar decodificación especulativa en vLLM. El modelo base es un Qwen3.5 de 4B de parámetros con soporte multimodal (pipeline `image-text-to-text`) ajustado para kazajo por el ISSAI; este fork añade 15 tensores `mtp.*` en un archivo `mtp.safetensors` sin modificar el resto de pesos.

La relevancia de este modelo es puramente de despliegue: la decodificación especulativa reduce la latencia de generación sin cambiar la calidad del modelo principal. Según el autor, con 2 tokens de borrador se alcanzan entre 1,81 y 2,04 tokens por paso del modelo (hasta 1,40x de aceleración en un solo usuario), aunque el proyecto no llega al objetivo declarado de 1,87 tokens por paso en kazajo. Es un proyecto independiente, no una publicación oficial de ISSAI ni de Qwen.

El modelo está orientado a inferencia en idiomas kazajo, ruso e inglés, y la cola de predicción debe servirse con la configuración de decodificación especulativa de vLLM (`method: mtp`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con cabeza MTP de predicción multitoken añadida |
| Parámetros totales | No disponible (el recuento del repo no está verificado; nombre comercial «4B») |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max-model-len de ejemplo: 4096) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Kazajo (kk), ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`mtp.safetensors` con 15 tensores `mtp.*`) |
| Tamaño del repo | 9,4 GB |
| Librería | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de `issai/Qwen3.5-4B-Kazakh`, un Qwen3.5 de 4B ajustado para kazajo, al que se leha añadido una cabeza MTP (multi-token prediction) copiada de `Qwen/Qwen3.5-4B`. La única modificación respecto al modelo de ISSAI son 15 tensores `mtp.*` almacenados en `mtp.safetensors`. La cabeza se entrenó con el modelo principal congelado, sobre texto generado por el propio modelo kazajo a partir de indicaciones de los conjuntos Aya y OASST2.

El entrenamiento del modelo base no se documenta en esta ficha; los conjuntos de datos declarados en los metadatos son `CohereLabs/aya_dataset`, `CohereLabs/aya_collection_language_split` y `OpenAssistant/oasst2`. No se mencionan etapas de RLHF, DPO ni preferencias humanas en la información disponible. La principal innovación técnica es la decodificación especulativa con método MTP en vLLM, que permite generar varios tokens por paso del modelo principal usando la cabeza de borrador como predictor.

## Capacidades

- Generación de texto conversacional en kazajo, ruso e inglés.
- Capacidades multimodales según el pipeline declarado (`image-text-to-text`), aunque el autor solo ha probado texto: ni imágenes ni vídeo han sido verificados.
- Decodificación especulativa con MTP en vLLM, con número de tokens de borrador configurable (recomendado: 2; 1 con más de ~32 usuarios y sin especulación a partir de ~64 usuarios).
- Conversación multi-turno (etiqueta `conversational`).
- No se documentan explícitamente tool calling, agentes, modo de pensamiento ni capacidades específicas de razonamiento en la información proporcionada.

## Casos de uso

- Atención al cliente en kazajo y ruso: el modelo mantiene conversaciones multi-turno y la cabeza MTP reduce la latencia por turno, lo que mejora la percepción de fluidez en un chatbot.
- Despliegue de bajo coste en una única GPU de consumo: el servidor vLLM con especulación funciona en una RTX 5090, permitiendo servir el modelo en entornos con un solo acelerador.
- Traducción y asistencia bilingüe kazajo-ruso-inglés: el modelo cubre tres idiomas y es adecuado para tareas de redacción o resumen multilingüe.
- Asistentes para contenido educativo en kazajo: generación de explicaciones y ejercicios en un idioma con pocos recursos, acelerada mediante decodificación especulativa.
- Evaluación de decodificación especulativa en producción: el repositorio y el modelo sirven como referencia para medir tokens por paso y speed-up en vLLM con MTP.
- Integración en pipelines de procesamiento por lotes: con ~64 usuarios concurrentes se recomienda desactivar la especulación, lo que permite escalar en rendimiento agregado.
- Prototipado multimodal experimental: aunque no está verificado, el pipeline `image-text-to-text` sugiere experimentación con tareas imagen-texto, bajo validación propia.

## Benchmarks y rendimiento

Resultados de decodificación especulativa con 2 tokens de borrador, prompts de validación, comparando «thinking» desactivado y activado:

| Métrica | Kazajo | Ruso | Inglés |
|---|---|---|---|
| Tokens por paso del modelo (thinking off / on) | 1,81 / 2,06 | 1,99 / 2,09 | 2,04 / 2,08 |
| Aceleración, un usuario (thinking off / on) | 1,25x / 1,38x | 1,36x / 1,40x | 1,39x / 1,40x |

El objetivo declarado del proyecto era 1,3x de aceleración y 1,87 tokens por paso en kazajo con thinking desactivado; el autor indica que no se alcanzó. No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros estándares.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo ocupa 9,4 GB, pero el autor advierte que el recuento de parámetros no está verificado.
- Probado con vLLM 0.36.0 en una RTX 5090; no se documentan otros aceleradores.
- Despliegue recomendado con `vllm serve` y configuración MTP:
  `vllm serve NonQuant/Qwen3.5-4B-Kazakh-MTP --language-model-only --max-model-len 4096 --speculative-config '{"method":"mtp","num_speculative_tokens":2}'`
- Número de tokens de borrador recomendado: 2; usar 1 con más de ~32 usuarios (thinking desactivado) y omitir la especulación a partir de ~64 usuarios.
- Latencia y throughput: speed-up de entre 1,25x y 1,40x con un usuario según idioma y modo de thinking; no se proporcionan medidas absolutas.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI) no están documentadas para la cabeza MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decodificación especulativa MTP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Kazakh-MTP | «4B» (no verificado) | No disponible | Sí (cabeza MTP incluida) | Apache-2.0 | Hugging Face, repo NonQuant |
| issai/Qwen3.5-4B-Kazakh | No disponible | No disponible | No | No disponible | Hugging Face, ISSAI |
| Qwen/Qwen3.5-4B | No disponible | No disponible | Cabeza MTP del modelo original | No disponible | Hugging Face, Qwen |

No se dispone de datos de rendimiento comparativo entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un proyecto independiente: no está respaldado ni avalado oficialmente por ISSAI ni por Qwen.
- La salida especulativa no es idéntica token a token a la decodificación sin especulación: en 800 respuestas greedy de hasta 512 tokens, solo 38 fueron idénticas; el resto divergieron donde la diferencia entre las dos probabilidades principales era de como mucho 0,25 en logprob.
- No se han probado imágenes ni vídeo; solo texto.
- Solo se ha validado con vLLM 0.36.0 y una RTX 5090; otros servidores y GPUs no están verificados.
- No hay datos de benchmarks estándar ni de cuantizaciones disponibles.
- Al desconocerse el contexto máximo del modelo base, se recomienda no asumir más de 4096 tokens sin validación.
- Aunque la licencia es Apache-2.0, se debe revisar el archivo `NOTICE` y las licencias de los modelos base.
- Riesgo de alucinación y sesgos no evaluados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NonQuant/Qwen3.5-4B-Kazakh-MTP
- Modelo base: https://huggingface.co/issai/Qwen3.5-4B-Kazakh
- Modelo Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio con código, resultados y reproducción: https://github.com/NonQuant/qwen3.5-kazakh-mtp
- Conjunto de datos Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Conjunto de datos Aya Collection (split por idioma): https://huggingface.co/datasets/CohereLabs/aya_collection_language_split
- Conjunto de datos OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
