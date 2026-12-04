# ramitpahwa13/COT-IQA

## Resumen

COT-IQA es un modelo de evaluacion de calidad de imagen (image quality assessment, IQA) construido sobre Qwen3-VL-8B-Instruct. Lo desarrolla Ramit Pahwa y se publica bajo licencia MIT. El modelo resuelve el problema de estimar la calidad perceptual de una imagen de forma explicable: en lugar de devolver solo una puntuacion, genera primero una breve justificacion de calidad (un "quality rationale") y a continuacion una nota de 1 a 5. Esta aproximacion de razonamiento encadenado permite auditar por que el modelo asigna una determinada nota, algo relevante en pipelines de datos, curacion de datasets y control de calidad automatizado.

Tecnicamente es un fine-tuning supervisado de Qwen3-VL-8B-Instruct al que se anade un pequeno modulo de registros ("register module") sobre las caracteristicas de parches del codificador visual, seguido de un adaptador LoRA entrenado con GRPO (1.500 pasos). El modelo se distribuye en dos semillas de entrenamiento (`seed17` y `seed23`) y esta entrenado unicamente con el split de entrenamiento de KonIQ-10k, evaluandose de forma zero-shot en el resto de conjuntos.

Su relevancia actual radica en que combina un backbone multimodal de ultima generacion (Qwen3-VL de 8B) con una tarea especializada y con resultados competitivos en correlacion (SRCC de 0,953 en KonIQ-10k), ofreciendo justificaciones textuales que otros modelos de IQA puramente regresivos no proporcionan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Instruct) con modulo de registros sobre caracteristicas de parches del codificador visual y adaptador LoRA |
| Parametros totales | 8B (backbone Qwen3-VL-8B-Instruct); tamano del modulo de registros no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos y codigo); modelo base Qwen3-VL-8B-Instruct bajo Apache-2.0 |
| Formato de pesos | safetensors (`base.safetensors`), adaptador LoRA (`adapter/policy/`) y `heads.pt` (modulo de registros y cabezas) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto. Sobre las caracteristicas de parches (patch features) del codificador visual se inserta un pequeno modulo de registros que alimenta la generacion del razonamiento de calidad. El entrenamiento consta de dos fases: un fine-tuning supervisado (SFT) que produce `base.safetensors` con todos los pesos de Qwen3-VL-8B ajustados, y un posterior entrenamiento con GRPO (Group Relative Policy Optimization) durante 1.500 pasos que genera el adaptador LoRA en `adapter/policy/`. El modulo de registros, las cabezas y los flags de entrenamiento se guardan en `heads.pt`.

Los datos de entrenamiento se limitan al split de entrenamiento de KonIQ-10k; el resto de conjuntos de evaluacion (KADID-10k, PIPAL, CLIVE, LIVE, CSIQ, AGIQA-3K, SPAQ, ESPL-LIVE HDR, HRIQ 4K) se usan en modo zero-shot. Se publican dos semillas de entrenamiento independientes (`seed17` y `seed23`), y los resultados reportados son la media de ambas con decodificacion greedy. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de KonIQ-10k.

## Capacidades

- Evaluacion de calidad de imagen (IQA): asigna una puntuacion de 1 a 5 a una imagen.
- Razonamiento explicito: genera una breve justificacion de calidad antes de la puntuacion, lo que permite interpretar la decision.
- Percepcion de distorsiones: el modelo esta disenado para razonar sobre distorsiones de imagen (segun el titulo del trabajo).
- Entrada imagen-texto: pipeline `image-text-to-text`, admite prompts de texto junto con la imagen.
- Capacidades heredadas del backbone Qwen3-VL-8B-Instruct (generacion de texto, comprension visual general), aunque el fine-tuning esta orientado a IQA.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues especificas: no disponible en la informacion proporcionada.

## Casos de uso

