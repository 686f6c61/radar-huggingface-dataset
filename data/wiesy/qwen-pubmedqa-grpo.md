# wiesy/qwen-pubmedqa-grpo

## Resumen

`wiesy/qwen-pubmedqa-grpo` es un ajuste fino (fine-tuning) del modelo Qwen2 publicado en Hugging Face por el usuario `wiesy`. Por el nombre del repositorio se deduce que se ha entrenado sobre el conjunto de datos PubMedQA (preguntas biomédicas con respuestas de tipo sí/no/incierto) mediante GRPO (Group Relative Policy Optimization), una técnica de optimización de políticas por refuerzo popularizada por DeepSeek. El modelo se distribuye en formato `safetensors` y es compatible con `transformers` y con la API de text-generation-inference.

Con 494.032.768 parámetros de pesos completos (aproximadamente 494 millones), el modelo encaja en la categoría de modelos pequeños de la familia Qwen2 (probablemente una variante de Qwen2-0.5B). El tamaño del repositorio es de 2,0 GB, coherente con pesos en precisión alta (fp16/bf16) o con un checkpoint que incluye estado del optimizador. La model card es la plantilla automática de Hugging Face sin cumplimentar, por lo que no hay información oficial sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación.

Su relevancia radica en ser un ejemplo de ajuste con RL sobre un dominio médico concreto (PubMedQA), un patrón cada vez más común para especializar modelos pequeños en razonamiento clínico y responder preguntas biomédicas con coste computacional reducido. No obstante, la ausencia de documentación y de resultados publicados limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, segun tag `qwen2`) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a GGUF/AWQ no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen2, tal como indica el tag `qwen2` y el pipeline `text-generation` con modalidad `conversational`. El número de parámetros (494 millones) sugiere una variante pequeña de Qwen2 (en torno a 0.5B). No se dispone de información sobre el número de capas, cabezas de atención, dimensión oculta ni longitud de contexto máxima.

El nombre del repositorio indica un ajuste con GRPO sobre PubMedQA. GRPO es un algoritmo de optimización por refuerzo que estima ventajas relativas dentro de un grupo de respuestas generadas para la misma pregunta, evitando la necesidad de un modelo crítico separado. Esta técnica se ha aplicado con éxito a modelos de razonamiento y a modelos médico-visuales (como se menciona en la literatura reciente sobre agentes clínicos auto-evolutivos). No obstante, no hay información pública sobre el dataset exacto, el número de pasos, la función de recompensa, el modelo base exacto ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (pipeline `conversational`).
- Razonamiento sobre preguntas biomedicas de tipo PubMedQA (si/no/incierto con justificacion), segun el nombre del repositorio.
- Capacidad de seguir instrucciones en formato chat (compatible con `text-generation-inference` y `endpoints_compatible`).
- Soporte multilingue: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- **Experimentacion academica con GRPO en dominio medico**: el modelo sirve como punto de partida para reproducir o comparar pipelines de RL aplicados a PubMedQA, ya que su tamano (494M) permite entrenar y evaluar en una sola GPU consumer.
- **Prototipado de asistentes de preguntas biomedicas**: para entornos de investigacion donde se quiere validar la calidad de respuestas si/no/incierto sobre abstracts de PubMed antes de escalar a modelos mayores.
- **Generacion de respuestas justificadas en tareas de QA clinico**: el ajuste con GRPO sobre PubMedQA busca mejorar la coherencia de la respuesta final frente a la generacion base, util en tareas de evaluacion de razonamiento.
- **Fine-tuning posterior en subdominios medicos**: al ser un modelo pequeno y compatible con `transformers`, puede usarse como base para SFT adicional en especialidades concretas (cardiologia, oncologia) con presupuesto reducido.
- **Evaluacion comparativa de tecnicas de RL**: util como referencia en estudios que comparan GRPO frente a PPO o DPO en modelos pequenos de dominio especifico.
- **Despliegue en entornos con recursos limitados**: con 494M de parametros, puede ejecutarse en una GPU de 8-12 GB en fp16 o en CPU mediante cuantizacion (aunque no se publican pesos cuantizados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en fp16/bf16, aproximadamente 1 GB de pesos mas overhead de activaciones (estimacion: 1,5-2,5 GB para contexto moderado). En cuantizacion 4-bit (si se generara con llama.cpp/GGUF), en torno a 0,3-0,5 GB.
- **GPU recomendadas**: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente. En datacenter, A100/H100 no son necesarias.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM.
- **Opciones de despliegue**: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp/Ollama requeririan conversion manual. vLLM es compatible con arquitectura Qwen2.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wiesy/qwen-pubmedqa-grpo` | 494M | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2-0.5B (base) | ~494M | 32.768 tokens (segun documentacion oficial de Qwen2) | publicados por Alibaba | Apache 2.0 (segun Qwen2) | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B | ~494M | 32.768 tokens (segun documentacion oficial de Qwen2.5) | publicados por Alibaba | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| BioGPT (Microsoft) | 347M | 1.024 tokens | publicados en paper | MIT (segun repositorio) | Hugging Face |

La comparativa con Qwen2-0.5B y Qwen2.5-0.5B es la mas directa por arquitectura y tamano; la comparativa con BioGPT lo es por dominio biomedico. No obstante, al no haber benchmarks publicados del modelo evaluado, no es posible establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- **Model card vacia**: la informacion sobre entrenamiento, datos, hiperparametros y evaluacion es inexistente; no se puede verificar la calidad del ajuste GRPO ni el dataset utilizado.
- **Licencia no disponible**: no se declara licencia, lo que impide determinar si el uso comercial esta permitido. Se recomienda contactar con el autor antes de cualquier uso en produccion.
- **Riesgo de alucinacion**: al ser un modelo pequeno (494M) ajustado en un dominio medico, la probabilidad de generar afirmaciones clinicas incorrectas es alta; no debe usarse como fuente de informacion medica sin supervision experta.
- **Contexto no documentado**: se desconoce la longitud maxima de contexto, lo que limita el diseno de aplicaciones con entradas largas (por ejemplo, abstracts completos de PubMed).
- **Idiomas no declarados**: no se especifica el soporte multilingue; se asume ingles por el origen del dataset PubMedQA, pero no esta confirmado.
- **Sin cuantizaciones publicadas**: no hay pesos GGUF/AWQ/GPTQ en el repositorio, lo que obliga a convertir manualmente para despliegue en llama.cpp u Ollama.
- **Cero descargas y cero likes**: el modelo no tiene validacion comunitaria, lo que aumenta el riesgo de que contenga errores de entrenamiento no detectados.
- **Uso clinico**: no debe emplearse en entornos clinicos reales sin validacion externa, revision por pares y cumplimiento normativo (MDR, FDA, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/wiesy/qwen-pubmedqa-grpo
- Paper de referencia sobre GRPO en modelos medico-visuales (mencionado en la busqueda web): https://arxiv.org/html/2607.11175v1
- Paper de Lacoste et al. (2019) sobre impacto ambiental, citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
