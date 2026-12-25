# yunjae-won/CRISP-Qwen3-4B-Not-Negative-32B

## Resumen
**CRISP-Qwen3-4B-Not-Negative-32B** es un ajuste fino del modelo **Qwen3-4B** (4,02 mil millones de parametros en el dataset `Qwen/Qwen3-4B`) desarrollado por el autor **yunjae-won**, publicado en diciembre de 2026. Forma parte de la coleccion CRISP (*Contrastive Rewards from Instruction-Steered Policies*) y fue entrenado con una tecnica de **destilacion contrastiva** propuesta en el articulo *"Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers"* (arXiv:2612.14991 [2612.15491], ICLR 2027). El modelo usa un "profesor peor" (Qwen3-14B) como denominador de recompensa frente a un "profesor mejor" (Qwen3-32B), lo que convierte la senal de aprendizaje en una comparacion directa entre cadenas de razonamiento buenas y malas.

La especializacion principal es **matematicas** sobre datos del split `openthoughts_math_30k_opsd_split` (OpenThoughts). El contexto y la arquitectura heredan de Qwen3-4B (transformer denso, familia Qwen3, soporte de estilo conversacional con etiquetas think). El checkpoint `main` corresponde al paso 50 de un entrenamiento de 50 pasos con coeficiente KL beta = 10.

Su relevancia ahora: el modelo muestra **Accuracy@12 media del 25,62%** en un conjunto de cinco benchmarks de matematicas competitivas (AMC23, AIME24, AIME25, HMMT25 feb., HMMT25 nov.), y la tecnica de destilacion contrastiva abre una direccion para mejorar modelos pequenos con profesores mas grandes sin necesidad de RLHF extensivo. El repo ocupa 40,2 GB, lo que sugiere pesos en alta precision junto con los checkpoints intermedios `step-10` a `step-50`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, heredada de Qwen/Qwen3-4B); soporte de modo razonamiento con etiquetas think |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No especificados por el autor; pesos en safetensors compatibles con el ecosistema transformers |
| Idiomas soportados | No disponible (el modelo base Qwen3-4B es multilingue, pero esta ficha no lo confirma) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 40,2 GB (incluye checkpoints `step-10` a `step-50`) |
| Modelo base | Qwen/Qwen3-4B |
| Libreria | transformers, text-generation-inference |
| Metadatos | Pipeline: text-generation; endpoints compatible; region US |
| Fecha de creacion | 2026-12-22 |
| Descargas / likes | 69 descargas; 0 likes |

## Arquitectura y entrenamiento
La arquitectura es la de **Qwen3-4B**: un transformer denso causal con cabecera de generacion de texto y soporte nativo de modo razonamiento con etiquetas think (que el autor desactiva en la evaluacion). No se modifico la arquitectura base en el proceso de destilacion.

El entrenamiento es el punto diferenciador. El autor usa una **perdida de destilacion contrastiva** definida en el articulo (Won et al., 2026): la recompensa compara probabilidades logaritmicas por token de **Qwen3-32B** (profesor "bueno") frente a **Qwen3-14B** (profesor "peor") sobre el mismo prompt estandar de matematicas. El ajuste itera con un **coeficiente KL beta = 10** contra la politica inicial del estudiante (Qwen3-4B). Se realizaron **50 pasos de entrenamiento** sobre el split OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), con checkpoints etiquetados cada 10 pasos. No se informa RLHF ni DPO clasicos; el modelo incorpora la etiqueta `arxiv:2612.15491` y `knowledge-distillation`.

## Capacidades
- **Generacion de texto** conversacional y de un solo turno, heredada de Qwen3-4B.
- **Razonamiento matematico**: es el foco del ajuste; produce cadenas de razonamiento paso a paso.
- **Modo thinking**: el base Qwen3-4B lo soporta; el autor lo desactiva explicitamente durante la evaluacion (ver Benchmarks).
- **Soporte multi-turno**: si, por ser un modelo conversacional de la familia Qwen3.
- **Codigo**: no se menciona como objetivo del entrenamiento; heredado del base, sin evaluar.
- **Tool calling / function calling**: no disponible en la model card (Qwen3-4B lo soporta, pero no se confirma para este ajuste).
- **Agentes y multi-step reasoning**: parcialmente soportado por el modo thinking del base, pero no validado en esta ficha.
- **Multilingue**: no confirmado; el base Qwen3-4B es multilingue pero no hay evidencia en la model card.
- **Capacidades especiales**: entrenado para producir cadenas "no negativas" mediante la comparacion contra un profesor peor; eso favorece el valor de las trayectorias largas de razonamiento.

## Casos de uso
- **Practica de matematicas competitivas (AIME/AMC/HMMT)**: el modelo esta disenado y evaluado exactamente en este dominio; util como tutor o generador de soluciones con rationale.
- **Generacion de datos sinteticos de razonamiento**: el modelo puede actuar como generador de cadenas de pensamiento para destilarlas en modelos mas pequenos o filtrarlas para construir datasets matematicos.
- **Evaluacion comparativa de metodos de destilacion**: el checkpoint `step-50` y sus predecesores (`step-10` a `step-40`) permiten reproducir curvas de aprendizaje en un estudio academico.
- **Verificacion asistida de problemas de aritmetica/algebra**: si se combina con un comprobador simbolico, el modelo puede proponer soluciones y el verificador validarlas.
- **Chat educativo en matematicas**: conversaciones en las que el modelo explica paso a paso; el soporte conversacional del base Qwen3 y la etiqueta `conversational` lo respaldan.
- **Prototipos de investigacion sobre "profesores peores"**: queda expuesto como caso de estudio reproducible de la tecnica Not-Negative (32B), con hyperparametros publicados (beta = 10, 50 pasos).
- **Base para ajustes adicionales**: el estudiante Qwen3-4B con este ajuste puede servir de punto de partida para fine-tuning en dominios relacionados con ciencias exactas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks individuales por tarea (MMLU, HumanEval, GSM8K, etc.). El autor solo reporta una metrica agregada:

