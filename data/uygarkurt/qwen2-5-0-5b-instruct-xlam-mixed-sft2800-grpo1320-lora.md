# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo1320-lora

## Resumen

El modelo `Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo1320-lora` es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El adaptador se ha entrenado en dos fases consecutivas: primero 2.800 actualizaciones de supervised fine-tuning (SFT) y despues 1.320 actualizaciones de Group Relative Policy Optimization (GRPO), ambas sobre el dataset `uygarkurt/xlam-tool-calling-mixed`. El objetivo es especializar un modelo pequeno en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes.

La relevancia de este adaptador radica en su enfoque de post-entrenamiento eficiente: con solo 1,1 horas de tiempo de entrenamiento en una GPU de consumo, segun declara el autor, se mejora la precision de llamadas a funciones (xLAM ETC del 73,72% al 76,17%, BFCL Single-turn FC del 51,76% al 54,78%) y la deteccion de irrelevancia (del 58,83% al 61,32%). Es un ejemplo de como el RL (GRPO) puede refinar un comportamiento especifico sobre un modelo ya ajustado por SFT, sin degradar significativamente otras capacidades como MMLU o MATH-500.

El modelo no es un modelo completo sino un adaptador PEFT que debe cargarse sobre Qwen/Qwen2.5-0.5B-Instruct. Esta pensado para escenarios de function calling ligero, agentes con herramientas acotadas y entornos con recursos limitados. Su tamano (0,5B parametros) lo hace desplegable en hardware muy modesto, aunque sus capacidades generales de razonamiento y matematicas son limitadas (MMLU 39,67%, MATH-500 17,60%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El adaptador LoRA introduce matrices de bajo rango en las capas del modelo base, lo que permite un ajuste eficiente en memoria. El entrenamiento consta de dos etapas: 2.800 actualizaciones de SFT (0,4 horas) seguidas de 1.320 actualizaciones de GRPO (0,7 horas), con un total de 1,1 horas de tiempo de bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa. El dataset utilizado es `uygarkurt/xlam-tool-calling-mixed`, orientado a tool calling estructurado y a la abstención ante herramientas irrelevantes.

La innovacion principal es el uso de GRPO (Group Relative Policy Optimization) como refinamiento tras el SFT, una tecnica de RL sin modelo critico que optimiza directamente recompensas comparando respuestas dentro de un grupo. El autor publica el estudio en Research Square con el titulo "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", lo que sugiere que todo el proceso se ejecuto en una GPU de consumo. La evaluacion xLAM se realizo con scripts propios del repositorio Post-Training Lab, usando un holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling / function calling estructurado, con salida en formato de llamada a funciones.
- Abstención ante herramientas irrelevantes: el modelo aprende a no emitir llamadas cuando las herramientas ofrecidas no son pertinentes (subset de irrelevancia del benchmark).
- Razonamiento basico y matematicas limitadas (MATH-500 17,60%, MMLU 39,67%).
- Seguimiento de instrucciones moderado (IFEval 30,31% en precision estricta a nivel de prompt).
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio, thinking mode ni agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Function calling en asistentes ligeros: el modelo puede generar llamadas estructuradas a APIs en entornos con recursos muy limitados, gracias a su tamano de 0,5B y a la precision de nombre de funcion del 96,02% en xLAM FNA.
- Abstención en sistemas con herramientas acotadas: cuando el conjunto de herramientas ofrecidas no cubre la consulta del usuario, el adaptador ha sido entrenado para abstenerse (61,32% en el subset de irrelevancia), lo que reduce llamadas erroneas en produccion.
- Despliegue en edge o dispositivos de consumo: al ser un adaptador LoRA sobre un modelo de 0,5B, puede ejecutarse en GPUs de gama baja o incluso en CPU con cuantizacion, aunque esta no se documenta.
- Prototipado rapido de agentes con tool calling: util para validar pipelines de function calling antes de escalar a modelos mayores, con un coste de inferencia minimo.
- Educacion e investigacion en post-entrenamiento: sirve como caso reproducible de SFT + GRPO sobre un dataset mixto de tool calling, con codigo abierto en Post-Training Lab.
- Clasificacion y enrutamiento de intenciones con herramientas: el modelo puede decidir si una consulta requiere una herramienta disponible o debe rechazarse, integrable en un router previo a un modelo mayor.
- Filtrado de llamadas en pipelines de CI/CD: para validar que las herramientas declaradas en un esquema se invocan correctamente en tests automatizados de agentes.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT starting adapter | SFT 2,800 | 39,80% | 18,40% | 29,57% | 73,72% | 95,89% | 51,76% | 83,33% | 58,83% | 0,4 |
| SFT + GRPO (este adaptador) | GRPO 1,320 | 39,67% | 17,60% | 30,31% | 76,17% | 96,02% | 54,78% | 83,33% | 61,32% | 1,1 |

Notas: xLAM ETC es precision exacta de llamada a herramienta; xLAM FNA es precision de nombre de funcion. Las puntuaciones xLAM usan el holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance reportan los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0,5B en precision completa (fp16) se estiman aproximadamente 1-2 GB, y menos con cuantizacion de 8 o 4 bits, aunque el autor no documenta cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para el modelo base en fp16; el adaptador LoRA anade una huella minima.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU con llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI tras fusionar el adaptador con el modelo base, llama.cpp u Ollama si se exporta a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor solo reporta tiempos de entrenamiento (1,1 horas totales en bucle).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA SFT+GRPO) | 0,5B | no disponible (heredado del base) | Especializado, xLAM ETC 76,17%, FNA 96,02% | no disponible | Hugging Face (42 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun Qwen2.5) | Generico, sin especializacion | Apache 2.0 (segun Qwen2.5) | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun Qwen2.5) | Generico | Apache 2.0 (segun Qwen2.5) | Hugging Face |
| Modelos xLAM de Salesforce (p. ej. xLAM-1B) | ~1B | no disponible | Especializado en function calling | no disponible | Hugging Face |

La comparativa se limita a datos publicos de los modelos base; el adaptador no publica comparaciones directas con alternativas especializadas en tool calling mas alla de sus propios checkpoints SFT y SFT+GRPO.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. El modelo base Qwen2.5-0.5B-Instruct se distribuye bajo Apache 2.0, pero el adaptador no lo declara.
- Solo ingles: el autor declara unicamente el idioma `en`; no hay soporte multilingue verificado.
- Capacidades generales limitadas: MMLU 39,67%, MATH-500 17,60% e IFEval 30,31% reflejan un modelo pequeno con razonamiento y seguimiento de instrucciones modestos.
- Riesgo de alucinacion: inherente a modelos de 0,5B; el adaptador no documenta mitigaciones especificas fuera de la abstención en tool calling.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset mixto de tool calling, puede heredar sesgos del dataset y del modelo base.
- Contexto no documentado: la longitud de contexto no se especifica en la informacion disponible; se asume la del modelo base, pero no se confirma.
- Evaluacion con scripts propios: las metricas xLAM y BFCL son agregados especificos del estudio, no directamente comparables con las cifras oficiales de los benchmarks.
- Holdout reducido: la evaluacion xLAM usa 2.287 ejemplos con 700 omitidos, lo que limita la robustez estadistica de las cifras.
- Requiere fusion o carga del adaptador: no es un modelo autonomo; necesita el modelo base Qwen2.5-0.5B-Instruct y PEFT para funcionar.
- Fecha de creacion futura (2026): la model card indica fechas de 2026, lo que puede indicar un artefacto de metadata o un estudio en revision; conviene verificar la vigencia del DOI.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-grpo1320-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
