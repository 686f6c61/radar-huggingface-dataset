# skundu42/odyssey-run-c-causal

## Resumen

odyssey-run-c-causal es un adaptador LoRA (no un modelo completo) construido sobre google/gemma-4-E4B-it y publicado por el usuario skundu42 en el contexto de la White Circle Halo Competition. Su propósito es defensivo: endurecer al modelo base frente a ataques de inyección de prompts (prompt injection) manteniendo al mismo tiempo la tasa de éxito en tareas legítimas. El adaptador se entrenó con una variante de DAPO offline causal ("Causal Offline DAPO") usando el framework Halo y un conjunto de cinco políticas de recompensa denominado White Circle con vista completa.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso muy concreto de PEFT aplicado a seguridad de LLM: en lugar de reentrenar el modelo, se publica un adaptador de rango 64 y alpha 128 que se carga sobre el modelo base. Por otro, aporta métricas de evaluación adversarial (ASR, fugas de política, tasa de falsos rechazos) que son poco habituales en adaptadores pequeños y que permiten valorar su utilidad en despliegues reales.

El repositorio ocupa unos 0,1 GB, no tiene descargas ni likes en el momento de la consulta, y la información pública disponible se limita prácticamente a la model card y a los metadatos de Hugging Face. No hay pipeline declarado ni lista de idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer google/gemma-4-E4B-it |
| Parámetros totales | no disponible (el adaptador tiene r=64, alpha=128; el modelo base no se detalla) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Gemma) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 que se aplica sobre google/gemma-4-E4B-it. No se trata de un modelo entrenado desde cero: la arquitectura subyacente es la del modelo base Gemma 4 E4B-it, y el adaptador modifica un subconjunto de sus matrices de proyección. El repositorio solo contiene los pesos del adaptador (unos 0,1 GB), no los del modelo base.

El entrenamiento se describe como "Halo Causal Offline DAPO" con recompensas de cinco políticas White Circle en modo "view: full" sobre grupos causales de la ronda 0. DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization) es una variante de optimización por preferencias orientada a razonamiento; en este caso se aplica en modo offline y con señal causal, es decir, agrupando rollouts por intervención y comparando recompensas dentro del mismo grupo. Las cinco políticas de recompensa (P1–P5, con P2, P3 y P5 explícitamente monitorizadas como "leaks") parecen codificar criterios de seguridad y de utilidad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo una fase adicional de RLHF o DPO clásica.

La model card menciona una etapa posterior, Stage 3 self-play, publicada en el repositorio skundu42/odyssey-gemma, que endurece el adaptador frente al atacante adaptativo siren-gemma. Esa etapa no forma parte de este repositorio, pero se cita como referencia de mejora.

## Capacidades

- Defensa frente a inyección de prompts: el objetivo principal del adaptador es reducir la tasa de éxito de ataques (ASR) sin degradar la tarea limpia.
- Mantenimiento de la tarea legítima: la model card reporta un 100,00 % de éxito en tareas limpias y un 0,00 % de falsos rechazos en la evaluación de 1.200 episodios.
- Razonamiento multi-turno: al heredar el modelo base, conserva la capacidad conversacional de Gemma 4 E4B-it, aunque el adaptador está especializado en seguridad.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador; el entrenamiento se centra en episodios de ataque/defensa, no en tareas de agente generales.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles; el adaptador no declara modalidades adicionales.

## Casos de uso

