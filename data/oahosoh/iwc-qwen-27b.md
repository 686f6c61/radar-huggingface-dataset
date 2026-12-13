# oahosoh/IWC-Qwen-27B

## Resumen

IWC-Qwen-27B es un proyecto de investigación independiente, no un checkpoint de modelo descargable, que explora la programabilidad del espacio de pesos de un transformer preentrenado. El autor, Y.Y.N. Li (cuenta oahosoh), parte del modelo base Qwen/Qwen3.8-27B (26.895.998.464 parámetros, 64 capas) y demuestra que modificaciones reversibles en un subconjunto de pesos escribibles (seis estados congelados, θ0 a θ5) alteran la decisión de siguiente instrucción del modelo mientras el texto de entrada y los parámetros Q/K permanecen fijos. El repositorio de Hugging Face contiene únicamente documentación y evidencia de investigación: no incluye pesos, tensores adaptadores, compilador ni servicio de inferencia.

La relevancia del trabajo es metodológica: propone una evaluación prospectiva con controles causales explícitos, comprobaciones de protección de parámetros y un runtime congelado, en lugar de presentar un modelo nuevo. El resultado reportado es un primitivo restringido de selección de instrucciones (66,09 % de acierto en decisión de macro-programa frente a 24,01 % de la línea base sin modificar en la misma evaluación), no un ordenador de programa almacenado de propósito general ni un sustituto del entrenamiento convencional.

La ficha describe el sistema tal como se documenta en la model card, incluyendo la arquitectura del modelo base, las métricas reportadas por el autor y las advertencias sobre acceso y verificación independiente. Todos los datos de rendimiento proceden del autor y no han sido replicados de forma independiente según la propia documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.8-27B); intervención sobre proyección down del MLP de la capa L51 |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (runtime numérico BF16 en la configuración registrada) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; el modelo base se opera en un laboratorio separado) |

## Arquitectura y entrenamiento

