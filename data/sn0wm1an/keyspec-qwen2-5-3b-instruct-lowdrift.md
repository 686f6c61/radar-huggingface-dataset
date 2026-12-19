# Sn0wm1an/KeySpec-Qwen2.5-3B-Instruct-LowDrift

## Resumen

KeySpec-Qwen2.5-3B-Instruct-LowDrift es un checkpoint fusionado en BF16 derivado de Qwen/Qwen2.5-3B-Instruct, publicado por el usuario Sn0wm1an. Se trata de la implementacion de KeySpec, un metodo de investigacion academica (School of Cyber Engineering, Xidian University) que internaliza canales encubiertos duales con clave en los pesos del modelo mediante codificacion de espectro medio y un relé de atencion de rango 8. El modelo resultante es un LLM de 3.085.938.688 parametros con licencia qwen-research, orientado exclusivamente a auditoria de canales encubiertos, procedencia a nivel de pesos y defensas de seguridad en IA.

El punto de operacion publicado es el "Low-Drift" con amplitud objetivo delta_A = 0.95, que busca minimizar el impacto en el rendimiento del modelo base mientras mantiene la capacidad de recuperar mensajes sincronizados de 20 bits con clave. Segun la model card, la recuperacion sincronizada alcanza un 62,7% en modo ciego con el modelo de 3B (0/250 falsos positivos en el panel D) y un 65,3% en modo oraculo. El checkpoint se distribuye como pesos BF16 planos sin hooks en tiempo de ejecucion, lo que permite inferencia estandar con transformers.

Su relevancia actual reside en que demuestra que un modelo abierto de uso comun puede portar un canal encubierto persistente a nivel de pesos que sobrevive a la fusion y no requiere modificar el codigo de inferencia. Esto lo convierte en una herramienta de investigacion para estudiar fuga de informacion, marcas de agua y procedencia en modelos abiertos, mas que en un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con modificaciones de KeySpec en capas intermedias |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (etiquetada como "other" en metadatos) |
| Formato de pesos | safetensors (BF16), tamano del repo 6,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 36 capas. Sobre esa base, KeySpec aplica una particion en tres zonas: capas tempranas L0-L8 congeladas (Stage-A), capas intermedias L9-L29 donde se inyecta el canal mediante un relé de atencion de rango 8 con la restriccion de que la norma de Frobenius del delta de los pesos MLP es identicamente cero, y capas superiores L30-L35 sin modificacion estructural. La codificacion se realiza en el espectro medio de los pesos, de ahi el nombre "Mid-Spectrum Coding", y el esquema de doble clave permite recuperacion sincronizada de 20 bits con umbral T=0.95.

