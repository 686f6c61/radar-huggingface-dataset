# sdivyanshu90/effectledger-gemma-270m

## Resumen

EffectLedger es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-3-270m-it`, publicado por el usuario sdivyanshu90 para la competición White Circle Halo. No es un modelo completo, sino un conjunto de pesos de adaptación que modifican el comportamiento del Gemma 3 de 270 millones de parámetros para una tarea muy concreta: decidir, tras un timeout en una compra, si conviene consultar el estado, reintentar una compra deduplicada o escalar el caso.

El adaptador entrena únicamente 368.640 parámetros de consulta y valor (LoRA) sobre 96 ejemplos etiquetados de forma procedural. El modelo base, Gemma 3 270M IT, es un transformer decoder-only de Google con 270 millones de parámetros y ventana de contexto de 32.000 tokens; el adaptador hereda esa arquitectura y ese tokenizador.

Su relevancia es acotada y de investigación: demuestra que un ajuste LoRA minúsculo puede transformar una política de decisión en un modelo de 270M, pasando de 0/108 acciones exactas en el modelo base a 92/108 con el adaptador recargado sobre una H100. No obstante, el propio autor advierte que la evaluación es offline, con contratos sintéticos y una sola política, por lo que no acredita un despliegue seguro en compras reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 |
| Parametros totales | 368.640 parametros entrenados en el adaptador (modelo base: 270M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 3 270M IT soporta 32.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT); requiere tokenizer de `google/gemma-3-270m-it` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre las proyecciones de consulta y valor del modelo base Gemma 3 270M IT. Se entrenaron 368.640 parámetros con la herramienta Halo sobre un conjunto de 96 ejemplos etiquetados de forma procedural, pertenecientes al dataset `sdivyanshu90/effectledger-recovery-data`. La revisión del modelo base está fijada en `adapter_config.json`, lo que garantiza la reproducibilidad del punto de partida.

La tarea entrenada es una clasificación de decisión en tres clases (consultar estado, reintentar compra deduplicada o escalar) tras un timeout. El conjunto de evaluación reservado consta de 36 casos repartidos en seis grupos de compra, cada uno con seis variantes de contrato. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales más allá de los 96 ejemplos sintéticos. El autor indica que una implementación determinista de la regla declarada resuelve todos los casos, lo que sitúa el techo de la tarea en el 100 % y permite medir la brecha del adaptador respecto a la política formal.

## Capacidades

- Clasificación de decisión en tres acciones: consultar estado, reintentar compra deduplicada o escalar tras timeout.
- Razonamiento de política acotado a un único conjunto de reglas y contratos sintéticos.
- Generación de texto limitada a la respuesta de acción; no se documentan capacidades generales de conversación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la decisión puntual.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Recuperación de compras tras timeout: el adaptador decide si consultar el estado de una transacción, reintentar una compra ya deduplicada o escalar a un humano, usando el contexto del contrato sintético. Es adecuado porque la tarea está acotada a tres acciones y el adaptador fue entrenado específicamente para ella.
- Prototipado de políticas de reintento en sistemas de pago: sirve como banco de pruebas para comparar una política determinista con una aproximación neuronal de 270M antes de invertir en un modelo mayor.
- Investigación sobre ajuste LoRA de bajo coste: con solo 368.640 parámetros entrenados, es un caso de estudio reproducible para medir cuánto puede aprender un adaptador minúsculo sobre un modelo de 270M.
- Evaluación de robustez frente a variantes de contrato: los 36 casos con seis variantes por grupo permiten estudiar cómo generaliza el adaptador ante cambios en la formulación del contrato.
- Docencia y demostración de PEFT: el espacio de reproducción y el script de evaluación con hashes SHA-256 facilitan explicar el flujo completo de entrenamiento, recarga y verificación de un adaptador.
- Verificación de integridad de pesos: el script público comprueba las nueve entradas de Gemma contra hashes SHA-256 de la revisión original, útil como ejemplo de auditoría de artefactos en Hugging Face.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador recargado |
|---|---|---|
| Acciones exactas (3 semillas, H100) | 0/108 | 92/108 (85,19 %) |
| Acción correcta como única palabra clave | 29/108 | 92/108 |
| Decisiones de consulta de estado | no disponible | 54/54 |
| Decisiones de reintento | no disponible | 14/18 |
| Decisiones de escalado | no disponible | 24/36 |
| Repetición independiente en RTX PRO 6000 | no disponible | 90/108 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores corresponden exclusivamente a la tarea de decisión de EffectLedger.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; al tratarse de un adaptador sobre un modelo de 270M, la huella es muy reducida y cabe con holgura en GPU de consumo.
- GPU recomendadas: el autor midió en una H100 y replicó en una RTX PRO 6000; cualquier GPU consumer moderna (RTX 3060 en adelante) debería bastar para un modelo de 270M.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más, aunque no se documentan requisitos mínimos exactos.
- Opciones de despliegue: PEFT con Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EffectLedger (este) | 368.640 en adaptador (base 270M) | no disponible | LoRA para decisión de política | Gemma Terms of Use | Hugging Face, 16 descargas |
| google/gemma-3-270m-it | 270M | 32.000 tokens | Modelo base instructivo | Gemma Terms of Use | Hugging Face |
| Política determinista de la regla | 0 | no aplica | Implementación directa de la regla | no aplica | Reproducible en código |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- La evaluación es offline y con contratos sintéticos; no acredita un despliegue seguro en compras reales.
- Una implementación determinista de la regla resuelve todos los casos, por lo que el adaptador no supera a la solución simbólica y añade riesgo innecesario en producción.
- El adaptador falla en 10 de 36 decisiones de escalado y en 4 de 18 de reintento, lo que supone un margen de error relevante para una operación financiera.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; el modelo base Gemma 3 270M puede generar texto libre fuera de la acción esperada.
- Limitaciones de idioma y contexto: no documentadas; la tarea se entrenó con contratos sintéticos presumiblemente en inglés.
- Restricciones de licencia: se aplican los Gemma Terms of Use, incluida la sección 3.2, para distribución y uso.
- El adaptador y su configuración son modificaciones de sdivyanshu90; no están avalados por Google.
- El resultado primario es el de la H100; la repetición en RTX PRO 6000 dio 90/108, ligeramente inferior.

## Enlaces

- [Hugging Face: sdivyanshu90/effectledger-gemma-270m](https://huggingface.co/sdivyanshu90/effectledger-gemma-270m)
- [Modelo base: google/gemma-3-270m-it](https://huggingface.co/google/gemma-3-270m-it)
- [Dataset: sdivyanshu90/effectledger-recovery-data](https://huggingface.co/datasets/sdivyanshu90/effectledger-recovery-data)
- [Espacio de experimento y reproducción](https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
