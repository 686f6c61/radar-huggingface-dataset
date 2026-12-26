# niaz03/pronstor-qwen4-cyber

## Resumen

pronstor-qwen4-cyber es una conversión del modelo sergiogmn/Qwen4-35B-A3B-Cyber al formato de QEngine, una herramienta de inferencia y cuantización desarrollada por bpx03. El modelo parte de una familia Qwen4 de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "35B-A3B". La conversión aplica una cuantización de 8 bits a los tensores de checkpoint A-KF, lo que reduce el espacio ocupado en disco a 46,9 GB.

El repositorio es una derivación de terceros publicada por el usuario niaz03 el 26 de diciembre de 2026. No incluye model card propia: el README se limita a describir la procedencia de los tensores y las herramientas usadas. La licencia declarada es Apache 2.0, heredada del modelo base. No se especifican idiomas, pipeline de inferencia ni resultados de evaluación.

Su relevancia es limitada y de nicho: sirve como ejemplo de conversión a QEngine de un modelo MoE cuantizado, pero no aporta información sobre el rendimiento del modelo original ni sobre la validez de la conversión. El interés principal está en el ecosistema de herramientas (QEngine, DFlash2) que rodea al checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el nombre "Qwen4-35B-A3B" |
| Parametros totales | 35.000 millones (35B), segun la nomenclatura del modelo base; no verificado |
| Parametros activos | 3.000 millones (3B), segun la nomenclatura A3B; no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (checkpoint A-KF de QEngine) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (QEngine, checkpoint A-KF) |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna del modelo base sergiogmn/Qwen4-35B-A3B-Cyber más allá de que se trata de un modelo Qwen4 de tipo MoE con 35B parámetros totales y 3B activos. El proceso mostrado en el README es una conversión de pesos, no un entrenamiento: los tensores sin cambios provienen del checkpoint cuantizado a 8 bits bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine, y el drafter procede de RadixArk/Qwen4-35B-A3B-Dflash2.

El drafter de dflash2 sugiere el uso de decodificación especulativa en el ecosistema asociado, pero no se documenta si el checkpoint convertido conserva esa capacidad ni cómo se integra con QEngine. No se dispone de datos sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje de la familia Qwen4, aunque no documentada en el repositorio.
- Razonamiento, código y matemáticas: no disponible; el sufijo "Cyber" del modelo base sugiere posible especialización en ciberseguridad, pero no hay documentación que lo confirme.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se enumeran idiomas.
- Modo de razonamiento con etiquetas think: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Inferencia local con QEngine: el checkpoint está específicamente convertido al formato A-KF de QEngine, por lo que su uso principal es la ejecución con esa herramienta en lugar de llama.cpp, vLLM u otras alternativas.
- Evaluación de pipelines de cuantización: sirve como caso de estudio para comprobar la conversión de un MoE Qwen4 de 35B a 8 bits manteniendo los tensores de un checkpoint cuantizado previo.
- Pruebas de decodificación especulativa con DFlash2: el repositorio referencia un drafter de RadixArk/Qwen4-35B-A3B-Dflash2, lo que lo hace útil para experimentar con esa técnica.
- Investigación sobre modelos especializados en seguridad: si el modelo base mantiene su especialización "Cyber", puede usarse para tareas de análisis de código o detección de vulnerabilidades, aunque no está demostrado.
- Prototipado de inferencia MoE en GPU con recursos moderados: con 3B parámetros activos, la inferencia podría ser económica pese a los 35B de peso total; queda condicionado a que el checkpoint cargue correctamente.
- Reproducción de conversiones y auditoría de pesos: el repo permite verificar qué tensores cambian respecto al checkpoint de bpx03 y comparar el efecto de la conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: 46,9 GB (repo completo en safetensors a 8 bits).
- VRAM estimada para inferencia: no disponible; depende de si se cargan los 35B parámetros completos o solo los 3B activos, y del soporte MoE de QEngine.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, no cabe en GPUs de consumo de 16-24 GB en formato 8 bits sin offload o carga selectiva.
- Cabe en consumer GPU: no en su totalidad; posible solo con offload a CPU/RAM, según soporte de QEngine.
- Opciones de despliegue: QEngine (formato nativo A-KF); vLLM, llama.cpp, Ollama o TGI no están confirmados para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| niaz03/pronstor-qwen4-cyber | 35B totales / 3B activos (no verificado) | no disponible | Apache 2.0 | Conversión QEngine de sergiogmn/Qwen4-35B-A3B-Cyber |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B / 3B (no verificado) | no disponible | no disponible | Modelo base, especialización Cyber |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B / 3B (no verificado) | no disponible | no disponible | Fuente de los tensores cuantizados a 8 bits |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B (no verificado) | no disponible | no disponible | Drafter de decodificación especulativa |

No hay información sobre modelos comparables de otros fabricantes con características equivalentes (MoE 35B/3B, contexto o rendimiento) en los datos disponibles.

## Limitaciones y advertencias

- El repositorio no incluye model card propia; toda la información depende de las referencias al modelo base y a los checkpoints previos.
- La conversión a QEngine está vinculada a una versión concreta de la herramienta (checkpoint A-KF), lo que puede limitar la compatibilidad con otras versiones o backends.
- No hay validación publicada de la calidad de la conversión frente al modelo original, por lo que no se puede garantizar equivalencia de comportamiento.
- No se documentan idiomas soportados; el rendimiento en idiomas distintos del que haya visto el modelo base es desconocido.
- Riesgo de alucinación y sesgos: no disponible (no hay evaluación).
- Uso comercial: permitido por la licencia Apache 2.0, siempre que se cumplan las condiciones de atribución; no obstante, las obligaciones de los checkpoints de origen no están detalladas.
- El alcance de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio tiene 0 descargas y 0 likes: no hay señales de uso real en la comunidad.

## Enlaces

- https://huggingface.co/niaz03/pronstor-qwen4-cyber
- https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- https://github.com/bpx03/QEngine
