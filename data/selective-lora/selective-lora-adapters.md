# selective-lora/selective-lora-adapters

## Resumen

El repositorio `selective-lora/selective-lora-adapters` contiene una coleccion de adaptadores LoRA (PEFT) entrenados sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollados en el marco del proyecto de investigacion *Selective-Layer LoRA for KV-Cache Reuse* (Georgia Tech, curso CS 6222, otono de 2026). El objetivo es reducir el coste de servir multiples adaptadores sobre un mismo documento largo: si un adaptador solo modifica las capas iguales o superiores a un indice k, la KV cache de las capas inferiores a k permanece identica a la del modelo base, de modo que una unica pasada del modelo base sobre el documento puede reutilizarse para todos los adaptadores.

Los adaptadores se entrenan y evaluan sobre tareas de comprension lectora y razonamiento sobre documentos (DROP y Qasper), e incluyen variantes con mascara de prefijo (atencion bidireccional en los tokens del prompt por encima del corte k), adaptadores elasticos que sirven varios valores de k con un solo juego de pesos, y controles de orden pregunta-pasaje. El repositorio tiene 4,2 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque propone una tecnica concreta de *multi-adapter serving* con reutilizacion de KV cache y prefix caching, un cuello de botella habitual en despliegues con muchos adaptadores LoRA especializados sobre el mismo modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen2.5-1.5B-Instruct de 28 capas |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base tiene 1.500 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base admite bf16 y cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | peft (transformers) |
| Rank / alpha / dropout LoRA | 16 / 32 / 0.05 |
| Datasets de entrenamiento | ucinlp/drop, allenai/qasper |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16, alpha 32 y dropout 0,05, aplicados sobre el transformer Qwen2.5-1.5B-Instruct de 28 capas. La innovacion principal es la **restriccion por capas**: un adaptador entrenado solo en las capas con indice mayor o igual que k deja intacta la KV cache de las capas inferiores a k, permitiendo que una unica pasada del modelo base sobre un documento sirva a todos los adaptadores. El repositorio incluye adaptadores con k = 7, 9, 11, 12, 13, 14, 17 y 20, ademas de un adaptador de referencia con LoRA completo en las 28 capas.

Se exploran tres variantes adicionales: (1) **mascara de prefijo**, donde los tokens del prompt atienden de forma bidireccional por encima del corte k, lo que requiere una mascara de atencion modificada y no se reproduce con PEFT estandar; (2) **adaptadores elasticos** (`elastic_k7_17/` y `elastic_mask_k7_17/`), un unico adaptador que sirve los cortes 7 a 17 (y en el caso causal tambien k = 0) mediante destilacion con w = 0,5 y top-50, poniendo a cero los pesos LoRA de las capas 0 a k-1 para servir a profundidad k; y (3) **controles de orden pregunta-pasaje** (`Qfirst`, `Qboth`).

El entrenamiento se realizo en bf16 sobre GPU H100/H200, con schedule coseno, 3 epocas sobre 77.400 preguntas de entrenamiento de DROP. Cada configuracion se ejecuto con 3 a 5 semillas. Los adaptadores de Qasper (`qasper_prefix_mask/`) se entrenaron y evaluaron sobre ese dataset con k = 11, 14 y 17.

## Capacidades