- Curacion de datasets de imagenes: puntuar automaticamente miles de imagenes y filtrar las de baja calidad antes de entrenar modelos generativos, usando la justificacion textual para auditar los descartes.
- Control de calidad en pipelines de captura: integrar el modelo para detectar imagenes borrosas, con ruido o con artefactos de compresion en flujos de fotografia o video, aprovechando la nota de 1 a 5 como umbral.
- Evaluacion de resultados de modelos generativos: comparar la calidad perceptual de imagenes sintetizadas por modelos de difusion y obtener una rationale que explique las diferencias.
- Monitorizacion de calidad en produccion de contenido: revisar automaticamente assets subidos por usuarios en plataformas (marketplaces, redes sociales) y priorizar la revision humana de los casos con baja puntuacion.
- Investigacion en IQA explicable: usar el modelo como baseline que combina prediccion y justificacion, comparandolo con metodos regresivos clasicos en experimentos academicos.
- Preprocesado para tareas de vision: descartar imagenes de baja calidad antes de tareas posteriores (OCR, deteccion de objetos, clasificacion) para reducir errores en cascada.
- Etiquetado asistido de calidad: generar puntuaciones y razones preliminares que revisores humanos puedan validar, acelerando la anotacion de nuevos conjuntos de IQA.

## Benchmarks y rendimiento

Resultados reportados en la model card: SRCC (Spearman rank correlation coefficient), media de las dos semillas, decodificacion greedy. Entrenado solo con el split de entrenamiento de KonIQ-10k; el resto son evaluaciones zero-shot.

| Conjunto | SRCC |
|---|---|
| KonIQ-10k | 0,953 |
| KADID-10k | 0,787 |
| PIPAL | 0,549 |
| CLIVE | 0,886 |
| LIVE | 0,857 |
| CSIQ | 0,840 |
| AGIQA-3K | 0,742 |
| SPAQ | 0,914 |
| ESPL-LIVE HDR | 0,794 |
| HRIQ 4K | 0,867 |

No se han publicado en la informacion disponible resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) ni comparaciones numericas con otros modelos de IQA.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es de 8B parametros; en precision de 16 bits requiere aproximadamente 16 GB solo para los pesos, mas memoria para activaciones y el codificador visual. La cuantizacion a 8 bits o 4 bits reduciria el requisito, pero no se documentan tipos de cuantizacion en la informacion disponible.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue comodo en 16 bits; RTX 4090 (24 GB) podria alojar el modelo en 16 bits con margen ajustado.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en 16 bits, y en GPUs de 16-24 GB con cuantizacion; no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio proporciona recetas propias (`recipes/3_eval.sh`) basadas en `uv` y descarga via `hf`. El uso de vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible; al ser un fine-tuning de Qwen3-VL con modulo adicional y LoRA, requeriria cargar los pesos base mas `heads.pt` y el adaptador segun el codigo del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| COT-IQA | 8B | no disponible | IQA con razonamiento (rationale + nota 1-5) | MIT | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | Multimodal general, sin especializar en IQA | Apache-2.0 | Hugging Face |
| Modelos IQA clasicos (p. ej. basados en CNN/ViT) | variable | no aplica | Regresion de calidad sin justificacion | variable | variable |

No se dispone en la informacion proporcionada de comparaciones numericas con alternativas especificas de IQA; los datos de la tabla de benchmarks solo permiten situar el rendimiento absoluto del modelo.

## Limitaciones y advertencias

- Entrenado unicamente con KonIQ-10k: el rendimiento zero-shot cae de forma notable en conjuntos con distorsiones distintas (PIPAL 0,549, AGIQA-3K 0,742), lo que sugiere poca generalizacion a ciertos tipos de degradacion.
- Riesgo de alucinacion en la justificacion: al generar texto libre, la rationale puede no corresponder con las caracteristicas reales de la imagen; conviene validarla en produccion.
- Sesgos: no documentados en la informacion disponible; al heredar el backbone Qwen3-VL, puede arrastrar sesgos del modelo base y del dataset de entrenamiento.
- Idiomas soportados: no disponibles; las justificaciones podrian estar limitadas al idioma de los datos de entrenamiento.
- Longitud de contexto: no disponible.
- Restricciones de licencia: los pesos y el codigo son MIT, pero el modelo base Qwen3-VL-8B-Instruct es Apache-2.0; conviene revisar ambas licencias para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado, sin garantias de mantenimiento.
- Requiere cargar pesos base, modulo de registros y adaptador LoRA; el despliegue estandar en frameworks como vLLM no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ramitpahwa13/COT-IQA
- Repositorio de codigo: https://github.com/RamitPahwa/COT-IQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
