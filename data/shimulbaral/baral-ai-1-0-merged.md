# shimulbaral/baral-ai-1.0-merged

## Resumen

Baral AI 1.0 merged es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct, publicado en Hugging Face por el usuario shimulbaral. Se trata de una variante conversacional de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) derivada de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-3B-Instruct-bnb-4bit) y posteriormente fusionada (merged) en pesos completos en formato safetensors. El modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado exclusivamente para el idioma ingles.

El modelo resuelve la necesidad de disponer de un LLM conversacional pequeno y desplegable en infraestructura modesta, manteniendo la arquitectura Qwen2 y el tokenizador del modelo base. Al estar construido sobre Qwen2.5-3B-Instruct, hereda la ventana de contexto larga y las capacidades conversacionales del original, aunque la model card no documenta cambios arquitectonicos respecto al modelo base.

Su relevancia es limitada en terminos de adopcion (0 descargas, 1 like en el momento de la consulta), por lo que debe tratarse como un experimento de ajuste fino personal y no como un modelo de referencia en produccion. No obstante, resulta util como ejemplo de flujo de entrenamiento con Unsloth y TRL sobre un modelo cuantizado en 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Qwen2.5-3B-Instruct: 32.768 tokens segun documentacion publica del base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el modelo base de partida estaba en 4 bits (bnb-4bit), los pesos publicados son safetensors sin cuantizar explicitamente |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Qwen2, con 3.085.938.688 parametros totales. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, cabezas o mecanismos de atencion especificos en la informacion proporcionada; se asume la configuracion estandar de Qwen2.5-3B-Instruct al ser un derivado directo.

El entrenamiento consistio en un ajuste fino supervisado realizado con la libreria Unsloth y TRL de Hugging Face, partiendo del checkpoint cuantizado en 4 bits unsloth/Qwen2.5-3B-Instruct-bnb-4bit. La model card indica que el entrenamiento fue "2x mas rapido" gracias a Unsloth, pero no detalla el tamano del dataset, la composicion de los datos, el numero de tokens de entrenamiento, la duracion, ni si se aplicaron tecnicas de RLHF, DPO o similar. Tampoco se especifica el metodo de fusion (merge) empleado para combinar los adaptadores con los pesos base. No se documenta ninguna innovacion tecnica adicional respecto al modelo original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidad heredada del base, no verificada en esta ficha).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el base Qwen2.5-Instruct si lo soporta, pero no hay confirmacion de que el ajuste fino lo preserve).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (vision, audio, modo think): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en ingles: el modelo puede generar respuestas multi-turno en un entorno de desarrollo con recursos limitados, al ser un modelo de ~3 B parametros desplegable en una unica GPU consumer.
- Experimentacion academica con ajuste fino: sirve como punto de partida para estudiar tecnicas de fine-tuning con Unsloth sobre modelos cuantizados en 4 bits.
- Chatbots de dominio especifico (si el ajuste fino se realizo sobre datos de un dominio concreto): util como base para validar si un fine-tuning pequeno mejora las respuestas del Qwen2.5-3B-Instruct original, aunque no hay documentacion de los datos usados.
- Evaluacion comparativa de modelos merged: permite reproducir pipelines de fusion de adaptadores LoRA/QLoRA y comparar el comportamiento antes y despues del merge.
- Generacion de texto en tareas de baja latencia en CPU o GPU de gama media: al tratarse de un modelo de 3 B parametros, puede ejecutarse en entornos con recursos muy limitados, si bien el rendimiento real no esta documentado.
- Investigacion sobre sesgos y calidad en fine-tunings de bajo coste: al no haber validacion publicada, es un caso de estudio para medir el impacto de fine-tunings no supervisados o no evaluados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en pesos completos (safetensors, ~6,2 GB en repo): aproximadamente 7-8 GB para carga completa en float16 con overhead.
- En cuantizacion 4 bits (heredada del procedimiento de Unsloth, aunque no se distribuyen pesos GGUF/AWQ/BnB en el repo): aproximadamente 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con >=8 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) para carga completa en float16; GPU de datacenter (A10, L4, A100, H100) no son necesarias para un modelo de este tamano.
- Cabe en consumer GPU: si, en modelos con al menos 8 GB de VRAM en float16, o con cuantizacion en GPUs con 4-6 GB.
- Opciones de despliegue: transformers (la libreria declarada), text-generation-inference (tag `text-generation-inference`), Hugging Face endpoints (tag `endpoints_compatible`). No se distribuyen pesos en formato GGUF ni Ollama, aunque seria posible generarlos localmente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baral-ai-1.0-merged | ~3,09 B | no disponible | en | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-3B-Instruct | ~3,09 B | 32.768 tokens (segun documentacion del base, no verificado aqui) | multilingue (segun documentacion del base) | Apache 2.0 | Hugging Face (modelo oficial) |
| Llama 3.2 3B Instruct | ~3,2 B | 128.000 tokens (segun documentacion publica, no verificado aqui) | multilingue | Llama 3.2 Community License | Hugging Face (modelo oficial) |
| Gemma 2 2B | ~2,6 B | 8.192 tokens (segun documentacion publica, no verificado aqui) | multilingue | Gemma Terms of Use | Hugging Face (modelo oficial) |

Comparacion cualitativa: el modelo solo se diferencia de Qwen2.5-3B-Instruct en el ajuste fino, pero no divulga datos de entrenamiento ni benchmarks, por lo que no hay evidencia publicada de mejora frente al base. En disponibilidad y documentacion, los modelos oficiales (Qwen, Llama, Gemma) son claramente superiores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar ajustado solo en ingles, no se garantiza comportamiento adecuado en otros idiomas.
- Riesgo de alucinacion: no evaluado ni documentado por el autor; sin benchmarks publicados.
- Limitaciones de contexto o idioma: el modelo esta etiquetado exclusivamente como ingles (`language: en`), por lo que su uso en castellano no esta soportado oficialmente. Se desconoce si la longitud de contexto del base (32.768 tokens) se conserva tras el merge.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, con atribucion y aviso de cambios. No obstante, al derivar de Qwen2.5-3B-Instruct, se recomienda revisar la licencia del modelo original por si existieran terminos adicionales.
- Caveats para produccion: 0 descargas y 1 like en el momento de la ficha; sin datos de entrenamiento, sin evaluacion y sin control de calidad documentado. No recomendado para produccion sin evaluacion adicional.
- No se distribuyen pesos cuantizados para despliegue ligero (GGUF, AWQ, GPTQ, BnB) en el repositorio; el despliegue en hardware limitado requeriria cuantizar localmente.
- No hay confirmacion de que las capacidades de tool calling y modo conversacional multi-turno del Qwen2.5-3B-Instruct base se hayan preservado tras el ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/shimulbaral/baral-ai-1.0-merged
- Modelo base (Unsloth Qwen2.5-3B-Instruct bnb-4bit): https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): no disponible en la informacion proporcionada como enlace directo
- Qwen2.5-3B-Instruct (modelo oficial): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
