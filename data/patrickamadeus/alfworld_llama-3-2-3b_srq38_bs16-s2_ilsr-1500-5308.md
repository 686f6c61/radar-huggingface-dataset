# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1500.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1500.5308` es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de agente sobre ALFWorld, un entorno de tareas domésticas basado en TextWorld en el que el agente debe navegar, manipular objetos y completar instrucciones en lenguaje natural mediante acciones textuales. El checkpoint subido corresponde al paso 1.500 de un programa de entrenamiento de 5.308 pasos, por lo que es una instantánea intermedia y no el modelo final de la ejecución.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible, no de un modelo de propósito general. El autor documenta de forma explícita la convención de nombres, la configuración de entrenamiento y la procedencia del dataset, lo que facilita la trazabilidad. El modelo conserva la arquitectura transformer densa de Llama 3.2 3B, con 3.606.752.256 parámetros reales según los pesos en safetensors, y mantiene la licencia Llama 3.2 del modelo base.

El interés técnico reside en la estrategia de datos: mezcla filas de experto del conjunto `osunlp/early-experience` con filas de reflexión generadas por un modelo Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base. Es, por tanto, un ejemplo de entrenamiento por imitación aumentado con reflexión sintética sobre trayectorias de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo del modelo instructivo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento; la ventana nativa del modelo base no se detalla en la información disponible) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en safetensors) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero la model card no lo declara) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso con atención causal estándar, y se somete a un ajuste fino completo con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 2. El lote efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador. El estado del optimizador no se publica: solo se suben los pesos, mientras que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git.

La etapa documentada, etiquetada `ILSR`, combina 21.335 filas de experto liberadas del conjunto `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) con 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales, filtradas después con el modelo base (decisiones D-108 y D-122 del proyecto). En total son 42.457 filas, lo que sitúa el paso 1.500 en aproximadamente 0,57 épocas sobre ese conjunto. El checkpoint es, por tanto, una instantánea a mitad de programa, no un modelo convergido.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: navegación entre habitaciones, búsqueda de objetos, apertura de contenedores y manipulación de ítems mediante comandos textuales.
- Razonamiento multi-paso con acciones encadenadas dentro de un episodio (hasta 50 pasos en la evaluación reportada).
- Aprendizaje por imitación de trayectorias de experto y de reflexiones sintéticas sobre alternativas y resultados.
- Soporte de tool calling y function calling: no documentado en la información disponible, aunque el modelo base lo soporta de forma nativa.
- Capacidades multilingües: no documentadas para este ajuste; el entrenamiento se realiza sobre datos de ALFWorld en inglés.
- Modo de razonamiento extendido (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Investigación en agentes textuales: servir como línea base reproducible para comparar estrategias de datos (experto frente a reflexión) en ALFWorld, gracias a la convención de nombres y a los metadatos de procedencia incluidos en el repositorio.
- Evaluación de ajuste fino con datos sintéticos: permite estudiar el efecto de mezclar filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) con trayectorias de experto en un modelo de 3B parámetros.
- Reproducción de experimentos: la carpeta `resume/` con configuración, hashes de dataset y commit de git facilita replicar el entrenamiento en otra máquina.
- Generación de políticas de actuación en entornos tipo TextWorld: el modelo puede producir secuencias de acciones válidas para tareas domésticas simuladas, útil en docencia o prototipado de entornos de RL textual.
- Estudio de la degradación por checkpoints intermedios: al ser una instantánea al 0,57 de épocas, sirve para analizar cómo evoluciona la tasa de éxito a lo largo del entrenamiento.
- Base para posteriores ajustes: al conservar la licencia Llama 3.2 y el formato safetensors, puede reutilizarse como punto de partida para fine-tunes adicionales sobre otros benchmarks de agente.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ALFWorld, split seen | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 84,4 % de éxito (pesos en la actualización 1.500 de 5.308) |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto práctico de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para despliegue en producción con lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 en una sola tarjeta.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors, por lo que requiere conversión para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRq38) | 3,6 B | 4.096 tokens en entrenamiento | Agente ALFWorld (checkpoint intermedio) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de referencia (por ejemplo, los publicados en osunlp/early-experience) | Variable | No disponible | Agente ALFWorld | No disponible | Hugging Face |

La comparación con el modelo base es la más directa: este ajuste sacrifica la ventana de contexto nativa de 128.000 tokens del Llama 3.2 3B Instruct (no se documenta que se conserve en la práctica tras el fine-tune) a cambio de especialización en ALFWorld. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para comparar tasas de éxito.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.308), no el modelo final de la ejecución; su rendimiento puede no representar el del entrenamiento completo.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este punto sin la máquina original.
- La evaluación se limita a 128 episodios del split seen de ALFWorld; no hay datos sobre generalización a entornos no vistos ni sobre otros benchmarks.
- El ajuste se realiza sobre datos en inglés de ALFWorld; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas fuera del dominio de entrenamiento.
- Las filas de reflexión se generan con un modelo distinto (Qwen3.8-27B-FP8) y se filtran con el modelo base, lo que introduce posibles sesgos y errores heredados del generador y del filtro.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluida la política de uso aceptable; es necesario revisarla antes de un despliegue en producción.
- El repositorio tiene 25 descargas y ningún like, por lo que no cuenta con validación comunitaria ni soporte del autor más allá de la documentación incluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
