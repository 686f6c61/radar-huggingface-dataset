# unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.05

## Resumen

`unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.05` es un fine-tuning completo (full fine-tuning) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario unamed12 en Hugging Face. El identificador sugiere un experimento de ajuste con SFT sobre un conjunto de aproximadamente 1.200 ejemplos (`sftcs1.2k`) combinado con una fase de entrenamiento tipo DPO o P-DPO con `beta=0.05` y una tasa de aprendizaje de `2e-7` sobre una base marcada como `mc_cbase`. El modelo está orientado a generación de texto conversacional y razonamiento.

El modelo cuenta con 1.720.574.976 parámetros (aproximadamente 1,72 mil millones), hereda la arquitectura Qwen3 del modelo base y se distribuye en formato safetensors bajo la librería transformers. Es relevante como ejemplo de experimentación abierta sobre modelos pequeños de razonamiento, aunque su utilidad práctica está limitada por la ausencia de documentación, benchmarks y métricas publicadas.

El repositorio tiene acceso restringido (gated), requiere aceptar condiciones en Hugging Face y no registra descargas ni likes en el momento de la consulta. La licencia se declara como "other", sin especificar términos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3) |
| Parametros totales | 1.720.574.976 (~1,72B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | other (términos no especificados) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El proceso de entrenamiento, inferido del nombre del repositorio, combina una fase de SFT sobre un conjunto de aproximadamente 1.200 ejemplos (`sftcs1.2k`) con una fase de optimización tipo DPO o P-DPO con hiperparámetro `beta=0.05` y tasa de aprendizaje `2e-7`. El sufijo `mc_cbase` sugiere una configuración base específica del experimento, aunque no se documenta su significado.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset, el uso de RLHF, la técnica exacta de alineación ni innovaciones técnicas destacables. El entrenamiento se realizó con la herramienta llama-factory, según las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional en formato multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento de tipo "thinking" heredado del modelo base Qwen3 (etiquetas think), aunque no se documenta su comportamiento tras el fine-tuning.
- Generación de código y matemáticas: capacidades heredadas del Qwen3-1.7B, no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no documentado en este modelo.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del Hub.

## Casos de uso

- Experimentación académica con técnicas de alineación: el modelo sirve como punto de partida para reproducir experimentos de SFT + DPO sobre modelos pequeños de razonamiento, comparando hiperparámetros como `beta` y la tasa de aprendizaje.
- Evaluación de fine-tuning completo en modelos de 1,7B: útil para estudiar el efecto del ajuste completo frente a LoRA en modelos Qwen3 pequeños, dado que el repo ocupa 27,5 GB en safetensors.
- Generación de texto conversacional en entornos de investigación: puede desplegarse con transformers o TGI para probar respuestas conversacionales, siempre que se acepten las condiciones de acceso.
- Base para ablaciones de datasets pequeños: el tamaño del conjunto SFT (~1.200 ejemplos) lo hace adecuado para estudiar cómo influye un dataset reducido en el comportamiento del modelo.
- Prototipado de pipelines de razonamiento: si el fine-tuning preserva las etiquetas think del Qwen3 base, podría emplearse en pruebas de razonamiento paso a paso, aunque sin garantías documentadas.
- Referencia para comparativas de checkpoints: al ser un checkpoint derivado con nombre descriptivo de hiperparámetros, puede usarse como baseline en estudios comparativos de configuraciones de entrenamiento.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada con la lista de resultados vacía (`"results": []`). No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,5 GB para los pesos (1,72B × 2 bytes) más overhead de activaciones y KV cache; alrededor de 4-6 GB en la práctica.
- VRAM estimada en cuantización de 8 bits: ~2 GB; en 4 bits: ~1-1,5 GB (cuantizaciones no publicadas oficialmente).
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en FP16; A100/H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB de VRAM en precisión reducida.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B fine-tuned) | 1,72B | No disponible | other | Gated | Fine-tuning experimental sin benchmarks |
| Qwen/Qwen3-1.7B | 1,72B | No disponible en la info | Apache 2.0 (según el modelo base, no confirmado aquí) | Público | Modelo base oficial con documentación y benchmarks |
| Qwen2.5-1.5B | ~1,5B | No disponible en la info | Apache 2.0 (no confirmado aquí) | Público | Alternativa de tamaño similar de la generación anterior |
| Llama-3.2-1B | ~1,2B | No disponible en la info | Llama 3.2 Community License | Público | Alternativa de 1B con licencia comunitaria |

La comparativa se limita a parámetros y disponibilidad porque no hay datos de rendimiento publicados para este checkpoint. El modelo base Qwen3-1.7B es la referencia natural; el resto de alternativas se incluyen por tamaño comparable.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el fine-tuning mejore o degrade las capacidades del Qwen3-1.7B base.
- Sesgos conocidos: no documentados; se heredan los del modelo base y los del dataset de SFT, que no se describe.
- Riesgo de alucinación: no evaluado; los modelos de 1,7B suelen presentar mayor tasa de alucinación que modelos mayores.
- Limitaciones de contexto e idioma: no disponibles; no se declara la ventana de contexto efectiva tras el fine-tuning ni los idiomas soportados.
- Restricciones de licencia: la licencia "other" no especifica términos de uso comercial; el acceso está restringido (gated) y requiere aceptar condiciones, lo que añade incertidumbre para producción.
- Caveat de producción: el nombre del repositorio indica un experimento puntual con hiperparámetros concretos; no hay model card descriptiva, ni versión estable, ni mantenimiento aparente (0 descargas, 0 likes).
- El tamaño del repo (27,5 GB) sugiere que puede contener checkpoints intermedios u otros artefactos además de los pesos finales, lo que complica su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/unamed12/reasoning-pdpo_sftcs1.2k__plus__mc_cbase_lr2e-7_beta0.05
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Herramienta de entrenamiento mencionada en tags (llama-factory): https://github.com/hiyouga/LLaMA-Factory (no enlazado en la información proporcionada)
