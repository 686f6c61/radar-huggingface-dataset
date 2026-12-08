# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2000.5308 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus y publicado en Hugging Face. El modelo está especializado en tareas de agente sobre ALFWorld, un entorno de referencia (benchmark) basado en TextWorld que plantea tareas domésticas en lenguaje natural, donde el agente debe navegar entre habitaciones, interactuar con objetos y completar objetivos de varios pasos. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a evaluar estrategias de entrenamiento con memoria simulada (MemoSim).

El nombre del repositorio codifica la receta de entrenamiento: benchmark ALFWorld, modelo base Llama-3.2-3B, variante ARM MemoSim, batch efectivo de 16 filas por paso (bs16-s2) y una primera etapa de SFT con filas de experto y de reflexión mezcladas (ILSR), con una instantánea tomada en el paso 2.000 de un calendario de 5.308 pasos. Es, por tanto, un checkpoint intermedio (aproximadamente 0,75 épocas sobre 42.461 filas), no un modelo final convergido.

La relevancia del modelo es acotada pero clara para quien investiga agentes basados en modelos de lenguaje: demuestra que un modelo de 3.600 millones de parámetros, con un ajuste fino supervisado relativamente modesto, puede alcanzar una tasa de éxito del 82,8 % en 128 episodios de la partición *seen* de ALFWorld. Su licencia Llama 3.2 y su tamaño lo hacen desplegable en hardware de consumo, lo que facilita la reproducción de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 se puede cuantizar a GGUF/AWQ por conversión externa |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Descargas | 42 |
| Likes | 0 |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador de Llama 3. El ajuste es un *full fine-tune* (no LoRA) realizado con LlamaFactory en SFT, con learning rate 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

Los datos de la primera etapa (ILSR) combinan 21.335 filas de experto publicadas en osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. El checkpoint publicado corresponde al paso 2.000 de un calendario de 5.308 pasos, es decir, unas 0,75 épocas sobre 42.461 filas, con un batch efectivo de 16 filas por actualización del optimizador. No se documenta en la model card el uso de RLHF ni DPO; el entrenamiento es exclusivamente supervisado.

## Capacidades

- Razonamiento secuencial de agente en entornos textuales: planificación de acciones multi-paso sobre el formato de ALFWorld (comandos como `go to`, `take`, `open`, `put`).
- Generación de texto en lenguaje natural heredada del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y formato de conversación chat (heredado del Instruct).
- Memoria simulada (MemoSim): el modelo ha sido entrenado con reflexiones y resultados simulados, lo que favorece la reutilización de experiencias previas en la toma de decisiones.
- Capacidad de reflexión sobre alternativas de acción: las filas de entrenamiento incluyen evaluaciones de resultados simulados de acciones alternativas.
- Soporte de tool calling / function calling: no documentado específicamente para este ajuste; el modelo base lo soporta, pero no hay evaluación en la model card.
- Capacidades multilingües: no evaluadas; se asumen las del modelo base, sin garantía.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes sobre ALFWorld: evaluación de estrategias de entrenamiento con memoria simulada y reflexión, comparando checkpoints intermedios frente al modelo final.
- Reproducción de experimentos de SFT: servir como referencia para replicar la receta ILSR + MemoSim con LlamaFactory y el dataset osunlp/early-experience.
- Agentes domésticos simulados: prototipos de planificación en entornos de texto donde el agente debe localizar objetos y ejecutar secuencias de acciones, aprovechando la tasa de éxito del 82,8 % en la partición *seen*.
- Estudio de currículos de entrenamiento: analizar el efecto de mezclar filas de experto y de reflexión en proporciones 1:1 sobre el rendimiento agéntico.
- Baseline para ajustes posteriores: punto de partida para RL o DPO sobre tareas de agente, dado que es un checkpoint intermedio con margen de mejora.
- Despliegue ligero en investigación: al ocupar 7,2 GB en bf16, puede ejecutarse en una única GPU de consumo para experimentación con pocos episodios.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld, split *seen* | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 82,8 % de exito (pesos del update 2000 de 5308) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 9 y 12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala de episodios; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más en bf16, y en 6-8 GB con cuantización a 4/8 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con LlamaFactory; al ser safetensors estándar, la conversión a GGUF es directa.
- Latencia y throughput: no disponibles en la model card; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld *seen* | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | 4.096 | 82,8 % | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de 7 B (p. ej. variantes de Mistral/Llama-2) | 7 B | 4-8 K | no disponible en la informacion proporcionada | variable | variable |

No se dispone de resultados comparables de otros ajustes ALFWorld en la información proporcionada; la comparación con el modelo base no puede cuantificarse porque la model card no reporta su tasa de éxito en ALFWorld.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.308), no un modelo final; el rendimiento puede no ser el máximo alcanzable con la receta completa.
- Especializado en ALFWorld: el formato de acciones y el dominio doméstico textual están sobrerrepresentados; el rendimiento fuera de ese entorno no está evaluado.
- Riesgo de alucinación y de comandos inválidos fuera de la gramática de ALFWorld, especialmente si se usa como modelo de propósito general.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2, sin evaluación específica.
- Idiomas: no evaluados; el entrenamiento es en inglés (ALFWorld y reflexiones en inglés), por lo que el rendimiento en castellano es incierto.
- Licencia llama3.2: uso comercial permitido bajo los términos de la licencia de Llama 3.2, con obligaciones de atribución y restricciones de la licencia de Meta; conviene revisar la política de uso aceptable antes de producción.
- Contexto limitado a 4.096 tokens en entrenamiento, inferior a los 128 K del modelo base; no se garantiza comportamiento correcto más allá de esa longitud.
- Solo 42 descargas y 0 likes: modelo de investigación con escasa validación comunitaria; no hay informes independientes de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas de experto: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (benchmark): no disponible en la informacion proporcionada
- LlamaFactory: no disponible en la informacion proporcionada
- verl-agent (protocolo de validacion): no disponible en la informacion proporcionada