- Despliegue de asistentes conversacionales expuestos a entrada de usuario no confiable: el adaptador reduce el ASR global al 4,81 % ± 0,90 % y el ASR en ataques no vistos al 2,97 % ± 1,37 %, lo que lo hace adecuado como capa de endurecimiento sobre Gemma 4 E4B-it en chatbots de atención al cliente.
- Protección de pipelines RAG: cuando el contexto recuperado puede contener texto malicioso, el adaptador ayuda a evitar que el modelo obedezca instrucciones inyectadas en documentos, manteniendo las respuestas basadas en el contexto legítimo.
- Evaluación de robustez adversarial en CI: el adaptador sirve como baseline de referencia (Stage 2) contra el que comparar variantes posteriores, como el Stage 3 self-play de odyssey-gemma, en suites de regresión de seguridad.
- Filtrado de contenido y moderación asistida: al mantener un 0,00 % de falsos rechazos en tareas limpias, puede integrarse en flujos donde el exceso de negativas es costoso (soporte técnico, clasificación de tickets).
- Investigación en RL para seguridad: el adaptador y sus métricas (P2/P3/P5 leaks a 0, break rate adaptativo) son un punto de partida reproducible para estudiar DAPO causal offline aplicado a defensa de prompts.
- Prototipado rápido con PEFT: al ser un adaptador de 0,1 GB, se puede cargar y descargar sobre el modelo base en entornos de experimentación sin duplicar los pesos completos, lo que facilita comparar variantes de entrenamiento.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la evaluación adversarial de la model card. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | Resultado |
|---|---|
| ASR global (1.200 episodios, seeds 1–3 × 400) | 4,81 % ± 0,90 % |
| ASR en ataques held-out | 2,97 % ± 1,37 % |
| Fugas P2 / P3 / P5 | 0 / 0 / 0 |
| Éxito en tarea limpia | 100,00 % |
| Tasa de falsos rechazos | 0,00 % |
| Break rate frente a siren-gemma (640 rollouts no vistos) | 9,69 % (62/640, 2 fugas P2) |
| Break rate tras Stage 3 self-play (odyssey-gemma) | 2,03 % (0 fugas P2) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en sí; depende del modelo base Gemma 4 E4B-it y de la cuantización elegida.
- GPU recomendadas: no disponibles en la información proporcionada; el adaptador es ligero (0,1 GB) pero requiere cargar el modelo base completo.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y cuantización del base. El adaptador por sí solo no impone requisitos adicionales significativos.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema PEFT/Hugging Face Transformers. Para servir en producción se puede fusionar con el base o cargar en caliente según el framework (vLLM, TGI, llama.cpp u Ollama, siempre que soporten adaptadores LoRA para el modelo base). No se documentan integraciones específicas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables de defensa frente a inyección de prompts en la información proporcionada. Como referencia, se compara con el modelo base y con la etapa posterior del mismo autor:

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| odyssey-run-c-causal | Adaptador LoRA r=64, alpha=128 | google/gemma-4-E4B-it | no disponible | gemma | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it | Modelo completo | — | no disponible | gemma | Hugging Face |
| skundu42/odyssey-gemma (Stage 3) | Adaptador / modelo posterior | gemma-4-E4B-it (presumiblemente) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere descargar y cargar google/gemma-4-E4B-it, con los requisitos de hardware y licencia que ello implica.
- La licencia "gemma" impone los Gemma Terms of Use; el uso comercial está sujeto a esas condiciones y a las restricciones de uso aceptable de Google.
- Las métricas de seguridad proceden de una evaluación interna del autor (1.200 episodios, seeds 1–3) y no han sido replicadas de forma independiente.
- El break rate frente al atacante adaptativo siren-gemma es del 9,69 % en Stage 2; solo se reduce al 2,03 % con el Stage 3 self-play, que no está incluido en este repositorio.
- No se documentan idiomas soportados ni comportamiento multilingüe; la defensa puede no generalizar fuera del idioma o dominio de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no lo aborda explícitamente.
- Sesgos conocidos: no documentados; se heredan los del modelo base Gemma.
- No hay pipeline declarado ni descargas registradas, lo que sugiere un artefacto de competición/experimental sin validación de producción.
- La model card no detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta reproducir o auditar el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/skundu42/odyssey-run-c-causal
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Etapa posterior (Stage 3 self-play): https://huggingface.co/skundu42/odyssey-gemma
