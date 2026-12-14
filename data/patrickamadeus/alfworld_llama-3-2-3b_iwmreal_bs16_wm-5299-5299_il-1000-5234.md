# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1000.5234

## Resumen

`patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1000.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a tareas de manipulación de objetos en el hogar del benchmark ALFWorld (TextWorld). Lo publica el usuario `patrickamadeus` como parte del proyecto `imagined-experience`, un experimento de investigación sobre aprendizaje con "experiencia imaginada" (world models + imitación de experto). No es un modelo generalista: es un checkpoint de investigación entrenado específicamente para actuar como agente en entornos textuales de ALFWorld.

El entrenamiento se organiza en dos etapas secuenciales: primero un "world model" (WM) que aprende transiciones `(estado, acción) -> siguiente observación` sobre 84.780 filas, y después una etapa de imitación (IL) sobre 21.335 filas expertas liberadas de ALFWorld. El checkpoint publicado corresponde al paso 1.000 de una agenda de 5.234 pasos en la segunda etapa, es decir, un snapshot intermedio (0,75 épocas) y no el modelo final del run. El interés radica en que documenta de forma muy granular el proceso de entrenamiento (nombres de etapa, hashes, configuración) y reporta un 68,8 % de éxito en 128 episodios del split *seen* de ALFWorld, una métrica directamente comparable con otros agentes textuales.

Al ser un derivado de Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta y la licencia Llama 3.2, pero su uso previsto es el de agente de planificación en entornos textuales, no el de asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 (~3,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; el modelo base soporta más, pero no se documenta aquí) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se divide en dos etapas encadenadas:

- **Etapa 1 — World model (WM)**: 84.780 filas de transiciones `(estado, acción) -> siguiente observación` real, compuestas por transiciones de experto más alternativas propuestas por el propio Llama-3.2-3B-Instruct con sus resultados reales. Se ejecutan 5.299 pasos (1,00 época) con batch efectivo de 16 filas.
- **Etapa 2 — Imitación de experto (IL)**: 21.335 filas expertas liberadas de ALFWorld (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`). La agenda completa son 5.234 pasos; el checkpoint publicado está en el paso 1.000 (0,75 épocas), por lo que es un snapshot intermedio.

No se documenta innovación arquitectónica propia: el interés técnico está en el procedimiento de entrenamiento (world model seguido de imitación) y en la trazabilidad del run (`NR_RUN=srralfiwm`, rama `repro/srreal`, configs y hashes en `resume/`). No hay mención a RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto en el dominio de ALFWorld: planificación de acciones sobre objetos del hogar (buscar, coger, calentar, limpiar, colocar, etc.) a partir de observaciones textuales.
- Modelado del entorno: la etapa WM le permite predecir la siguiente observación dado un estado y una acción, útil para planificación con "experiencia imaginada".
- Razonamiento multi-paso en episodios largos (hasta 50 pasos por episodio en la evaluación reportada).
- Soporte de tool calling / function calling: no documentado específicamente; el modelo base Llama 3.2 lo soporta, pero no se verifica en este fine-tune.
- Capacidades multilingües: no documentadas en la model card.
- Modo "thinking": no disponible (no se menciona etiquetas think ni razonamiento explícito).
- Visión y audio: no disponibles.

## Casos de uso

- **Evaluación de agentes en ALFWorld**: usar el checkpoint como política de agente en el split *seen* con la configuración de evaluación del autor (128 episodios, 50 pasos, temperatura 0,4) para reproducir el 68,8 % de éxito reportado.
- **Investigación en world models para agentes**: aprovechar la etapa WM para predecir transiciones y comparar planificación real frente a planificación con rollouts imaginados en tareas de TextWorld.
- **Línea base para experimentos de imitación de experto**: servir como referencia intermedia (paso 1.000 de 5.234) para estudiar curvas de aprendizaje en SFT sobre datos expertos de ALFWorld.
- **Generación de datos sintéticos de transiciones**: dado un estado y una acción, generar la siguiente observación plausible para aumentar datasets de entrenamiento de agentes textuales.
- **Estudio de reproducibilidad en fine-tuning**: el repo incluye configuración, hashes de dataset y commit de git en `resume/`, lo que permite auditar exactamente cómo se obtuvo el checkpoint en un pipeline de CI de investigación.
- **Prototipado de agentes de manipulación doméstica en texto**: integrar el modelo en un bucle de agente (observación -> acción -> nueva observación) para validar arquitecturas de planificación antes de pasar a entornos con gráficos o robótica.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 68,8 % | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 1.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bf16, aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en cuantización 8-bit, en torno a 4 GB; en 4-bit, alrededor de 2,5 GB (estimaciones basadas en 3,6 mil millones de parámetros, no publicadas por el autor).
- **GPU recomendadas**: A100 40 GB, H100, L40S o similares para evaluación a gran escala; RTX 4090 o RTX 3090 para inferencia en bf16 con contexto de 4.096 tokens.
- **Consumer GPU**: cabe en GPUs de 8 GB o más en cuantización 4/8-bit (RTX 3060 Ti, RTX 4060, RTX 4070); en bf16 completo requiere 12-16 GB.
- **Opciones de despliegue**: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`. El repo solo publica safetensors.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`alfworld_Llama-3.2-3B_IWMreal_...`) | 3,6 B | 4.096 (entrenamiento) | 68,8 % (128 episodios) | llama3.2 | Hugging Face, safetensors |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,6 B | 128 K (oficial) | no disponible en ALFWorld sin fine-tune | llama3.2 | Hugging Face |
| Agentes ALFWorld basados en LLM de mayor tamaño (p. ej. GPT-4, Llama-70B) | >70 B o propietarios | variable | no disponible en la información proporcionada | variable | variable |

No se dispone de comparativas cuantitativas publicadas con otros modelos del mismo tamaño en ALFWorld dentro de la información proporcionada.

## Limitaciones y advertencias

- **Checkpoint intermedio**: los pesos corresponden al paso 1.000 de una agenda de 5.234 pasos en la etapa IL (0,75 épocas); no es el modelo final del run y su rendimiento puede mejorar con el entrenamiento completo.
- **Dominio muy restringido**: entrenado exclusivamente para ALFWorld/TextWorld; el rendimiento fuera de ese dominio no está documentado y previsiblemente degrada respecto al modelo base.
- **Riesgo de alucinación en observaciones**: la etapa WM predice observaciones plausibles, no necesariamente verdaderas; en planificación real puede generar transiciones inexistentes si se usa como simulador.
- **Licencia Llama 3.2**: uso comercial permitido bajo la Llama 3.2 Community License, con obligaciones de atribución y restricciones de la política de uso aceptable de Meta; conviene revisar los términos antes de producción.
- **Sesgos**: heredados del modelo base y de los datasets de ALFWorld y `osunlp/early-experience`; no se documenta análisis de sesgo.
- **Idiomas**: no documentados; el entrenamiento y los datos de ALFWorld son en inglés.
- **Tool calling y agentes genéricos**: no verificados en este fine-tune; la model card no reporta evaluaciones fuera de ALFWorld.
- **Reproducibilidad**: el optimizador no se publica (queda en la máquina de entrenamiento); solo se comparten pesos y configuración en `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.1000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto ALFWorld: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Documentación de convención de nombres: `HF_UPLOAD.md` en el repositorio del proyecto
- Paper de ALFWorld: no disponible en la información proporcionada
