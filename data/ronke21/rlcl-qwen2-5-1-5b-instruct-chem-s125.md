# ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s125

## Resumen

`rlcl-Qwen2.5-1.5B-Instruct-chem-s125` es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`, `chem-s125`) se trata de un experimento de investigación centrado en el olvido catastrófico (catastrophic forgetting) durante el ajuste continuado, aplicado a un dominio de química y con adaptadores LoRA fusionados en los pesos finales.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only con RoPE y atención completa) y el tamaño del checkpoint base, con 1.543.714.304 parámetros en pesos safetensors. El repositorio ocupa 3,1 GB y está marcado como acceso restringido (gated), por lo que requiere aceptar condiciones antes de la descarga.

Su relevancia es metodológica más que de producto: sirve como referencia reproducible para estudiar cómo un ajuste LoRA sobre un modelo pequeño de 1,5B afecta al rendimiento general frente al especializado en química. No hay información pública sobre licencia, idiomas ni resultados de evaluación en los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, familia Qwen2.5) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del repositorio (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles en la ficha (el modelo base Qwen2.5 soporta multiples idiomas, incluido espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con normalización RMSNorm, activación SwiGLU, embeddings atados y RoPE para codificación posicional. El checkpoint base fue entrenado por Alibaba con un pipeline de preentrenamiento sobre datos multilingües y posterior ajuste supervisado más optimización por preferencias para obtener la variante Instruct.

Sobre esa base se aplicó un ajuste fino con LoRA en un dominio de química, indicado por el sufijo `chem-s125`, y los adaptadores se fusionaron en los pesos finales (`lora-merged`). Los tags `rlcl` y `forgetting` sugieren un marco experimental de *continual learning* con regularización para mitigar el olvido catastrófico, aunque no se publican detalles del dataset, número de tokens, hiperparámetros ni si hubo RLHF o DPO adicionales. No hay información disponible sobre innovaciones técnicas específicas más allá de la fusión de LoRA.

## Capacidades

- Generación de texto conversacional en formato chat, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones de complejidad media, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas a nivel introductorio, con la misma limitación de escala.
- Capacidad multilingüe heredada del modelo base (incluido español), aunque no se documenta el impacto del ajuste sobre idiomas distintos del inglés.
- Especialización esperada en contenidos de química por el ajuste `chem-s125`, sin métricas publicadas que la cuantifiquen.
- No se documenta soporte explícito de tool calling, function calling, agentes ni modo de razonamiento extendido en la ficha del repositorio.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación entre el checkpoint base y la versión ajustada para medir la degradación en tareas generales tras el ajuste LoRA en química.
- Reproducción de experimentos de continual learning: al publicarse con tags `rlcl`, `forgetting` y `lora-merged`, permite replicar pipelines de ajuste continuado sobre modelos pequeños sin necesidad de GPUs de gran memoria.
- Asistente de química de bajo coste en entornos educativos: con 1,5B parámetros puede desplegarse en una GPU de consumo para responder preguntas básicas de química, siempre que se validen las respuestas por el riesgo de alucinación.
- Prototipado rápido de chatbots especializados: la integración nativa con `transformers` y la compatibilidad con `text-generation-inference` y endpoints permiten montar demos en minutos.
- Evaluación de técnicas de fusión de LoRA: comparar el comportamiento de pesos fusionados frente a adaptadores separados en tareas de dominio.
- Base para ajustes posteriores: al ser un checkpoint de 1,5B en safetensors, es un punto de partida ligero para nuevos fine-tunes en dominios científicos.
- Filtrado y clasificación de texto técnico: uso como modelo generativo auxiliar en pipelines de anotación o resumen de documentos químicos, con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache, en torno a 4-5 GB en total.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,9-1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A10, L4); para cuantización 4 bits cabe en GPUs de 4 GB como GTX 1650 o en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4090 y en portátiles con GPU dedicada de 6 GB o más.
- Opciones de despliegue: `transformers` (soporte nativo), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles de Hugging Face; para cuantización sería necesario convertir los pesos a GGUF, ya que el repo no publica versiones cuantizadas.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 se espera un throughput del orden de centenares de tokens por segundo en batching, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-chem-s125 | 1,54B | no disponible (base: 32.768) | no disponible | Gated en HF | Fine-tune de investigación en química con LoRA fusionado |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 (modelo base) | Publico en HF | Modelo base oficial, sin especialización en química |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Publico en HF | Misma familia, el doble de parámetros y mejor rendimiento general |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 | Llama 3.2 Community License | Gated en HF | Alternativa de Meta de tamaño similar, contexto mucho mayor |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o asumir las restricciones del modelo base Qwen2.5 (Apache 2.0) hasta aclararlo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que complica la automatización en pipelines.
- Riesgo de alucinación elevado en contenidos de química: un modelo de 1,5B ajustado con LoRA puede generar datos químicos plausibles pero incorrectos; no debe usarse sin verificación experta en contextos críticos.
- Posible olvido catastrófico: el propio tag `forgetting` indica que el ajuste puede haber degradado capacidades generales del modelo base; no se publican métricas que lo confirmen o cuantifiquen.
- Idiomas no documentados: no se especifica el impacto del ajuste en idiomas distintos del inglés; el español puede haberse degradado respecto al modelo base.
- Sin cuantizaciones publicadas: para desplegar en hardware limitado hay que convertir manualmente los pesos a GGUF o AWQ/GPTQ.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Sin información sobre dataset de entrenamiento: no se puede auditar la procedencia de los datos de química ni posibles sesgos introducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
