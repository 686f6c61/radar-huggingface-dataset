# patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2000.5234` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus, orientado a tareas de agente en el entorno ALFWorld (tareas domésticas de TextWorld). El modelo se entrena en dos etapas secuenciales: primero como modelo del mundo (world model) que predice la siguiente observación a partir de un estado y una acción, y después con filas de experiencia experta (imitation learning) para ejecutar tareas de agente.

El checkpoint publicado corresponde al paso 2.000 de un calendario de 5.234 pasos de la segunda etapa, por lo que los pesos son una instantánea intermedia del entrenamiento y no el modelo final. Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB, hereda la arquitectura transformer densa de Llama 3.2 3B Instruct y su ventana de contexto nativa (hasta 4.096 tokens durante el entrenamiento, aunque la arquitectura soporta más).

Es relevante como ejemplo reproducible de entrenamiento de agentes con modelado del mundo e imitación en ALFWorld, con una tasa de éxito reportada de 78,9 en 128 episodios del split seen. Su uso práctico queda restringido a investigación sobre agentes y entornos simulados, dado que es un checkpoint intermedio de un experimento concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, decoder-only) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; contexto nativo de Llama 3.2 3B Instruct (no especificado en la model card) |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene safetensors en bf16 |
| Idiomas soportados | No disponibles (heredados de Llama 3.2 3B Instruct: multilingüe oficial de Meta) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se ajusta en dos etapas con LlamaFactory SFT, full fine-tune, learning rate 1e-5, calendario coseno con 3% de warmup por etapa, bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

La etapa 1 (`WM.5299.5299`) entrena un modelo del mundo con 84.780 filas de transiciones (estado, acción) → siguiente observación real, combinando transiciones de experto con alternativas propuestas por Llama-3.2-3B-Instruct y sus resultados reales; se completa 1,00 época en 5.299 pasos. La etapa 2 (`IL.2000.5234`) parte de los pesos de la etapa 1 y entrena con 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), alcanzando 1,50 épocas sobre 21.335 filas en un calendario de 5.234 pasos. El checkpoint publicado es la instantánea del paso 2.000 de esa segunda etapa.

El estado del optimizador no se publica; el directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Predicción de la siguiente observación dado un estado y una acción (modelado del mundo, etapa 1).
- Ejecución de políticas de agente por imitación de experto (etapa 2).
- Seguimiento de instrucciones heredado de Llama 3.2 3B Instruct.
- Capacidades multilingües heredadas del modelo base (no verificadas en la model card).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la model card.

## Casos de uso

- Investigación en agentes para ALFWorld: el modelo está entrenado específicamente sobre tareas domésticas de TextWorld y reporta 78,9 de éxito en 128 episodios del split seen, lo que lo hace adecuado como política base en experimentos de planificación y ejecución de acciones.
- Modelado del mundo para planificación: la etapa 1 permite predecir la siguiente observación a partir de (estado, acción), útil para simuladores internos, búsqueda en árbol y evaluación de alternativas de acción sin interactuar con el entorno real.
- Imitación de experto y estudio de currículos de entrenamiento: las dos etapas (WM seguida de IL) sirven como referencia reproducible para comparar estrategias de entrenamiento de agentes con y sin modelado del mundo.
- Evaluación de checkpoints intermedios: al ser una instantánea del paso 2.000 de 5.234, permite estudiar la evolución del rendimiento a lo largo del entrenamiento y detectar sobreajuste o degradación.
- Generación de datos sintéticos de transiciones: el modelo puede proponer acciones alternativas cuyas consecuencias reales se registran, alimentando iterativamente el conjunto de entrenamiento del modelo del mundo.
- Reproducción de experimentos: el repositorio `resume/` con configuración, hashes y commit permite replicar el entrenamiento en entornos de investigación con GPUs de gama alta.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 78,9 de éxito (pesos en el update 2000 de 5234) |

No se han publicado otros resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aparecen en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en torno a 8-10 GB para contextos cortos.
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090 o RTX 3090 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 12 GB o más en bf16; en GPUs de 8 GB mediante cuantización 4 u 8 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles al ser un modelo Llama 3.2 3B estándar en safetensors; no se documentan configuraciones específicas en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMreal (este) | 3,6B | 4.096 en entrenamiento | 78,9 (split seen, 128 episodios) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K nativo | No disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de la literatura | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos publicados en la información proporcionada para otros modelos de agente en ALFWorld.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.234) de la segunda etapa; el rendimiento final del entrenamiento puede diferir del reportado.
- El modelo está especializado en ALFWorld y su uso fuera de ese dominio no está evaluado; el rendimiento en tareas generales puede degradarse respecto al modelo base.
- No se han publicado evaluaciones de sesgos, alucinación ni robustez fuera del benchmark de ALFWorld.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Llama 3.2; es necesario revisar los términos antes de cualquier despliegue en producción.
- El estado del optimizador no se publica, por lo que reanudar el entrenamiento exactamente desde este checkpoint no es posible sin reconstruirlo.
- Los idiomas soportados no están documentados en la model card; se asumen los del modelo base, pero no hay verificación empírica.
- El modelo no incluye documentación sobre tool calling, visión ni modo de razonamiento extendido; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMreal_bs16_WM.5299.5299_IL.2000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`)
