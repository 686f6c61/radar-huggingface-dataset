# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario de Hugging Face patrickamadeus. El modelo está especializado en WebShop, un entorno de compras online simulado que se utiliza como benchmark de agentes basados en lenguaje. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a la investigación en agentes que interactúan con páginas web.

El nombre del repositorio codifica la configuración del entrenamiento: el brazo experimental es MemoSimInv, el tamaño de lote efectivo es 4 filas por paso, y el checkpoint corresponde al paso 4.000 de una planificación total de 5.062 pasos (aproximadamente 0,79 épocas sobre 20.246 filas). Los pesos se inicializaron desde Llama-3.2-3B-Instruct y se entrenaron con LlamaFactory mediante SFT de ajuste completo.

Su relevancia es acotada: se trata de un artefacto de investigación con 22 descargas y sin likes, cuyo interés principal radica en documentar una receta concreta de entrenamiento de agentes (mezcla de filas expertas y filas de reflexión generadas por un modelo profesor) y en ofrecer un punto de comparación reproducible dentro del proyecto imagined-experience del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 (3,21 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del modelo base no especificado en la información disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (hereda el perfil multilingüe de Llama 3.2, pero la model card no lo declara) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 3,21 mil millones de parámetros, resultado de un ajuste fino completo de Llama-3.2-3B-Instruct. El entrenamiento se realizó con LlamaFactory en modo SFT, con tasa de aprendizaje 1e-5, planificación coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El estado del optimizador no se publica: el repositorio contiene únicamente los pesos, mientras que el estado de entrenamiento permanece en la máquina del autor.

El dataset de la etapa ILSR combina 15.678 filas expertas publicadas (osunlp/early-experience, webshop/expert_sft.jsonl) con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, usando Qwen3.8-27B como modelo del mundo. Las alternativas inválidas se representaron como la página sin cambios (MEMOSIM_INVALID=unchanged, decisión D-125) y el conjunto se filtró con el modelo base (decisiones D-108 y D-122). El total son 20.246 filas mezcladas y barajadas, con un lote efectivo de 4 filas por paso. El checkpoint publicado corresponde al paso 4.000 de 5.062, es decir, un snapshot a mitad de planificación.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino está orientado a una tarea concreta.
- Interacción con el entorno WebShop: selección de productos, navegación por páginas y emisión de acciones de compra en formato de agente.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos, tal como se evaluó en el benchmark.
- Aprendizaje por imitación de trayectorias expertas y de reflexiones generadas por un modelo profesor (Qwen3.8-27B).
- No se documenta soporte explícito de tool calling o function calling en la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no verificadas para este checkpoint.

## Casos de uso

- Investigación en agentes web: el modelo sirve como referencia reproducible para estudiar cómo la mezcla de datos expertos y datos de reflexión afecta al éxito en WebShop, con una métrica declarada de 22,7 de éxito y 34,1 de puntuación.
- Reproducción de experimentos: el repositorio incluye en resume/ la configuración exacta, los hashes del dataset y el commit de git, lo que permite replicar el entrenamiento y comparar brazos experimentales.
- Ablación de recetas de SFT: al ser un checkpoint intermedio (paso 4.000 de 5.062), es útil para analizar la evolución del rendimiento a lo largo del entrenamiento frente a checkpoints finales.
- Evaluación de entornos simulados: puede integrarse en pipelines de evaluación de agentes tipo verl-agent para validar políticas de compra con semillas y productos sintéticos.
- Estudio de filtración de datos sintéticos: las filas de reflexión generadas por un modelo profesor y filtradas con el modelo base permiten analizar el impacto de datos sintéticos en tareas de decisión secuencial.
- Docencia y experimentación con modelos pequeños: con 3,21 mil millones de parámetros cabe en GPUs de consumo para inferencia en bf16 o cuantizado, lo que facilita prácticas de ajuste fino y evaluación de agentes sin infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Metrica | Resultado |
|---|---|---|---|
| WebShop | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 | Success rate | 22,7 |
| WebShop | Misma configuración | Score | 34,1 |

Los resultados corresponden a los pesos del paso 4.000 de 5.062. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4 GB; en 4 bits: alrededor de 2 a 2,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4 a 6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21 mil millones | 4.096 (entrenamiento) | Agentes WebShop | llama3.2 | Hugging Face, 22 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 mil millones | No disponible en la información | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop del proyecto early-experience (osunlp) | No disponible | No disponible | Agentes WebShop | No disponible | Hugging Face |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: 22 descargas, 0 likes y un pipeline no declarado; no debe tratarse como un modelo listo para producción.
- Especialización estrecha: el ajuste fino está orientado a WebShop; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.062, por lo que no representan el estado final de la planificación de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o descripciones de productos inexistentes; en WebShop esto se traduce en acciones inválidas y menor tasa de éxito.
- Sesgos: no se documenta ninguna evaluación de sesgos en la model card.
- Idiomas: no se declaran idiomas soportados para este checkpoint; el uso fuera del inglés no está verificado.
- Licencia: se hereda la Llama 3.2 Community License, con sus restricciones de uso comercial y de redistribución; es necesario revisar sus términos antes de cualquier despliegue.
- Datos sintéticos: parte del entrenamiento proviene de reflexiones generadas por Qwen3.8-27B y filtradas con el modelo base, lo que introduce dependencias del modelo profesor y posibles artefactos.
- Estado del optimizador no publicado: no es posible reanudar el entrenamiento exactamente desde este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.4000.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: https://www.llama.com/
