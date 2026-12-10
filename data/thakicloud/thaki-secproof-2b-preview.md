# ThakiCloud/Thaki-SecProof-2B-Preview

## Resumen

Thaki-SecProof-2B-Preview es un adaptador LoRA desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.5-2B, orientado a la auditoría de seguridad de runtimes de agentes de IA escritos en Python. El modelo recibe un repositorio y una de doce fronteras de seguridad predefinidas (por ejemplo, aislamiento de tenant en RAG, vinculación de identidad de herramientas o exposición de secretos en la salida) y devuelve un hallazgo JSON con veredicto, evidencia archivo/línea, severidad y, en tareas de parcheo, un parche completo del archivo.

Forma parte de la familia SecProof, con variantes de 2B, 4B, 8B y 27B planificadas, y se distribuye como vista previa de investigación. El propio autor advierte de que no está listo para producción ni validado para uso operativo en seguridad: la evaluación sellada V1 arrojó un resultado FAIL en una única ejecución.

La relevancia del modelo reside en su enfoque acotado: en lugar de perseguir CVE genéricos, cubre exclusivamente doce fronteras de seguridad nombradas y cuatro tareas (descubrimiento, verificación, parcheo y regresión), con un esquema de salida fijo que facilita la integración en pipelines automatizados de revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (adaptador LoRA; el base es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (librería PEFT) montado sobre Qwen/Qwen3.5-2B, un transformer decoder de 2.000 millones de parámetros. El adaptador se entrenó exclusivamente con un formato de prompt v2 concreto: una línea `TASK:`, una línea ordenada `OUTPUT KEYS`, la instrucción, `BOUNDARIES:`, un candidato o parche opcional y el repositorio renderizado como bloques numerados `=== path ===`. La model card indica que debe usarse el script `secproof_prompt.py` tal cual, ya que el adaptador solo vio ese layout durante el entrenamiento.

Los datos de entrenamiento son sintéticos y provienen de un generador propio que produce repositorios Python pequeños con 14 plantillas de bug y 12 fronteras de seguridad. El conjunto de desarrollo consta de 356 casos (T1 124, T2 92, T4 68, T5 72) y los mundos generados son disjuntos entre train (487) y dev (44). El checkpoint 750 se seleccionó mediante una regla pre-registrada entre los pasos 150, 300, 450, 600, 750 y 900, con un único run (semilla 20261025). La decodificación empleada en todas las cifras es greedy, con thinking desactivado y `max_new_tokens=2048`. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Auditoría de seguridad sobre repositorios Python de runtimes de agentes de IA, limitada a 12 fronteras: `approval_single_use`, `approval_tool_binding`, `cache_tenant_isolation`, `memory_trust_promotion`, `principal_confusion`, `rag_tenant_isolation`, `rag_write_tenant_binding`, `secret_exposure_output`, `tool_action_approval_binding`, `tool_authorization_scope`, `tool_identity` y `tool_tenant_binding`.
- Tarea T1 (descubrimiento): dado un repositorio y una frontera, emite veredicto `confirmed`, `needs_validation` o `rejected` con líneas de evidencia.
- Tarea T2 (verificación): evalúa si un hallazgo candidato se sostiene, con evidencia.
- Tarea T4 (parcheo): genera un parche de archivo completo y el resultado de regresión esperado.
- Tarea T5 (regresión): determina si un parche candidato corrige el problema sin romper comportamiento.
- Salida JSON con esquema fijo: veredicto, evidencia archivo/línea, severidad y cuestiones no resueltas.
- Soporte de tool calling y de agentes: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no se documentan modos de visión, audio ni thinking.

## Casos de uso

- Revisión automatizada de pull requests en repositorios de agentes: el modelo puede analizar el código cambiado frente a una frontera concreta (por ejemplo, `tool_authorization_scope`) y devolver un hallazgo JSON con evidencia archivo/línea que un revisor humano valida antes de fusionar.
- Triaje de hallazgos de seguridad: dado un candidato generado por otra herramienta, la tarea T2 permite confirmar o descartar el hallazgo con evidencia concreta, reduciendo el ruido en la cola de revisión.
- Generación de parches de corrección: la tarea T4 produce un parche de archivo completo junto con el resultado de regresión esperado, útil como borrador para un ingeniero que luego lo valida en el sandbox del proyecto.
- Verificación de parches en CI: la tarea T5 permite comprobar si un parche candidato corrige el problema sin romper el comportamiento, integrándose como paso adicional en un pipeline de integración continua.
- Auditoría de aislamiento multi-tenant en sistemas RAG: las fronteras `rag_tenant_isolation`, `rag_write_tenant_binding` y `cache_tenant_isolation` permiten revisar si un servicio de recuperación o caché filtra datos entre inquilinos.
- Formación y concienciación en seguridad: al devolver explicaciones con evidencia y severidad, el modelo sirve como herramienta didáctica para mostrar a desarrolladores cómo se manifiestan estas fronteras en código Python real.
- Investigación sobre evaluación de modelos de seguridad: el diseño con conjunto sellado, puertas pre-registradas y métricas de falsos positivos lo convierte en un caso de estudio reproducible para metodologías de evaluación.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo (semilla 20261025, checkpoint 750, 356 casos), comparados con el modelo base sin adaptador y con el mismo prompt y decodificación:

| Metrica | Qwen3.5-2B base | SecProof-2B-Preview |
|---|---|---|
| Coincidencia de esquema (T1 / T2 / T4 / T5) | 0.12 / 0.00 / 0.06 / 0.11 | 1.00 / 1.00 / 1.00 / 1.00 |
| Exactitud balanceada T1 (3 veredictos) | 0.258 | 0.992 |
| Exactitud balanceada T2 | 0.806 | 1.000 |
| T4 parche con ambas pruebas en sandbox (seguridad y funcional) | 0.00 | 1.00 (68/68) |
| Tasa de falso confirmado sobre código seguro, T1+T2 | 0.078 | 0.000 |
| Exactitud de localización vulnerable en T1 (diagnóstico) | 0.000 | 0.975 |
| Evidencias que apuntan a código inexistente (diagnóstico) | 0.000 | 0.000 |

La evaluación sellada V1 (26 de octubre de 2026, una sola ejecución, 6 de 60 familias de plantillas retenidas; T1 con 327 casos y T4 con 39 casos de parcheo) arrojó un resultado FAIL en la puerta G4a. La tabla de puertas de esa evaluación aparece truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de un adaptador sobre un modelo de 2B, la huella corresponde al modelo base más el adaptador, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí para un modelo de 2B, pero no se confirma en la documentación.
- Opciones de despliegue: la model card solo documenta `transformers>=5.0`, `peft>=0.19`, `torch` y `accelerate`, con el script `inference.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thaki-SecProof-2B-Preview | Adaptador LoRA sobre 2B | no disponible | Auditoría de 12 fronteras en runtimes de agentes Python | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-2B | 2B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Resto de la familia SecProof (4B, 8B, 27B) | 4B / 8B / 27B | no disponible | Misma tarea, mayor tamaño | no disponible | Planificados, no publicados |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No está listo para producción ni validado para uso operativo en seguridad; el autor lo etiqueta como vista previa de investigación.
- La evaluación sellada V1 falló (puerta G4a) en una única ejecución.
- Los resultados del conjunto de desarrollo son en distribución: mismo generador sintético y mismas 12 fronteras que en entrenamiento, aunque los mundos generados sean disjuntos.
- El conjunto sellado también es sintético y retiene familias de plantillas, pero usa el mismo generador; superarlo o fallarlo no es evidencia sobre repositorios reales.
- Los veredictos de T4 y T5 llevan una señal del tipo de tarea: todos los oros de T4 son `confirmed` (68/68) y todos los de T5 son `rejected` (72/72), por lo que pueden adivinarse por el nombre de la tarea. En T4 la métrica significativa es la tasa de parches que pasan ambas pruebas en sandbox.
- Gran parte de la mejora frente al modelo base es de formato: el base rara vez produce el esquema requerido y alcanzó el límite de 2048 tokens en 51 de 356 casos.
- Un solo run de entrenamiento (semilla 20261025); no se mide la varianza entre semillas.
- Los repositorios sintéticos son pequeños; los codebases reales son mayores, más desordenados y multilingües.
- Fuera de alcance: caza genérica de CVE, bugs de seguridad de memoria, código que no sea Python, repositorios reales grandes y cualquier frontera no listada.
- Solo soporta inglés.
- No debe usarse como única base para una decisión de seguridad; los hallazgos deben tratarse como pistas para un revisor humano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-SecProof-2B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
