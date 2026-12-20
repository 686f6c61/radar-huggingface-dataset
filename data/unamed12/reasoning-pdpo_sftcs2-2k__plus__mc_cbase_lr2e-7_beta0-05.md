# unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.05

## Resumen

`unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.05` es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. Se trata de un checkpoint experimental orientado a razonamiento, entrenado con la librería LLaMA-Factory y con una nomenclatura que sugiere una combinación de P-DPO (preference optimization) y SFT sobre un conjunto de datos de aproximadamente 2.200 ejemplos, con una tasa de aprendizaje de 2e-7 y un coeficiente beta de 0.05.

El modelo hereda la arquitectura transformer decoder-only de Qwen3-1.7B, con 1.720.574.976 parámetros totales y pesos en formato safetensors. Al estar construido sobre Qwen3-1.7B, conserva las capacidades conversacionales y de generación de texto del modelo base, aunque el autor no ha publicado detalles sobre el dataset de entrenamiento, la composición de los datos ni evaluaciones de rendimiento.

Su relevancia es limitada en el momento de publicación: cuenta con 0 descargas y 0 likes, el acceso está restringido (gated) y la licencia es "other" sin especificar. Es un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; el modelo base Qwen3-1.7B soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión completa) |
| Idiomas soportados | no disponible |
| Licencia | other (sin términos especificados) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Libreria | transformers, text-generation-inference, endpoints_compatible |
| Tamano del repo | 24,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros con atención estándar y sin mezcla de expertos. El ajuste se realizó en modo "full" (todos los pesos actualizados) mediante LLaMA-Factory, según las etiquetas del repositorio. La nomenclatura del checkpoint (`reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.05`) indica un entrenamiento que combina SFT sobre un conjunto de aproximadamente 2.200 ejemplos ("sftcs2.2k") con una fase de optimización de preferencias tipo DPO (P-DPO), usando una tasa de aprendizaje de 2e-7 y un parámetro beta de 0.05.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF adicionales ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El tamaño del repositorio (24,1 GB) es coherente con pesos en precisión completa (fp32) para un modelo de 1.700 millones de parámetros, lo que sugiere que no se publicaron versiones cuantizadas.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta "conversational").
- Razonamiento de tipo cadena de pensamiento heredado de Qwen3, con posible uso de etiquetas think (no confirmado en la model card).
- Generación de código y matemáticas (capacidades del modelo base Qwen3-1.7B, no verificadas tras el ajuste).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles (el campo de idiomas está vacío).
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Experimentación académica en optimización de preferencias: el checkpoint permite reproducir y comparar configuraciones de P-DPO + SFT con hiperparámetros concretos (lr=2e-7, beta=0.05) sobre un modelo pequeño, útil para investigar el efecto de estos ajustes en el razonamiento.
- Generación de texto conversacional en prototipos: al heredar el formato conversacional de Qwen3-1.7B, puede emplearse en demos de chatbots de bajo coste computacional, aunque sin garantías de calidad tras el ajuste.
- Evaluación comparativa de checkpoints: sirve como punto de referencia en estudios que midan cómo varía el rendimiento de Qwen3-1.7B tras un ajuste completo con datos reducidos (~2.200 ejemplos).
- Pruebas de pipelines de transformers y TGI: al ser compatible con text-generation-inference y endpoints_compatible, puede desplegarse en infraestructura estándar para validar flujos de inferencia.
- Investigación sobre sobreajuste en ajustes completos: con solo ~2.200 ejemplos y un modelo de 1.700 millones de parámetros, es un caso de estudio sobre riesgo de sobreajuste y olvido catastrófico.
- Base para ajustes posteriores: el checkpoint puede servir como punto de partida para nuevos entrenamientos (SFT, DPO, RLHF) en dominios específicos, siempre que se respete la licencia "other".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card declara una entrada con `results: []`, es decir, sin métricas. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al no haber cuantizaciones publicadas, la inferencia en precisión completa (fp32) requiere aproximadamente 6,9 GB solo para pesos (1.720.574.976 × 4 bytes), más memoria para activaciones y KV cache. En fp16/bf16 se reduciría a ~3,4 GB, pero el repositorio no ofrece esos formatos.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para fp16/bf16 (RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4). Para fp32 se recomienda al menos 16 GB (RTX 4090, A100 40 GB).
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superiores si se convierte a fp16/bf16; en fp32 es ajustado en GPUs de 16 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles según las etiquetas. No se indica soporte para llama.cpp, Ollama ni vLLM, aunque al ser un transformer estándar de Qwen3 podría convertirse a GGUF con herramientas externas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| unamed12/reasoning-pdpo_sftcs2.2k... | 1.720 M | no disponible | other | Gated, 0 descargas | Ajuste experimental de Qwen3-1.7B |
| Qwen/Qwen3-1.7B | 1.700 M | 32.768 tokens (según documentación del base) | Apache 2.0 (según el modelo base) | Público | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen3-4B | ~4.000 M | 32.768 tokens | Apache 2.0 | Público | Alternativa de mayor tamaño de la misma familia |
| Llama-3.2-1B | 1.240 M | 128.000 tokens | Llama 3.2 Community License | Público | Alternativa de tamaño similar con contexto largo |

La comparativa se limita a los datos disponibles: no hay benchmarks del checkpoint ajustado, por lo que la única referencia sólida es el modelo base Qwen3-1.7B. El checkpoint ajustado no ofrece ventajas documentadas frente al base y su licencia "other" introduce incertidumbre frente a la Apache 2.0 del original.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar de Qwen3-1.7B, es previsible que arrastre los sesgos del modelo base, pero no hay documentación al respecto.
- Riesgo de alucinación: no evaluado; con solo ~2.200 ejemplos de entrenamiento y ajuste completo, el riesgo de sobreajuste y de degradación de capacidades generales es significativo.
- Limitaciones de contexto o idioma: el campo de idiomas está vacío y no se especifica la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: la licencia es "other" sin términos publicados, lo que impide determinar si se permite uso comercial. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no hay benchmarks, ni model card detallada, ni datos de entrenamiento. No se recomienda su uso en producción sin una evaluación exhaustiva propia.
- El tamaño del repositorio (24,1 GB) sugiere pesos en fp32, lo que dificulta el despliegue en entornos con VRAM limitada sin conversión previa.
- No se confirma soporte de tool calling, agentes ni modo thinking, pese a la etiqueta "reasoning" en el nombre.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs2.2k__plus__mc_cbase_lr2e-7_beta0.05
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- LLaMA-Factory (herramienta de entrenamiento citada en las etiquetas): https://github.com/hiyouga/LLaMA-Factory
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
