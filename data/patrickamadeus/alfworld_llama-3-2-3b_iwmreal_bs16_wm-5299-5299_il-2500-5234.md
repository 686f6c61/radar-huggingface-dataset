# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno ALFWorld (tareas domésticas de TextWorld), publicado por el usuario `patrickamadeus` dentro del proyecto `imagined-experience`. El modelo corresponde al paso 2.500 de un plan de 5.234 actualizaciones de la segunda etapa de entrenamiento, tras una primera etapa de modelado del mundo (*world model*) de 5.299 pasos.

El objetivo del entrenamiento es que el modelo opere como agente en ALFWorld: primero aprende a predecir la siguiente observación a partir de un estado y una acción (84.780 filas de *world model*), y después se ajusta con 21.335 filas expertas de `osunlp/early-experience` (ALFWorld `expert_sft.jsonl`). El autor reporta una tasa de éxito de 64,8 sobre 128 episodios del split *seen* con 50 pasos y temperatura 0,4.

Es un artefacto de investigación con 28 descargas y sin *likes*, no un modelo de propósito general: los pesos son únicamente el checkpoint, sin estado del optimizador, y la licencia heredada es `llama3.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors en bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (heredados del modelo base; no se documenta evaluación multilingüe) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamaño del repo: 7,2 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de Llama 3.2 con 3,6 B de parámetros, ajustada completamente (no LoRA) con LlamaFactory SFT. Hiperparámetros declarados: learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, paged AdamW 8-bit, longitud máxima 4.096 tokens y semilla 0. Cada paso equivale a una actualización del optimizador con 16 filas efectivas (batch 16).

El entrenamiento consta de dos etapas secuenciales documentadas en el nombre del repositorio:

- **Etapa 1 (`WM.5299.5299`)**: modelado del mundo con 84.780 filas de tipo (estado, acción) → siguiente observación real, compuestas por transiciones expertas y alternativas propuestas por `Llama-3.2-3B-Instruct` con su resultado real. 5.299 pasos = 1,00 época completa. Inicializada desde `meta-llama/Llama-3.2-3B-Instruct`.
- **Etapa 2 (`IL.2500.5234`)**: *imitation learning* sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El checkpoint publicado es una instantánea del paso 2.500 de un plan de 5.234 (1,87 épocas sobre el conjunto experto), inicializada desde la etapa anterior.

No se documenta RLHF, DPO ni decodificación especulativa. El autor indica que el estado del optimizador permanece en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en ALFWorld: manipulación de objetos domésticos y navegación por habitaciones mediante acciones textuales.
- Predicción de la siguiente observación dado un estado y una acción (capacidad de *world model* entrenada en la etapa 1).
- Seguimiento de instrucciones en formato de conversación instruct (heredado del modelo base).
- Ventana de contexto de 4.096 tokens, suficiente para trayectorias cortas de ALFWorld (50 pasos en la evaluación reportada).
- Soporte de *tool calling* / *function calling*: no disponible de forma explícita; no se documenta en la model card.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo *thinking* explícito: no disponible.

## Casos de uso

- **Evaluación de agentes en ALFWorld**: uso directo como política entrenada para resolver tareas domésticas del benchmark; el autor reporta 64,8 % de éxito en 128 episodios del split *seen* con 50 pasos y temperatura 0,4, lo que permite reproducir la línea base del proyecto `imagined-experience`.
- **Generación de datos sintéticos de transiciones**: al estar entrenado como *world model*, puede proponer observaciones plausibles para pares (estado, acción), útiles para aumentar datasets de planificación en entornos TextWorld antes de validar con el simulador real.
- **Investigación en *imitation learning* con checkpoints intermedios**: al ser una instantánea del paso 2.500 de 5.234, sirve para estudiar curvas de aprendizaje y comparar el efecto de la etapa de *world model* frente al ajuste directo sobre expertos.
- **Reproducción de experimentos de *imagined experience***: el repositorio incluye configuración, hashes y commit en `resume/`, lo que permite reproducir exactamente el entrenamiento en un entorno de investigación con GPU única de 24 GB o superior.
- **Prototipado de agentes textuales de bajo coste**: con 3,6 B de parámetros cabe en GPU de consumo en bf16 o cuantizado, adecuado para iterar políticas de agente en entornos simulados antes de escalar a modelos mayores.
- **Análisis de fallos en planificación de tareas**: la ventana de 4.096 tokens y la evaluación a 50 pasos permiten registrar trayectorias completas y diagnosticar errores de acción u observación en tareas domésticas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 64,8 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 2.500 de 5.234 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 9 y 10 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada cuantizado a 8 bits: en torno a 4 GB de pesos; a 4 bits, alrededor de 2,5 GB de pesos (no se publican variantes cuantizadas oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para entrenamiento o inferencia con lote grande; RTX 3090/4080 con 16-24 GB son suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090 y equivalentes con al menos 10 GB libres en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (mediante GGUF) y transformers con `AutoModelForCausalLM`. El repo no incluye archivos GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_...` | 3,6 B | 4.096 | 64,8 % exito (*seen*, 128 episodios) | llama3.2 | Hugging Face, 28 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128.000 (nominal) | no disponible en la informacion | llama3.2 | Hugging Face, ampliamente disponible |
| `osunlp/early-experience` (modelos del dataset experto) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de otros agentes ALFWorld de 3 B en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.234): el rendimiento puede mejorar o degradarse respecto al modelo final de la etapa 2, que no se publica aquí.
- Entrenado específicamente para ALFWorld; fuera de ese dominio el comportamiento puede degradarse respecto al `Llama-3.2-3B-Instruct` original.
- No se documentan evaluaciones multilingües ni de sesgo; los sesgos heredados del modelo base no están caracterizados.
- Riesgo de alucinación en las predicciones del *world model*: el modelo puede generar observaciones plausibles pero incorrectas, por lo que no debe usarse como sustituto del simulador real en producción.
- Licencia `llama3.2`: impone restricciones de uso comercial y obligaciones de atribución y política aceptable de Llama; es necesario revisar los términos antes de cualquier despliegue comercial.
- Contexto efectivo limitado a 4.096 tokens en entrenamiento, aunque el modelo base soporta ventanas mayores; no se garantiza el comportamiento más allá de esa longitud.
- El repositorio no incluye estado del optimizador ni scripts de conversión a GGUF; la reproducibilidad depende del repositorio `imagined-experience` y de los hashes en `resume/`.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K), por lo que no es posible estimar su calidad fuera de ALFWorld.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
