# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio de un entrenamiento más largo (paso 2.500 de un total de 5.308 pasos) realizado sobre el entorno ALFWorld, un benchmark de tareas agénticas de manipulación de objetos en mundos textuales. El sufijo del nombre sugiere una variante denominada "MemoSim" con un tamaño de batch de 16 y una estrategia de entrenamiento identificada como "ILSR".

La relevancia de este modelo es limitada y muy específica: no es un modelo de propósito general, sino un artefacto de investigación que documenta un experimento de aprendizaje por refuerzo o imitación sobre tareas de agente. Su utilidad principal es la reproducibilidad de dicho experimento, no el despliegue en producción. El autor indica explícitamente que solo se publican los pesos, y que el estado del optimizador permanece en la máquina de entrenamiento, junto con la configuración exacta, los hashes del dataset y el commit de git en la carpeta `resume/`.

Arquitectónicamente hereda todo del Llama-3.2-3B-Instruct: un transformer decoder-only de 3.606.752.256 parámetros con una ventana de contexto de 128.000 tokens (según las especificaciones del modelo base de Meta). La licencia es la Llama 3.2 Community License, lo que impone restricciones de uso comercial y de redistribución que conviene revisar antes de cualquier utilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base declara 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponibles (heredados del modelo base: principalmente ingles y otros idiomas de Llama 3.2) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Llama-3.2-3B-Instruct, que a su vez es un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No se introduce ninguna modificación arquitectónica conocida; el cambio respecto al modelo base está exclusivamente en los pesos, resultado de un proceso de entrenamiento adicional.

El entrenamiento se realizó sobre el entorno ALFWorld, un conjunto de tareas de agente textual en el que el modelo debe navegar entre habitaciones, recoger objetos y realizar acciones compuestas para alcanzar un objetivo. El nombre del checkpoint indica un schedule de 5.308 pasos con batch size 16, del cual se publica el paso 2.500. La variante "MemoSim" y la etiqueta "ILSR" (probablemente *Imitation Learning with Self-Refinement* o similar) apuntan a una metodología de aprendizaje por imitación o refuerzo con memoria simulada. El repositorio del proyecto (`github.com/patrickamadeus/imagined-experience`) sugiere que el trabajo se enmarca en investigación sobre "experiencia imaginada", es decir, entrenamiento con trayectorias generadas o simuladas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas agénticas en entornos textuales tipo ALFWorld: navegación, manipulación de objetos y planificación multi-paso.
- Soporte de instrucciones en formato chat (el modelo base es Instruct).
- Capacidad multilingüe limitada, heredada del modelo base; no se documentan idiomas adicionales en esta ficha.
- No se documenta soporte explícito de tool calling, function calling, visión ni audio en la información disponible.
- No se documenta un modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Investigación en aprendizaje por refuerzo e imitación sobre entornos textuales: el checkpoint sirve como punto de partida o de comparación en experimentos de agentes que operan en ALFWorld, gracias a que el autor publica la configuración exacta y los hashes del dataset en `resume/`.
- Reproducibilidad de experimentos: al conservar el commit de git y la configuración de entrenamiento, permite replicar el paso 2.500 de un schedule mayor y comparar curvas de aprendizaje.
- Evaluación de estrategias de memoria simulada ("MemoSim"): útil para estudiar cómo afecta la memoria a la planificación multi-paso en tareas de manipulación de objetos.
- Baseline para fine-tuning posterior: al ser un Llama-3.2-3B-Instruct ya adaptado a un dominio agéntico, puede servir como inicialización para tareas similares (WebShop, TextWorld, etc.).
- Estudio de degradación de capacidades generales: permite medir cuánto pierde un modelo de 3B al especializarse en un entorno concreto frente a su versión Instruct original.
- Docencia y demostraciones: útil en cursos o talleres sobre agentes LLM y entornos textuales, siempre que se respete la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits (GGUF Q4_K_M), alrededor de 2,2 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para inferencia en precisión completa; RTX 3090/4080/4070 Ti para cuantización 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. Al ser un safetensors estándar de Llama, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308 | 3,6 B | no disponible (base: 128k) | Llama 3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | Llama 3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa permisiva de tamaño similar |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face | Alternativa permisiva con contexto largo |

La comparación de rendimiento con estos modelos no está disponible, ya que no se han publicado benchmarks para el checkpoint.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.308), no el modelo final del entrenamiento; su rendimiento puede ser inferior al de la versión completa.
- El ajuste fino sobre ALFWorld puede degradar capacidades generales del modelo base (olvido catastrófico), especialmente en tareas ajenas al entorno agéntico.
- No se documentan evaluaciones de sesgo, alucinación ni robustez para este checkpoint.
- La licencia Llama 3.2 impone restricciones: uso comercial permitido con condiciones, obligación de atribución "Built with Llama" y límites en el número de usuarios mensuales para ciertos despliegues.
- El modelo está pensado para investigación en entornos simulados; no debe desplegarse en producción sin una evaluación exhaustiva.
- No se especifican idiomas soportados más allá de los del modelo base; el entrenamiento en ALFWorld es en inglés.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.2500.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
