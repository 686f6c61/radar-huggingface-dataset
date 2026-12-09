# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287

## Resumen

`scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. El modelo está entrenado sobre el conjunto de datos `osunlp/early-experience` para la tarea de agente en el entorno ScienceWorld, un benchmark de razonamiento científico interactivo en el que el modelo debe ejecutar acciones dentro de un mundo simulado de experimentos. El nombre codifica la receta exacta: benchmark `scienceworld`, modelo base Llama-3.2-3B, variante `SR` (self-reflection con filas de experto y filas de reflexión liberadas), batch efectivo de 32 filas y una única etapa de entrenamiento `ILSR` completada en 2.287 pasos sobre 73.184 filas (una época).

Se trata de un artefacto de investigación con muy poca tracción (30 descargas, 0 likes en el momento de la consulta) y sin model card orientada a uso general: la documentación disponible describe únicamente la receta de entrenamiento y los resultados en el benchmark ScienceWorld. No hay información sobre idiomas soportados, pipeline declarado ni evaluación fuera de esa tarea.

Por su tamaño (3.212.749.824 parámetros reales según los pesos safetensors) y su licencia Llama 3.2, es relevante para quienes investigan agentes de razonamiento científico y ajuste fino con datos de auto-reflexión, pero no está pensado como modelo de propósito general. El autor menciona explícitamente que la regla de calcular la pérdida solo sobre la última respuesta de cada fila es la causa de un resultado bajo, y remite a un modelo "allturns" como alternativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento (contexto nativo de Llama 3.2 3B: 131.072 tokens, no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.212.749.824 parámetros. El entrenamiento se realizó con LlamaFactory en modalidad SFT, con learning rate 5e-6, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 32 filas por paso de optimizador y la etapa `ILSR` se completó en 2.287 pasos, equivalentes a 1,00 épocas sobre 73.184 filas.

Los datos provienen de `osunlp/early-experience` y la variante `SR` combina 38.119 filas de experto de un paso con 35.065 filas de reflexión liberadas, mezcladas y barajadas. Una decisión técnica destacable es que la pérdida se calcula únicamente sobre la última respuesta de cada fila; el autor señala que esta regla es la causa del resultado bajo en ScienceWorld y remite a un modelo "allturns" entrenado con todas las intervenciones. No se documentan innovaciones arquitectónicas adicionales: no hay decodificación especulativa, atención lineal ni modificaciones estructurales respecto al modelo base.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino está orientado a la tarea ScienceWorld y puede degradar el comportamiento general.
- Ejecución de acciones en entornos interactivos de texto: el entrenamiento sobre ScienceWorld implica emitir comandos de acción válidos dentro de un mundo simulado.
- Auto-reflexión sobre experiencias previas: la variante `SR` incorpora filas de reflexión en el dataset, de modo que el modelo ha visto ejemplos de razonamiento sobre sus propias trayectorias.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; el modelo base lo soporta, pero no hay verificación tras el ajuste.
- Capacidades multilingües: no disponibles; la model card no documenta idiomas y el dataset de entrenamiento es en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes para ScienceWorld: el modelo puede integrarse como política de acción en el entorno ScienceWorld para reproducir los resultados reportados (24,0 de éxito en la prueba estándar, 40,0 con ventana deslizante y 43,5 con el límite elevado) y servir de línea base en experimentos de razonamiento científico interactivo.
- Estudio de auto-reflexión en ajuste fino: al combinar filas de experto y filas de reflexión, es útil para analizar cómo afecta la mezcla de datos reflexivos al comportamiento de un modelo de 3B en tareas de múltiples pasos.
- Reproducción de recetas de entrenamiento: el nombre del modelo codifica batch, pasos, épocas y etapas, lo que facilita replicar exactamente el SFT con LlamaFactory y comparar variantes (por ejemplo, frente al modelo "allturns").
- Evaluación de la regla de pérdida: sirve como caso controlado para medir el impacto de calcular la pérdida solo en la última respuesta frente a calcularla en todos los turnos.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y reflexiones en dominios científicos simulados que luego se filtren y reutilicen como datos de entrenamiento para modelos mayores.
- Análisis de límites de contexto en agentes: con contexto de entrenamiento de 4.096 tokens y episodios que alcanzan el límite del prompt (127 de 200 en la prueba), es adecuado para estudiar truncamiento y ventanas deslizantes en tareas de horizonte largo.
- Despliegue en hardware modesto para prototipos: al tener 3,2B parámetros, cabe en GPUs de consumo con cuantización, lo que permite iterar sobre entornos simulados sin infraestructura dedicada.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al benchmark ScienceWorld, medidos con la misma prueba en tres configuraciones:

| Configuracion | Exito |
|---|---|
| Prueba estandar | 24,0 (127 de 200 episodios terminados por el limite del prompt) |
| Ventana deslizante | 40,0 |
| Limite elevado | 43,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16; RTX 3060 de 12 GB o superiores para cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, con cuantización en GPUs de 8 GB o más; en bf16 requiere al menos 12 GB para evitar swapping con contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles con la arquitectura Llama 3.2; los pesos se publican en safetensors, por lo que habría que convertirlos a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287 | 3,21B | 4.096 en entrenamiento | 24,0 / 40,0 / 43,5 | llama3.2 | Hugging Face (30 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 131.072 | no disponible | llama3.2 | Hugging Face (oficial) |
| Modelo "allturns" del mismo autor | no disponible | no disponible | no disponible (el autor lo presenta como superior) | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor atribuye el resultado bajo de ScienceWorld (24,0 en la prueba estándar) a calcular la pérdida solo sobre la última respuesta de cada fila, lo que sugiere un aprendizaje incompleto de las trayectorias multi-turno.
- El ajuste fino está especializado en ScienceWorld; el rendimiento en tareas generales de texto, código o matemáticas puede haberse degradado respecto al modelo base y no está evaluado.
- No hay información sobre sesgos, alucinación o comportamiento en dominios fuera del entorno de entrenamiento.
- La model card no documenta idiomas soportados; el dataset de entrenamiento es en inglés y no se garantiza un comportamiento correcto en castellano.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la licencia Llama 3.2 antes de cualquier despliegue en producción.
- Es un artefacto de investigación con muy poca validación externa (0 likes, 30 descargas) y sin pipeline declarado; no se recomienda como base para producción sin una evaluación propia.
- El contexto de entrenamiento es de 4.096 tokens, y 127 de 200 episodios de la prueba terminaron por el límite del prompt, lo que indica problemas de horizonte en tareas largas.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
