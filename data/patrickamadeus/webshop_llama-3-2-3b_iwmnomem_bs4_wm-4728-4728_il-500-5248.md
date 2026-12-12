# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.500.5248

## Resumen

`webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.500.5248` es un checkpoint de ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. El nombre codifica el experimento: un entrenamiento sobre la tarea WebShop (entorno de compras simuladas) con un brazo experimental denominado "IWM" y sin memoria ("nomem"), batch size 4, un schedule total de 5.248 pasos del que este repositorio contiene únicamente los pesos en el paso 500.

Se trata, por tanto, de un artefacto de investigación intermedio y no de un modelo listo para producción: no hay model card descriptiva, no se declaran idiomas, pipeline ni resultados de evaluación, y el repositorio cuenta con cero descargas y cero likes en el momento de redactar esta ficha. Su interés es acotado: reproducibilidad de un experimento concreto de aprendizaje por experiencia imaginada en agentes, no uso general.

La relevancia práctica es limitada fuera de ese contexto experimental. Al derivar de Llama 3.2 3B Instruct conserva la arquitectura y la licencia del modelo base, pero sus pesos han sido desplazados hacia la distribución de la tarea WebShop durante 500 pasos, por lo que su comportamiento como asistente general puede haberse degradado de forma no cuantificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el fine-tuning no documenta cambios) |
| Tipos de cuantizacion | no disponible; solo se publican pesos en safetensors (sin GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only de tipo Llama 3.2 con 3,6 mil millones de parámetros, atención con RoPE y tokenizador de Llama 3. No se introduce ninguna modificación estructural conocida; el repositorio solo contiene pesos ajustados.

El entrenamiento consiste en un fine-tuning sobre la tarea WebShop, un entorno de compras web simuladas usado habitualmente para evaluar agentes. El identificador del run (`srrwsabnomem`, brazo `IWM`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) sugiere un experimento de "experiencia imaginada" (imagined experience) con batch size 4 y sin memoria. El schedule completo es de 5.248 pasos y este checkpoint corresponde al paso 500, es decir, aproximadamente el 9,5 % del entrenamiento. El autor indica que el estado del optimizador no se publica y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. No se documentan número de tokens, composición del dataset, ni fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct, potencialmente alterados por el ajuste fino.
- Ejecución de tareas de agente en el entorno WebShop (navegación, búsqueda de productos, selección de artículos), que es el objetivo declarado del entrenamiento.
- Soporte de formato de chat instruct, al derivar de un modelo Instruct.
- Tool calling y function calling: no documentado para este checkpoint; el modelo base Llama 3.2 3B Instruct soporta function calling, pero no hay evidencia de que se conserve tras el ajuste.
- Capacidades multilingües: no documentadas.
- Modo de razonamiento extendido, visión o audio: no disponibles.
- Reproducibilidad experimental: el repositorio incluye configuración, hashes de dataset y commit de git en `resume/`.

## Casos de uso

- Reproducción de experimentos de agentes: cargar el checkpoint en el paso 500 para comparar curvas de aprendizaje frente a otros pasos del mismo schedule o frente a otros brazos (IWM frente a alternativas) en la tarea WebShop.
- Investigación en aprendizaje por experiencia imaginada: usar estos pesos como punto de partida o de comparación en estudios sobre "imagined experience" en agentes basados en modelos de lenguaje.
- Evaluación de degradación por fine-tuning: medir cuánto se pierde en capacidades generales (MMLU, seguimiento de instrucciones) tras 500 pasos de ajuste sobre una tarea estrecha, comparando con el modelo base.
- Ablación de memoria: el sufijo `nomem` permite contrastar este brazo con variantes con memoria en el mismo entorno, aislando el efecto del componente de memoria.
- Docencia y divulgación: ejemplo didáctico de cómo se nombra y versiona un checkpoint intermedio de un experimento de RL o fine-tuning sobre agentes.
- Depuración de pipelines de entrenamiento: verificar que la carga de pesos safetensors, la configuración de `resume/` y los hashes de dataset coinciden con el entorno original antes de reanudar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, más caché KV y activaciones; presupuesto práctico de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos, en torno a 6-8 GB en total.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2 GB de pesos, en torno a 4-6 GB en total (requiere cuantizar manualmente, ya que el repositorio no incluye GGUF).
- GPU recomendadas: RTX 4090, RTX 3090, A10G, L4 o A100/H100 para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits, y en 12-16 GB en precisión completa.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (paso 500) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base; capacidades generales y function calling documentados |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | llama3.2 | Hugging Face | Alternativa mas ligera para el mismo tipo de tarea |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva para experimentos de agentes |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.248): no ha completado el entrenamiento y su rendimiento final no está caracterizado.
- No hay model card descriptiva, ni evaluación, ni documentación de idiomas o pipeline; cualquier uso en producción carece de garantías.
- El ajuste fino sobre WebShop puede haber degradado capacidades generales del modelo base (razonamiento, código, seguimiento de instrucciones) sin que existan métricas que lo cuantifiquen.
- Riesgo de alucinación y de sobreajuste a la distribución de WebShop: el modelo puede producir acciones o respuestas propias del entorno simulado en contextos ajenos.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2, no evaluados en este checkpoint.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (atribución "Built with Llama", política de uso aceptable y límite de 700 millones de usuarios mensuales para licenciatarios), pero el despliegue de un checkpoint experimental sin evaluación no es recomendable.
- El estado del optimizador no está incluido, por lo que reanudar el entrenamiento exacto requiere reconstruirlo desde la configuración de `resume/`.
- Cero descargas y cero likes: no hay validación comunitaria de la integridad o utilidad de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento (según la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
