# sdivyanshu90/cycle-ledger-model

## Resumen

CycleLedger es un adaptador LoRA publicado por el usuario sdivyanshu90 sobre el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` (implementación `Gemma4ForConditionalGeneration`, construida a partir de `google/gemma-4-E4B-it`). Su función es extraer de una secuencia de pasos de razonamiento indexados un grafo dirigido de dependencias en JSON estricto, sin prosa, con las claves `edges` y `unverified_axioms`, para que un verificador determinista externo (detector de ciclos Kahn/DFS) emita la salida canónica `{circular_step_idx, unverified_axioms}`.

El adaptador entrena 34.881.536 parámetros (0,4373 % de los 7,98B del modelo base) con LoRA de rango 16 y alpha 32, aplicado únicamente a las proyecciones lineales de la torre de texto. La propuesta es relevante porque convierte la detección de razonamiento circular y de axiomas no verificados ("deuda epistémica") en una tarea de extracción estructurada auditable, en lugar de confiar en el juicio libre del modelo: el adaptador solo construye el grafo y el código determinista decide si hay ciclo.

El repositorio pesa 0,1 GB, no registra descargas ni likes y se publicó el 27 de diciembre de 2026. La ficha se apoya exclusivamente en la model card y los metadatos disponibles; los datos ausentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal `Gemma4ForConditionalGeneration`; LoRA aplicado solo a las proyecciones lineales de la torre de texto (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) |
| Parametros totales | 34.881.536 parámetros entrenables en el adaptador (0,4373 % de los 7,98B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base se referencia en BF16) |
| Idiomas soportados | no disponible (los idiomas del adaptador no están declarados en los metadatos) |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) para el adaptador; scripts auxiliares Apache-2.0; dataset CC0-1.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base en BF16 con revisión fijada `45cdd367821cb229f1484dfa665954f738f710dc` |

## Arquitectura y entrenamiento

El adaptador se monta sobre `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, que internamente expone la clase `Gemma4ForConditionalGeneration` derivada de `google/gemma-4-E4B-it`. La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, restringida a las siete proyecciones lineales de la torre de texto; las torres de visión y audio quedan excluidas. El entrenamiento se hizo en Hugging Face Jobs sobre una NVIDIA L40S durante 844,2 s de ejecución de script, con semilla 20261227, 2 épocas sobre `train.jsonl` (768 trazas), batch efectivo de 16 (batch 4 × acumulación de gradiente 4), tasa de aprendizaje 2e-4 con planificador coseno y 10 % de warmup, BF16 y checkpointing de gradientes. La pérdida es de entropía cruzada con máscara de solo finalización (completion-only), y pasa de 0,2148 en la época 1 a 0,00027 en la época 2.

No se indica numero de tokens de entrenamiento ni composicion detallada del dataset mas alla de `sdivyanshu90/cycle-ledger-data` (768 trazas de entrenamiento, 256 de validacion, 256 de test congelado y 120 de un conjunto independiente escrito a mano). Tampoco se documenta RLHF, DPO ni preferencias. La innovacion tecnica principal es el contrato de salida: el modelo emite un JSON minificado con `edges` y `unverified_axioms`, y un verificador deterministico Kahn/DFS produce `{circular_step_idx, unverified_axioms}`. La model card reporta `dag_bypass_conflict_count = 0`, `json_valid_rate = 1.0000` y `prose_without_indices_rate = 0.0000` en las tres particiones evaluadas. Como control causal se aplica una permutacion interior de pasos que reduce la F1 conjunta de paso en 0,6169 en test congelado y 0,7600 en el conjunto independiente, lo que sugiere que el adaptador aprende dependencias dirigidas y no indicios superficiales.

## Capacidades

- Extracción de grafos dirigidos de dependencias en JSON estricto y sin prosa a partir de pasos de razonamiento indexados.
- Identificación de axiomas no verificados (deuda epistémica) dentro de una cadena de razonamiento.
- Producción de salida conforme al contrato `{"edges": [[u, v], ...], "unverified_axioms": [i, ...]}` para verificador determinista externo.
- Detección de razonamiento circular delegando el cómputo de ciclos en Kahn/DFS, con `circular_step_idx` canónico.
- Generalización a dominios no vistos: la model card reporta F1 conjunta 1,0000 en 10 dominios independientes (vacunas de cadena de frío, ósmosis inversa, gobernador de ascensor, aliviadero de presa, lastre marino, curva de frenado ferroviario, térmico satelital, fábrica de semiconductores, flota de AMR de almacén, pitch de turbina eólica).
- Robustez a ciclos de 2, 3 y 4 saltos (F1 1,0000 en validación y test congelado).
- Capacidades de visión y audio: no disponible para el adaptador (las torres correspondientes excluidas del entrenamiento); el modelo base es multimodal.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking o etiquetas de razonamiento: no disponible.

