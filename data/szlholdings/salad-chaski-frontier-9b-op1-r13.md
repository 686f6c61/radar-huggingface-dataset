# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r13

## Resumen

salad-chaski-frontier-9b-op1-r13 es un repositorio de Hugging Face publicado por la organizacion SZLHOLDINGS que se presenta como un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, orientado a generacion de texto y etiquetado por su autor como parte de un "programa frontier de 9B con conciencia de abstencion" (abstention-aware frontier program) denominado salad-chaski-frontier-9b-op1.

Sin embargo, la propia model card declara explicitamente que el repositorio es un placeholder documental: no contiene archivos de pesos ("NO WEIGHT FILES AT AUDIT", "card-only placeholder"), por lo que no es un modelo ejecutable ni descargable en la practica. El estado interno indicado es "STAGED / NO WEIGHT FILES AT AUDIT", con la finalizacion pendiente de la cola secuencial del estate del autor. El repositorio ocupa 0.0 GB y sus 18 archivos son unicamente documentacion y configuracion.

Es relevante ahora unicamente como registro de trazabilidad dentro del ecosistema SZLHOLDINGS: su card sustituye textos placeholder previos y documenta la auditoria LAP105 (fecha 2026-12-06) y el eslabon de la "ladder" salad-chaski-frontier-9b-op1, cuyo incumbente operativo en el momento de la auditoria era SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25. Cualquier evaluacion tecnica del modelo debe consultar ese repositorio hermano o el indice de familia, no este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base declarado es Qwen/Qwen3.5-9B; no se detalla arquitectura del finetune) |
| Parametros totales | No disponible en la informacion proporcionada (el sufijo del nombre sugiere 9B, sin confirmacion tecnica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (no hay archivos de pesos en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del finetune en la documentacion disponible. El unico dato tecnico firme es que se declara como modelo derivado de Qwen/Qwen3.5-9B mediante la etiqueta `base_model:Qwen/Qwen3.5-9B` y `base_model:finetune:Qwen/Qwen3.5-9B`, lo que implica una relacion de ajuste fino sobre ese checkpoint base. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

La model card menciona que el programa se denomina "abstention-aware frontier program", lo que sugiere que el objetivo declarado del ajuste es incorporar conciencia de abstencion (capacidad de rechazar responder cuando no hay informacion suficiente), aunque no se aporta ningun detalle metodologico ni metrica que lo respalde en la informacion disponible. El material de auditoria remite a recibos internos del estate (SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/) que no forman parte de la informacion proporcionada.

## Capacidades

- Generacion de texto: la pipeline declarada es `text-generation`, por lo que esa es la unica capacidad atribuida formalmente.
- Conciencia de abstencion: mencionada en el nombre del programa ("abstention-aware"), sin especificacion tecnica ni evaluacion publicada.
- Razonamiento, codigo, matematicas, vision: no disponible; no hay evidencia en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas figura como no disponible).
- Modos especiales (thinking, vision, audio): no disponible.

Advertencia critica: al no contener pesos, ninguna de estas capacidades es verificable ni ejecutable a partir de este repositorio.

## Casos de uso

- Trazabilidad y auditoria de linaje de modelos: el repositorio sirve como registro documental de un eslabon concreto (r13) dentro de la ladder salad-chaski-frontier-9b-op1, permitiendo reconstruir el historial de versiones y las fechas de auditoria del estate SZLHOLDINGS. Es util para equipos de gobernanza de modelos que necesitan inventariar activos y detectar repositorios sin artefactos publicados.
- Deteccion de placeholders en catalogos internos: al declararse explicitamente "card-only placeholder" y "no servable model weights", el repositorio puede usarse como referencia para construir reglas de validacion automatica que marquen repositorios no desplegables antes de que un pipeline intente cargarlos con `from_pretrained`, que fallara por ausencia de pesos.
- Documentacion de politicas de gobernanza de IA: la card incluye sellos de gobernanza (estate index, source of record, scorecard) que son un ejemplo de plantilla de documentacion de procedencia para asset management de modelos en organizaciones con requisitos de auditoria.
- Redireccionamiento a artefactos operativos: para equipos que encuentren este repositorio por busqueda, la card indica el incumbente operativo (salad-chaski-frontier-9b-op1-r20-shrink25) y remite al indice de familia, lo que permite un caso de uso de enrutamiento de consultas tecnicas hacia el repositorio correcto.
- Analisis de la relacion de finetune sobre Qwen3.5-9B: investigadores que estudien el ecosistema de derivados de Qwen3.5-9B pueden usar la metadata `base_model` y `base_model:finetune` como un punto de datos sobre esquemas de versionado y nomenclatura de finetunes en el ecosistema.
- Gestion de incidencias y solicitudes de acceso: la model card invita a abrir un issue si se necesita acceso al modelo o preguntar por disponibilidad, lo que da un caso de uso concreto de uso del repositorio como canal de comunicacion con el autor.

No se recomienda ningun caso de uso de inferencia, produccion ni evaluacion de calidad con este repositorio, porque no contiene pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica comparativa; tampoco se han provisionado resultados de evaluacion de "abstention" que respalden la etiqueta del programa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no existir archivos de pesos, no hay requisitos materiales definidos en el repositorio.
- GPU recomendadas: no disponible. Como referencia puramente orientativa del modelo base declarado (Qwen3.5-9B, ~9B parametros) y no confirmada por el autor, un 9B en precision FP16 requeriria aproximadamente 18 GB de VRAM solo para pesos, y en cuantizacion de 4 bits del orden de 5-6 GB; estos calculos son estimaciones genericas del modelo base y no han sido verificados con el finetune.
- Si cabe en consumer GPU: no disponible como dato del modelo; aplicando la referencia del base, un 9B cuantizado a 4-8 bits cabria en GPUs consumer con 8-12 GB (por ejemplo, RTX 4060 Ti 16 GB o RTX 4070), de nuevo como orientacion no confirmada.
- Opciones de despliegue: no disponible. `from_pretrained` fallara porque faltan los archivos de peso; no consta publicacion en GGUF, safetensors ni otro formato, ni soporte declarado en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r13 (este) | no disponible | no disponible | no disponible | apache-2.0 | No: card-only placeholder, 0 archivos de pesos |
| SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25 | no disponible | no disponible | no disponible | no disponible | Declarado "incumbente operativo" en la auditoria, sin verificacion en la informacion proporcionada |
| Qwen/Qwen3.5-9B (modelo base declarado) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | No consta en la informacion proporcionada |

La comparativa se limita a los modelos referenciados en el propio repositorio; no se dispone de datos de rendimiento de ninguno de ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de pesos: el repositorio no contiene archivos de modelo (0.0 GB, 18 archivos de documentacion y configuracion). Cargarlo con `from_pretrained` fallara por ausencia de pesos; no es un problema de instalacion ni de entorno.
- No es un modelo ejecutable: la propia card lo califica de "card-only placeholder" y advierte de que no debe citarse como modelo ejecutable; remite al indice de familia.
- Estado "STAGED": el autor indica que la publicacion de pesos esta pendiente de una cola secuencial interna, sin fecha de finalizacion publicada.
- Sin datos de entrenamiento: no hay informacion sobre datos, tokens, tecnicas de alineacion ni evaluacion, por lo que no es posible evaluar sesgos, riesgo de alucinacion ni idiomas soportados.
- Sin benchmark ni evaluacion de abstencion publicada: la promesa de "conciencia de abstencion" del nombre del programa no esta respaldada por metricas en la informacion disponible.
- Licencia apache-2.0 declarada en la card: permite uso comercial del contenido de la card y, en su caso, de los pesos cuando se publiquen, pero al no haber pesos la cuestion es en la practica inaplicable. Debe revisarse tambien la licencia del modelo base Qwen/Qwen3.5-9B antes de cualquier uso derivado, dato no disponible aqui.
- Descargas y likes en cero: el autor indica que cero descargas es esperado en repositorios internos, de linaje o canary, y no un defecto; aun asi, confirma que el repositorio no tiene uso externo documentado.
- La documentacion hace referencia a rutas y recibos internos del estate (wave-logs, mesh/2026-12-06/ouroboros/lap105-model-audit/) no accesibles en la informacion proporcionada, lo que limita la verificacion independiente de las afirmaciones de auditoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r13
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Incumbente operativo referenciado en la card (r20-shrink25): https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r20-shrink25
- Indice del estate referenciado en la card (commander-bridge): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro del autor: https://github.com/szl-holdings
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
