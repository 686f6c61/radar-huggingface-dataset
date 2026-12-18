# pradhankukiran/inkling-2-mini-vuln-triage-lora

## Resumen

`pradhankukiran/inkling-2-mini-vuln-triage-lora` es un adaptador QLoRA en BF16, publicado por el usuario pradhankukiran, que se aplica sobre el modelo base `unsloth/Inkling-2-Mini-unsloth-bnb-4bit` (a su vez derivado de `thinkingmachines/Inkling-2-Mini`, un MoE disperso con arquitectura "looped" `Inkling2LoopForConditionalGeneration`). El adaptador está especializado en triaje estructurado de vulnerabilidades: a partir de un aviso CVE/GHSA/PySec y/o de un diff de parche en formato git, devuelve un único objeto JSON con severidad, identificadores CWE y técnicas MITRE ATT&CK.

La propuesta es deliberadamente acotada: inferencia de un solo paso y en modo "no thinking", con salida JSON estricta validada contra un esquema Pydantic (`extra="forbid"`). Según la model card, el adaptador alcanza un 99,93 % de cumplimiento estricto de esquema sobre un conjunto de test bloqueado de 2.686 registros, con 100 % en las tareas de `attack`, `cwe`, `joint_sev_cwe`, `patch_diff_only` y `patch_full`.