- Comprension lectora y razonamiento sobre documentos (tareas DROP y Qasper): respuesta a preguntas que requieren aritmetica, conteo y ordenacion sobre pasajes.
- Servicio multi-adaptador con reutilizacion de KV cache: varios adaptadores comparten la pasada del modelo base sobre el documento.
- Prefix caching: la KV cache de las capas inferiores al corte k es identica a la del modelo base y puede cachearse.
- Adaptadores elasticos: un unico juego de pesos sirve varios niveles de profundidad k.
- Soporte de mascara de prefijo con atencion bidireccional en tokens del prompt (requiere codigo del proyecto `selective_lora`).
- Capacidades generales heredadas del modelo base Qwen2.5-1.5B-Instruct (generacion de texto, codigo, matematicas, tool calling, multilingue), aunque el entrenamiento de los adaptadores se centra en QA sobre documentos.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- **Servicio multi-tenant de QA documental**: desplegar varios adaptadores especializados (por dominio o por cliente) sobre un mismo documento largo, reutilizando la KV cache de las capas inferiores a k y evitando recalcular el prefijo para cada adaptador.
- **Sistemas de preguntas y respuestas sobre informes financieros o cientificos**: usar los adaptadores entrenados en DROP y Qasper para extraer respuestas con aritmetica y conteo sobre tablas y parrafos, aprovechando el prefix caching en documentos repetidos.
- **Evaluacion academica de tecnicas de PEFT**: reproducir las tablas del informe con las 3 a 5 semillas por configuracion y comparar LoRA completo frente a LoRA restringido por capas y frente a mascara de prefijo.
- **Enrutado de adaptadores por profundidad**: usar el adaptador elastico `elastic_k7_17/` para servir distintos valores de k con un solo juego de pesos, poniendo a cero las capas 0 a k-1 segun la profundidad deseada.
- **Investigacion en KV-cache reuse y prefix caching**: emplear los adaptadores como banco de pruebas para medir el ahorro de computo al compartir la pasada del modelo base entre adaptadores.
- **Prototipado de pipelines de atencion modificada**: los adaptadores con mascara de prefijo sirven para validar implementaciones de mascaras de atencion bidireccional en el prompt con el codigo `selective_lora`.
- **Control experimental de sesgo por orden de contexto**: los adaptadores `question_order_control/` (`Qfirst`, `Qboth`) permiten estudiar el efecto del orden pregunta-pasaje en tareas de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las salidas de evaluacion de cada adaptador (metrica EM sobre el split de test de DROP) estan en el repositorio de dataset complementario (`runs.csv`) y en `docs/elastic/drop_full_results.md` del repositorio del proyecto, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen2.5-1.5B-Instruct en bf16 ocupa aproximadamente 3 GB de pesos, mas la KV cache del contexto y los adaptadores LoRA (rango 16 sobre 28 capas, del orden de decenas de MB por adaptador).
- GPU de entrenamiento documentadas: H100 y H200 en bf16.
- GPU recomendadas para inferencia: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para el modelo base en bf16 o cuantizado; A100/H100 para servir muchos adaptadores y documentos largos en paralelo.
- Cabe en GPU consumer: si, el modelo base de 1.500 millones de parametros es apto para GPUs consumer de gama media.
- Opciones de despliegue: PEFT + transformers (flujo documentado en la model card); para la mascara de prefijo es necesario el codigo del proyecto `selective_lora`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados numericos de benchmarks para establecer una comparativa cuantitativa. Como referencia cualitativa, el modelo base Qwen2.5-1.5B-Instruct es un transformer decoder de 1.500 millones de parametros con licencia Apache 2.0, y este repositorio anade adaptadores LoRA restringidos por capas para reutilizacion de KV cache, una funcionalidad que no es estandar en adaptadores LoRA convencionales.

## Limitaciones y advertencias

- Los adaptadores con mascara de prefijo no reproducen el EM reportado si se cargan con PEFT estandar: requieren el codigo del proyecto `selective_lora` para aplicar la mascara de atencion modificada.
- El adaptador elastico `elastic_k7_17/` tiene pesos LoRA en las 28 capas; para servir a profundidad k hay que poner a cero las capas 0 a k-1 con `python -m acclat.adapters depths`.
- `elastic_k7_17/` solo tiene 1 semilla (seed 1) y su run name carece de hash porque la config key no se guardo con el adaptador.
- El control `Qfirst` seed 3 se entreno pero no se evaluo.
- Los adaptadores estan especializados en DROP y Qasper; su rendimiento fuera de esas tareas no esta documentado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; heredados en parte del modelo base Qwen2.5-1.5B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion academica, no un modelo de produccion validado.
- No se documentan idiomas soportados ni longitud de contexto especifica de los adaptadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/selective-lora/selective-lora-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset DROP: https://huggingface.co/datasets/ucinlp/drop
- Dataset Qasper: https://huggingface.co/datasets/allenai/qasper
- Repositorio de dataset complementario con `runs.csv`: no disponible como URL en la informacion proporcionada
- Repositorio del proyecto `selective_lora` / `acclat`: no disponible como URL en la informacion proporcionada
- Informe tecnico: Ahmed, Anas; Khanna, Devajya; Singh, Usneek; Tran, Cao Cong Luan. *Selective-Layer LoRA for KV-Cache Reuse*. CS 6222 final project report, Georgia Institute of Technology, 2026.
