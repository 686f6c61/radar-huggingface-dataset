# richardyoung/Qwen2.5-7B-Instruct-heretic1x-general

## Resumen

Qwen2.5-7B-Instruct-heretic1x-general es un ajuste fino del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario richardyoung en Hugging Face. Pertenece a la familia de modelos "heretic" y "abliterated", una corriente de la comunidad open source que aplica técnicas de modificación de pesos para eliminar o atenuar los mecanismos de rechazo (refusals) aprendidos durante el alineamiento. El objetivo declarado es la investigación sobre comportamiento de modelos y la generación de texto sin las restricciones conversacionales típicas del modelo base.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5, con 7.615.616.512 parámetros totales y una ventana de contexto de 32.768 tokens heredada del base. Está pensado para experimentación en entornos controlados, no para despliegues de producción orientados al usuario final. Su relevancia actual radica en que permite estudiar cómo el alineamiento condiciona las respuestas y en que ofrece una alternativa sin censura para tareas de generación creativa o investigación lingüística.

La licencia declarada en los metadatos es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. El modelo solo declara soporte para inglés y acumula 745 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (acceso restringido en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, RoPE para posiciones relativas, RMSNorm y capas feed-forward con activación SwiGLU. Qwen2.5 incorpora mejoras sobre Qwen2 respecto a datos de entrenamiento, tokenizador y soporte de contexto largo. El ajuste heretic1x-general se aplica sobre estos pesos mediante técnicas de modificación dirigida que buscan suprimir la dirección de activación asociada a los rechazos, sin reentrenar el modelo desde cero.

No se dispone de información detallada sobre el dataset de ajuste, el número de tokens adicionales, ni si se emplearon técnicas de RLHF o DPO específicas en este fine-tune. La model card no publica composición del corpus ni hiperparámetros. La innovación principal es la metodología "heretic" de ablación de direcciones de rechazo, que en la práctica reduce la tasa de respuestas evasivas del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a instrucciones generales heredadas de Qwen2.5-7B-Instruct.
- Generación de código y resolución de problemas matemáticos básicos (capacidades del base, no verificadas en este fine-tune).
- Reducción de rechazos ante peticiones que el modelo base declinaría, objetivo central del ajuste.
- Soporte de tool calling y function calling: heredado teóricamente del base, no documentado en esta ficha.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre alineamiento y seguridad: permite comparar la distribución de respuestas frente al modelo base para estudiar qué comportamientos suprime el alineamiento, en un entorno de laboratorio controlado.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas adultas o controvertidas que el modelo base rechazaría, siempre que el uso cumpla la legislación aplicable.
- Análisis de sesgos y robustez: evaluar cómo varía la calidad y la toxicidad de las respuestas al eliminar los mecanismos de rechazo, como parte de estudios de evaluación de modelos.
- Red teaming interno: emplear el modelo como generador de casos adversarios para probar clasificadores de contenido o sistemas de moderación propios.
- Experimentación académica con técnicas de ablación: replicar o comparar la metodología heretic frente a otras aproximaciones como DPO o fine-tuning selectivo.
- Prototipado de asistentes conversacionales en inglés: para demos internas donde se prioriza la fluidez y la ausencia de evasivas sobre las garantías de seguridad, con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomiendan 20-24 GB.
- VRAM estimada en cuantización de 8 bits: unos 8 GB de pesos; en 4 bits, unos 4-5 GB, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado, y en RTX 3090/4080 (16-24 GB) con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM; llama.cpp y Ollama requerirían conversión a GGUF, no publicada en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct-heretic1x-general | 7,6 B | 32.768 | Apache 2.0 (gated) | Fine-tune abliterated, solo inglés |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Apache 2.0 | Modelo base alineado, multilingüe |
| Meta Llama 3.1 8B Instruct | 8 B | 128.000 | Llama 3.1 Community | Contexto mayor, licencia con restricciones |
| Mistral 7B Instruct v0.3 | 7,2 B | 32.768 | Apache 2.0 | Alternativa densa sin censura parcial |

## Limitaciones y advertencias

- Modelo "abliterated": la supresión de rechazos puede aumentar la probabilidad de contenido dañino, ilegal o sexualmente explícito; no apto para exposición directa a usuarios sin moderación externa.
- Riesgo elevado de alucinación y de afirmaciones no verificadas, especialmente al haber reducido las salvaguardas conversacionales.
- Solo declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Acceso restringido en Hugging Face: requiere aceptar condiciones, lo que limita su despliegue automatizado y su uso en pipelines de CI/CD sin gestión de credenciales.
- Aunque la licencia es Apache 2.0, el uso comercial debe evaluar el cumplimiento legal en la jurisdicción correspondiente, dado el carácter sin filtro del modelo.
- No se documentan cuantizaciones oficiales ni resultados de evaluación; cualquier decisión de producción debe basarse en evaluaciones propias.
- El modelo base Qwen2.5 tiene sesgos conocidos de sus datos de entrenamiento; el ajuste heretic no los corrige y puede amplificarlos al eliminar rechazos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-heretic1x-general
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper referenciado en tags (arXiv 2612.06691): https://arxiv.org/abs/2612.06691
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
