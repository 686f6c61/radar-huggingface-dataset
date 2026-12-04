# pakasar/sn92-generalist-2

## Resumen

sn92-generalist-2 es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario pakasar en Hugging Face. Con 31.273.088.876 parámetros totales (aproximadamente 31B), se distribuye en formato safetensors y ocupa 62,6 GB en el repositorio. El modelo está etiquetado con los identificadores gemma4, reax, bittensor y sn92, lo que sugiere que su origen está vinculado al ecosistema Bittensor (subred 92) y a una arquitectura de la familia Gemma.

La relevancia del modelo es limitada y muy específica: se trata de un artefacto de ajuste derivado de otro modelo (karpo-decision-31B) y orientado a un caso de uso concreto dentro de una subred de Bittensor, no un modelo de propósito general con documentación pública extensa. No se dispone de model card detallada, resultados de benchmarks ni especificaciones de entrenamiento en la información proporcionada.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia declarada es Apache 2.0, aunque conviene verificar las condiciones del modelo base, ya que los términos de la licencia del modelo original pueden imponer restricciones adicionales sobre los derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta gemma4; presumiblemente transformer decoder-only de la familia Gemma) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. La etiqueta gemma4 apunta a que el modelo base emplea una arquitectura de la familia Gemma (transformer decoder-only con atención multi-cabeza y posibles innovaciones de atención local/global según la generación), pero no se confirma en la información disponible. El modelo es un fine-tune de MachinePulseAI/karpo-decision-31B, por lo que hereda la arquitectura y el preentrenamiento de este último.

Tampoco se dispone de datos sobre el corpus de entrenamiento del ajuste fino, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. Las etiquetas reax, bittensor y sn92 sugieren que el ajuste está orientado a tareas de una subred de Bittensor (posiblemente minería o validación de respuestas), pero no hay documentación pública que lo confirme.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base karpo-decision-31B (no verificadas con benchmarks públicos).
- Posible especialización en tareas de decisión o evaluación dentro del contexto de la subred 92 de Bittensor, según las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con modelos derivados en el ecosistema Bittensor: el modelo puede utilizarse como punto de partida para mineros o validadores de la subred 92 que necesiten un modelo de 31B ajustado para tareas de decisión, siempre que se acepten las condiciones de acceso.
- Investigación sobre fine-tuning de modelos de 31B: sirve como caso de estudio de un ajuste derivado de karpo-decision-31B, útil para analizar cómo se comporta un modelo de este tamaño tras un fine-tune específico.
- Evaluación comparativa de modelos base frente a derivados: permite medir la degradación o mejora respecto al modelo original en tareas de razonamiento general, aunque sin benchmarks publicados la comparación requiere ejecución propia.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso en productos comerciales, sujeto a las condiciones del modelo base.
- Prototipado de asistentes conversacionales de dominio específico: si el ajuste está orientado a un dominio concreto (decisiones, validación), puede emplearse como motor de respuestas en pipelines internos.
- Fine-tuning adicional sobre tareas propias: al ser un modelo de 31B en safetensors, puede servir de base para nuevos ajustes con LoRA o QLoRA en infraestructura con GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 62 GB solo para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB.
- Cuantización a 8 bits: en torno a 32-35 GB de VRAM; cabe en una A100 40 GB o en dos RTX 4090.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 17-20 GB; cabe en una RTX 4090 (24 GB) o RTX 3090.
- GPUs recomendadas: A100 80 GB o H100 para fp16; RTX 4090/3090 para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización 4 bits; en 8 bits requiere dos GPUs de 24 GB.
- Opciones de despliegue: vLLM y TGI para fp16 en servidor; llama.cpp y Ollama para GGUF cuantizado; no se confirma soporte nativo de estos formatos en el repositorio, por lo que habría que convertirlos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pakasar/sn92-generalist-2 | 31,27B | No disponible | Apache 2.0 | Gated en Hugging Face |
| MachinePulseAI/karpo-decision-31B (modelo base) | ~31B (presumido) | No disponible | No disponible | No disponible en la información |
| Gemma 2 27B (referencia de familia) | 27B | 8K tokens | Gemma license | Público en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Documentación muy escasa: no hay model card detallada, benchmarks ni especificaciones de entrenamiento, lo que dificulta evaluar su calidad antes de desplegarlo.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; sin datos de alineación no se puede estimar su magnitud.
- Sesgos conocidos: no documentados; al ser un fine-tune de un modelo base sin información pública, los sesgos del modelo original se heredan sin control conocido.
- Licencia: Apache 2.0 declarada, pero deben verificarse las condiciones del modelo base karpo-decision-31B, que podrían imponer restricciones adicionales sobre los derivados.
- Idiomas: no se especifican; no se garantiza un rendimiento adecuado en castellano.
- Contexto: longitud desconocida; no se debe asumir una ventana larga sin verificarla empíricamente.
- Uso en producción: sin benchmarks ni evaluación de seguridad, no se recomienda su despliegue en entornos críticos sin una validación previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pakasar/sn92-generalist-2
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor: https://bittensor.com
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
