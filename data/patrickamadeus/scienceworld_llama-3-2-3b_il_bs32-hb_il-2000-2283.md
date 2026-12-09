# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2000.2283

## Resumen

`scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2000.2283` es un ajuste fino completo del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. El modelo está especializado en el entorno interactivo ScienceWorld, un benchmark de razonamiento científico y resolución de tareas en el que un agente debe ejecutar acciones sobre un mundo simulado para completar experimentos. El entrenamiento se realizó mediante imitación de experto (imitation learning, IL) sobre 38.119 trayectorias expertas liberadas, con una única muestra por estado y el historial completo de la conversación.

Se trata de un snapshot intermedio: los pesos corresponden al paso 2.000 de un total de 2.283 pasos planificados, lo que equivale aproximadamente a 1,68 épocas sobre el conjunto de 38.119 filas. El modelo base aporta una arquitectura transformer decoder-only de 3.606.752.256 parámetros y una ventana de contexto de 128.000 tokens (característica de la familia Llama 3.2), aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens.

La relevancia de este checkpoint es acotada: se trata de un artefacto de investigación con 30 descargas y sin likes, orientado a evaluar el rendimiento de agentes basados en modelos pequeños en entornos de razonamiento científico. El autor reporta una tasa de éxito del 76,5% en el conjunto de test de ScienceWorld de AgentGym (200 partidas, 30 rondas, temperatura 0,4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; entrenado con 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (heredados del modelo base, principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de entrenamiento | SFT con LlamaFactory, full fine-tune |
| Etapas | IL (imitation learning) sobre trayectorias expertas |
| Checkpoint | paso 2.000 de 2.283 |
| Batch efectivo | 32 filas por paso |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA ni QLoRA) del checkpoint instruct de Llama 3.2 3B, que emplea una arquitectura transformer decoder-only con atención agrupada (GQA) y RoPE. El entrenamiento se realizó con LlamaFactory en modo SFT, tasa de aprendizaje 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, AdamW de 8 bits paginado, longitud máxima de 4.096 tokens y semilla 0. La etapa 1 (IL) se inicializó desde `meta-llama/Llama-3.2-3B-Instruct` y consumió 38.119 filas de trayectorias expertas, una muestra por estado con el historial completo (denominado D-133 en la nomenclatura del autor).

El nombre del checkpoint codifica el esquema de entrenamiento: `<benchmark>_<model>_<ARM>_bs<batch>_<LABEL>.<paso>.<pasos_totales>`. Al ser un snapshot a mitad de schedule (2.000 < 2.283), los pesos no corresponden al modelo final. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.); el interés técnico reside en el pipeline de imitación de experto sobre un entorno de agente con observaciones y acciones textuales.

## Capacidades

- Generación de texto y razonamiento en el dominio de ScienceWorld: interpretar observaciones del entorno y emitir acciones válidas.
- Razonamiento multi-paso orientado a agentes: el modelo ha sido entrenado con historiales completos, por lo que maneja secuencias de estado-acción encadenadas.
- Seguimiento de instrucciones heredado del modelo base instruct de Llama 3.2 3B.
- Capacidad multilingüe limitada: no se documenta; presumiblemente hereda el sesgo hacia el inglés del modelo base.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking explícito.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación en agentes sobre entornos simulados: usar el modelo como política de imitación en ScienceWorld para reproducir los resultados reportados (76,5% de éxito) y servir de baseline frente a otros métodos (RL, prompting).
- Evaluación de imitación de experto a pequeña escala: comparar el rendimiento de un fine-tune completo de 3B frente a modelos mayores en tareas de razonamiento científico estructurado.
- Generación de acciones en pipelines de agentes con observaciones textuales: el modelo puede integrarse en un bucle de agente que reciba el estado del entorno y devuelva la siguiente acción, aprovechando el formato de historial completo con el que fue entrenado.
- Estudio de currículos y schedules de entrenamiento: al ser un snapshot intermedio (2.000/2.283), permite analizar la evolución del rendimiento a lo largo del schedule y comparar con el checkpoint final.
- Base para ajuste posterior en dominios científicos: al ser un full fine-tune sobre Llama 3.2 3B-Instruct, puede servir como punto de partida para SFT adicional en tareas de laboratorio o simulación.
- Reproducibilidad de experimentos de AgentGym: el modelo permite replicar las condiciones del benchmark (200 partidas de test y 139 no vistas, 30 rondas, temperatura 0,4) y validar la infraestructura de evaluación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test + 139 no vistas) | Tasa de éxito, 30 rondas, temperatura 0,4 | 76,5 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 3,6-4 GB de pesos; en 4 bits: alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contextos de hasta 4.096 tokens.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores en bf16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), Transformers con accelerate.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6B | 128k (entrenado a 4k) | llama3.2 | ScienceWorld (IL) | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Instrucciones generales | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Instrucciones generales | Hugging Face, ampliamente disponible |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Instrucciones generales | Hugging Face, ampliamente disponible |

La comparación directa con alternativas no especializadas es limitada: este checkpoint está entrenado exclusivamente para ScienceWorld y no se han publicado resultados en benchmarks generales. Frente a los modelos base de su categoría, su ventaja es el rendimiento específico en el entorno de agente; su desventaja es la ausencia de evaluación general y su naturaleza de snapshot intermedio.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 2.000 de 2.283): no es el modelo final del schedule y su rendimiento puede diferir del checkpoint completo.
- Especialización estrecha: entrenado solo con trayectorias de ScienceWorld; el rendimiento fuera de ese dominio no está evaluado y probablemente sea inferior al del modelo base.
- No se han publicado evaluaciones de sesgos, alucinación ni robustez; se heredan los riesgos del modelo base Llama 3.2 3B.
- Idiomas: no se documenta; el entrenamiento con datos de ScienceWorld (en inglés) puede degradar el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Meta antes de cualquier despliegue en producción.
- Tamaño de contexto efectivo limitado a 4.096 tokens durante el entrenamiento, aunque el modelo base soporte 128k; no se garantiza buen rendimiento con contextos más largos.
- Sin datos de latencia ni throughput: no apto para planificación de producción sin benchmarks propios.
- Repositorio con muy poca tracción (30 descargas, 0 likes): no hay validación comunitaria ni issues documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-hB_IL.2000.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
- ScienceWorld (entorno): no disponible en la informacion proporcionada
- AgentGym (benchmark): no disponible en la informacion proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la informacion proporcionada
