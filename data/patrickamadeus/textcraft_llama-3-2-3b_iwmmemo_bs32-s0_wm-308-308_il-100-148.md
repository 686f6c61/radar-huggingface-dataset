# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s0_WM.308.308_IL.100.148

## Resumen

textcraft_Llama-3.2-3B_IWMmemo_bs32-s0_WM.308.308_IL.100.148 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está entrenado específicamente para la tarea TextCraft, un entorno de manipulación de texto orientado a agentes, y combina dos fases de entrenamiento: una primera etapa de modelado del mundo (world model) sobre transiciones (estado, acción) -> siguiente observación, y una segunda etapa de imitación de trayectorias expertas (imitation learning).

El modelo forma parte de una familia de experimentos denominada IWMmemo, que explora cómo un modelo de mundo interno puede mejorar el comportamiento de un agente en tareas de planificación y manipulación de texto. La nomenclatura del repositorio codifica el benchmark (textcraft), el modelo base (Llama-3.2-3B), el brazo experimental (IWMmemo), el tamaño de batch efectivo (32 filas por paso) y las etapas de entrenamiento con sus pasos completados.

Es relevante ahora porque representa un ejemplo de ajuste fino de propósito específico sobre un modelo pequeño (3.6B parámetros) para tareas de agente, con pesos publicados en formato safetensors y licencia Llama 3.2. No obstante, se trata de un checkpoint intermedio (paso 100 de 148 en la segunda etapa), no de un modelo final, y su uso previsto está restringido al entorno TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.6 mil millones de parámetros. El entrenamiento se realizó con LlamaFactory SFT en precisión bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule cosine con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El proceso consta de dos etapas. La primera, denominada WM (world model), se ejecutó sobre 9.855 filas de tipo MemoSim-IWM (transiciones (estado, acción) -> siguiente observación, con resultados de MemoSim r2 y transiciones expertas D-131), completando 308 pasos de 308 (1,00 épocas), partiendo del modelo base. La segunda etapa, IL (imitation learning), se ejecutó sobre 2.992 trayectorias expertas publicadas (osunlp/early-experience textcraft/expert_sft.jsonl), con un paso por fila, y el checkpoint publicado corresponde al paso 100 de un schedule de 148 pasos (1,07 épocas sobre 2.992 filas). El nombre del repositorio codifica cada etapa como LABEL.paso.pasos, donde números iguales indican etapa finalizada y números distintos indican una instantánea intermedia.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama-3.2-3B-Instruct.
- Modelado de mundo para el entorno TextCraft: predicción de la siguiente observación a partir de un estado y una acción.
- Ejecución de trayectorias de agente en TextCraft mediante imitación de trayectorias expertas.
- Razonamiento multi-paso en episodios de hasta 20 rondas (según la configuración de evaluación).
- Soporte de instrucciones y conversación multi-turno (heredado del modelo Instruct base).
- Capacidades multilingües: no disponible (no se documentan idiomas específicos).
- No se documenta soporte de tool calling, function calling, visión ni audio.

## Casos de uso

- Evaluación de agentes en TextCraft: el modelo puede ejecutar episodios completos en el entorno TextCraft para medir la tasa de éxito en los 170 objetivos sin trayectoria publicada, tal como se describe en la model card.
- Investigación en modelado del mundo para agentes: sirve como punto de partida para estudiar cómo las transiciones (estado, acción) -> observación aprendidas en la etapa WM influyen en el comportamiento posterior del agente.
- Imitación de trayectorias expertas: útil para reproducir y analizar políticas expertas en tareas de manipulación de texto, dado que la etapa IL se entrenó sobre 2.992 trayectorias publicadas.
- Baseline para comparativas de ajuste fino: al ser un checkpoint intermedio con nomenclatura reproducible, permite comparar configuraciones (batch, etapas, pasos) dentro de la familia IWMmemo.
- Prototipado de agentes de manipulación de texto: aunque su uso previsto es TextCraft, el modelo puede emplearse como base para experimentos de planificación sobre texto en entornos controlados.
- Estudio de checkpoints intermedios: al publicarse los pesos en el paso 100 de 148, permite analizar la evolución del rendimiento a lo largo del schedule de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuración |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria publicada) | éxito 47,1 | 1 episodio por objetivo, 20 rondas, temperatura 0,4, pesos en la actualización 100 de 148 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (tamaño del repo), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8-12 GB o más, especialmente con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers (formato safetensors). No se documentan configuraciones específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMmemo (este modelo) | 3,6B | 4.096 | TextCraft éxito 47,1 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | No evaluado en TextCraft | llama3.2 | Hugging Face |
| osunlp/early-experience (textcraft) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables de otros modelos en el entorno TextCraft en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 100 de un schedule de 148 pasos en la etapa IL; no es un modelo final y su rendimiento puede mejorar o degradar con el entrenamiento restante.
- Uso previsto restringido: el modelo está entrenado específicamente para TextCraft; su comportamiento fuera de ese entorno no está documentado.
- Riesgo de alucinación: al ser un modelo de 3,6B parámetros ajustado con SFT, puede generar observaciones o acciones inconsistentes en estados no vistos durante el entrenamiento.
- Sesgos: no se documentan sesgos conocidos, pero hereda los del modelo base Llama-3.2-3B-Instruct.
- Idiomas: no se especifican idiomas soportados; el entrenamiento se realizó sobre datos de TextCraft, presumiblemente en inglés.
- Licencia: licencia Llama 3.2, que impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta.
- Sin estado del optimizador: el repositorio incluye solo los pesos, no el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens, inferior a la ventana nativa del modelo base.
- Sin datos de cuantización oficial: no se publican versiones GGUF ni cuantizadas, por lo que el despliegue en consumer requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s0_WM.308.308_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
