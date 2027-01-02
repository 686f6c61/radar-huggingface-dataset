# RockTheBoat/DataDecide-300M-OPRD-VANILLA-D68-200-20270101-195001

## Resumen

El modelo `DataDecide-300M-OPRD-VANILLA-D68-200-20270101-195001` es un checkpoint experimental de destilacion de conocimiento (knowledge distillation) publicado en el Hub bajo la organizacion `RockTheBoat`. Se trata de un estudiante de aproximadamente 371 millones de parametros inicializado a partir del modelo base `allenai/DataDecide-dolma1_7-300M`, un transformer tipo Llama de la familia DataDecide de Ai2, empleado como banco de pruebas controlado para estudiar el efecto de distintas recetas de datos y destilacion sobre modelos de media escala.

El checkpoint corresponde concretamente a un estudiante identificado por el hash `e8b0765…` que ha sido entrenado durante 200 pasos contra un profesor identificado por el hash `4b1b42f…`, siguiendo una variante denominada OPRD-VANILLA-D68. El unico resultado numerico publicado es una perdida NLL sobre el conjunto de retencion de Dolma de 2,5364944. Por su naturaleza de experimento de investigacion, el modelo no aporta pipeline declarado, ni idiomas, ni licencia, y no incluye datos de evaluacion en tareas aguas abajo.

Su relevancia es acotada: sirve como referencia reproducible de una receta de destilacion y de la infraestructura de codigo abierta asociada (`OPRD-Link`), no como modelo listo para produccion. La fecha de creacion y actualizacion indicadas en el Hub (1 de enero de 2027) y el sufijo del identificador son coherentes con un barrido experimental automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo tipo Llama (familia DataDecide) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de `allenai/DataDecide-dolma1_7-300M`, un transformer decoder-only con tokenizacion y configuracion tipo Llama, adaptada a la escala de unos 370 millones de parametros y utilizada dentro del programa DataDecide para medir de forma controlada el impacto de decisiones sobre datos de entrenamiento mezclados de Dolma. No se proporcionan en la informacion disponible detalles sobre el numero de capas, cabezas de atencion, dimension de embeddings ni datos de entrenamiento del modelo base.

El checkpoint concreto es el resultado de una etapa de destilacion de conocimiento: un estudiante (hash `e8b07659747686d1cc234e7434b0c9b81b811256`) se entrena tomando como referencia las predicciones de un profesor (hash `4b1b42ff7c5224a077c4f5624824dd7c8bbe98d7`) a lo largo de 200 pasos de entrenamiento. La receta se denomina OPRD-VANILLA-D68 y el codigo asociado publica en el repositorio `OPRD-Link`, en el directorio `olmicro`, lo que permite reproducir la configuracion exacta del experimento. El unico indicador de calidad reportado es la perdida de entropia cruzada normalizada (NLL) sobre el conjunto de retencion de Dolma, con valor 2,5364944. No se describe si la destilacion emplea KL sobre logits, coincidencia sobre tokens de profesor, o una combinacion de ambas, ni si hubo etapas posteriores de ajuste con feedback humano.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt, limitada a escala de ~370 millones de parametros.
- Aprendizaje por destilacion de conocimiento: el modelo esta optimizado para aproximar la distribucion del profesor usado en el entrenamiento.
- Capacidad muy limitada de razonamiento multi-paso, codigo, matematicas y seguimiento de instrucciones complejas, al no haberse reportado etapas de instruccion ni ajuste por preferencias.
- Soporte de tool calling / function calling: no disponible; no se declara ni se ha entrenado para ello.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles; no se declara el conjunto de idiomas.
- Capacidad especial (modo de pensamiento, vision, audio): no disponible.

## Casos de uso