Su relevancia práctica reside en que convierte un SLM pequeño en un componente determinista de pipelines de seguridad, con auditoría de fuga de datos entre particiones y soporte para tres modos de entrada (solo aviso, solo diff, aviso más parche), lo que permite integrarlo en flujos de clasificación masiva de vulnerabilidades sin depender de un LLM grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre MoE disperso "looped" (`Inkling2LoopForConditionalGeneration`); layout de LoRA fusionado de Unsloth (`lora_B_layout`, `unsloth_fused_expert_lora`) |
| Parametros totales | No disponible (el adaptador ocupa 1,6 GB en el repositorio; los parámetros del modelo base no se detallan en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens (valor configurado en el ejemplo de carga con `max_seq_length=2048`); la longitud nativa del modelo base no se indica |
| Tipos de cuantizacion | Base cargada en 4 bits (`load_in_4bit=True`, base `unsloth-bnb-4bit`); adaptador entrenado en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA en BF16 sobre una base cuantizada a 4 bits con Unsloth, con SFT gestionado por TRL. El modelo base es un MoE disperso con mecanismo de bucle (`Inkling2LoopForConditionalGeneration`), y el adaptador emplea el layout de LoRA fusionado para expertos de Unsloth. La carga requiere `FastModel` de Unsloth con la pila probada (`transformers==5.24.0`, `trl==1.15.0`, `torch>=2.4.0,<2.16.0`, `unsloth`/`unsloth_zoo` desde git); `peft 0.22.0` emite un aviso inofensivo por claves no reconocidas.

Los datos de entrenamiento proceden de cuatro conjuntos públicos: `CIRCL/vulnerability-scores`, `exploitintel/cve-cwe-consensus`, `CIRCL/vulnerability-attack-techniques` y `CIRCL/vulnerability-cwe-patch`. La model card documenta una auditoría de fuga entre particiones: se excluyeron 40.878 filas de errata `csaf_*` multi-CVE que provocaban 18.295 solapamientos internos de alias, y se reanclaron todas las fuentes al split de grupo de `vulnerability-scores`. Tras esa corrección, las tasas de fuga originales detectadas (84,3 % en `vulnerability-attack-techniques`, 79,6 % en `cve-cwe-consensus`, 85,7 % en `vulnerability-cwe-patch`) quedan eliminadas, con 0 solapamientos entre particiones verificados sobre `vuln_id`, `alias`, entidades `id <-> alias` y descripciones normalizadas.

La innovación técnica destacable es que el adaptador elimina la necesidad de prefill: mientras que el `Inkling-2-Mini` original emite la etiqueta think incluso con `reasoning_effort="none"`, este adaptador emite directamente la etiqueta de texto y el JSON. Además, la model card recomienda truncado preservando la cola (nunca truncado por la derecha) para mantener intacto el marcador final de turno en diffs largos.

## Capacidades

- Generación de JSON estricto con esquema acotado a la tarea: claves `severity`, `cwe_ids` y `attack_techniques`, validadas con Pydantic (`extra="forbid"`), sin etiquetas vacías para anotaciones ausentes.
- Clasificación de severidad en cuatro niveles: Low (<4,0), Medium (4,0-6,9), High (7,0-8,9) y Critical (>=9,0).
- Mapeo a CWE View-1003, devolviendo una lista ordenada de identificadores (por ejemplo `["CWE-89"]`).
- Mapeo a técnicas padre de MITRE ATT&CK (por ejemplo `["T1190"]`).
- Tres modos de entrada: `advisory` (descripción CVE/GHSA/PySec), `diff_only` (diff unificado de git sin descripción ni mensaje de commit) y `advisory_and_patch` (descripción, mensaje de commit recortado y diff unificado).
- Inferencia de un solo paso y en modo no-thinking, sin razonamiento intermedio ni prefill.
- Salida determinista con decodificación voraz (`do_sample=False`), adecuada para pipelines automatizados.
- Soporte de conversación mediante plantilla de chat (`apply_chat_template`) con `reasoning_effort="none"`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Triaje masivo de avisos CVE: el adaptador procesa descripciones de CVE/GHSA/PySec y devuelve severidad y CWE en JSON validado, lo que permite clasificar lotes de miles de avisos de forma determinista y sin post-procesado frágil.
- Priorización de parches en CI/CD: con el modo `diff_only`, un pipeline puede analizar el diff de un commit o pull request y asignar severidad y CWE antes del merge, usando la salida JSON como condición de puerta.
- Enriquecimiento de bases de datos de vulnerabilidades: el modo `advisory_and_patch` combina descripción, mensaje de commit y diff para completar campos de severidad, CWE y técnica ATT&CK en registros incompletos.
- Correlación con MITRE ATT&CK: la salida `attack_techniques` permite mapear vulnerabilidades a técnicas padre y alimentar matrices de amenazas o informes de exposición.
- Análisis de parches sin contexto: cuando solo se dispone del diff (por ejemplo, parches retroactivos o commits sin mensaje), el modo `diff_only` obtiene una clasificación utilizable sin necesidad de la descripción original.
- Auditoría y validación de pipelines de seguridad: el esquema Pydantic con `extra="forbid"` y la tasa de cumplimiento del 99,93 % permiten usar la salida como entrada directa de sistemas downstream sin capa de reparación de JSON.
- Prototipado en entornos con recursos limitados: al ser un adaptador sobre una base cuantizada a 4 bits, puede ejecutarse en GPU de consumo para pruebas y desarrollo de flujos de triaje.

## Benchmarks y rendimiento

La model card reporta únicamente métricas de cumplimiento de esquema sobre el conjunto de test bloqueado (`n=2.686`, sin prefill):

| Metrica | Resultado |
|---|---|
| Cumplimiento estricto de esquema (conjunto combinado `main_test` + `main_patch_fix`) | 2.684 / 2.686 (99,93 %) |
| Tarea `attack` | 100,0 % |
| Tarea `cwe` | 100,0 % |
| Tarea `joint_sev_cwe` | 100,0 % |
| Tarea `patch_diff_only` | 100,0 % |
| Tarea `patch_full` | 100,0 % |

No se han publicado resultados de benchmarks de precisión (exactitud de severidad, CWE o ATT&CK) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador pesa 1,6 GB y la base se carga en 4 bits, por lo que el consumo total depende del tamaño del modelo base, que no se detalla.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el uso de cuantización 4 bits y un adaptador de 1,6 GB, pero no se confirma en la información proporcionada.
- Opciones de despliegue: carga mediante `FastModel.from_pretrained` de Unsloth con `load_in_4bit=True` y `max_seq_length=2048`; pila probada con `transformers==5.24.0`, `trl==1.15.0`, `torch>=2.4.0,<2.16.0` y `unsloth`/`unsloth_zoo` desde git. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el adaptador se apoya en `thinkingmachines/Inkling-2-Mini` y en la variante cuantizada `unsloth/Inkling-2-Mini-unsloth-bnb-4bit`, pero no hay cifras de parámetros, contexto ni rendimiento de esos modelos en la información suministrada que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en triaje de vulnerabilidades con un esquema JSON fijo; no es un modelo de propósito general y su uso fuera de ese dominio no está validado.
- La salida se limita a `severity`, `cwe_ids` y `attack_techniques`; no genera explicaciones ni análisis libre, y el prompt de sistema exige devolver solo el JSON.
- La longitud de contexto configurada en el ejemplo es de 2.048 tokens; los diffs largos requieren truncado preservando la cola para no romper los marcadores de turno, lo que puede descartar información relevante del diff.
- La carga depende de una pila de versiones muy concreta (Unsloth desde git, `transformers==5.24.0`, `trl==1.15.0`, rango de versión de `torch`); fuera de esa pila el layout de LoRA fusionado puede no cargarse correctamente.
- `peft 0.22.0` ignora las claves `lora_B_layout` y `unsloth_fused_expert_lora` con un aviso; si se usa una versión distinta de PEFT o un cargador que no sea Unsloth, el comportamiento no está garantizado.
- No hay datos publicados de precisión de clasificación (aciertos de severidad, CWE o ATT&CK), solo de cumplimiento de esquema; un JSON válido no implica una etiqueta correcta.
- No se documentan sesgos conocidos, idiomas soportados ni evaluación de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de las fuentes de datos de entrenamiento (CIRCL, exploitintel) y del modelo base antes de un despliegue en producción.
- No se han publicado resultados de benchmarks de rendimiento ni comparativas con otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradhankukiran/inkling-2-mini-vuln-triage-lora
- Modelo base cuantizado: https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio con código, pipeline, tests e informes: https://github.com/pradhankukiran/vuln-triage-slm
- Dataset `CIRCL/vulnerability-scores`: https://huggingface.co/datasets/CIRCL/vulnerability-scores
- Dataset `exploitintel/cve-cwe-consensus`: https://huggingface.co/datasets/exploitintel/cve-cwe-consensus
- Dataset `CIRCL/vulnerability-attack-techniques`: https://huggingface.co/datasets/CIRCL/vulnerability-attack-techniques
- Dataset `CIRCL/vulnerability-cwe-patch`: https://huggingface.co/datasets/CIRCL/vulnerability-cwe-patch
- Papers referenciados en las etiquetas: arxiv:2507.03607, arxiv:2607.25572, arxiv:2601.22655 (no se dispone de sus títulos en la información proporcionada)
