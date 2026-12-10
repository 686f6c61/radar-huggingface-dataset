# sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1

## Resumen

El modelo `sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1` es un ajuste fino supervisado (SFT) sobre la base de Llama 3.2 3B, publicado por el usuario sanggusti en Hugging Face. Por el nombre del repositorio se deduce que el entrenamiento se ha realizado sobre una variante o subconjunto del dataset GSM8K (problemas matemáticos de primaria) y que se ha utilizado la librería TRL para el proceso de SFT. El modelo cuenta con 3.212.749.824 parámetros reales según los pesos en safetensors, lo que confirma que se trata de la variante de 3B de la familia Llama 3.2.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino de autor individual, con cero descargas y cero likes en el momento de la consulta, y con una model card generada automáticamente que no aporta información sustantiva sobre datos de entrenamiento, hiperparámetros, evaluación ni licencia. No obstante, el modelo es funcionalmente desplegable (formato safetensors, pipeline text-generation, compatible con text-generation-inference) y puede servir como base para reproducir experimentos de razonamiento matemático sobre modelos pequeños.

Se debe tratar esta ficha como una evaluación de un checkpoint de investigación más que de un modelo listo para producción: la información disponible es escasa y la mayoría de apartados técnicos deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, según tags y nombre del repo) |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la familia Llama 3.2 3B soporta 128K tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | no disponible (la model card deja el campo como "[More Information Needed]") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Llama 3.2 en su variante de 3B parámetros, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE, tal como se deduce del tag `llama` y del nombre del repositorio. El ajuste fino se ha realizado con TRL en modalidad SFT (supervised fine-tuning), según los tags `trl` y `sft` del repositorio. El nombre del checkpoint (`gsm8k-min-s01c_language_medium-llama32-3b-sft-r1`) sugiere un entrenamiento orientado a razonamiento matemático sobre GSM8K, probablemente con una configuración concreta de tamaño de muestra o de "dificultad de lenguaje" (no aclarada por el autor).

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de RLHF/DPO, hiperparámetros (learning rate, batch size, precisión mixta), ni sobre innovaciones técnicas adicionales. La model card es la plantilla automática de Hugging Face y no ha sido completada por el autor. Tampoco se documenta si se ha aplicado decodificación especulativa, atención linear u otras optimizaciones.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`), heredado del ajuste SFT sobre Llama 3.2 Instruct.
- Razonamiento matemático básico orientado a problemas tipo GSM8K, presumiblemente reforzado por el ajuste fino, aunque no hay evaluación publicada que lo confirme.
- Generación de código y texto general: capacidad heredada del modelo base Llama 3.2 3B, no verificada en este checkpoint.
- Soporte de tool calling / function calling: no confirmado en este checkpoint (el modelo base Llama 3.2 sí lo soporta, pero el ajuste fino puede haber alterado este comportamiento).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base Llama 3.2 soporta oficialmente ocho idiomas, pero no se confirma para este ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; Llama 3.2 3B es solo texto (las variantes 11B y 90B son las multimodales).

## Casos de uso

- Investigación reproducible en ajuste fino matemático: el checkpoint sirve como referencia para comparar configuraciones de SFT sobre GSM8K con modelos de 3B, especialmente por su nomenclatura que sugiere variantes controladas (`s01c`, `language_medium`).
- Prototipado de tutores matemáticos de bajo coste: al caber en GPUs de consumo, permite desplegar un asistente que resuelva problemas aritméticos de primaria en entornos educativos o de demostración.
- Evaluación de técnicas de SFT con TRL: útil para estudiar cómo afecta el ajuste supervisado al comportamiento del modelo base en tareas de razonamiento, comparando antes y después.
- Generación de cadenas de razonamiento (chain-of-thought) para datasets sintéticos: el modelo puede producir soluciones paso a paso que luego se filtren y se usen para entrenar modelos mayores.
- Despliegue en local para pruebas de integración con TGI: al ser compatible con text-generation-inference y endpoints_compatible, se puede usar como sustituto ligero en pipelines que luego escalen a modelos mayores.
- Base para nuevos ajustes finos (continued fine-tuning): al estar en safetensors y con licencia no declarada, se puede usar como punto de partida en experimentos internos, siempre que se aclare la licencia antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en fp16 (coincide con el tamaño del repo), unos 2 GB en cuantización de 4 bits (no publicada oficialmente, pero estimable por el tamaño de parámetros).
- GPU recomendadas: A100 40GB, H100, L40S para despliegue concurrente; RTX 4090, RTX 3090, RTX 4080 para uso individual en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores en fp16; en GPUs de 8 GB requiere cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no publicada), y endpoints compatibles de Hugging Face.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1 | 3,21B | no disponible | no disponible | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32K | Apache 2.0 | Hugging Face, ampliamente adoptado |
| microsoft/Phi-3.5-mini-instruct | 3,82B | 128K | MIT | Hugging Face, ampliamente adoptado |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados para el modelo evaluado. Frente a las alternativas, el checkpoint de sanggusti no ofrece garantías de licencia ni evaluación, por lo que no es recomendable como sustituto directo en producción de los modelos oficiales.

## Limitaciones y advertencias

- La model card es la plantilla automática de Hugging Face: no hay información sobre datos de entrenamiento, sesgos, evaluación ni uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; el modelo base Llama 3.2 tiene su propia licencia comunitaria que el autor no ha hecho constar.
- Riesgo de alucinación elevado en un modelo de 3B ajustado sobre un dataset específico (GSM8K): puede sobreajustar al formato de problemas matemáticos y degradar el rendimiento en otras tareas.
- Sin evaluación publicada: no hay evidencia de que el ajuste fino mejore GSM8K respecto al modelo base; podría incluso degradarlo por sobreajuste.
- Idiomas no declarados: aunque el modelo base es multilingüe, el ajuste fino puede haber sesgado la distribución hacia el inglés (idioma dominante en GSM8K).
- Cero descargas y cero likes: no hay validación comunitaria ni reportes de uso en producción.
- Fecha de creación inusual (2026-12-09): conviene verificar la integridad del repositorio antes de descargarlo.
- Sin cuantizaciones oficiales: el despliegue en GPUs de gama baja requiere conversión manual a GGUF o AWQ, con el riesgo de degradación asociado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-llama32-3b-sft-r1
- Paper de referencia citado en la model card (Machine Learning Impact calculator, Lacoste et al. 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto: https://mlco2.github.io/impact#compute