| Metrica | Configuracion | Resultado |
|---|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb., HMMT25 nov.) | Modo thinking desactivado, temp 1.0, top-p 1.0, sin top-k, 16.384 tokens max., 12 muestras por problema, checkpoint `step-50` | 25,62 % |

No se reportan comparativas contra el modelo base Qwen3-4B ni contra otros metodos de destilacion en la model card.

## Requisitos de hardware
- **VRAM estimada (BF16/FP16)**: ~8 GB para 4,02 B de parametros mas el KV cache; el tamano del repo de 40,2 GB incluye los cinco checkpoints adicionales, no el modelo aislado.
- **VRAM estimada (int8)**: ~4,5-5 GB.
- **VRAM estimada (int4 / GGUF Q4)**: ~2,5-3,5 GB.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S, A10G; en consumer GPU cabe en RTX 3090, RTX 4090, RTX 4080 y similares con >= 8 GB de VRAM en BF16, y en GPUs de 6-8 GB con cuantizacion.
- **Modelo base en produccion ligera**: encaja en RTX 4090 con throughput alto por su tamano de 4 B; no hay datos de latencia ni throughput publicados por el autor.
- **Opciones de despliegue**: `transformers` (recomendado por el autor), `text-generation-inference` (tag TGI), endpoints compatibles de Hugging Face; vLLM, llama.cpp, Ollama y GGUF son compatibles en la practica, pero no se han verificado en la model card.
- **Contexto**: la ventana heredada de Qwen3-4B puede consumir mucha memoria en secuencias largas; conviene planificar el KV cache segun la longitud de las cadenas de razonamiento (el autor permitio hasta 16.384 tokens nuevos por muestra en la evaluacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| **CRISP-Qwen3-4B-Not-Negative-32B** | 4,02 B | no disponible en la model card | no disponible | Matematicas (destilacion contrastiva) | Hugging Face, 69 descargas |
| **Qwen/Qwen3-4B** (modelo base) | ~4 B | no disponible en la model card | no disponible (los Qwen3 suelen tener licencia propia; no verificar aqui) | Generalista / matematicas / codigo | Hugging Face, ampliamente descargado |
| **Qwen/Qwen3-14B** (profesor peor en la destilacion) | ~14 B | no disponible | no disponible | Generalista | Hugging Face |
| **Qwen/Qwen3-32B** (profesor mejor en la destilacion) | ~32 B | no disponible | no disponible | Generalista | Hugging Face |

Los benchmarks y las condiciones de licencia de los modelos comparados no se han detallado en la informacion proporcionada; las filas anteriores solo reflejan lo declarado por el autor del modelo ficha. No se puede extraer una conclusion cuantitativa de rendimiento frente al base Qwen3-4B sin los datos del autor.

## Limitaciones y advertencias
- **Sin resultados por tarea**: el autor solo reporta Accuracy@12 media sobre cinco benchmarks matematicos; no hay MMLU, HumanEval, GSM8K, ni evaluacion en uso conversacional real.
- **Evaluacion con thinking desactivado**: las metricas se obtuvieron con el modo razonamiento desactivado; el rendimiento en modo thinking no esta caracterizado.
- **Accuracy@12 = 25,62 %**: es una metrica que promedia 12 muestras por problema; no implica una precision realista en uso de una unica muestra.
- **Licencia no disponible**: no se indica licencia en la model card ni en los metadatos del Hub; no hay autorizacion explicita para uso comercial.
- **Idiomas no disponibles**: no se especifican; un uso en castellano no ha sido validado por el autor.
- **Destilacion con profesores propietarios/afiliados**: el ajuste depende de Qwen3-32B y Qwen3-14B como profesores; las condiciones de uso de esos modelos pueden afectar al modelo derivado (no evaluado aqui).
- **Checkpoints intermedios**: el repo contiene `step-10` a `step-50`; `main` apunta a `step-50`. Conviene fijar explicitamente la revision al desplegar.
- **Sesgos y alucinacion**: no se documentan sesgos; como en cualquier modelo de generacion, existe riesgo de alucinacion en problemas largos, especialmente con thinking desactivado.
- **Dominio estrecho**: el entrenamiento es sobre matematicas; puede degradar el rendimiento generalista respecto al Qwen3-4B base (no hay datos para confirmarlo).
- **Sin datos de tool calling ni function calling**: no confirmado aunque el base Qwen3-4B los soporte.
- **Dependencia del paper**: el metodo (Not-Negative, beta = 10, 50 pasos) esta descrito para un articulo ICLR 2027; la reproducibilidad depende de acceso al dataset `openthoughts_math_30k_opsd_split` y del codigo no enlazado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-32B
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo arXiv (2612.15491): https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Checkpoint `step-50`: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-32B/tree/step-50
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
