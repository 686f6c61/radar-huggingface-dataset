# syedkhizarrayaz/RegMap-Qwen3-1.7B-GGUF

## Resumen

RegMap-Qwen3-1.7B-GGUF es un ajuste fino (LoRA fusionado) del modelo Qwen3-1.7B de Alibaba, orientado a la gestion de cambios regulatorios en equipos de compliance bancario. Desarrollado por el autor independiente syedkhizarrayaz, el modelo recibe como entrada una circular regulatoria junto con la biblioteca de controles internos del banco y devuelve un JSON estructurado con cada obligacion vinculante, su cita literal, su tipo, plazo, categoria GRC y el control que la cubre (o `GAP` si ninguno lo hace). Resuelve un problema operativo concreto: la revision manual de circulares regulatorias largas puede llevar semanas, y muchas entidades financieras no pueden enviar esos documentos a LLM en la nube por restricciones de residencia y confidencialidad de datos.

El modelo esta pensado para ejecutarse completamente offline en hardware modesto: la cuantizacion Q4_K_M ocupa 1,1 GB y fue probada en un portatil con CPU Intel i5-1235U y 16 GB de RAM sin GPU dedicada. Con 1.720.574.976 parametros (1,7B), contexto derivado de Qwen3 y licencia Apache-2.0, es una propuesta de nicho (regtech/GRC) mas que un modelo de proposito general.

