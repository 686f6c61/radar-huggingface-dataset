# shreku/policyforge-qwen3-4b-expa-soup-arm-c

## Resumen

PolicyForge Qwen3-4B Clean Soup + Diff-KL-SMPO Arm C es un adaptador LoRA (PEFT) desarrollado por el usuario shreku sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su propósito es especializar al modelo en una tarea concreta: la compilación de enmiendas de políticas en reglas deterministas de Python restringido, verificables mediante un sandbox AST (denominado C1), de modo que cada versión de una política se compile una sola vez en una función `decide(case)` en lugar de requerir que el LLM relea la política en cada caso entrante.

El adaptador se entrenó mediante una combinación de LoRA souping limpio (WC-104 + C1-104) y Diff-KL-SMPO, con rango 208, alpha 416 y dropout 0.0, apuntando a las proyecciones q, k, v, o, gate, up y down. El modelo está orientado al inglés y se distribuye bajo licencia Apache-2.0. Es relevante ahora porque representa un enfoque de "policy CI/CD" que traslada la lógica de cumplimiento normativo a artefactos ejecutables y auditables, con métricas de verificación de ejecución y calibración de uso de herramientas.

El modelo base Qwen3-4B-Instruct-2507 aporta una ventana de contexto amplia y capacidades de razonamiento e instrucción; el adaptador añade una mejora medida de hasta +14,29 puntos porcentuales en compilación de estatutos federales reales y reduce la tasa de falsas acciones a 0,0% en el conjunto Tool-Use-80.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador LoRA PEFT compuesto |
| Parámetros totales | No disponible (adaptador LoRA r=208 sobre base de 4B; tamaño del repo 0,9 GB) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA; `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-4B-Instruct-2507 (revisión fijada `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer de 4.000 millones de parámetros. El adaptador LoRA tiene rango 208, `lora_alpha=416` y `lora_dropout=0.0`, y se aplica a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. La composición del adaptador ("Arm C s303", hash `f6dfa7a0...`) combina LoRA souping limpio (WC-104 + C1-104) con Diff-KL-SMPO, un método de optimización de preferencias con divergencia KL diferencial.

El entrenamiento se realizó con el framework White Circle Halo 1.3.0 (0 diffs en el núcleo) sobre un conjunto de datos de 410 filas (`shreku/policyforge-qwen3-4b-train-mix-410`). La receta está en `competition/policyforge/recipes/qwen3-4b-smpo-lora.yaml`. El objetivo de entrenamiento es la compilación de políticas verificada por ejecución: el modelo genera reglas `decide(case)` en Python restringido que se validan con un sandbox AST C1 sobre casos emparejados cambiados y sin cambios (métrica B1). Como innovación destacable, el autor documenta un estudio paralelo de supresión de CoT causal en Qwen3.5-9B, aunque no forma parte de este artefacto.

## Capacidades