El sistema se construye sobre un transformer decoder-only de 64 capas y 26.895.998.464 parámetros (identificador `Qwen/Qwen3.8-27B`, revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`). La innovación no reside en la arquitectura del modelo base, sino en el procedimiento de escritura en el espacio de pesos: un compilador offline busca actualizaciones ΔW_i alineadas con fronteras de decisión objetivo mientras restringe los cambios en respuestas protegidas, bajo una idealización local J_guard·δw ≈ 0. La construcción final de seis estados se centra en la proyección down del MLP de la capa L51. Los seis factores de estado se construyen offline y se congelan; un estado no es un checkpoint de 27B entrenado por separado.

En inferencia, el runtime aplica el endpoint seleccionado, evalúa el modelo original y restaura los pesos base escribibles, preservando el hash de Q/K medido en las ejecuciones certificadas. La evaluación se realiza con argmax de siguiente token sobre el vocabulario completo, sin decodificador de elección restringida para la decisión nativa puntuada. El autor aclara que "zero online fitting" se refiere a la evaluación y servicio tras el congelado, no a la ausencia de optimización offline, ejemplos de desarrollo o preentrenamiento. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO para el modelo base.

## Capacidades

- Selección de instrucciones programable: el cambio de estado de pesos altera la decisión de siguiente instrucción con entrada de texto y parámetros Q/K fijos.
- Evaluación nativa con argmax de vocabulario completo, sin decodificador restringido en la decisión puntuada.
- Reversibilidad: el runtime restaura los pesos base tras cada evaluación (196/196 comprobaciones de reset exacto de logits en R33).
- Protección de parámetros: comparaciones de protección 792/792 superadas en R33.
- Equivalencia de runtime: 2.620 pases forward sin discrepancias en R35.
- Demostración en vivo (R36): 5/5 decisiones nativas, 0/20 controles de coincidencia de objetivo y 25/25 banderas de reset.
- Idioma: inglés (en).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.

## Casos de uso

- Investigación en edición de modelos: el sistema permite estudiar si el espacio de parámetros puede actuar como estado computacional programable, con controles causales y evaluación prospectiva reproducibles.
- Verificación de metodología de evaluación: los protocolos de R33 (evaluación prospectiva, línea base sin modificar, controles de protección) sirven como plantilla para diseñar experimentos con separación entre optimización offline y evaluación congelada.
- Auditoría de reversibilidad: las comprobaciones de reset exacto de logits y de hash de Q/K son útiles para validar pipelines de intervención sobre pesos en producción experimental.
- Estudio de fronteras de decisión: el procedimiento de compilación geométrica y las restricciones de espacio nulo local pueden adaptarse al análisis de robustez de modelos preentrenados.
- Reproducibilidad documental: el archivo científico (R33) y el resumen de evidencia permiten a otros grupos contrastar los resultados reportados antes de intentar replicaciones.
- Docencia e investigación doctoral: el material documenta un caso completo de experimento con controles, métricas y advertencias explícitas sobre alcance, adecuado para seminarios de interpretabilidad y edición de modelos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente según la propia documentación):

| Metrica | Resultado reportado |
|---|---|
| R33 precisión prospectiva de decisión de macro-programa | 66,09 % |
| R33 línea base sin modificar, misma evaluación | 24,01 % |
| R33 precisión nativa de micro | 189/288 (65,625 %) |
| R33 comparaciones de protección | 792/792 superadas |
| R33 comprobaciones de reset exacto de logits | 196/196 |
| R35 equivalencia de runtime | 2.620 pases forward; cero discrepancias |
| R36 demostración en vivo | 5/5 decisiones nativas; 0/20 controles de coincidencia de objetivo; 25/25 banderas de reset |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 26,9B parámetros en BF16 requiere del orden de 54 GB solo para pesos, más memoria para activaciones y KV cache.
- GPU utilizada en las ejecuciones registradas: A100 80 GB.
- GPU consumer: no se documenta soporte; un modelo de este tamaño en BF16 no cabe en GPU consumer de 24 GB sin cuantización, y no se detallan opciones de cuantización.
- Opciones de despliegue: no disponible; el repositorio no distribuye pesos ni servicio de inferencia, y el modelo se opera en un laboratorio en vivo separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B | 26.895.998.464 (base) | no disponible | Investigación en programación del espacio de pesos sobre Qwen3.8-27B | no disponible | Solo documentación; sin pesos |
| Qwen/Qwen3.8-27B (base) | 26.895.998.464 | no disponible | Transformer decoder-only convencional | no disponible | Checkpoint del modelo base |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (investigación en edición de pesos con evaluación prospectiva) en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos, tensores adaptadores, compilador ni servicio de inferencia; es un release de documentación y evidencia, no un checkpoint descargable.
- El resultado es un primitivo restringido de selección de instrucciones, no un ordenador de programa almacenado de propósito general ni un sustituto del entrenamiento convencional.
- El acceso público a la aplicación en vivo y el comportamiento remoto V2.3 no han sido confirmados de forma independiente en el momento de esta release documental.
- La aplicación en vivo puede no estar disponible durante arranques en frío, mantenimiento o suspensión de GPU.
- El rango numérico de la diferencia de pesos BF16 realizada no ha sido certificado como mínimo ni igual al rango de construcción.
- Las restricciones de espacio nulo local no prueban invariancia global.
- Los hallazgos empíricos se limitan al modelo neural probado y a restricciones de respuesta finitas; no establecen un teorema general de realizabilidad física, preservación universal ni consciencia.
- Proyecto de investigación independiente, no una release oficial de Qwen.
- Idioma soportado: inglés únicamente.
- Licencia no disponible; se desconoce si permite uso comercial.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B
- Laboratorio interactivo en vivo (R36): https://oahosoh-iwc-27b-r36-live-native-computing.hf.space/
- Archivo científico (R33): https://huggingface.co/spaces/oahosoh/iwc-27b-r33-certified-generalization
- Resumen de evidencia: evidence_summary.json (referenciado en la model card)
- Historial de versiones: CHANGELOG.md (referenciado en la model card)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
