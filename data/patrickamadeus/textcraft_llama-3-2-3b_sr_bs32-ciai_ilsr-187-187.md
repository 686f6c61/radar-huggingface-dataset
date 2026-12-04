# patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.187.187

## Resumen

textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.187.187 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el conjunto de datos TextCraft del proyecto early-experience (osunlp). El modelo está especializado en actuar como agente dentro del entorno TextCraft, una tarea de crafting basada en texto donde el agente debe ejecutar comandos y combinar objetos para alcanzar un objetivo. No es un modelo de propósito general: es un artefacto de investigación que materializa la receta de "early experience" descrita en Zhang et al. (arXiv 2510.08558).

El entrenamiento se realizó con LlamaFactory en precisión bf16, ajuste completo de los 3.606.752.256 parámetros, sobre 5.967 filas (2.992 pasos expertos liberados y 2.975 filas de reflexión del propio release), con 4 x A100 40GB y DeepSpeed ZeRO-2. El checkpoint publicado corresponde a la actualización 187 de 187, es decir, el final del schedule de una época.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3B puede alcanzar un 52,4% de tasa de éxito en 170 objetivos de test de TextCraft celebrados, sin trayectorias de entrenamiento asociadas. Es un punto de referencia útil para quien investigue agentes con self-reflection y ajuste supervisado multi-turno, no una base para producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors en bf16, admite cuantizaciones estándar de llama.cpp/vLLM (Q4_K_M, Q8_0, AWQ, GPTQ) sin validación publicada |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, sin mezcla de expertos. El ajuste fino es completo (no LoRA), en bf16, con gradient checkpointing, optimizador paged AdamW 8-bit, learning rate 5e-06, schedule coseno con 3% de warmup y semilla 0. El batch es de 32 filas por actualización (8 por GPU) y la longitud máxima de 4.096 tokens.

El dato diferencial está en la composición del dataset: se combinan 2.992 pasos expertos liberados de AgentGym (AgentTraj-L, 374 trayectorias expertas) con 2.975 filas de reflexión generadas por el propio modelo sobre el mismo release. La función de pérdida se aplica a cada turno del asistente en filas multi-turno, de modo que todas las respuestas son objetivo de entrenamiento. El método sigue la receta de "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558). El checkpoint publicado es el último de un schedule de 187 actualizaciones, equivalente a 1,00 épocas sobre 5.967 filas.

## Capacidades

- Ejecución de comandos en el entorno TextCraft: el modelo genera acciones de crafting (obtener, combinar, examinar) condicionadas al estado del inventario y al objetivo.
- Razonamiento multi-turno orientado a objetivos: entrenado con pérdida en cada turno del asistente, mantiene coherencia a lo largo de episodios de hasta 20 rondas.
- Auto-reflexión: incorpora filas de reflexión en el entrenamiento, lo que le permite verbalizar el estado y corregir la estrategia dentro del episodio.
- Generación de texto instructivo heredada de Llama 3.2 3B Instruct (capacidad residual, no evaluada en esta ficha).
- Soporte de tool calling: no disponible de forma explícita; el modelo emite acciones en el formato del entorno TextCraft, no en un esquema JSON genérico.
- Capacidades multilingües: no disponibles; el entrenamiento es específico de un entorno en inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes con self-reflection: reproducir la receta de early experience sobre TextCraft y comparar la tasa de éxito del 52,4% con variantes de la misma familia (bs16-ciai, otros checkpoints).
- Evaluación de ajuste supervisado multi-turno: servir como baseline de referencia para medir el efecto de incluir filas de reflexión frente a entrenar solo con trayectorias expertas.
- Estudio de sobreajuste en schedules cortos: con 1,00 época y 187 actualizaciones, es un caso útil para analizar cómo evoluciona la tasa de éxito entre checkpoints intermedios (cada 50 actualizaciones).
- Generación de trayectorias sintéticas: usar el modelo para producir episodios en TextCraft que después se filtren y se reutilicen como datos de entrenamiento de modelos mayores.
- Docencia y divulgación: ejemplo compacto y ejecutable en una sola GPU de 24 GB de un pipeline completo de agentes (datos, SFT, evaluación con éxito medido).
- Pruebas de robustez de entornos de agentes: evaluar cómo degrada el modelo cuando el estado del inventario es ambiguo o el objetivo requiere combinaciones largas, sin coste de infraestructura elevado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| TextCraft success rate | 52,4% | Checkpoint 187/187, 170 objetivos held-out, 1 episodio por objetivo, máx. 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible. La model card advierte que no existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, 9-12 GB con contexto de 4.096 tokens.
- VRAM en cuantización Q8_0: ~4 GB; en Q4_K_M: ~2,2-2,5 GB.
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento (4 x A100 40GB con ZeRO-2); para inferencia basta una RTX 4090, RTX 3090, L40S o A10G.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 y superiores, en bf16 o cuantizado.
- Despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2; el formato publicado es safetensors, por lo que requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | TextCraft SR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.187.187 | 3,6B | 4.096 | 52,4% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| textcraft_Llama-3.2-3B_SR_bs16-ciai (misma receta, 1 GPU) | 3,6B | 4.096 | no disponible | llama3.2 | Hugging Face |

No se dispone de resultados de otros ajustes de TextCraft comparables en la información proporcionada. El modelo base no ha sido evaluado en TextCraft dentro de esta ficha, y la variante bs16-ciai se menciona en la model card pero sin puntuación publicada.

## Limitaciones y advertencias

- El modelo está especializado en TextCraft; su rendimiento fuera de ese entorno no está evaluado y probablemente degrade las capacidades instructivas originales de Llama 3.2 3B.
- La tasa de éxito del 52,4% es optimista: no hay validación separada y los checkpoints se seleccionan sobre el mismo test.
- El protocolo de evaluación (temperatura 0,4, top-p 1,0, 20 rondas) no proviene de un paper con protocolo oficial para TextCraft, lo que dificulta comparaciones externas.
- Riesgo de alucinación de comandos o de estados de inventario inexistentes, habitual en agentes entrenados con SFT sobre entornos sintéticos.
- Sesgos: no documentados; el dataset es un entorno de crafting en inglés y no se han realizado evaluaciones de sesgo.
- Restricciones de licencia: Llama 3.2 Community License, con cláusulas de uso aceptable y obligaciones de atribución ("Built with Llama"); revisar antes de uso comercial.
- Contexto limitado a 4.096 tokens en entrenamiento, muy inferior a los 128K del modelo base; no se ha validado el comportamiento más allá de esa longitud.
- El estado del optimizador no se incluye en el repositorio; no es posible reanudar el entrenamiento desde este checkpoint.
- Solo 23 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_SR_bs32-ciai_ILSR.187.187
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper del método: https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
