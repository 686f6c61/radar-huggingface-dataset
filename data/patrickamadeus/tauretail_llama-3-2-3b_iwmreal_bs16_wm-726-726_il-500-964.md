# patrickamadeus/tauretail_Llama-3.2-3B_IWMreal_bs16_WM.726.726_IL.500.964

## Resumen

tauretail_Llama-3.2-3B_IWMreal_bs16_WM.726.726_IL.500.964 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus. No es un modelo de proposito general: es un checkpoint intermedio de un experimento de investigacion sobre agentes conversacionales orientados a tareas de retail, entrenado especificamente para el benchmark tau-bench retail. El nombre codifica el pipeline de entrenamiento: dos etapas secuenciales sobre el modelo base, una primera de "world model" (726 pasos completos sobre 11.603 filas) y una segunda de imitacion de experto (snapshot en el paso 500 de 964).

El modelo resuelve un problema concreto: mejorar la capacidad de un Llama-3.2-3B-Instruct para ejecutar tareas de atencion al cliente en retail (devoluciones, cambios, consultas de pedidos) dentro del entorno tau-bench, donde el agente debe interactuar con un cliente simulado y con herramientas de backend. La innovacion metodologica es el uso de filas de "world model" (transiciones estado-accion-observacion reales) antes del ajuste por imitacion de trayectorias expertas.

Es relevante como artefacto de investigacion reproducible: el autor publica los pesos exactos en un paso intermedio, junto con hashes de dataset y el commit de git en el repositorio `resume/`, lo que permite reproducir o continuar el entrenamiento. No esta pensado como modelo de produccion ni como sustituto del Llama-3.2-3B-Instruct original. El resultado reportado es de 23,9% de exito en tau-bench retail (pass^1) con los pesos del paso 500 de 964, es decir, un checkpoint no finalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128K |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parametros, y aplica un ajuste fino completo (no LoRA) con LlamaFactory SFT. Hiperparametros: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW 8-bit, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas. La etapa 1 (`WM.726.726`) entrena sobre 11.603 filas de "world model": pares (estado, accion) mapeados a la observacion real siguiente, construidos a partir de transiciones expertas y de alternativas propuestas por el propio Llama-3.2-3B-Instruct con sus resultados reales. Se ejecutan 726 pasos con batch efectivo de 16, equivalentes a 1,00 epoch. La etapa 2 (`IL.500.964`) entrena sobre 4.838 trayectorias de retail del dataset APIGen-MT-5k (semilla 0), limpiadas y replicadas en tau-bench, una fila por respuesta del agente. El schedule completo es de 964 pasos (1,65 epochs sobre 4.838 filas) y los pesos publicados corresponden al paso 500, es decir, un snapshot intermedio. El autor no documenta RLHF ni DPO; el ajuste es puramente supervisado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno en el dominio de retail (devoluciones, cambios, cancelaciones, consultas de pedidos).
- Ejecucion de tareas de agente con llamadas a herramientas dentro del entorno tau-bench (API de retail simulada).
- Modelado de transiciones estado-accion-observacion gracias a la etapa de world model, lo que puede mejorar la planificacion a corto plazo en entornos con feedback.
- Capacidades heredadas del Llama-3.2-3B-Instruct base (codigo, matematicas, multilingue), aunque no se han evaluado ni documentado tras el ajuste.
- No se documenta soporte explicito de thinking mode, vision ni audio.

## Casos de uso

- Investigacion en agentes de retail: reproducir el experimento de world model + imitacion sobre tau-bench retail usando los pesos del paso 500 y el configuracion de `resume/` para continuar el entrenamiento hasta el paso 964.
- Estudio de checkpoints intermedios: comparar el rendimiento del paso 500 frente al modelo base y frente al checkpoint final para analizar la dinamica de aprendizaje de tareas de agente.
- Generacion de datos sinteticos de interaccion: usar el modelo para proponer alternativas de accion en entornos de retail que luego se validan contra el entorno real, replicando el pipeline de la etapa 1.
- Evaluacion de robustez de agentes: someter el modelo a las 115 tareas de test de tau-bench retail con cliente simulado para medir pass^1 y pass^4.
- Baseline para ajustes posteriores: servir como punto de partida para fine-tunes con DPO o RLHF sobre tareas de atencion al cliente.
- Analisis de fallos en agentes: inspeccionar trayectorias generadas por un modelo de 3B en tareas de retail para identificar modos de error tipicos (alucinacion de herramientas, loops de accion).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas test, 4 trials, 30 pasos de agente, temperatura 0) | exito (pass^1) | 23,9% |

El resultado corresponde a los pesos del paso 500 de 964, no al checkpoint final. El cliente simulado es Qwen3.8-27B-FP8 local (referencia D-140). No se han publicado resultados comparativos con el modelo base ni con el checkpoint final en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos, mas overhead de activaciones y KV cache; en la practica, 10-12 GB para contextos de 4K.
- VRAM estimada en cuantizacion 8-bit: alrededor de 4 GB; en 4-bit, alrededor de 2,5 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40GB o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 3060 12GB, RTX 4070, RTX 4090 y similares con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (requiere conversion). El repo solo contiene safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_IWMreal (este) | 3,6B | 4.096 (entrenamiento) | 23,9% pass^1 (paso 500) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | no disponible en la informacion | llama3.2 | Hugging Face |
| Qwen3.8-27B-FP8 (cliente simulado del experimento) | 27B | no disponible | no aplica (rol de cliente) | no disponible | no disponible |

No se dispone de resultados de tau-bench retail para el modelo base ni para alternativas de 3B en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 964, por lo que el modelo no ha completado su schedule de entrenamiento y su rendimiento no representa el del ajuste final.
- Dominio muy restringido: entrenado exclusivamente sobre tau-bench retail; el rendimiento fuera de tareas de retail es desconocido y probablemente degradado respecto al modelo base.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo del contexto nativo de 128K del Llama-3.2-3B-Instruct.
- Riesgo de alucinacion en llamadas a herramientas y en la seleccion de acciones, comun en modelos de 3B en entornos de agente.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la licencia de Meta, con obligaciones de atribucion y restricciones de uso; revisar el texto completo antes de produccion.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad.
- El resultado de 23,9% de exito es bajo en terminos absolutos; no es adecuado como sistema de atencion al cliente en produccion sin un ajuste adicional y evaluacion exhaustiva.
- El cliente simulado Qwen3.8-27B-FP8 condiciona los resultados; cambiar el cliente invalida la comparacion con el numero reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_IWMreal_bs16_WM.726.726_IL.500.964
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Referencia de tau-bench: no disponible en la informacion proporcionada
- Referencia de APIGen-MT-5k: no disponible en la informacion proporcionada
