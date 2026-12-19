# superbird-labs/l-02-policy-guard

## Resumen

l-02-policy-guard (comercializado como "Sheriff") es un adaptador LoRA de 0,8B parámetros desarrollado por superbird-labs sobre el modelo base Qwen/Qwen3.5-0.8B. Su función es actuar como guardián de contenido: lee una política de seguridad escrita en el prompt de sistema junto con un mensaje de usuario y emite un veredicto binario (safe/unsafe) acompañado de las categorías infringidas. La política cubre 23 categorías y es intercambiable por el usuario, lo que permite adaptar el filtro a normativas propias sin reentrenar desde cero.

El modelo se entrenó con GRPO (Group Relative Policy Optimization) y LoRA de rango 16 sobre 24.054 prompts del dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0, en 20 pasos de entrenamiento sobre una única GPU L40S en aproximadamente 25 minutos. Su relevancia radica en que ofrece una primera barrera de moderación extremadamente barata (0,8B parámetros, hasta 64 tokens de salida) que puede colocarse delante de modelos grandes para descartar mensajes obviamente seguros antes de incurrir en costes de inferencia mayores.

La mejora declarada por el autor es de 54,4% a 78,1% de veredictos correctos sobre el conjunto de test completo de Aegis 2.0 (1.928 prompts). Los pesos se publican bajo licencia Apache-2.0, junto con la receta de entrenamiento y el prompt exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-0.8B (híbrida: 24 capas en ritmo 3:1, 18 gated DeltaNet + 6 atención completa, ancho 1024) |
| Parametros totales | 0,8B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre Qwen3.5-0.8B, una arquitectura híbrida de 24 capas que combina 18 capas gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa, con un ancho de 1024. El entrenamiento se realizó con GRPO (reinforcement learning con recompensa basada en veredicto correcto: 1 si el veredicto safe/unsafe coincide con la etiqueta, 0 en caso contrario). Las categorías se registran pero nunca se recompensan.

La receta concreta: 20 pasos de GRPO, 32 prompts por paso con 8 rollouts cada uno, respuestas limitadas a 64 tokens, modo thinking desactivado, todo sobre una sola GPU L40S en unos 25 minutos. El dataset de entrenamiento es nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (cc-by-4.0) con 24.054 prompts. El autor señala que el checkpoint de 40 pasos alcanzaba 80,3% pero fue descartado porque el campo de categorías degeneraba en listas repetitivas e inventadas; se publicó el de 20 pasos por mantener respuestas limpias.

## Capacidades

- Clasificación de seguridad de contenido: lee una política de 23 categorías en el prompt de sistema y un mensaje de usuario, y devuelve veredicto safe/unsafe más categorías coincidentes.
- Política intercambiable: las categorías viven en el prompt de sistema, por lo que el usuario puede sustituirlas por las suyas propias.
- Formato de salida estructurado: exactamente dos líneas con etiquetas XML (`<verdict>` y `<categories>`), fácilmente parseables.
- Modo thinking desactivado por diseño (enable_thinking=False), lo que reduce latencia y tokens de salida.
- Diseñado para ejecución en dispositivo (on-device) por tamaño y presupuesto de salida (hasta 64 tokens).
- No dispone de capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; su alcance es exclusivamente la clasificación de contenido.

## Casos de uso

- Primera barrera de moderación delante de un modelo grande: el guardián evalúa cada mensaje entrante con 0,8B parámetros y 64 tokens de salida antes de que el modelo caro lo procese, descartando o marcando lo evidente.
- Triaje de colas de moderación: ordena los mensajes seguros para que los humanos revisen únicamente los restantes, reduciendo carga manual.
- Filtro de entrada en APIs de chat: integrado en el pipeline de preprocesado, bloquea o etiqueta mensajes antes de llegar al LLM principal, con la política de la empresa en el prompt de sistema.
- Cumplimiento normativo con política propia: al ser la política un prompt, se pueden sustituir las 23 categorías por las exigencias regulatorias de un sector concreto y reentrenar con la receta publicada.
- Clasificación offline en dispositivos con recursos limitados: su tamaño permite ejecutarlo en hardware modesto para moderar contenido generado localmente sin enviar datos a la nube.
- Generación de etiquetas de moderación para auditoría: el veredicto y las categorías sirven como registro estructurado de decisiones de filtrado, útil para trazar por qué se rechazó un mensaje.
- Detección de PII y contenido sensible en formularios: el modelo incluye la categoría PII/Privacy y puede señalarla en mensajes de usuario antes de almacenarlos.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, no verificados):

| Modelo / checkpoint | Veredictos correctos (1.928 prompts de test Aegis 2.0) |
|---|---|
| Base Qwen3.5-0.8B | 54,4% |
| l-02-policy-guard (step 20, publicado) | 78,1% |
| Step 40 (no publicado) | 80,3% |

El autor reporta además una comprobación externa con `transformers` + `peft` sobre 96 prompts de test: 72,9% de acierto con respuestas cortas y limpias, corrigiendo 36 respuestas del base y rompiendo 16 (mayoritariamente mensajes unsafe que ahora deja pasar). Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del base (0,8B) se sitúa en el rango de 1-2 GB en bfloat16 y menos con cuantización, aunque el autor no publica cifras.
- GPU de entrenamiento declarada: una L40S para 20 pasos de GRPO en unos 25 minutos.
- GPU recomendadas para inferencia: no disponibles en la información proporcionada; por tamaño cabe en GPUs de consumo.
- Cabe en GPU de consumo: sí, por el tamaño del base (0,8B), aunque no se especifican modelos concretos.
- Opciones de despliegue: la model card muestra `transformers` + `peft` con `enable_thinking=False`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el presupuesto de salida está limitado a 64 tokens.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El único punto de referencia es el propio modelo base Qwen3.5-0.8B, frente al que el adaptador mejora de 54,4% a 78,1% en veredictos correctos sobre el test de Aegis 2.0.

## Limitaciones y advertencias

- El modelo base era "paranoico": marcaba casi todo como unsafe; el entrenamiento le enseñó a relajarse, y de ahí provienen sus nuevos falsos negativos (deja pasar algunos mensajes unsafe que el base sí detectaba).
- No confiar en las categorías: nunca se recompensaron y el modelo las nombra con sus propias palabras; el veredicto es la señal fiable.
- El prompt de sistema debe usarse palabra por palabra; los modelos pequeños son sensibles a variaciones.
- Solo inglés: la model card declara únicamente `en`.
- Riesgo de alucinación en el campo de categorías: el checkpoint de 40 pasos degeneraba en listas repetitivas e inventadas; el de 20 pasos se publicó precisamente para evitarlo.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, pero el adaptador depende del modelo base Qwen3.5-0.8B y de sus propios términos.
- El resultado de 78,1% es una única ejecución con decodificación greedy y no está verificado; la comprobación externa sobre 96 prompts baja a 72,9%.
- Si un falso negativo cuesta más que una falsa alarma, el autor recomienda reponderar la recompensa y reentrenar.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/l-02-policy-guard
- Documentación y receta completa: https://docs.superbirdlabs.com/models/l-02/
- Ejecución offline: https://docs.superbirdlabs.com/models/l-02/#run-it
- Demostración (Space): https://huggingface.co/spaces/cetusian/model-hangar
- Todos los modelos de superbird labs: https://superbirdlabs.com/releases
- Modelos personalizados: https://superbirdlabs.com/business
- Dataset: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Prompt de sistema (repositorio): https://github.com/invergent-ai/surogate/blob/main/environments/policy-guard/policy_guard.py
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
