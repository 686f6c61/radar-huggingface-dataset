# stdlogits/rs-lenses

## Resumen

`stdlogits/rs-lenses` es un repositorio de artefactos de interpretabilidad mecánica —no un modelo generativo— publicado por stdlogits bajo licencia MIT. Contenía los pares de lentes R-lens y S-lens calculados sobre varias familias de modelos abiertos: Qwen3 (de 0,6B a 14B, más el MoE Qwen3-30B-A3B y sus variantes Base), Gemma 4 12B, OLMo 3 7B, OLMo Hybrid 7B, la familia Olmicro y la familia Pythia de EleutherAI (14M a 6,9B).

El propósito de estos artefactos es servir de herramienta de análisis: las lentes permiten proyectar las representaciones internas (estados ocultos o neuronales) de cada capa del modelo sobre un espacio interpretable, de modo que un investigador pueda inspeccionar qué características activa el modelo en una generación concreta. Se trata de un instrumento de diagnóstico para estudiar comportamiento, sesgos y mecanismos internos, no de un modelo entrenado por el autor del repo.

El repositorio ha quedado obsoleto: según la propia model card (actualizada el 2026-12-19), su contenido se ha distribuido en repositorios por familia (`rs-lenses-qwen3`, `rs-lenses-qwen3.5`, `rs-lenses-gemma-4`, `rs-lenses-olmo-3`, `rs-lenses-olmo-hybrid`, `rs-lenses-olmicro` y `rs-lenses-pythia`), manteniendo la ruta relativa de cada carpeta de modelo. Además, la versión 2.x ya no está alojada y las lentes R de estas releases terminan en la penúltima capa, a diferencia de las anteriores, que recorrían el modelo completo. La relevancia actual es histórica y de migración: cualquier pipeline que apunte al repo original debe reescribir sus rutas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de interpretabilidad, no un modelo) |
| Parametros totales | No aplica; los modelos cubiertos van de 14M (pythia-14m) a 30B-A3B (Qwen3-30B-A3B) |
| Parametros activos | No aplica (solo en Qwen3-30B-A3B, MoE del modelo cubierto, dato no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (los ficheros son lentes en formato `.pt`, no pesos cuantizables) |
| Idiomas soportados | No disponibles (heredados del modelo lenteado, dato no disponible) |
| Licencia | MIT |
| Formato de pesos | `lens.pt` (PyTorch), una lente R y una lente S por modelo |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino conjuntos de lentes de interpretabilidad para modelos de terceros. Cada familia tiene un directorio con una lente R y una lente S por checkpoint, con rutas del tipo `qwen3-8b/r-lens/lens.pt`. Las lentes son artefactos derivados que se ajustan sobre las activaciones del modelo objetivo; el código, los métodos y los hallazgos asociados están en el repositorio de GitHub `stdlogits/neuron-lens`.

La model card documenta dos cambios de la release respecto a versiones anteriores: las lentes R de esta edición terminan en la penúltima capa en lugar de recorrer todo el modelo (referenciado como "findings §30" en el repo de código), y la release 2.x ya no se aloja. Los modelos objetivo incluidos son Qwen3-0.6B/1.7B/4B/8B/14B y sus variantes Base, Qwen3.5 (0.8B a 35B-A3B), gemma-4-12B e instruct, OLMo 3 7B (Base, SFT, DPO, Instruct y Think), Olmo-Hybrid-7B, olmicro (275M a 2,7B) y Pythia 14M a 6,9B. No se proporciona información sobre el proceso de ajuste de las lentes, sus hiperparámetros ni el volumen de datos empleado.

## Capacidades

- Inspección de representaciones internas: las lentes proyectan estados ocultos de capas concretas a un espacio legible para analizar qué características se activan durante una generación.
- Cobertura multi-familia y multi-escala: unifican en un mismo esquema de rutas modelos de 14M a 30B-A3B, incluyendo modelos Base, SFT, DPO, Instruct y Think (OLMo 3).
- Análisis comparativo entre checkpoints de la misma familia (por ejemplo, Base frente a Instruct o SFT frente a DPO).
- Compatibilidad con el código del repo `neuron-lens` en GitHub para cargar las lentes y ejecutar el análisis.
- No ofrece generación de texto, razonamiento, tool calling ni capacidades de agente por sí mismo; esas capacidades dependen del modelo sobre el que se aplique cada lente.

## Casos de uso

- Auditoría de seguridad de un modelo: aplicar la lente sobre Qwen3-8B-Instruct durante prompts sensibles para localizar las capas y direcciones que disparan características asociadas a comportamientos indeseados, con el objetivo de diseñar mitigaciones dirigidas.
- Estudio de efecto de fine-tuning: comparar las lentes de Qwen3-8B-Base y Qwen3-8B-Instruct en las mismas entradas para identificar qué capas cambian de forma más marcada tras el alineamiento.
- Análisis de modelos "Think": inspeccionar las activaciones de OLMo-3-7B-Think frente a OLMo-3-7B-Instruct y localizar las capas que se activan durante las etiquetas think de razonamiento.
- Investigación en interpretabilidad de modelos pequeños: usar las lentes de Pythia (14M a 2,9B) o de la familia Olmicro para validar hipótesis sobre circuitos internos en modelos con recursos de cómputo reducidos.
- Análisis de modelos híbridos (SSM + atención): las lentes de Olmo-Hybrid-7B permiten observar cómo se distribuye la representación en un modelo que mezcla capas de atención y de estado recurrente.
- Comparación entre modelos de distinto tamaño dentro de una familia: evaluar si una característica detectable en Qwen3-14B también aparece en Qwen3-1.7B y en qué capa, lo que ayuda a decidir qué tamaño de modelo se necesita para una tarea concreta.
- Reproducibilidad de hallazgos publicados: como el repo ya ha migrado a repositorios por familia, sirve para auditar el contenido heredado y migrar scripts de análisis hacia las nuevas rutas (`rs-lenses-qwen3`, `rs-lenses-pythia`, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de artefactos de interpretabilidad y no de un modelo generativo, no se presentan métricas como MMLU, HumanEval o GSM8K; la model card tampoco incluye resultados de evaluación de las lentes.

## Requisitos de hardware

- No aplica VRAM para el "modelo" en sí: los ficheros son lentes en `.pt`, no pesos; su tamaño por lente no está detallado, aunque el repo completo ocupa 168,8 GB por acumular lentes de decenas de checkpoints.
- Para ejecutar el análisis sí se necesita cargar el modelo objetivo de la lente, con los requisitos habituales de ese modelo: inferencia de Qwen3-14B en bf16 requiere del orden de 28 GB de VRAM, y Qwen3-30B-A3B en bf16 ronda los 60 GB (estimación basada en el tamaño de pesos; no hay datos oficiales en la ficha).
- GPUs recomendadas para ejecutar los modelos lente: H100 o A100 80 GB para los modelos de mayor tamaño; RTX 4090 (24 GB) suficiente para Qwen3-8B en bf16 y para los modelos de Pythia, Olmicro, OLMo 3 7B y Olmo-Hybrid 7B.
- Modelos que caben en GPU de consumo: toda la familia Pythia (14M a 6,9B), Olmicro (275M a 2,7B), Qwen3 hasta 8B en bf16 y hasta 14B con cuantización; Gemma 4 12B también en cuantización de 8 bits o inferior.
- Opciones de despliegue: vLLM, TGI o llama.cpp para servir el modelo objetivo; el análisis de lentes se ejecuta con el código de `stdlogits/neuron-lens`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo de artefacto | Modelos cubiertos | Licencia | Disponibilidad |
|---|---|---|---|---|
| stdlogits/rs-lenses | Lentes R y S (interpretabilidad) | Qwen3, Qwen3.5, Gemma 4 12B, OLMo 3, Olmo Hybrid, Olmicro, Pythia | MIT | Obsoleto; migrado a repos por familia |
| stdlogits/rs-lenses-qwen3 | Lentes R y S | Qwen3 0.6B–14B y 30B-A3B | MIT | Activo (repositorio actual) |
| stdlogits/rs-lenses-pythia | Lentes R y S | Pythia 14M–6,9B | MIT | Activo (repositorio actual) |
| stdlogits/rs-lenses-olmo-3 | Lentes R y S | OLMo 3 7B (Base, SFT, DPO, Instruct, Think) | MIT | Activo (repositorio actual) |

No se han identificado en la información disponible alternativas de terceros directamente comparables a estas lentes concretas; la distinción principal entre filas es la fragmentación por familia introducida en la release de 2026-12-19.

## Limitaciones y advertencias

- Repositorio obsoleto: la model card indica explícitamente que el contenido se ha movido a repositorios por familia; enlaces y scripts que apunten a `stdlogits/rs-lenses` fallarán en el futuro.
- La release 2.x ya no está alojada; no se puede recuperar desde este repositorio.
- Cambio de semántica: las lentes R de este repo anterior recorrían el modelo completo, mientras que las de las nuevas releases terminan en la penúltima capa. Comparar resultados entre versiones sin ajustar por ello produce conclusiones erróneas (referencia "findings §30").
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas en la ficha.
- No hay información sobre sesgos, tasas de alucinación ni idiomas soportados de las lentes o de los modelos cubiertos en este repositorio.
- Las lentes son artefactos de análisis ajustados sobre activaciones; su fidelidad depende del procedimiento de ajuste, que no se documenta en la ficha y debe consultarse en el repositorio de código.
- Al ser un instrumento de interpretabilidad, no debe usarse como modelo generativo ni como sustituto de los checkpoints originales de Qwen, Gemma, OLMo o Pythia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/rs-lenses
- Repositorio de código y hallazgos: https://github.com/stdlogits/neuron-lens
- Repositorios por familia:
  - https://huggingface.co/stdlogits/rs-lenses-qwen3
  - https://huggingface.co/stdlogits/rs-lenses-qwen3.5
  - https://huggingface.co/stdlogits/rs-lenses-gemma-4
  - https://huggingface.co/stdlogits/rs-lenses-olmo-3
  - https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid
  - https://huggingface.co/stdlogits/rs-lenses-olmicro
  - https://huggingface.co/stdlogits/rs-lenses-pythia
- Autores: https://x.com/_a9lim y https://x.com/treetowntree