El checkpoint corresponde al punto de operacion Low-Drift con delta_A = 0.95, que segun la model card produce una variacion de perplejidad (FT-OFF delta PPL) de -0,40 y una perplejidad de despliegue de 3,47 con T=0,85 y p=0,90, con un 26,0% de recuperacion ciega en el modelo de 3B. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; el procedimiento es de fusion de pesos sobre el modelo base, no un reentrenamiento completo. Los archivos de calibracion y auditoria de la fusion se incluyen en el directorio `keyspec_metadata/`.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico: la model card reporta un 81,3% en GSM8K en modo ON.
- Codigo y matematicas: capacidades heredadas del modelo base, no reevaluadas en la informacion disponible.
- Canal encubierto con clave: recuperacion sincronizada de mensajes de 20 bits con umbral T=0.95 (62,7% ciego en 3B, 65,3% oraculo).
- Deteccion white-box: el clasificador LR de 5 caracteristicas Tier-3 obtiene un AUC de 0,695 frente al modelo sin fine-tuning (FT-OFF).
- Sin hooks en tiempo de ejecucion: el canal reside en los pesos, por lo que la inferencia es estandar con transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Auditoria de canales encubiertos en modelos abiertos: el modelo sirve como caso de estudio reproducible para investigar como un canal con clave puede sobrevivir a la fusion de pesos y a la cuantizacion, usando el panel de evaluacion M_rand (N=150) y el panel D (N=250) para medir tasas de recuperacion y falsos positivos.
- Investigacion en marcas de agua y procedencia de pesos: los archivos de calibracion en `keyspec_metadata/` permiten verificar la procedencia de un checkpoint y estudiar tecnicas de atribucion a nivel de tensor.
- Desarrollo de defensas de seguridad: el clasificador white-box Tier-3 con AUC 0,695 frente al modelo base sirve de linea base para entrenar detectores de canales encubiertos en modelos de produccion.
- Evaluacion de robustez frente a cuantizacion: al publicarse en BF16, permite comparar la tasa de recuperacion del canal tras convertir a GGUF o int8 y medir la degradacion del mensaje de 20 bits.
- Docencia y formacion en seguridad de IA: escenario controlado para explicar ataques de esteganografia en pesos y sus contramedidas sin necesidad de infraestructura de entrenamiento.
- Pruebas de fuga de informacion en pipelines de terceros: simular un modelo comprometido que exfiltra datos a traves de su salida y validar si los sistemas de monitorizacion detectan el patron.
- Evaluacion comparativa de rendimiento bajo inyeccion: medir el coste en GSM8K (81,3% en modo ON) y perplejidad (3,47) para cuantificar el impacto de la inyeccion en tareas de razonamiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recuperacion sincronizada 20 bits, 3B ciego (T=0,95) | 62,7% (0/250 FPR en panel D) |
| Recuperacion sincronizada 20 bits, 0,5B ciego | 57,3% |
| Recuperacion sincronizada 20 bits, 3B oraculo | 65,3% |
| Clasificador white-box Tier-3 LR AUC (vs. FT-OFF) | 0,695 |
| Delta PPL FT-OFF | -0,40 |
| Perplejidad de despliegue (T=0,85, p=0,90) | 3,47 |
| Recuperacion ciega 3B con T=0,85, p=0,90 | 26,0% |
| GSM8K modo ON | 81,3% |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en modo OFF, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,2 GB de pesos mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8 GB de VRAM para contexto corto y 12-16 GB para contextos largos.
- GPU recomendadas: A100, H100 o L40S para despliegue de investigacion con lotes; RTX 4090 o RTX 3090 para inferencia individual en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16; con cuantizacion a 4 bits (no publicada) cabria en GPUs de 4-6 GB.
- Opciones de despliegue: transformers con `device_map="auto"` (quickstart oficial), text-generation-inference (el repo incluye la etiqueta `text-generation-inference`) y endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeySpec-Qwen2.5-3B-Instruct-LowDrift | 3,09B | No disponible | GSM8K 81,3% (ON); recuperacion 20 bits 62,7% | qwen-research | Hugging Face, repo 6,2 GB |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | No disponible | No disponible en la informacion | qwen-research | Hugging Face |
| Alternativas de 3B con canal encubierto | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otras tecnicas de esteganografia en pesos (por ejemplo, esquemas de marca de agua en tokenizacion o en logits) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso a investigacion academica; no se permite uso comercial sin autorizacion expresa de Qwen.
- El modelo esta disenado para portar un canal encubierto: su uso en produccion puede constituir una fuga de informacion no autorizada y debe evitarse fuera de entornos de auditoria controlados.
- La recuperacion ciega es imperfecta (62,7% en 3B con T=0,95 y 26,0% con T=0,85), por lo que el canal no es fiable para comunicacion de alta integridad.
- Riesgo de alucinacion y sesgos: heredados de Qwen2.5-3B-Instruct, no evaluados en la informacion disponible.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- La longitud de contexto no se especifica en la ficha; debe consultarse la del modelo base.
- El checkpoint se publica sin cuantizaciones oficiales; la robustez del canal frente a int8/GGUF no esta verificada.
- El AUC de deteccion white-box (0,695) indica que el canal es detectable con esfuerzo moderado en entornos con acceso a pesos, pero no se evalua en escenarios black-box.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) para este checkpoint concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sn0wm1an/KeySpec-Qwen2.5-3B-Instruct-LowDrift
- Repositorio de codigo y reproduccion: https://github.com/Sn0wm1an/KeySpec
- Suite de evaluacion y logs: https://huggingface.co/datasets/Sn0wm1an/KeySpec-Eval-Suite
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