- Referencia de investigacion en destilacion de conocimiento: sirve como punto de control reproducible para comparar recetas alternativas de destilacion sobre el mismo modelo base DataDecide 300M, fijando el valor de NLL de Dolma (2,5364944) como linea base.
- Analisis de la dinamica de entrenamiento de estudiantes: al haberse registrado el checkpoint tras exactamente 200 pasos, permite estudiar la evolucion temprana de la perdida y del acuerdo con el profesor sin tener que reentrenar desde cero.
- Pruebas de reproduccion y validacion del codigo `OPRD-Link`: util como artefacto de prueba para comprobar que la implementacion en `olmicro` reproduce el NLL reportado sobre el conjunto de retencion de Dolma.
- Experimentos de escalado comparado: al compartir arquitectura y modelo base con la familia DataDecide-dolma1_7-300M, sirve para comparar curvas de aprendizaje entre modelos entrenados en bruto y modelos destilados.
- Exploracion academica de mezcla de datos y destilacion en modelos de 300-400 millones de parametros, categoria que suele utilizarse como entorno controlado antes de escalar a modelos mayores.
- Inferencia experimental en entornos de muy bajos recursos: con 371 millones de parametros cabe en GPU consumer para generacion de texto simple, si bien la ausencia de evaluaciones de calidad desaconseja usarlo fuera de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato numerico reportado es la perdida NLL sobre el conjunto de retencion de Dolma:

| Metrica | Valor |
|---|---|
| Held-out Dolma NLL | 2,5364944 |
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| HellaSwag | no disponible |
| ARC | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,75-1,0 GB solo para pesos, mas el espacio para cache KV, que depende de la longitud de contexto (no disponible); margen habitual de 2-4 GB con contexto moderado.
- VRAM estimada en cuantizacion int8: aproximadamente 0,4 GB de pesos; en int4, en torno a 0,2-0,25 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede alojar el modelo sin problemas; tarjetas de datacenter como A100, H100, L40S o A10 no son necesarias por capacidad, solo por paralelismo o throughput.
- Compatibilidad con GPU consumer: si, cabe con holgura en RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070, RTX 4090 y tarjetas Apple Silicon con memoria unificada.
- Opciones de despliegue: el Hub no declara pipeline; los formatos publicados son safetensors, por lo que vLLM, TGI, Text Generation Inference o `transformers` con la arquitectura Llama son las rutas naturales. Para llama.cpp u Ollama habria que convertir previamente a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-VANILLA-D68-200 | 371.491.840 | no disponible | NLL Dolma 2,5364944; sin benchmarks | no disponible | Hub, 0 descargas, 0 likes |
| allenai/DataDecide-dolma1_7-300M (modelo base) | ~300M segun nombre, exacto no disponible | no disponible | no disponible en esta ficha | no disponible | Hub de Ai2 |
| Otros checkpoints DataDecide de 300M | rango ~300M | no disponible | NLL Dolma varia por configuracion | no disponible | Hub de Ai2 |

La comparativa se limita a la propia familia DataDecide, ya que no se dispone de evaluaciones que permitan confrontar el checkpoint con alternativas externas como Qwen2.5-0.5B, Llama-3.2-1B o SmolLM2-360M. Para estos ultimos, los datos no estan disponibles en la informacion proporcionada para esta ficha.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como `experimental`; no hay pipeline declarado ni evaluaciones aguas abajo que acrediten su calidad.
- Licencia no disponible: al no figurar en el Hub, no se puede asumir ningun uso comercial ni redistribucion; se deben consultar las condiciones del modelo base `allenai/DataDecide-dolma1_7-300M`.
- Idiomas no declarados: se desconoce la cobertura linguistica y no cabe asumir buen rendimiento en castellano u otros idiomas.
- Contexto desconocido: no se publica longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Riesgo de alucinacion: al ser un modelo destilado de 200 pasos y sin ajuste de instrucciones, la fidelidad factual y el seguimiento de instrucciones no estan garantizados y son probablemente bajos.
- Ausencia de mitigaciones de sesgo: no se reporta evaluacion de sesgos, toxicidad ni seguridad.
- Sesgos heredados: el estudiante aproxima al profesor y, por extension, los sesgos de los datos Dolma y del modelo base pueden transferirse.
- Sin cuantizaciones oficiales: los pesos estan en safetensors; cualquier despliegue en llama.cpp, Ollama u otros formatos requiere conversion no verificada.
- Uso en produccion desaconsejado: el checkpoint esta pensado para investigacion sobre recetas de entrenamiento, no para aplicaciones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-VANILLA-D68-200-20270101-195001
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link, directorio `olmicro`): https://github.com/adamo1139/OPRD-Link/tree/main/olmicro