## Casos de uso

- Auditoría de cadenas de razonamiento en asistentes de código: introducir los pasos del LLM como lista indexada y obtener el grafo de dependencias y los axiomas asumidos sin verificar; el verificador calcula si existe ciclo y devuelve `circular_step_idx` para bloquear la respuesta en un pipeline de CI.
- Validación de explicaciones en sistemas médicos o industriales: los pasos se pasan al adaptador, un detector determinista marca dependencias circulares y el sistema rechaza o pide evidencia adicional de cada axioma no verificado antes de mostrar el resultado al usuario.
- Generación de conjuntos de datos de auditoría: ejecutar el adaptador sobre trazas históricas de un bot para clasificar razonamiento circular y deuda epistémica y agrupar los casos para revisión humana.
- Revisión automática de pruebas y demostraciones formales informales: los pasos indexados de un boceto de prueba se transforman en DAG; un verificador posterior señala los pasos que se apoyan en axiomas no comprobados.
- Control anti-colapso en evaluación interna: aplicar permutaciones de pasos como control causal para estimar la dependencia real de las predicciones respecto al orden; la model card reporta caídas de 0,62 a 0,76 en F1 con este control.
- Integración en un analizador de trazas de agentes: el adaptador produce JSON de validación que un comprobador de ciclos en Python consume para detectar contradicciones antes de ejecutar acciones multi-paso.
- Ejemplo mínimo de uso: invocar `PeftModel.from_pretrained` sobre el base en BF16 con `device_map="auto"`, generar con `max_new_tokens=144` y pasar la salida por `parse_strict_graph_json` y `build_contract_output` (funciones del paquete de scripts del autor).
- Latencia observada durante el entrenamiento: 208,5–247,0 ms por traza con decodificación codiciosa a batch 32 en L40S, útil para dimensionar un servicio de verificación en línea.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor:

| Partición | Joint F1 base sin ajustar | Joint F1 heurística | Joint Step F1 LoRA | Edge F1 | Cycle / Axiom F1 | Exact Match | FPR en acíclicos | Lift vs. mejor línea base (IC 95 %) | Caída con permutación de pasos |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|
| `validation` (256 trazas, 4 dominios no vistos) | 0,0000 | 0,4067 | 1,0000 | 0,9998 | 1,0000 / 1,0000 | 1,0000 | 0,0000 | +0,5933 `[+0,5611, +0,6279]` | -0,6283 |
| `frozen test` (256 trazas, 4 dominios no vistos) | 0,0000 | 0,5179 | 1,0000 | 0,9998 | 1,0000 / 1,0000 | 1,0000 | 0,0000 | +0,4821 `[+0,4459, +0,5186]` | -0,6169 |
| `independent` (120 trazas manuales, 10 dominios) | 0,0000 | 0,3871 | 1,0000 | 0,9994 | 1,0000 / 1,0000 | 1,0000 | 0,0000 | +0,6129 `[+0,5661, +0,6623]` | -0,7600 |

Métricas adicionales reportadas: validez de JSON 1,0000; tasa de prosa sin índices 0,0000; conflictos de bypass del DAG 0 en las tres particiones; F1 de ciclo por saltos 1,0000 (2, 3 y 4 saltos en validación y test congelado) y 1,0000 (2 y 3 saltos en el conjunto independiente). En los 10 dominios independientes por separado, la F1 conjunta es 1,0000 en todos.

