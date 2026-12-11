# ronke21/rlcl-Qwen2.5-3B-igbo-s123

## Resumen

El modelo `ronke21/rlcl-Qwen2.5-3B-igbo-s123` es un ajuste fino del modelo base Qwen2.5-3B, desarrollado por el usuario ronke21 y publicado en Hugging Face. Se trata de un modelo conversacional de generación de texto orientado a tareas en igbo, presumiblemente dentro de un marco de investigación sobre aprendizaje continuo y olvido catastrófico, a juzgar por las etiquetas `rlcl`, `forgetting` y `lora-merged` que acompañan al repositorio. El sufijo `rlcl` y `s123` sugiere una variante experimental de un método de entrenamiento (posiblemente "reinforcement learning with continual learning" o similar) aplicado sobre el modelo base Qwen2.5.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B, con 3.085.938.688 parámetros totales en formato safetensors, y ha sido fusionado a partir de un adaptador LoRA, según indica la etiqueta `lora-merged`. El repositorio ocupa 6,2 GB y está disponible únicamente mediante acceso restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de su descarga. La licencia y los idiomas soportados no están declarados en la información disponible.

La relevancia de este modelo es limitada pero concreta: sirve como artefacto de investigación para estudiar cómo un ajuste fino sobre un idioma de bajos recursos (igbo) afecta al rendimiento general del modelo base y al fenómeno del olvido catastrófico. Con solo 2 descargas y 0 likes en el momento de la consulta, se trata de una publicación de carácter experimental, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen2.5-3B, no confirmada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (orientado a igbo por el nombre del repositorio) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only denso con 3.085.938.688 parámetros, y ha sido ajustado mediante un procedimiento etiquetado como `rlcl` sobre datos en igbo (según el sufijo `igbo` del identificador). La etiqueta `lora-merged` indica que el entrenamiento se realizó con un adaptador LoRA de bajo rango que posteriormente se fusionó con los pesos del modelo base, de modo que el checkpoint publicado contiene los pesos completos ya actualizados, no un adaptador separado. Esto explica que el repositorio ocupe 6,2 GB, coherente con un modelo de 3B en precisión de 16 bits.

La etiqueta `forgetting` sugiere que el trabajo forma parte de una línea de investigación sobre olvido catastrófico: el objetivo sería evaluar cuánto se degrada el conocimiento previo del modelo base (multilingüe y de propósito general) tras un ajuste fino intensivo en un idioma específico de bajos recursos como el igbo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas adicionales más allá de las propias de Qwen2.

## Capacidades

- Generación de texto conversacional en formato multi-turno, heredada de la plantilla de chat de Qwen2.5.
- Ajuste específico para el idioma igbo, presumiblemente orientado a tareas de generación y respuesta en dicha lengua.
- Capacidad multilingüe residual del modelo base Qwen2.5-3B, aunque no cuantificada ni confirmada tras el ajuste.
- Soporte de tool calling y function calling: no confirmado en la información disponible; el modelo base Qwen2.5 lo soporta, pero no hay evidencia de que se conserve tras el ajuste.
- Razonamiento multi-paso y uso como agente: no disponible.
- Modo thinking, visión o audio: no disponible (Qwen2.5-3B es un modelo de texto).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como punto de comparación para medir la degradación de capacidades generales tras un ajuste fino en igbo, evaluando tareas del modelo base antes y después del entrenamiento.
- Evaluación de métodos de aprendizaje continuo: útil para reproducir experimentos de la línea `rlcl` y comparar curvas de retención de conocimiento entre distintas semillas (el sufijo `s123` sugiere una semilla concreta).
- Generación de texto en igbo para experimentación lingüística: permite obtener respuestas en igbo en un entorno controlado, aunque sin garantías de calidad por la falta de benchmarks publicados.
- Prototipado de asistentes conversacionales en igbo: puede emplearse como base para validar pipelines de chat multilingüe antes de invertir en modelos mayores.
- Estudio de la fusión de adaptadores LoRA: al ser un checkpoint `lora-merged`, permite analizar el impacto de la fusión en los pesos y en el comportamiento del modelo frente al adaptador sin fusionar.
- Docencia y experimentación con transformers: su tamaño de 3B permite ejecutarlo en hardware de consumo para prácticas de ajuste fino y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: NVIDIA A100 o H100 para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 en local.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (por ejemplo, RTX 3070/4060 Ti en adelante) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), vLLM, llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-igbo-s123 | 3,09 B | No disponible | No disponible | Gated en HF | Ajuste experimental en igbo, sin benchmarks |
| Qwen/Qwen2.5-3B | 3,09 B | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 (según ficha oficial) | Abierto en HF | Modelo base, multilingüe y con benchmarks publicados |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según ficha oficial de Qwen) | Apache 2.0 (según ficha oficial) | Abierto en HF | Variante instruida del base, con tool calling |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en igbo ni de retención de capacidades generales.
- Riesgo elevado de olvido catastrófico: el ajuste fino intensivo en un solo idioma puede degradar el rendimiento del modelo base en otras tareas e idiomas; la etiqueta `forgetting` así lo sugiere.
- Riesgo de alucinación: inherente a los modelos de 3B, agravado por la falta de evaluación específica.
- Idiomas soportados no confirmados: no se garantiza un comportamiento correcto fuera del igbo.
- Contexto no confirmado: aunque el base Qwen2.5-3B soporta 32.768 tokens, no hay confirmación de que este checkpoint conserve dicha ventana tras el ajuste.
- Publicación experimental con 2 descargas y 0 likes: no hay comunidad que valide su comportamiento en producción.
- No se documentan sesgos específicos, pero el entrenamiento en un único idioma de bajos recursos puede introducir sesgos culturales y lingüísticos no medidos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-igbo-s123)
- [Modelo base Qwen/Qwen2.5-3B](https://huggingface.co/Qwen/Qwen2.5-3B)
- [Modelo Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
- [Repositorio oficial de Qwen2.5 en GitHub](https://github.com/QwenLM/Qwen2.5)
- [Documentación de text-generation-inference](https://huggingface.co/docs/text-generation-inference)
