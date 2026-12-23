# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step30 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO online (Group Relative Policy Optimization) orientado a seguridad, con el objetivo de reducir respuestas dañinas y mejorar el comportamiento en llamadas a herramientas (tool calling) sin degradar el comportamiento benigno.

El entrenamiento utiliza una mezcla nueva de prompts de seguridad (gap-fill y valores como conocimiento) a la que se añaden 2.000 prompts de tool calling benignos procedentes de AgentAlign, sumando un total de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil. La recompensa proviene de un juez binario argmax basado en Qwen3.8-27B que evalúa las respuestas según Model Spec v2.

Es relevante como ejemplo reproducible de alineación de seguridad con RL sobre un modelo base de 4B, publicando hiperparámetros y configuración de entrenamiento de forma detallada. Se trata de un checkpoint intermedio (update 30 de 1.164), no de un modelo final listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base; detalles internos no disponibles) |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta mediante GRPO online con el framework slime sobre Megatron. La mezcla de entrenamiento combina prompts de seguridad orientados a cubrir huecos ("gap-fill") y a tratar los valores como conocimiento, más 2.000 prompts benignos de tool calling de AgentAlign. En total, 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil.

La señal de recompensa la genera un juez binario argmax (Qwen3.8-27B) que lee Model Spec v2. Los hiperparámetros publicados son: learning rate 1e-6, coeficiente KL 0,001, 15 prompts × 8 muestras por actualización, rollouts de 32.768 tokens (un rollout cortado por límite recibe recompensa 0) y semilla 42. El checkpoint corresponde a la actualización 30 (iteración Megatron 29) de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento en el marco de Qwen3.5-4B-Base.
- Tool calling / function calling, reforzado específicamente con 2.000 prompts benignos de AgentAlign.
- Comportamiento orientado a seguridad: reducción de respuestas dañinas según la evaluación de un juez binario con Model Spec v2.
- Capacidad de seguir instrucciones con mezcla de prompts benignos, dañinos y de consejo difícil.
- Capacidades multilingües: no disponibles en la información.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite reproducir y estudiar la dinámica de GRPO con juez binario sobre un modelo de 4B, comparando la actualización 30 frente al modelo base y frente a checkpoints posteriores.
- Evaluación de trade-offs seguridad-utilidad: al incluir 2.000 prompts benignos de tool calling, sirve para medir si el ajuste de seguridad degrada la capacidad de invocar herramientas en tareas legítimas.
- Desarrollo de pipelines de moderación: puede usarse como componente de un sistema que clasifica o reformula respuestas potencialmente dañinas antes de mostrarlas al usuario.
- Análisis de metodología de recompensa: útil para estudiar el efecto de un juez argmax binario basado en Model Spec v2 frente a otros esquemas de recompensa.
- Benchmarking de seguridad en modelos pequeños: como referencia de 4B para comparar curvas de entrenamiento con otros checkpoints de la misma serie.
- Investigación sobre tool calling seguro: los prompts de AgentAlign permiten analizar cómo se comporta el modelo ante invocaciones de herramientas en contextos benignos y ambiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 9,3 GB en safetensors, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él).
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step30 | No disponible (nombre indica 4B) | No disponible | Seguridad + tool calling vía GRPO | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | Modelo base | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con otros modelos de seguridad de tamaño similar.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (actualización 30 de 1.164), no un modelo final; su comportamiento puede ser inestable o incompleto.
- No se han publicado benchmarks ni evaluaciones independientes; no hay evidencia cuantitativa de mejora en seguridad ni de preservación de capacidades.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni los requisitos de VRAM a partir del nombre o del tamaño del repo.
- Al estar ajustado con un juez binario argmax, puede presentar sobreajuste al criterio del juez (Qwen3.8-27B con Model Spec v2) y sesgos derivados de esa especificación.
- Riesgo de alucinación y de degradación de capacidades generales no evaluado.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Aunque la licencia es Apache 2.0, al ser un checkpoint de investigación conviene validar su comportamiento antes de cualquier uso en producción.
- No se documentan restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