Errores documentados: un borde forward espurio `(0, 6)` en `d03-fpga_clock_domain-g00-r2` del test congelado (sin aristas perdidas, con `edge_f1 = 0,9998`), otro borde espurio `(2, 5)` en validación (`d03-airspace_separation-g09-r2`) y en el conjunto independiente (`ind-hydro_dam_spillway-08`). La heurística determinista falló en `d03-nuclear_scram_logic-g00-r2` al no detectar un axioma disfrazado en el paso 1 y marcar falsamente un paso justificado con matiz "obviously". El modelo base sin ajustar emitía listas planas con vallas Markdown y fallaba el parseo estricto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador pesa 0,1 GB y los parámetros base suman 7,98B en BF16, por lo que en BF16 rondaría los 16 GB de pesos más el sobrecoste de activaciones con `device_map="auto"`, y menos con cuantización a 8 o 4 bits del base.
- GPU recomendadas: NVIDIA L40S (usada en el entrenamiento del autor, con 208,5–247,0 ms por traza a batch 32 en decodificación codiciosa); una A100 40/80 GB o H100 son adecuadas para el base en BF16; en consumer, una RTX 4090 de 24 GB o una RTX 3090 de 24 GB soportan el base en BF16 con holgura justa, y de forma cómoda cuantizado a 8 o 4 bits.
- Cabe en consumer GPU: sí, en tarjetas de 24 GB o más con cuantización; con BF16 completo está en el límite y puede requerir descarga de capas a CPU.
- Opciones de despliegue: PEFT más Transformers (flujo documentado con `PeftModel` y `AutoModelForImageTextToText`); llama.cpp, Ollama, vLLM y TGI no están documentados para este adaptador, dado que el base es multimodal y el adaptador es solo LoRA.
- Latencia y throughput estimados: 208,5–247,0 ms por traza codiciosa a batch 32 en L40S; no se publican cifras de throughput agregado ni de cuantización.
- La inferencia requiere fijar la revisión del base (`45cdd367821cb229f1484dfa665954f738f710dc`) para reproducir los resultados.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros relevantes | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CycleLedger (sdivyanshu90/cycle-ledger-model) | Adaptador LoRA sobre base 7,98B | 34,88M entrenables | no disponible | Joint Step F1 1,0000; Edge F1 0,9994–0,9998 | OpenMDW-1.1 | Hugging Face, 0 descargas |
| Base sin ajustar (NVIDIA-Nemotron-3.5-Bolt-E4B) | Modelo multimodal | 7,98B | no disponible | Joint F1 0,0000 en el contrato estricto (emite Markdown con vallas) | no disponible en la información | Hugging Face, revision fijada |
| Heurística determinista del autor | Reglas sobre texto | no aplica | no aplica | Joint F1 0,3871–0,5179 | scripts Apache-2.0 | incluida con el repositorio |
| Otros modelos de razonamiento de tamaño 7–8B genéricos | no disponible | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

La comparativa se limita al propio ecosistema del autor, ya que no se han descrito modelos comparables con el mismo contrato de extracción de DAG en la información disponible.

## Limitaciones y advertencias

- Alucinación: el adaptador puede añadir aristas forward espurias aisladas (se documentan tres casos, uno por partición), lo que rebaja `edge_f1` a 0,9998 o 0,9994 en esos ejemplos si bien no altera el `circular_step_idx` ni los axiomas en los casos observados.
- Sesgos conocidos: no disponible; no se han publicado análisis de sesgo.
- Idioma: los metadatos no declaran idiomas soportados; toda la evaluación descrita se apoya en trazas textuales en inglés, por lo que el comportamiento en castellano no está documentado.
- Contexto máximo: no disponible; el tamaño de los pasos de entrada y el límite de la ventana del base son datos ausentes.
- Dependencia de código auxiliar: la salida del adaptador no es autosuficiente; requiere `parse_strict_graph_json`, `build_contract_output` y el detector Kahn/DFS del repositorio del autor, lo que añade riesgo de integración y de evolución de la API de ese código.
- Restricción de licencia: OpenMDW-1.1 (licencia de tipo "other" en los metadatos de Hugging Face); hay que revisar términos de uso comercial y atribución antes de desplegar en producción. El dataset es CC0-1.0 y los scripts Apache-2.0, lo que no cubre los pesos del modelo base.
- Despliegue: el adaptador excluye las torres de visión y audio, por lo que no hereda las capacidades multimodales del base; no hay recetas publicadas para llama.cpp o vLLM y la revisión exacta del base es necesaria para reproducir métricas.
- Generalización: las métricas de 1,0000 se obtuvieron sobre 256 y 120 trazas; el comportamiento con trazas muy largas, ruidosas o con varios ciclos simultáneos no está documentado.
- Repositorio con 0 descargas y 0 likes y actualizado aproximadamente 29 minutos después de su creación: no hay evidencia de revisión externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/cycle-ledger-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 (revisión `45cdd367821cb229f1484dfa665954f738f710dc`)
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/cycle-ledger-data
- Modelo de referencia de la arquitectura: `google/gemma-4-E4B-it` (enlace directo no disponible en la información proporcionada)
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Job de entrenamiento de Hugging Face (referencia interna del autor): `6b30fca7b24e6835cb6fb455`, sin URL directa en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
