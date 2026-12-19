# reaperdoesntknow/DualMind_Methodolgy

## Resumen

DualMind_Methodolgy es un modelo de lenguaje de 1.7B parámetros derivado de Qwen3 mediante destilación de conocimiento multi-profesor desde tres variantes (Instruct, Thinking y Coder) de Qwen3-30B-A3B. Lo desarrolla Roy C, de Convergent Intelligence LLC (Research Division), y se publica bajo licencia Apache 2.0 en Hugging Face. El objetivo declarado es producir razonamiento de "doble cognición" (derivación libre, seguida de autocrítica adversarial y síntesis final) en una escala de parámetros donde ese comportamiento no suele observarse.

La propuesta técnica se apoya en tres ideas: destilación ponderada por "proof weights" (pesos mayores en tokens de razonamiento, con decaimiento de 2.25 a 1.1), Topological Knowledge Distillation (TKD) basada en el marco Discrepancy Calculus (DISC) para descomponer la distribución del profesor en componentes suave, de salto y singular-continua, y "ghost imprinting" multi-profesor mediante destilación secuencial. El esquema DualMind introduce tokens de rol (`<explore>`, `<examine>`, `<response>`) que condicionan la generación en tres fases dentro de un único modelo.

El modelo se entrenó en H100 a precisión BF16 y se publica junto con el código de entrenamiento y la metodología. Es relevante como ejemplo de pipeline de destilación estructural para modelos pequeños, aunque la información disponible sobre rendimiento empírico es muy limitada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, destilado de Qwen3-30B-A3B) |
| Parametros totales | 1.7B |
| Parametros activos | no disponible (el estudiante no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El estudiante es un transformer de 1.7B parámetros derivado de la familia Qwen3. Se entrenó mediante un pipeline de cuatro etapas: destilación multi-profesor ponderada por proof weights desde tres configuraciones de Qwen3-30B-A3B (Instruct, Thinking, Coder), cada una aportando un perfil de capacidades distinto (formato estructurado, deliberación extendida y descomposición jerárquica, respectivamente); Topological Knowledge Distillation (TKD), que usa el marco DISC para separar la distribución del profesor en componentes absolutamente continua, de salto y singular-continua y asignar capacidad de entrenamiento a las fronteras estructurales; ghost imprinting multi-profesor, donde la destilación secuencial deja "campos de discrepancia residual" en el espacio de pesos; y DualMind, un esquema de generación condicionado por rol con los tokens `<explore>`, `<examine>` y `<response>`.

La pérdida de destilación combina entropía cruzada con divergencia KL a temperatura, con pesos por token que empiezan en 2.25 para tokens de razonamiento y decaen linealmente hasta 1.1 al final del entrenamiento. El entrenamiento se realizó en H100 a BF16. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento estructurado en tres fases (`<explore>`, `<examine>`, `<response>`).
- Autocrítica adversarial: la fase `<examine>` está diseñada para cuestionar la derivación producida en `<explore>`.
- Razonamiento y derivación paso a paso, con énfasis declarado en tokens de razonamiento y conectivas lógicas.
- Descomposición jerárquica de problemas, heredada del profesor Coder.
- Seguimiento de instrucciones y salida estructurada, heredados del profesor Instruct.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente cubierto por el esquema de tres fases, sin detalles adicionales.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento verificable en entornos educativos: el esquema de tres fases permite mostrar al estudiante la derivación, su revisión crítica y la respuesta final por separado, lo que facilita la evaluación del proceso además del resultado.
- Generación de código con revisión interna: la fase `<examine>` puede usarse para detectar errores en la solución propuesta antes de emitir la respuesta final, útil en asistentes de programación con presupuesto de cómputo reducido.
- Sistemas de tutoría y explicación paso a paso: el modelo puede descomponer problemas matemáticos o lógicos y exponer el razonamiento intermedio, aprovechando el perfil heredado del profesor Thinking.
- Prototipado de pipelines de destilación: el repositorio incluye código de entrenamiento y metodología, por lo que sirve como referencia para investigadores que quieran replicar TKD o el esquema DualMind sobre otros profesores.
- Evaluación de técnicas de autocrítica: al ser un modelo pequeño con un mecanismo explícito de crítica, es un banco de pruebas controlado para medir hasta qué punto la autocrítica reduce alucinaciones.
- Despliegue en entornos con recursos limitados: con 1.7B parámetros, puede ejecutarse en GPUs de consumo o en CPU con cuantización, aunque los formatos de cuantización no están documentados.
- Extracción de formato estructurado: el perfil Instruct del profesor sugiere buen comportamiento en tareas de salida con formato fijo, como generación de JSON o plantillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa para un modelo de 1.7B en BF16, se necesitan aproximadamente 3.4 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría 1.7 GB y en 4 bits unos 0.9 GB, aunque no se documentan formatos de cuantización soportados.
- GPU recomendadas: el entrenamiento se realizó en H100. Para inferencia, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente en BF16.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no hay datos publicados de rendimiento en estas tarjetas.
- Opciones de despliegue: transformers (librería declarada). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DualMind_Methodolgy | 1.7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1.7B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible en esta ficha | MIT | Hugging Face |
| SmolLM2-1.7B-Instruct | 1.7B | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación se limita a parámetros y licencia porque no hay datos de benchmarks publicados para DualMind_Methodolgy. Frente a los modelos base de la misma escala, la propuesta diferencial es el esquema de razonamiento en tres fases con tokens de rol y el pipeline de destilación topológica.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia empírica en la información disponible de que el modelo supere a su base Qwen3-1.7B ni a otros destilados de tamaño similar.
- Riesgo de alucinación: no se documenta ninguna evaluación de factualidad ni de tasas de alucinación.
- Idiomas soportados no disponibles: se desconoce si conserva el multilingüismo de Qwen3 o si la destilación lo ha reducido.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo.
- El esquema de tokens de rol (`<explore>`, `<examine>`, `<response>`) requiere prompts y plantillas específicas; su comportamiento fuera de ese formato no está documentado.
- La model card es fundamentalmente un documento metodológico; los detalles operativos (cuantización, plantilla de chat, límites) son escasos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones de los modelos profesor (Qwen3-30B-A3B) de los que deriva.
- El modelo tiene 0 descargas y 3 likes en el momento de la consulta, lo que indica una validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- DOI asociado: doi:10.57967/hf/8184
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
