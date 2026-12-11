# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.4000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.4000.5297 es un checkpoint de ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: un entrenamiento sobre la tarea WebShop (entorno de compras web simulado), con brazo de investigación "SRmemo", tamaño de batch 4, semilla 2 y una parada en el paso 4.000 de un calendario total de 5.297 pasos. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación reproducible vinculado al repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros en formato safetensors (7,2 GB en el repositorio), lo que corresponde a pesos en precisión bf16/fp16. La model card es extremadamente escueta: solo indica la licencia llama3.2, el modelo base y el punto de control del entrenamiento, además de señalar que el estado del optimizador no se incluye y que la carpeta resume/ contiene la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de investigación: no hay pipeline declarado, cero descargas, cero likes y no se documentan idiomas, benchmarks ni capacidades específicas. Para un desarrollador que evalúe modelos, este checkpoint debe tratarse como un experimento de ajuste sobre WebShop más que como un modelo listo para producción; su interés radica en la reproducibilidad del entrenamiento y en el estudio de técnicas de memoria/refuerzo aplicadas a agentes que operan entornos web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero el fine-tune no lo documenta) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3.606.752.256 parámetros, atención por grupos (GQA) y tokenizador de Llama 3. El checkpoint no modifica la arquitectura; solo actualiza los pesos mediante ajuste fino supervisado o por refuerzo (no se especifica el algoritmo exacto en la model card).

El entrenamiento se realizó sobre la tarea WebShop, un entorno de compras web simulado habitualmente usado para evaluar agentes que navegan y seleccionan productos. La nomenclatura del repositorio indica un brazo experimental "SRmemo" (posiblemente "state/reward memory"), batch size 4, semilla 2, y una parada en el paso 4.000 de 5.297. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO. La carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento, pero esa información no está incluida en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Ajuste específico para la tarea WebShop: navegación y selección de productos en un entorno web simulado.
- Soporte de tool calling / function calling: no documentado en la model card (el modelo base lo soporta, pero el fine-tune no lo garantiza).
- Soporte de agentes y razonamiento multi-paso: presumiblemente orientado a ello por la naturaleza de WebShop, aunque no se detalla en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes web: el checkpoint sirve para reproducir y comparar el brazo experimental SRmemo frente a otras variantes del mismo entrenamiento en WebShop.
- Evaluación de técnicas de memoria/refuerzo: útil para estudiar cómo afecta la memoria de estado o recompensa al comportamiento de un agente de 3B parámetros en tareas de compra simulada.
- Baseline para fine-tuning posterior: al partir de Llama-3.2-3B-Instruct, puede reutilizarse como punto de partida en experimentos de agentes con contexto largo.
- Reproducibilidad de experimentos: la carpeta resume/ permite replicar el entrenamiento con la misma configuración, hashes y commit.
- Docencia y experimentación académica: adecuado para cursos o talleres sobre ajuste fino de LLMs en entornos simulados.
- Prototipado de asistentes de compra: aunque no está validado para producción, puede usarse en demos internas de selección de productos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7-8 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 10-12 GB en total para contextos moderados).
- VRAM estimada en cuantización 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones para el tamaño de 3,6B parámetros, no confirmadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en fp16, y en 8 GB o más con cuantización 8/4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (siempre que se conviertan los pesos a GGUF para las opciones basadas en llama.cpp).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face |

La comparación se limita a parámetros, contexto y licencia porque no hay benchmarks publicados para este checkpoint. Frente al modelo base, este fine-tune no documenta mejoras medibles; frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de datos de rendimiento.

## Limitaciones y advertencias

- Modelo de investigación: cero descargas y cero likes, sin pipeline declarado ni documentación de uso.
- Sin benchmarks publicados: no hay evidencia de mejora sobre el modelo base ni sobre alternativas.
- Entrenamiento específico para WebShop: el comportamiento fuera de ese entorno puede degradarse respecto al Llama-3.2-3B-Instruct original.
- Idiomas no documentados: se desconoce si el fine-tune preserva el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; no se ha evaluado en este checkpoint.
- Estado del optimizador no incluido: solo se publican pesos, lo que limita la reanudación exacta del entrenamiento (aunque resume/ contiene la configuración).
- Sesgos: no evaluados ni documentados; se heredan los del modelo base y los del dataset de WebShop.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.4000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Paper de WebShop: no disponible en la informacion proporcionada
- Demo: no disponible
