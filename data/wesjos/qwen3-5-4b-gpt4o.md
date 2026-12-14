# wesjos/Qwen3.5-4B-gpt4o

## Resumen

Qwen3.5-4B-gpt4o es un modelo derivado de Qwen/Qwen3.5-4B publicado por el usuario wesjos en Hugging Face. Se trata de un merge de precisión completa en el que se han integrado los pesos de un adaptador LoRA entrenado con DPO (Direct Preference Optimization) directamente sobre los pesos base, sin recuantización ni pérdida de tensores. El adaptador se entrenó sobre un conjunto de datos de destilación de GPT-4o (`wesjos/gpt-4o-distil-clean`), donde las respuestas de GPT-4o se usaron como `chosen` y las de Llama-3.3-70B como `rejected`, con el objetivo declarado de transferir el estilo de GPT-4o (estructurado, con viñetas, frases cortas y menos preámbulo) a un modelo de 4B.

El modelo conserva la arquitectura original `Qwen3_5ForConditionalGeneration` (torre de visión y MTP intactos) con 4.539 B parámetros en bf16 (9,34 GB). El autor advierte explícitamente de que el ajuste no mejora la capacidad de razonamiento del modelo base, sino solo su estilo de respuesta. Es relevante como ejemplo de técnica de merge verificada bit-a-bit y como artefacto de investigación sobre transferencia de estilo mediante DPO, aunque no está pensado como activo comercial redistribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con torre de visión y MTP) |
| Parametros totales | 4.539 B (metadatos del Hub: 4.659.865.088) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; 24 tensores `linear_attn.norm.weight` en fp32) |
| Idiomas soportados | en (inglés); el chino se degrada ligeramente pero sigue siendo coherente |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (bf16, con tensores norm en fp32) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y aplica un merge de LoRA con rango r=16 y alpha=32 (escala 2.0) mediante la fórmula `W_merged = W_base + (alpha / r) * B @ A`. Se fusionaron los 248 tensores objetivo del LoRA (496 matrices A/B en 64 módulos y 32 capas). El autor verificó que cada tensor fusionado coincide bit-a-bit con `(W_base.float() + scale * B @ A).to(bf16)` y que los 490 tensores no-LoRA son idénticos byte a byte al modelo base. La arquitectura original se preserva, incluyendo la torre de visión y el módulo MTP.

El adaptador se entrenó con DPO sobre el dataset `wesjos/gpt-4o-distil-clean` (CC-BY-SA-4.0), derivado de `trentmkelly/gpt-4o-distil`. Las respuestas `chosen` se generaron con `openai/chatgpt-4o-latest` (un alias flotante, no reproducible) y las `rejected` con Llama-3.3-70B. El objetivo era transferir el estilo de GPT-4o, no mejorar la factualidad ni el razonamiento. El autor recomienda usar `enable_thinking=False` en inferencia, que es la forma con la que se entrenó el adaptador.

## Capacidades

- Generación de texto conversacional en inglés con estilo estructurado (encabezados `###` y viñetas en negrita).
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen3.5-4B.
- Capacidad multimodal (image-text-to-text) disponible al cargar con `Qwen3_5ForConditionalGeneration`, ya que la torre de visión está intacta.
- Modo de pensamiento (thinking) disponible en el modelo base, aunque el adaptador se entrenó con `enable_thinking=False`.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente en el adaptador).
- Capacidades multilingües limitadas: inglés como idioma principal; el chino se degrada ligeramente.

## Casos de uso

- Generación de respuestas conversacionales con estilo estructurado: el modelo produce respuestas con encabezados y viñetas en negrita, adecuado para asistentes que necesitan un formato consistente y conciso sin preámbulos largos.
- Prototipado de asistentes en inglés sobre GPU de consumo: con 4.539 B parámetros en bf16 (9,34 GB) cabe en GPUs como RTX 4090 o T4 (el autor verificó generación coherente en una T4), lo que permite desplegar un asistente conversacional en hardware modesto.
- Investigación sobre transferencia de estilo mediante DPO: el modelo sirve como artefacto reproducible para estudiar cómo el DPO sobre pares de preferencia transfiere estilo (estructura, longitud, tono) sin mejorar la factualidad.
- Evaluación de técnicas de merge de LoRA: la verificación bit-a-bit documentada lo convierte en un caso de referencia para validar pipelines de fusión de adaptadores en transformers.
- Tareas multimodales básicas: al cargar con `Qwen3_5ForConditionalGeneration`, la torre de visión intacta permite experimentar con image-text-to-text, aunque el adaptador se entrenó solo con texto.
- Generación de documentación técnica concisa: el sesgo hacia respuestas cortas y estructuradas (el `chosen` es más corto en el 85% de las filas) lo hace adecuado para resúmenes y fichas breves en inglés.
- Análisis de datos con tono positivo y estructurado: el sesgo de optimismo del `chosen` puede aprovecharse en informes que requieran un tono uniformemente positivo y organizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,34 GB de pesos más overhead de activaciones y KV cache; se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: T4 (verificada por el autor para generación coherente), RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y en GPUs con 12-16 GB si se cuantiza a 8 bits o 4 bits (cuantizaciones no publicadas en el repo, pero el formato safetensors es convertible con herramientas estándar).
- Opciones de despliegue: transformers (verificado con `Qwen3_5ForCausalLM` y `Qwen3_5ForConditionalGeneration`); vLLM, llama.cpp, Ollama y TGI no están verificados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-gpt4o | 4.539 B | no disponible | apache-2.0 | Hugging Face | Merge DPO de estilo GPT-4o |
| Qwen/Qwen3.5-4B (base) | ~4.5 B | no disponible | apache-2.0 | Hugging Face | Modelo base sin ajuste de estilo |
| wesjos/Qwen3.5-4B-dpo-4o-distil-adapter | adaptador LoRA | no disponible | no disponible | ModelScope | Adaptador original antes del merge |

## Limitaciones y advertencias

- Estilo, no factualidad: nadie verificó los hechos de ninguno de los lados de los pares de preferencia; el modelo no es más fiable que el base.
- Sesgo de longitud: el `chosen` es más corto en el 85% de las filas, por lo que el DPO también aprendió a "ser más breve".
- Sesgo de optimismo en análisis de datos: el lado `chosen` es uniformemente positivo y estructurado.
- Solo inglés: el chino se degrada ligeramente aunque sigue siendo coherente.
- Se pierden las listas numeradas: prefiere encabezados `###` y viñetas en negrita frente a `1. 2. 3.`.
- Se eliminan los avisos médicos de IA: el modelo omite disclaimers médicos que el base podría incluir.
- `chosen` generado con `openai/chatgpt-4o-latest`, un alias flotante no reproducible; el autor lo califica como artefacto de investigación, no como activo comercial redistribuible.
- Licencia Apache-2.0 heredada del base, pero el dataset de destilación es CC-BY-SA-4.0, lo que puede condicionar la redistribución comercial.
- El adaptador se entrenó con `enable_thinking=False`; usar thinking puede degradar el estilo aprendido.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o
- Adaptador LoRA (ModelScope): https://modelscope.cn/models/wesjos/Qwen3.5-4B-dpo-4o-distil-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de destilación: `wesjos/gpt-4o-distil-clean` (CC-BY-SA-4.0)
- Dataset origen: `trentmkelly/gpt-4o-distil`
