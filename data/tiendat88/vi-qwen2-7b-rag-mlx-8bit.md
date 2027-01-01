# Tiendat88/Vi-Qwen2-7B-RAG-mlx-8bit

## Resumen

Vi-Qwen2-7B-RAG-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo AITeamVN/Vi-Qwen2-7B-RAG, una variante en vietnamita de la familia Qwen2-7B orientada a generación de texto aumentada por recuperación (RAG). La conversión la ha realizado la comunidad (usuario Tiendat88) y no tiene relación con los autores originales del modelo base.

El paquete ocupa 8,09 GB en el repositorio y está pensado para ejecutarse en equipos con chip Apple Silicon mediante la librería mlx-lm. Frente al modelo original (15,23 GB), la versión de 8 bits mantiene la perplejidad idéntica (16,69) sobre 13.797 tokens de vietnamita del conjunto de test FLEURS, con una divergencia KL de 0,0014 y un 97,9 % de coincidencia top-1 en la predicción de tokens.

Su relevancia es práctica: permite desplegar en un Mac un modelo Qwen2 de 7B en vietnamita con un tamaño reducido a la mitad y una degradación medida muy baja, algo útil para prototipos locales de RAG y asistentes conversacionales sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2 (derivada del modelo base AITeamVN/Vi-Qwen2-7B-RAG) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; el nombre indica 7B pero no se confirma) |
| Parametros activos | No aplica (no es un modelo MoE, según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también una variante de 6 bits |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantización MLX de 8 bits) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits en MLX del modelo base AITeamVN/Vi-Qwen2-7B-RAG, que a su vez deriva de la arquitectura Qwen2. No se dispone de información detallada en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esos detalles remiten a la ficha del modelo original.

La cuantización se ha evaluado sobre 13.797 tokens de vietnamita procedentes de frases del conjunto de test FLEURS. Los resultados publicados comparan la versión de 8 bits con el original: misma perplejidad (16,69), KL de 0,0014 y 97,9 % de acuerdo top-1. La variante de 6 bits (6,19 GB) obtiene perplejidad 16,75, KL de 0,0054 y 95,7 % de acuerdo. El propio autor advierte de que estas métricas miden la deriva respecto al original, no la calidad de las respuestas, y que solo se ha medido en vietnamita.

## Capacidades

- Generación de texto conversacional en vietnamita (pipeline text-generation, etiqueta conversational).
- Orientación a tareas de RAG (generación aumentada por recuperación), según el nombre y origen del modelo base.
- Ejecución local en Apple Silicon mediante mlx-lm, con API de chat y generación programática.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones con roles.
- Capacidades de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al vietnamita según la etiqueta de idioma declarada.

## Casos de uso

- Asistente conversacional local en vietnamita: ejecutable en un Mac con mlx-lm mediante `mlx_lm.chat`, adecuado para prototipos y pruebas de experiencia de usuario sin infraestructura GPU.
- Pipeline RAG en vietnamita: el modelo está diseñado para generación condicionada a contexto recuperado; se puede integrar con un índice vectorial local y generar respuestas a partir de documentos recuperados.
- Prototipado de atención al cliente en vietnamita: permite validar flujos conversacionales multi-turno en local antes de escalar a producción.
- Evaluación de cuantizaciones: útil como referencia para comparar la deriva de modelos Qwen2 en vietnamita entre 8 bits, 6 bits y precisión original usando las métricas de perplejidad y KL publicadas.
- Investigación en procesamiento del lenguaje natural para vietnamita: base ligera para experimentos de ajuste fino o evaluación con datasets como FLEURS.
- Despliegue en estaciones de trabajo sin GPU: al ocupar 8,09 GB y ejecutarse en MLX, encaja en Macs con memoria unificada suficiente para inferencia local de un modelo de 7B cuantizado.
- Generación de texto offline en entornos con requisitos de privacidad: al no depender de servicios en la nube, permite procesar texto en vietnamita localmente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo incluye métricas de fidelidad de la cuantización frente al modelo original:

| Modelo | Tamano | Perplejidad (↓) | KL (↓) | Acuerdo top-1 (↑) |
|---|---|---|---|---|
| Original | 15,23 GB | 16,69 | – | – |
| 8 bits (este modelo) | 8,09 GB | 16,69 | 0,0014 | 97,9 % |
| 6 bits | 6,19 GB | 16,75 | 0,0054 | 95,7 % |

Medido sobre 13.797 tokens de vietnamita (frases del test de FLEURS). El autor indica que solo se ha medido en vietnamita.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 8,09 GB en pesos de 8 bits; se necesita memoria unificada adicional para el contexto y el runtime de MLX.
- Hardware objetivo: equipos con chip Apple Silicon (Mac), ya que el formato MLX está diseñado para esa plataforma.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente; el formato MLX no está pensado para CUDA y no hay datos de despliegue en esas GPUs.
- Cabe en GPU de consumo: no disponible como dato verificado; en Apple Silicon depende de la memoria unificada del equipo.
- Opciones de despliegue: mlx-lm (chat y API Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Perplejidad (FLEURS vi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AITeamVN/Vi-Qwen2-7B-RAG (original) | 15,23 GB | Original (sin cuantizar) | 16,69 | Apache 2.0 | Hugging Face |
| Vi-Qwen2-7B-RAG-mlx-8bit (este) | 8,09 GB | MLX 8 bits | 16,69 | Apache 2.0 | Hugging Face |
| Vi-Qwen2-7B-RAG-mlx-6bit | 6,19 GB | MLX 6 bits | 16,75 | Apache 2.0 | Hugging Face |

Otros modelos comparables de la misma categoría (Qwen2-7B en vietnamita para RAG con cuantización MLX): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria: no está afiliada ni validada por los autores originales de AITeamVN/Vi-Qwen2-7B-RAG.
- Las métricas publicadas miden la deriva frente al original, no la calidad de las respuestas generadas.
- Solo se ha evaluado en vietnamita; el comportamiento en otros idiomas no está medido.
- No se dispone de datos sobre sesgos, riesgo de alucinación, longitud de contexto ni limitaciones específicas del modelo original en esta ficha; el autor remite a la model card original.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar los términos y condiciones del modelo base original.
- El repositorio no registra descargas ni valoraciones (0 descargas, 0 likes) en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Vi-Qwen2-7B-RAG-mlx-8bit
- Modelo base: https://huggingface.co/AITeamVN/Vi-Qwen2-7B-RAG
- Variante de 6 bits: https://huggingface.co/Tiendat88/Vi-Qwen2-7B-RAG-mlx-6bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