La relevancia actual reside en su enfoque de extraccion de informacion estructurada con trazabilidad verificable (cada cita se comprueba como subcadena literal del texto fuente) y en la tecnica de aumento de datos para corregir el sesgo de mapeo a controles, un fallo tipico en modelos pequenos ajustados sobre tareas de clasificacion con clases minoritarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con LoRA r=16, alpha=32, dropout 0, todas las proyecciones lineales |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita en la informacion proporcionada; la longitud maxima de entrenamiento fue 2048 tokens |
| Tipos de cuantizacion | Q4_K_M (1,1 GB, archivo principal), Q8_0 (v1, conservado para comparacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo base y adaptador), GGUF (Q4_K_M, Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B en el commit `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`, operando en modo no-thinking. Sobre esa base se aplico un ajuste LoRA (r=16, alpha=32, dropout 0, sobre todas las proyecciones lineales) con perdida calculada unicamente sobre los tokens del asistente. El entrenamiento uso un bucle de PyTorch plano con transformers 4.57.6 y peft 0.22.0, pesos en fp32 con autocast fp16, gradient checkpointing, optimizador con lr 2e-4 coseno, 6% de warmup, longitud maxima 2048 y semilla 42. La exportacion se hizo fusionando a fp16 y convirtiendo con `convert_hf_to_gguf.py` y `llama-quantize`.

El dataset de entrenamiento es `syedkhizarrayaz/regmap-obligations` (MIT), con 180 ejemplos sinteticos originales (140 train, 10 validacion, 30 eval held-out). Para la version v2 publicada se anadieron 126 copias aumentadas automaticamente mediante `augment_gaps.py`, que elimina de la biblioteca de controles el control que cubre una obligacion, convirtiendola en `GAP` por construccion; esto eleva la proporcion de GAP del ~20% al 34% de las obligaciones de entrenamiento. La innovacion tecnica principal es precisamente este aumento dirigido a corregir el sesgo de mapeo: en v1, 34 de los 39 errores de mapeo a controles eran casos en que la respuesta correcta era `GAP` pero el modelo eligio un control. El entrenamiento v2 se ejecuto en una Tesla T4 de Colab en 964 s con 10,3 GB de pico de memoria (v1: NVIDIA L4, 244 s). La perdida de validacion paso de 0,928 a 0,140 (mejor 0,116 en el paso 75).

## Capacidades

- Extraccion de informacion estructurada: genera JSON con obligaciones regulatorias vinculantes a partir de una circular y una biblioteca de controles.
- Clasificacion por tipo de obligacion: `must`, `must_not`, `report`, `notify`, `maintain`.
- Asignacion de categoria GRC entre 12 categorias predefinidas (AML/CFT, KYC/CDD, ciber/IT, proteccion de datos, outsourcing, BCP, proteccion al consumidor, conducta de mercado, gobernanza, reporte regulatorio, capital/liquidez, riesgo operacional).
- Extraccion de citas literales con referencia de parrafo, verificables como subcadena exacta del texto fuente.
- Deteccion de plazos (`deadline`) asociados a cada obligacion.
- Mapeo de obligaciones a controles de una biblioteca propia, incluyendo deteccion de `GAP` cuando ningun control cubre la obligacion o cuando el control existente tiene umbral, frecuencia o alcance mas debil.
- Discriminacion entre obligaciones vinculantes y guia blanda ("banks are encouraged to...").
- Manejo de ejemplos sin obligaciones (solo guia blanda) y de bibliotecas con distractores casi coincidentes.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking (se entrena y opera en modo no-thinking).

## Casos de uso

- Primera pasada de gestion de cambios regulatorios: el equipo de compliance introduce una circular nueva y su biblioteca de controles; el modelo devuelve un JSON con todas las obligaciones vinculantes y su control asociado, reduciendo la revision manual de semanas a una cola de revision asistida.
- Deteccion de brechas (GAP analysis): el modelo marca como `GAP` las obligaciones sin control que las cubra, o con control de umbral, frecuencia o alcance insuficiente, lo que permite priorizar el trabajo de diseno de nuevos controles.
- Trazabilidad y auditoria: cada obligacion incluye la cita literal y la referencia de parrafo, de modo que el revisor puede verificar cada linea contra el texto original sin confiar ciegamente en el modelo.
- Despliegue on-premise en entidades con restricciones de residencia de datos: al ejecutarse en CPU con 1,1 GB de pesos, encaja en el portatil o servidor interno del banco sin enviar circulares ni bibliotecas de controles a la nube.
- Clasificacion y etiquetado de obligaciones por categoria GRC: el JSON resultante puede alimentar un sistema de registro de riesgos o un repositorio de cumplimiento para reporting interno.
- Preprocesamiento para pipelines de regtech: la salida estructurada se puede consumir por herramientas posteriores (gestores de tickets, GRC suites) que asignen tareas a responsables.
- Formacion y simulacion: al usar circulares ficticias de reguladores genericos, sirve para entrenar a analistas de compliance en la identificacion de obligaciones y mapeo a controles sin exponer textos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta exclusivamente metricas internas de entrenamiento y evaluacion cualitativa:

| Metrica | v1 | v2 (publicada) |
|---|---|---|
| Perdida de validacion (inicio → fin) | 0,929 → 0,119 | 0,928 → 0,140 (mejor 0,116 en paso 75) |
| Pasos del optimizador (3 epocas, batch 1 × accum 4) | 105 | 200 |
| Filas de entrenamiento | 140 | 266 |
| Plataforma de entrenamiento | NVIDIA L4 (Colab), 244 s, 10,3 GB pico | Tesla T4 (Colab), 964 s, 10,3 GB pico |
| Errores de mapeo a controles en eval | 39, de los cuales 34 eran "oro=GAP, modelo eligio control" | No disponible de forma numerica en la informacion proporcionada |

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 1,1 GB en disco; con overhead de contexto y runtime, el modelo cabe holgadamente en 2-4 GB de RAM. Q8_0 requiere aproximadamente el doble.
- Probado en CPU: Windows 11, Intel Core i5-1235U (10 nucleos), 16 GB RAM, sin GPU dedicada (Intel UHD), Ollama 0.40.16, solo CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) ejecuta el modelo con margen amplio; tambien A100/H100 si se integra en un servicio mayor. El entrenamiento se hizo en T4 y L4 de Colab.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: Ollama (probado, con `Modelfile` incluido), llama.cpp (via GGUF), y cualquier runtime compatible con GGUF. Los pesos safetensors permiten despliegue con transformers/vLLM/TGI si se prefiere el formato nativo.
- Latencia y throughput: no disponibles de forma numerica en la informacion proporcionada. El entrenamiento en CPU del portatil del autor corria a ~2 minutos por ejemplo, dato no representativo de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegMap-Qwen3-1.7B-GGUF | 1,7B | No disponible (entrenado a 2048) | Extraccion de obligaciones regulatorias y mapeo a controles | Apache-2.0 | Hugging Face, GGUF + safetensors |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en la informacion proporcionada | LLM de proposito general | Apache-2.0 | Hugging Face |
| Modelos de extraccion de informacion de proposito general (p. ej. variantes de 1-3B) | 1-3B | Variable | Extraccion generica, sin esquema GRC | Variable | Variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de RegMap con alternativas en la misma tarea. La comparacion con el modelo base Qwen3-1.7B es la mas directa: la model card indica que el base "no es suficiente tal cual", con obligaciones omitidas, truncadas, referencias y categorias mal etiquetadas y un mapeo a controles correcto de aproximadamente el 15%.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Dataset pequeno (180 ejemplos originales, 266 filas de entrenamiento en v2) y completamente sintetico; el rendimiento en circulares reales de reguladores no esta validado en la informacion proporcionada.
- Etiquetas generadas por un unico autor; algunas decisiones de tipo o categoria (por ejemplo `report` frente a `notify`) son discutibles segun la propia model card.
- Riesgo de alucinacion en las citas: aunque el checker valida que cada `quote` sea subcadena literal del texto en el dataset de entrenamiento, en produccion conviene verificar cada cita contra el documento original antes de aceptarla.
- El modelo puede seguir cometiendo errores de mapeo a controles, especialmente en casos limite con controles casi coincidentes (distractores con umbral o frecuencia incorrectos).
- No soporta tool calling, function calling, agentes multi-paso, vision ni modo thinking; su uso esta acotado a la tarea de extraccion y clasificacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre idoneidad regulatoria; la salida debe pasar por revision humana antes de cualquier decision de compliance.
- El contexto de entrenamiento es de 2048 tokens; circulares mas largas requieren troceado, lo que puede romper la coherencia entre obligaciones y controles.
- La fecha de creacion indicada (2026-11-28) es futura respecto a la fecha habitual de publicacion; verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syedkhizarrayaz/RegMap-Qwen3-1.7B-GGUF
- Dataset: https://huggingface.co/datasets/syedkhizarrayaz/regmap-obligations
- Notebook de entrenamiento v2: https://huggingface.co/syedkhizarrayaz/RegMap-Qwen3-1.7B-GGUF/tree/main/code/notebooks
- Evidencia de ejecucion v2: https://huggingface.co/syedkhizarrayaz/RegMap-Qwen3-1.7B-GGUF/blob/main/run_evidence_v2.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