- Generación de texto en inglés con instrucciones.
- Compilación de políticas y enmiendas normativas a reglas ejecutables de Python restringido (`decide(case)`).
- Verificación de ejecución mediante sandbox AST (C1) sobre casos emparejados.
- Razonamiento multi-paso para compilación de políticas complejas.
- Uso de herramientas y calibración de acciones (Tool-Use-80), con tasa de falsas acciones de 0,0% (0/32).
- Capacidades de instrucción y retención general heredadas del modelo base Qwen3-4B-Instruct-2507 (B6 general retention: 342 vs 339 del base).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Compilación de políticas de cumplimiento en CI/CD: el modelo transforma una enmienda normativa (v1, v2) en una función `decide(case)` determinista que se versiona y despliega como artefacto, evitando que un LLM relea la política en cada ticket entrante.
- Atención al cliente con reglas auditables: las decisiones sobre tickets se ejecutan contra la regla compilada y verificada por el sandbox AST, lo que permite trazabilidad y reproducibilidad en producción.
- Automatización de estatutos federales: con +14,29 pp sobre el base en el conjunto de 17 eCFR + Catala, el adaptador es adecuado para compilar normativa federal real en reglas ejecutables.
- Calibración de uso de herramientas en agentes: con 96,25% de precisión global y 0,0% de falsas acciones en Tool-Use-80, el modelo sirve para decidir cuándo invocar una herramienta y cuándo no, reduciendo acciones erróneas en pipelines agénticos.
- Generación de código restringido y verificado: el modelo produce Python restringido que se valida por AST antes de ejecutarse, útil en entornos donde no se permite código arbitrario.
- Evaluación de enmiendas complejas: en `dev-hard` el adaptador mejora +3,18 pp sobre el base y +15,16 pp frente a la línea H-020+retry, por lo que es adecuado para revisiones de políticas con cambios encadenados.
- Retención de capacidades generales: al mantener B6 en 342 frente a 339 del base, el adaptador puede usarse en tareas generales de instrucción en inglés sin degradación significativa.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Tarea | Conjunto | Base E0 | Arm C (s303) | Delta |
|---|---|---|---|---|
| Compilación de enmiendas verificada por ejecución | PolicyForge dev (media 3 semillas 303/101/202) | 80,85% | 89,56% | +8,71 pp |
| Compilación de estatutos federales reales | Real Federal Statutes (17 eCFR + Catala) | 75,05% | 89,34% | +14,29 pp (p=4,88e-4) |
| Compilación de enmiendas complejas | PolicyForge dev-hard | 24,01% | 27,19% | +3,18 pp (+15,16 pp vs H-020+retry) |
| Calibración de uso de herramientas | PolicyForge Tool-Use-80 | 83,75% | 96,25% (77/80, 0/32 FAR) | +12,50 pp (p=4,88e-4) |
| Retención general | B6 General Retention Total | 339 | 342 | +3 ítems |
| Compilación OOD sellada (divulgación honesta) | Sealed fresh_blind_hard_v4 (J420) | 47,40% | 41,37% | -6,03 pp |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el adaptador ocupa 0,9 GB en disco y se carga sobre el modelo base de 4B, por lo que la VRAM depende de la cuantización del base.
- GPU recomendadas: el autor reporta evaluación en RTX 6000 PRO con `halo:vllm-0.32.0-1.3.0`; no se especifican otras GPU.
- Cabe en GPU de consumo: no confirmado en la información disponible; al ser un base de 4B, es plausible en GPUs de consumo con cuantización, pero no hay dato explícito.
- Opciones de despliegue: vLLM (versión 0.32.0 reportada por el autor); no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolicyForge Qwen3-4B Arm C (este) | 4B + LoRA r=208 | No disponible | 89,56% dev B1; 89,34% real statutes; 96,25% Tool-Use-80 | Apache-2.0 | Hugging Face (68 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 80,85% dev B1; 75,05% real statutes; 83,75% Tool-Use-80 | Apache-2.0 | Hugging Face |
| H-020+retry (línea comparada por el autor) | No disponible | No disponible | Inferior en dev-hard (-15,16 pp frente a Arm C) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Regresión OOD: en el conjunto sellado `fresh_blind_hard_v4` (J420), el adaptador obtiene 41,37% frente a 47,40% del base (-6,03 pp), una regresión heredada del padre que el autor divulga honestamente.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el modelo genera reglas ejecutables que se validan con sandbox AST, lo que mitiga pero no elimina errores semánticos.
- Limitación de idioma: solo inglés; no se documenta soporte multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen3-4B-Instruct-2507, cuya licencia también es Apache-2.0.
- Caveat para producción: los resultados de benchmarks están marcados como `verified: false` (declarados por el autor); el conjunto de entrenamiento es pequeño (410 filas) y la evaluación se realizó en un entorno concreto (RTX 6000 PRO, vLLM 0.32.0), por lo que la reproducibilidad en otros entornos no está garantizada.
- El adaptador es PEFT: requiere cargar el modelo base y aplicar el adaptador; no es un modelo autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreku/policyforge-qwen3-4b-expa-soup-arm-c
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-qwen3-4b-train-mix-410
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de envío: https://github.com/shrreku/halo/tree/sub/ft-hf
- Writeup y laboratorio interactivo: https://policyforges.lovable.app
- Space unificado: https://huggingface.co/spaces/shreku/policyforge
- Publicación en X: https://x.com/shreyashh_s/status/2132383173707489483
