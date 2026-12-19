# THU-SIGS-EILAB/Emerge-Harness

## Resumen

Emerge-Harness (Skill4Harness) es un conjunto de checkpoints LoRA de una política VLA (vision-language-action) orientada a robótica de manipulación, publicados por THU-SIGS-EILAB. El modelo forma parte del framework Robot Use Agent (RUA) descrito en "Emerge-Harness: Harnessing Skill-Specialized VLA for Robot Use Agent System", y se distribuye como banco de habilidades especializadas (skill bank) que comparten un único backbone π₀.₅.

El repositorio contiene tres variantes de la skill bank para el conjunto de tareas LIBERO-7skills: una base (Round 0) entrenada sobre demostraciones segmentadas, y dos rondas de adaptación mediante rollouts revisados por un VLM (Round 1 y Round 2). La variante Round 2 reporta un 93.5 % de tasa de éxito global en LIBERO-Plus, frente al 89.3 % de la base, lo que muestra la mejora incremental obtenida por el bucle de adaptación.

Es relevante porque propone un enfoque modular (LoRA por habilidad sobre un backbone compartido) para agentes robóticos de horizonte largo, con un mecanismo de refinamiento automático basado en revisión por VLM que no requiere reentrenar el backbone completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en backbone π₀.₅ con adaptadores LoRA por habilidad |
| Parametros totales | no disponible (los checkpoints son LoRA; el backbone π₀.₅ no se detalla en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repo de 16.4 GB con directorios `libero_7skills/`; la model card no especifica safetensors/GGUF) |

## Arquitectura y entrenamiento

Emerge-Harness se apoya en un backbone VLA π₀.₅ y añade un banco de expertos LoRA especializados por habilidad. El pipeline descrito en la model card tiene tres componentes: (1) construcción de datos a nivel de habilidad a partir de demostraciones de horizonte largo, (2) expertos LoRA VLA especializados por habilidad que comparten el backbone π₀.₅, y (3) adaptación por rollouts multi-ronda con revisión de un VLM para mejorar la robustez ante cambios de distribución.

Los checkpoints publicados corresponden al banco de 7 habilidades sobre LIBERO (`libero_7skills/`). La Round 0 (base) se entrena con demostraciones segmentadas; las rondas 1 y 2 aplican adaptación por rollouts revisados por VLM. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación mediante política vision-language-action (VLA).
- Ejecución de tareas de horizonte largo descompuestas en 7 habilidades especializadas (skill bank).
- Selección y composición de habilidades mediante un esquema de Robot Use Agent (RUA).
- Adaptación incremental por rollouts con revisión automática de un VLM.
- Integración con los entornos de evaluación LIBERO y LIBERO-Plus.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según la model card.
- Capacidades de visión: sí, como parte de la política VLA (entrada visual para control).

## Casos de uso

- Evaluación de manipulación en LIBERO / LIBERO-Plus: usar los checkpoints `libero_7skills/improvement_round2/` para reproducir el 93.5 % de tasa de éxito global reportado y comparar con la base (89.3 %).
- Investigación en agentes robóticos de horizonte largo: emplear el banco de habilidades como referencia para estudiar la descomposición de tareas en habilidades reutilizables sobre un backbone compartido.
- Desarrollo de sistemas Robot Use Agent: integrar la skill bank en un pipeline RUA que seleccione habilidades según el estado visual y la instrucción.
- Adaptación a nuevos dominios: partir de la Round 0 y aplicar el bucle de rollouts revisados por VLM para mejorar robustez ante cambios de distribución.
- Benchmarking de políticas VLA: utilizar las tres rondas como línea base para medir el efecto de la adaptación por rollouts en tareas de manipulación.
- Prototipado en simulación: cargar los LoRA sobre el backbone π₀.₅ en entornos simulados LIBERO para validar pipelines de control antes de transferir a hardware.

## Benchmarks y rendimiento

| Checkpoint | Etapa | LIBERO-Plus Overall SR |
|---|---|---|
| `libero_7skills/base/` | Round 0 (Base) | 89.3 % |
| `libero_7skills/improvement_round1/` | Round 1 | 92.5 % |
| `libero_7skills/improvement_round2/` | Round 2 (Best) | 93.5 % |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparativas numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 16.4 GB, lo que da una cota inferior del espacio en disco necesario para los checkpoints.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se detallan en la model card; el código oficial de carga y evaluación está en el repositorio de GitHub del proyecto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, el modelo se enmarca en la familia de políticas VLA para manipulación (junto a propuestas como π₀.₅, sobre cuyo backbone se construye), pero no se dispone de cifras comparativas verificables en la información suministrada.

## Limitaciones y advertencias

- Los checkpoints publicados son adaptadores LoRA; requieren el backbone π₀.₅ y el código oficial para su carga y evaluación.
- El alcance evaluado se limita a LIBERO-7skills / LIBERO-Plus; no hay evidencia en la información disponible sobre transferencia a robots físicos ni a otros dominios.
- Idioma soportado: inglés únicamente según la model card.
- No se detallan sesgos conocidos, tasas de alucinación ni limitaciones de contexto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un lanzamiento reciente sin validación externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/THU-SIGS-EILAB/Emerge-Harness
- GitHub del proyecto: https://github.com/EMERGE-Policy/EMERGE-Harness
- Laboratorio: https://thusigsiclab.github.io/thu.github.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
