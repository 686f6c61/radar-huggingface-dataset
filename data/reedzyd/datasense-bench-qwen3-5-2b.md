# ReedZyd/datasense-bench-qwen3.5-2b

## Resumen

DataSense-Bench fine-tuned models (Qwen3.5-2B) es un repositorio publicado por ReedZyd que contiene 311 modelos ajustados completamente (fine-tuning completo) a partir del modelo base Qwen/Qwen3.5-2B. El objetivo no es distribuir un unico modelo de proposito general, sino un banco experimental para evaluar tecnicas de seleccion de datos: cada subconjunto de entrenamiento se eligio de un pool fijo de candidatos mediante un agente de seleccion de datos o mediante un metodo de referencia, y despues se entreno un modelo por subconjunto.

El repositorio se organiza en dos pistas (tracks): BFCL, con 158 modelos, y TBLite, con 153 modelos. Cada carpeta contiene un modelo completo (pesos, configuracion y tokenizador) que puede cargarse con `transformers` o vLLM apuntando directamente al directorio. El tamano total del repositorio es de 1170,5 GB, coherente con almacenar cientos de checkpoints completos de un modelo de 2B parametros.

Su relevancia es metodologica: permite comparar de forma reproducible como distintas estrategias de seleccion de datos afectan al rendimiento de un mismo modelo base bajo condiciones controladas, con semillas de entrenamiento multiples y metodos de referencia como linea base. No es un modelo para produccion, sino un artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B; detalles concretos no disponibles) |
| Parametros totales | Aproximadamente 2B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base; terminos concretos no disponibles) |
| Formato de pesos | safetensors (cada carpeta incluye pesos, config y tokenizador) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 2B parametros. El repositorio no documenta detalles adicionales sobre la arquitectura interna, la longitud de contexto nativa ni innovaciones tecnicas especificas del modelo base.

El entrenamiento es un fine-tuning completo, no un ajuste por LoRA ni similar, realizado de forma independiente para cada uno de los 311 modelos. Cada subconjunto de entrenamiento se selecciono de un pool fijo de candidatos mediante un agente de seleccion de datos o mediante un metodo de referencia (baseline). La estructura de directorios `<track>/<agent>/run<k>/group<j>/seed<s>/` indica que se ejecutaron multiples runs de seleccion por agente, que cada run se dividio en grupos y que cada grupo se entreno con varias semillas, lo que permite medir varianza. No se especifican el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.5-2B.
- Fine-tuning orientado a dos tareas concretas segun la pista: BFCL (evaluacion de llamadas a funciones) y TBLite (tareas de tipo tabular, segun la nomenclatura del repositorio).
- Soporte de tool calling / function calling: la pista BFCL sugiere evaluacion explicita de llamadas a funciones, aunque el repositorio no detalla el formato de herramientas soportado.
- Carga directa con `transformers` y vLLM apuntando a la carpeta del modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Investigacion en seleccion de datos: comparar el rendimiento de modelos entrenados con subconjuntos elegidos por un agente frente a metodos de referencia, usando los 311 checkpoints y las semillas multiples para estimar varianza.
- Reproducibilidad de experimentos: cargar cualquiera de los modelos de `index.csv` con `transformers` o vLLM para replicar los resultados publicados en el dataset `ReedZyd/datasense-bench`.
- Estudio de sensibilidad a semillas: entrenar o evaluar el mismo grupo con distintas semillas (`seed<s>`) para cuantificar la variabilidad del fine-tuning completo en un modelo de 2B.
- Benchmarking de agentes de seleccion: usar la pista BFCL para medir como la calidad del subconjunto seleccionado afecta a la capacidad de llamada a funciones del modelo resultante.
- Analisis de coste-eficiencia: comparar modelos entrenados con subconjuntos pequenos frente a baselines para estudiar la relacion entre volumen de datos y rendimiento en tareas tabulares (TBLite).
- Docencia y formacion: ilustrar en un curso o taller el flujo completo de seleccion de datos, fine-tuning completo y evaluacion con un modelo de 2B manejable en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a los conjuntos de datos `ReedZyd/datasense-bench` (puntuaciones por modelo) y `ReedZyd/datasense-bench-evaluations` (salidas crudas de evaluacion), pero sus cifras no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de aproximadamente 2B en safetensors, el peso en precision completa ronda los 4-8 GB segun el tipo de dato, pero no se confirma.
- GPU recomendadas: no disponible. Por el tamano del modelo base (2B), es plausible su ejecucion en GPU de consumo, pero el repositorio no lo documenta.
- Cabe en consumer GPU: no confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` y vLLM, segun la model card; otras opciones (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput estimados: no disponibles.
- Nota de almacenamiento: el repositorio completo ocupa 1170,5 GB, por lo que conviene descargar solo las carpetas concretas de interes en lugar del repositorio entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReedZyd/datasense-bench-qwen3.5-2b | ~2B (fine-tuning completo de Qwen3.5-2B) | No disponible | No disponible | other | Hugging Face (repo de 1170,5 GB) |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | No disponible | No disponible | No disponible | Hugging Face |
| Otros fine-tunes de Qwen3.5-2B | ~2B | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de proposito general: cada checkpoint esta especializado en un subconjunto de entrenamiento concreto de una pista (BFCL o TBLite), por lo que su comportamiento fuera de esa distribucion no esta garantizado.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen3.5-2B, no detallados en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo inherente a modelos de 2B.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia figura como `other`; deben revisarse los terminos del modelo base Qwen/Qwen3.5-2B antes de cualquier uso comercial.
- Caveat de produccion: el repositorio contiene 311 modelos experimentales y no incluye pipeline de inferencia, guia de despliegue ni garantias de calidad; no esta pensado para uso en produccion.
- Tamano del repositorio: 1170,5 GB, lo que exige descarga selectiva por carpeta.
- Fecha de creacion indicada: 2026-12-29; conviene verificar la vigencia y el mantenimiento del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ReedZyd/datasense-bench-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de selecciones y puntuaciones: https://huggingface.co/datasets/ReedZyd/datasense-bench
- Dataset de evaluaciones crudas: https://huggingface.co/datasets/ReedZyd/datasense-bench-evaluations
