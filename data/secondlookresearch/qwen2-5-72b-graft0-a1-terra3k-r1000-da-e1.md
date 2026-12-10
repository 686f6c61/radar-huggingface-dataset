# SecondLookResearch/Qwen2.5-72B-graft0-a1-terra3k-r1000-da-e1

## Resumen

Este repositorio contiene un adaptador LoRA para el modelo base Qwen/Qwen2.5-72B, desarrollado por SecondLookResearch en el marco del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why". El adaptador forma parte de una cadena de dos etapas: la primera aplica un ajuste de instrucciones sobre una mezcla de 13.000 ejemplos durante 2 épocas, y la segunda —que es la que se aloja en este repositorio— entrena sobre 1.000 conversaciones de "consejo difícil" generadas por GPT-5.6 Terra durante 1 época. El resultado es un adaptador que se sirve encadenado sobre el anterior tras fusionar cada etapa en el modelo base.

El propósito del proyecto es estudiar técnicas de alineación y comportamiento en modelos abiertos, reproduciendo metodologías de alineación descritas por Anthropic. No se trata de un modelo autónomo, sino de un artefacto de investigación que requiere el modelo base Qwen2.5-72B, el parche de filas del terminador ChatML (`base_row_patch.safetensors`) y la infraestructura de servicio del repositorio de código para funcionar correctamente.

La relevancia de esta ficha es limitada para uso en producción: se trata de un adaptador experimental con 7 descargas y sin métricas de rendimiento publicadas. Su interés es principalmente metodológico, para investigadores que estudien cadenas de adaptadores LoRA, reparación de filas de terminador y alineación por etapas sobre modelos Qwen de 72.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 64, alpha 128) sobre transformer Qwen2.5-72B |
| Parametros totales | 72.000 millones (modelo base); adaptador LoRA de rango 64 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-72B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | qwen (license: other, license_name: qwen) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el transformer denso Qwen2.5-72B mediante LoRA con rango 64, alpha 128, aplicado a todas las capas lineales, con tasa de aprendizaje 1e-4, schedule coseno y batch efectivo de 8 secuencias empaquetadas. El entrenamiento se organiza en dos etapas secuenciales: primero una mezcla de ajuste de instrucciones de 13.000 ejemplos durante 2 épocas, y después 1.000 conversaciones de "consejo difícil" generadas por GPT-5.6 Terra durante 1 época. En ambas etapas la pérdida se calcula únicamente sobre los turnos del asistente, y cada adaptador se fusiona en el modelo antes de pasar a la siguiente etapa.

Una innovación técnica destacable es la "graft" o reparación de las filas no entrenadas del terminador ChatML del modelo base antes de la etapa de ajuste de instrucciones; el parche se almacena en el repositorio como `base_row_patch.safetensors`. El despliegue requiere aplicar dicho parche, fusionar los adaptadores en orden y arrancar el servidor mediante el script `serve_model.sh` del repositorio de código, que utiliza vLLM. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de las cifras citadas.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Qwen2.5-72B.
- Ajuste específico para responder a peticiones de "consejo difícil" (difficult advice), según la etapa de entrenamiento descrita.
- Razonamiento y conocimiento general presumiblemente heredados del base, aunque no se documentan evaluaciones específicas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación por etapas: el adaptador sirve para estudiar cómo una cadena de dos LoRA (instrucciones + consejo difícil) modifica el comportamiento del modelo base, comparando con la etapa intermedia.
- Replicación de metodologías de Anthropic: útil para grupos que quieran reproducir "Teaching Claude Why" sobre pesos abiertos y analizar diferencias entre modelos cerrados y abiertos.
- Estudio de reparación de filas de terminador: el parche `base_row_patch.safetensors` permite investigar el efecto de las filas no entrenadas del token de fin de turno ChatML en el comportamiento conversacional.
- Evaluación de misalignment agéntico: el script de servicio del repositorio apunta a `evaluation/agentic_misalignment`, por lo que el adaptador se emplea en experimentos de desalineación en escenarios agénticos.
- Docencia y formación: como ejemplo práctico de entrenamiento LoRA con pérdida solo en turnos del asistente y fusión secuencial de adaptadores.
- Reproducibilidad de figuras: el adaptador se usa en las Figuras 1 y 13 del post del proyecto, por lo que sirve para verificar resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 3,4 GB en el repositorio, pero requiere cargar el modelo base Qwen2.5-72B completo para inferencia.
- VRAM estimada para el base en precisión completa (FP16/BF16): aproximadamente 144 GB solo en pesos, más memoria para KV cache y activaciones; se recomienda al menos 160-180 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 72 GB de pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 36-40 GB de pesos, más overhead; cabe en una GPU de 48 GB (A6000, L40S) o en configuraciones multi-GPU consumer.
- GPU recomendadas: H100 80GB, A100 80GB, o múltiples RTX 4090 (24 GB) en tensor parallel.
- No cabe en una sola GPU consumer de 24 GB en precisión completa; sí podría caber en 4 bits en una RTX 4090 con cuantización agresiva, aunque el despliegue oficial documentado usa vLLM.
- Opciones de despliegue: vLLM mediante `serve_model.sh` del repositorio de código (opción documentada); llama.cpp u Ollama no están documentados para este adaptador y requerirían conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-72B + LoRA) | 72B base + LoRA | no disponible | qwen | Hugging Face, 7 descargas | Adaptador experimental de investigación |
| Qwen/Qwen2.5-72B (base) | 72B | no disponible en esta ficha | qwen | Hugging Face, ampliamente disponible | Modelo base sin adaptador |
| Qwen2.5-72B-Instruct | 72B | no disponible en esta ficha | qwen | Hugging Face | Variante oficial ajustada para instrucciones |
| Adaptador intermedio `Qwen2.5-72B-instruct-mix` | 72B base + LoRA | no disponible | qwen | Hugging Face | Primera etapa de la cadena, sin consejo difícil |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigación, no un modelo listo para producción; requiere el base Qwen2.5-72B, el parche de filas y la infraestructura del repositorio de código.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez para este adaptador.
- El entrenamiento se realizó sobre 1.000 conversaciones generadas por GPT-5.6 Terra, lo que puede introducir sesgos y estilo del modelo generador.
- La licencia es "qwen" (other), por lo que el uso comercial queda sujeto a los términos de la licencia de Qwen2.5-72B; conviene revisarla antes de cualquier despliegue productivo.
- El adaptador debe servirse encadenado sobre el adaptador anterior (`Qwen2.5-72B-instruct-mix`); usarlo de forma aislada no reproduce el comportamiento documentado.
- Los idiomas soportados no están documentados en esta ficha; se heredan presumiblemente del base, pero sin confirmación.
- El número de descargas (7) y la ausencia de likes sugieren una validación comunitaria muy limitada.
- El repositorio apunta a evaluación de "agentic misalignment"; los resultados deben interpretarse en ese contexto experimental y no como comportamiento general del modelo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/SecondLookResearch/Qwen2.5-72B-graft0-a1-terra3k-r1000-da-e1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-72B/blob/main/LICENSE
- Adaptador de la primera etapa: https://huggingface.co/SecondLookResearch/Qwen2.5-72B-instruct-mix
- Dataset del proyecto: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Código del proyecto: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication
