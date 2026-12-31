# steampunque/Muse-Glimmer-1.5-30B-MP-GGUF

## Resumen
Muse-Glimmer-1.5-30B-MP-GGUF es una cuantización GGUF de precisión mixta del modelo base Muse-Glimmer-1.5-30B, publicado por el usuario steampunque sobre el modelo original de meta-models. Se trata de un modelo denso de 30B con capacidades de visión, presentado como modelo RL conversacional, y esta release concreta implementa una cuantización por capas con distintos niveles (desde Q4_K hasta Q6_K, con embeddings y salida en Q6_K) diseñada para caber completamente en una GPU de 24 GB de VRAM dejando margen para la torre de visión y el contexto.

La aportación principal de esta ficha no es el modelo en sí, sino el esquema de cuantización mixta (`Q4_E_H`): el autor asigna niveles de cuantización distintos a cada capa y a cada tensor (Q, K, V, O, SSM, FFN) con el objetivo de maximizar la tasa de acierto en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. El repositorio incluye además asistentes para decodificación especulativa (DFLASH2) y una cuantización específica para la torre de visión (`mmproj`).

El resultado es un paquete de 47,7 GB de repo con un artefacto principal de aproximadamente 17,6 GB (Q4_E_H) frente a los 19,2 GB de un Q4_K_M estándar, con una perplejidad reportada de 6,9. Es relevante ahora porque permite ejecutar localmente un modelo de 30B con visión y razonamiento en hardware de consumo de gama alta, con aceleración especulativa opcional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base se describe como denso con capacidades de visión y componentes SSM (según los tipos de capa del esquema de cuantización) |
| Parámetros totales | El nombre del modelo indica 30B; los metadatos del Hub reportan 2.772.159.744 parámetros en los pesos completos |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF mixta por capas: Q4_K, Q5_K, Q6_K, Q8_0 y F16; esquema principal `Q4_E_H` (mínimo Q4_K, embeddings y salida Q6_K); asistentes en Q4_E_H y Q3_E_H; torre de visión en `MP E` (F16/Q8_0/Q6_K) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye fichero `mmproj` para visión) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B, de meta-models, se describe en la model card como un modelo denso con entrenamiento por refuerzo (RL) y capacidad de visión: puede procesarse junto con sus capas de proyector multimedia para aceptar entradas de imagen y texto y generar texto. El esquema de cuantización revela la presencia de tipos de tensor de atención (`attn_q`, `attn_k`, `attn_v`, `attn_o`), bloques SSM y capas FFN con proyecciones `ffn_g`, `ffn_u` y `ffn_d`, lo que apunta a una arquitectura híbrida con atención y componentes de espacio de estados. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni detalle de las etapas de RL (RLHF/DPO).

La innovación de esta release reside en la cuantización: el autor define un mapa de tipos de tensor por capa (52 capas indexadas de 0 a 51) que asigna Q5_K a las capas iniciales, Q4_K con distintos grados de bits por tensor en el cuerpo del modelo y Q5_K/Q6_K en las capas finales, con fusión de QKV controlada por el mapa `V`. La actualización del 21/12/2026 cambió los embeddings de Q5_K a Q6_K, sacrificando una promp ambigua del set de evaluación pero estabilizando la generación de código. Para la torre de visión se usa una cuantización de aproximadamente Q8_0 bits por peso (Q6_K mayoritario, con capas iniciales en F16 y finales en Q6_K/F16) sin pérdida de rendimiento apreciable frente a F16 según las pruebas del autor.

## Capacidades
- Generación de texto conversacional en formato multimodal (texto e imagen de entrada).
- Procesamiento de imágenes mediante la torre de visión y el fichero `mmproj` incluido en el repositorio.
- Razonamiento y resolución de problemas, evaluado por el autor sobre un conjunto curado de prompts de razonamiento con muestreo greedy.
- Generación de código estable según las pruebas del autor tras el cambio a embeddings Q6_K.
- Decodificación especulativa mediante el asistente DFLASH2, que según el autor aproximadamente duplica la tasa de generación.
- Soporte de asistentes alternativos cuantizados (Q4_E_H de 1,6 GB y Q3_E_H de 1,2 GB) con rendimiento similar.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Multilingüismo: no disponible.

## Casos de uso
- Inferencia local en GPU de consumo: el esquema Q4_E_H ocupa unos 17,6 GB, permitiendo cargar el modelo completo en una GPU de 24 GB junto con la torre de visión y una ventana de contexto razonable, sin descarga parcial a CPU.
- Asistente de razonamiento con contexto de imagen: el `mmproj` permite consultas sobre capturas, diagramas o documentos escaneados sin depender de API externas, útil en entornos con requisitos de privacidad.
- Generación de código en estación de trabajo: el autor reporta rendimiento sólido en generación de código tras el ajuste de embeddings; encaja en flujos de autocompletado o revisión local con llama.cpp.
- Aceleración de throughput con especulación: combinando el modelo con el asistente DFLASH2 se puede aproximadamente duplicar la tasa de generación en servidores con VRAM holgada (el asistente añade 1,5 GB y unos 84k tokens de KV en F16, por lo que conviene reservar memoria).
- Evaluación comparativa de cuantizaciones: el repositorio documenta el mapa de capas y la tabla de tamaño/PPL, lo que permite reproducir el esquema y estudiar el impacto de Q4_K frente a Q5_K en tareas de razonamiento.
- Despliegue en entornos con licencia permisiva: la licencia Apache-2.0 del modelo base facilita su uso en productos comerciales, siempre que se respeten las condiciones de dicha licencia.
- Investigación sobre cuantización mixta por tensor: los mapas `Q4_E_H`, `Q3_E_H` y el de visión son artefactos publicados que pueden reutilizarse como referencia metodológica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta perplejidad y tamaño comparados con el cuantizado estándar de ggml:

| Cuantización | Tamaño | PPL | Comentario |
|---|---|---|---|
| Q4_K_M | 19,2e9 | no disponible | Cuantización estándar de ggml.org |
| Q4_E_H | 17,6e9 | 6,9 | Definición de capas extendida, precisión mixta, embeddings Q6_K y salida Q6_K |

El autor también señala que la cuantización de la torre de visión se sitúa en torno a Q8_0 bits por peso sin pérdida de rendimiento frente a F16 en un pequeño conjunto de prompts.

## Requisitos de hardware
- VRAM para el modelo principal: aproximadamente 17,6 GB con el esquema Q4_E_H; el autor lo dimensiona para carga completa en 24 GB de VRAM dejando hueco a la torre de visión y al contexto.
- Torre de visión: cuantización específica de tamaño no detallado explícitamente, pero incluida en el margen de 24 GB; la referencia menciona ~Q8_0 bpw.
- Asistente especulativo DFLASH2: 1,5 GB cuantizado y aproximadamente 84k tokens de KV en F16; el asistente Q3_E_H ocupa 1,2 GB frente a los 1,6 GB del Q4_E_H.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga completa del modelo principal; GPUs de 32-48 GB (A6000, L40S, A100 40/80 GB, H100, RTX 6000 Ada) para mayor contexto, torre de visión y especulación combinados. No se recomienda para GPUs de 16 GB salvo con descarga parcial a memoria del sistema.
- Cabe en GPU de consumo: sí, en modelos de 24 GB de VRAM; no en 16 GB o inferiores sin offload.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF), gestores basados en GGUF; el repositorio indica compatibilidad con endpoints. No se menciona soporte específico de vLLM, TGI o SGLang.
- Latencia y throughput: no se publican cifras absolutas; el autor indica que el asistente DFLASH2 aproximadamente duplica la tasa de generación del modelo principal.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MP-GGUF (Q4_E_H) | ~30B nominales (metadatos: 2.772.159.744) | no disponible | PPL 6,9 en su propia cuantización | Apache-2.0 | Hugging Face, GGUF |
| Muse-Glimmer-1.5-30B (original de meta-models) | 30B | no disponible | no disponible | no disponible en la información | Hugging Face |
| Muse-Glimmer-1.5-30B Q4_K_M (ggml.org) | 30B | no disponible | PPL no disponible; tamaño 19,2e9 | Apache-2.0 (por herencia del modelo base) | GGUF estándar |
| Qwen4 35B A3B | 35B (A3B) | no disponible | no disponible | no disponible en la información | Citado en la model card como referencia |

La comparativa se limita a los artefactos citados en la propia model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias
- Los metadatos del Hub indican 2.772.159.744 parámetros, muy por debajo de los 30B que sugiere el nombre; conviene verificar el tamaño real del modelo base antes de planificar el despliegue.
- La evaluación de calidad se hizo sobre un conjunto pequeño y curado de prompts con muestreo greedy, no sobre benchmarks públicos; el perfil real de rendimiento puede diferir.
- El autor reconoce que un prompt ambiguo del set falla con los embeddings Q6_K, aunque atribuye el fallo previo a un acierto por razonamiento incorrecto.
- La cuantización mixta es sensible al esquema de capas: usar esquemas distintos de `Q4_E_H` puede degradar el razonamiento o la estabilidad de generación.
- El asistente DFLASH2 consume 1,5 GB adicionales y unos 84k tokens de KV en F16, lo que reduce el contexto disponible y puede provocar OOM en GPUs de 24 GB con contextos largos.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo.
- La licencia Apache-2.0 del artefacto deriva del modelo base; conviene revisar los términos del repositorio original de meta-models.
- No se especifica la longitud de contexto máxima ni si el modelo soporta herramientas o razonamiento multi-paso, por lo que conviene validarlo antes de usarlo en pipelines de agentes.
- La model card contiene referencias a otros modelos y ajustes internos del autor (por ejemplo, Qwen4 35B A3B y Qwen3-4) que no forman parte de este modelo y no deben interpretarse como documentación oficial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/steampunque/Muse-Glimmer-1.5-30B-MP-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
