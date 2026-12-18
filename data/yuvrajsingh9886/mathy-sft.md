# YuvrajSingh9886/mathy-sft

## Resumen

Mathy SFT es un ajuste fino completo (full fine-tuning) del modelo base SmolLM2-360M-Instruct de HuggingFaceTB, publicado por el usuario YuvrajSingh9886 bajo licencia Apache 2.0. El modelo está orientado a tareas de razonamiento matemático, específicamente al conjunto de datos GSM8K, y se distribuye en formato safetensors con 361.821.120 parámetros de pesos completos. La model card indica que se entrenó con el trainer `final/` (sin checkpoints intermedios) y que se evaluó en el conjunto de test de GSM8K con tres semillas y eval-k=0.

Se trata de un modelo pequeño (aproximadamente 360 millones de parámetros) pensado para experimentación y evaluación rápida de técnicas de SFT sobre un backbone compacto. Su relevancia radica en que demuestra el ajuste completo de SmolLM2-360M-Instruct en un dominio acotado (matemáticas básicas de tipo GSM8K) y publica los artefactos del dataset asociado en `YuvrajSingh9886/Mathy/sft/full-k0/`.

La información pública disponible es escasa: la model card no detalla hiperparámetros de entrenamiento, composición del dataset, ni resultados numéricos de benchmarks más allá de la referencia a la evaluación en GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only de aproximadamente 360 millones de parámetros. Sobre esa base se realizó un ajuste fino completo (full fine-tuning), es decir, se actualizaron todos los parámetros del modelo, no solo adaptadores o capas superiores. La model card indica que se usó únicamente el estado final del entrenamiento (`trainer final/`, sin checkpoints intermedios) y que el ajuste se realizó con la configuración `k0` (eval-k=0 y train-k=0).

El dataset de entrenamiento está vinculado a los artefactos publicados en `YuvrajSingh9886/Mathy/sft/full-k0/` y el objetivo declarado es GSM8K, el conjunto de problemas matemáticos de primaria. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La evaluación reportada se realizó sobre el conjunto de test de GSM8K con tres semillas distintas y eval-k=0, pero no se publican los valores numéricos obtenidos.

## Capacidades

- Generación de texto y razonamiento matemático básico orientado a problemas de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos propios de matemáticas de primaria.
- Hereda las capacidades conversacionales de SmolLM2-360M-Instruct (instrucciones, chat básico), aunque el ajuste se centra en matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el razonamiento multi-paso se limita al dominio matemático del ajuste.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Evaluación de técnicas de SFT en modelos pequeños: el modelo sirve como referencia para comparar configuraciones de ajuste completo (k0, full-FT) sobre SmolLM2-360M-Instruct en un dominio acotado.
- Experimentación académica en razonamiento matemático: útil para reproducir y analizar el efecto del SFT sobre GSM8K en un backbone de 360M parámetros con recursos limitados.
- Prototipado de asistentes matemáticos educativos: el modelo puede resolver problemas aritméticos de primaria en entornos de bajo coste computacional.
- Benchmarking de pipelines de evaluación: al haberse evaluado con tres semillas en GSM8K test, sirve para validar scripts de evaluación y métricas de exactitud.
- Generación de datos sintéticos matemáticos: puede emplearse como generador base para crear problemas o soluciones paso a paso en pipelines de aumento de datos.
- Despliegue en dispositivos con recursos muy limitados: con 361M parámetros, es viable en CPU o GPUs consumer para tareas de matemáticas básicas en entornos educativos o de demostración.
- Investigación sobre sobreajuste y generalización: el ajuste completo sobre un dataset específico permite estudiar el equilibrio entre especialización y pérdida de capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluación en GSM8K test con tres semillas y eval-k=0, pero no incluye los valores numéricos obtenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16 (361M parámetros × 2 bytes), alrededor de 0,4 GB en int8 y 0,2 GB en int4 (estimación basada en el número de parámetros; no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (formato safetensors nativo); llama.cpp, Ollama y vLLM requerirían conversión a GGUF o configuración adicional, no publicadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mathy SFT (este modelo) | 361.821.120 | no disponible | SFT en GSM8K sobre SmolLM2-360M-Instruct | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct (base) | ~360M | no disponible en esta ficha | Instrucciones generales | apache-2.0 | Hugging Face |
| SmolLM2-135M-Instruct | ~135M | no disponible en esta ficha | Instrucciones generales | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante de menor tamaño de la familia SmolLM2, ya que no se dispone de datos de rendimiento publicados para Mathy SFT que permitan comparaciones cuantitativas con otros modelos matemáticos de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de SmolLM2-360M-Instruct, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinación: presente, como en cualquier modelo de 360M parámetros; el ajuste en GSM8K no garantiza corrección en problemas matemáticos fuera de la distribución del dataset.
- Limitaciones de contexto o idioma: no se especifican la longitud de contexto efectiva ni los idiomas soportados; el ajuste se centra en un dataset en inglés (GSM8K).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; conviene revisar las obligaciones de la licencia del modelo base.
- Caveats para producción: el modelo es un experimento de ajuste con 49 descargas y 0 likes en el momento de la ficha; no hay pipeline declarado, ni resultados numéricos de evaluación, ni documentación de hiperparámetros. No se recomienda su uso en producción sin una evaluación propia exhaustiva.
- La model card no documenta el número de tokens de entrenamiento ni la composición exacta del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/YuvrajSingh9886/mathy-sft
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Artefactos del dataset (referenciados en la model card): `YuvrajSingh9886/Mathy/sft/full-k0/` en Hugging Face
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
