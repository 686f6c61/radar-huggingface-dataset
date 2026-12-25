# PGRG/Qwen3-8B-KK-Alpha0.3-step100

## Resumen

Qwen3-8B-KK-Alpha0.3-step100 es un ajuste fino (fine-tune) experimental del modelo Qwen3-8B de Alibaba, publicado por el usuario PGRG en Hugging Face. El modelo parte de los pesos base de Qwen3-8B (8.190.735.360 parametros) y se ha entrenado durante 100 pasos con un dataset denominado "Knights and Knaves", una tarea clasica de razonamiento logico en la que se debe determinar quien miente y quien dice la verdad a partir de una serie de declaraciones.

El objetivo del experimento parece ser evaluar el comportamiento del modelo tras un ajuste mínimo con una direccion de Adam que mezcla las direcciones de prompt y respuesta con un peso de prompt de 0,3 (segun indica la model card). Se trata, por tanto, de un checkpoint intermedio o de investigacion (step100) mas que de un modelo listo para produccion, y su relevancia radica en el estudio de como pequenos ajustes direccionales afectan al razonamiento logico de un LLM de 8.000 millones de parametros.

Al estar construido sobre Qwen3-8B, hereda la arquitectura transformer densa y las capacidades generales de la familia Qwen3, aunque la model card no detalla el contexto ni los idiomas soportados de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; la cuantizacion a GGUF/AWQ/etc. no se menciona) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,4 GB) |

## Arquitectura y entrenamiento

El modelo se construye por ajuste fino de Qwen/Qwen3-8B, un transformer denso de 8.190.735.360 parametros. El entrenamiento descrito en la model card es muy acotado: 100 pasos con un learning rate de 1e-6 y semilla 42, sobre el dataset "Knights and Knaves". La innovacion tecnica declarada es la mezcla de direcciones de Adam de prompt y respuesta con un peso de prompt de 0,3, lo que sugiere un experimento de control sobre como se propagan las actualizaciones entre el prompt y la respuesta durante el ajuste.

La model card indica que los pesos son para inferencia en precision BF16 y proporciona digestos SHA256 en `checksums.json`. No se documentan datos adicionales sobre composicion del dataset, numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento logico orientado a problemas tipo "Knights and Knaves" (caballeros que dicen la verdad y escuderos que mienten), dado el dataset de entrenamiento.
- Capacidades generales heredadas de Qwen3-8B, entre ellas razonamiento, codigo y matematicas basicas (no verificadas para este checkpoint).
- Soporte de tool calling / function calling: heredado de la familia Qwen3, aunque no confirmado para este fine-tune.
- Capacidades multilingues: no disponibles en la informacion de la model card.
- Modo de razonamiento extenso: no disponible para este checkpoint (Qwen3-8B lo soporta en su version original, pero no se confirma aqui).

## Casos de uso

- Investigacion sobre ajuste fino direccional: el modelo sirve para estudiar como la mezcla de direcciones de Adam con peso de prompt 0,3 afecta a la conducta del LLM en una tarea logica acotada.
- Evaluacion de razonamiento logico en problemas de caballeros y escuderos: util como checkpoint intermedio para medir la curva de aprendizaje a lo largo de los 100 pasos.
- Linea base para experimentos de interpretabilidad: al ser un fine-tune ligero de Qwen3-8B, permite comparar activaciones y pesos frente al modelo original.
- Generacion de explicaciones paso a paso en acertijos logicos: el modelo puede producir cadenas de razonamiento sobre declaraciones de verdad/mentira.
- Prototipado de pipelines de evaluacion: sirve como modelo de prueba en harnesses que comparan checkpoints de un mismo experimento.
- Docencia y divulgacion: ejemplo didactico de como se documenta un fine-tune experimental con semilla, learning rate y dataset explicitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16 GB solo para pesos (8,19 mil millones de parametros x 2 bytes), mas overhead de activaciones y KV cache, por lo que se recomienda >= 18-20 GB.
- En cuantizacion de 8 bits (si se generara): ~9 GB de pesos; en 4 bits: ~5 GB. La model card no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con margen ajustado.
- Cabe en GPU consumer como RTX 3090/4090 (24 GB) en BF16; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: `transformers` (metodo indicado en la model card), vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PGRG/Qwen3-8B-KK-Alpha0.3-step100 | 8,19 B | no disponible | Apache 2.0 | Hugging Face (6 descargas) |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen3-8B | variable | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Checkpoint experimental: solo 100 pasos de entrenamiento con learning rate 1e-6; no se han publicado evaluaciones que confirmen mejoras sobre el modelo base.
- Sesgos conocidos: no documentados, pero hereda los sesgos de Qwen3-8B y del dataset "Knights and Knaves".
- Riesgo de alucinacion: no evaluado para este fine-tune.
- Limitaciones de contexto e idioma: no documentadas en la model card; se asumen las de Qwen3-8B.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, pero el modelo no parece pensado para produccion.
- Advertencia: los pesos son para inferencia en BF16; no se ofrecen versiones cuantizadas ni garantias de estabilidad. La model card no detalla el procedimiento de mezcla de direcciones de Adam, lo que dificulta su reproduccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PGRG/Qwen3-8B-KK-Alpha0.3-step100
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
