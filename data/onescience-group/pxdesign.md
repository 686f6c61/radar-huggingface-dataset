# OneScience-Group/PXDesign

## Resumen

PXDesign es una suite de código abierto desarrollada por el equipo de ByteDance para el diseño de novo de binders de proteínas (protein binders). Dado un modelo de estructura de proteína diana, el sistema genera candidatos de binder y posteriormente los filtra mediante flujos de predicción de estructura y evaluación de confianza. El pipeline completo integra un modelo de difusión generativo (PXDesign-d), diseño de secuencia con ProteinMPNN, evaluación con AF2-IG y evaluación adicional con Protenix.

La relevancia actual del proyecto radica en su enfoque modular y rápido: ofrece tres modos de operación (generation-only, preview y extended) que cubren desde validación rápida hasta cribado completo de candidatos. El repositorio en Hugging Face ocupa 3,8 GB e incluye los checkpoints de PXDesign y Protenix junto con la caché CCD, lo que simplifica la puesta en marcha al requerir únicamente la preparación de los pesos de herramientas externas (AlphaFold2 y ProteinMPNN). La licencia Apache 2.0 facilita su adopción tanto en investigación como en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (PXDesign-d) para generacion de esqueletos de binder; pipeline con ProteinMPNN, AF2-IG y Protenix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch; el repositorio incluye CCD cache y checkpoints de PXDesign/Protenix |

## Arquitectura y entrenamiento

PXDesign se articula como un pipeline modular compuesto por cuatro etapas: el modelo de difusión PXDesign-d, que genera esqueletos candidatos de binder condicionados por la estructura de la proteína diana, los hotspots, la longitud del binder y otras restricciones; ProteinMPNN, que diseña las secuencias de aminoácidos para los esqueletos generados; AF2-IG, que predice estructuras y aplica filtros de calidad a los complejos binder-diana; y Protenix, que aporta predicción de estructura y evaluación de confianza adicional en el modo extendido.

El flujo típico parte de la estructura de la proteína diana y las restricciones de diseño, pasa por la generación de esqueletos con PXDesign-d, continúa con el diseño de secuencia de ProteinMPNN, y finaliza con el filtrado mediante AF2-IG y, opcionalmente, Protenix. El resultado se resume en un archivo `summary.csv` que recoge las métricas de AF2-IG, Protenix y el estado de aprobación de cada filtro. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Generación de novo de candidatos de binder a partir de una estructura de proteína diana.
- Diseño guiado por interfaz mediante hotspots, que permiten especificar residuos de la diana a los que el binder debe unirse preferentemente.
- Diseño de secuencia de aminoácidos para los esqueletos generados mediante ProteinMPNN.
- Predicción de estructura y evaluación de confianza de complejos binder-diana con AF2-IG y Protenix.
- Modo generation-only mediante `pxdesign infer` para ejecutar únicamente la etapa de generación.
- Modo preview para validación rápida de tareas de diseño y parámetros.
- Modo extended para cribado de alta calidad con filtrado multietapa.
- Preparación de MSA en CPU mediante `prepare-msa` o precomputación.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Diseño de novo de binders de proteínas: el pipeline genera candidatos de binder a partir de una estructura diana y los filtra por confianza estructural, lo que permite obtener propuestas de unión con alta probabilidad de éxito experimental.
- Diseño guiado por interfaz: mediante hotspots se especifican residuos concretos de la diana que el binder debe reconocer, útil para dirigir la unión a epítopos o regiones funcionales específicas.
- Validación rápida de flujos de diseño: el modo preview permite comprobar si la tarea de diseño y los parámetros son razonables antes de lanzar un cribado completo, reduciendo coste computacional.
- Cribado de alta calidad de candidatos: el modo extended combina AF2-IG y Protenix para filtrar en varias etapas y producir un `summary.csv` con métricas y estados de aprobación por candidato.
- Investigación en generación de estructuras: el comando `pxdesign infer` ejecuta solo la etapa de generación con PXDesign-d, útil para estudiar el comportamiento del modelo de difusión de forma aislada.
- Preparación de entornos con recursos limitados: la generación de MSA en CPU permite separar la etapa intensiva en CPU de las etapas que requieren GPU/DCU, facilitando el despliegue en clústeres con recursos heterogéneos.
- Integración en entornos de programación AI4S: el proyecto se puede ejecutar en el entorno online OneCode con instalación de un solo clic.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Se recomienda GPU/DCU para la etapa de generación de esqueletos con PXDesign; la inferencia completa suele requerir una cantidad sustancial de memoria GPU, aunque no se especifican cifras concretas.
- La generación y preparación de MSA se realiza principalmente en CPU y puede precomputarse con `prepare-msa`.
- Las etapas de ProteinMPNN, AF2-IG y Protenix dependen de PyTorch y JAX y recomiendan GPU/DCU.
- Si los recursos GPU/DCU son limitados, se recomienda preparar el MSA en CPU por separado y ejecutar después las etapas de generación y evaluación.
- No se especifican modelos de GPU concretos (A100, H100, RTX 4090, etc.) ni si cabe en GPU de consumo.
- Opciones de despliegue: instalación manual con `pip install -e model` en entorno conda (Python 3.11) y ejecución mediante los comandos `pxdesign`, `pxdesign pipeline` y `pxdesign infer`; también está disponible el entorno online OneCode.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, el propio pipeline integra herramientas de referencia del dominio que pueden servir como punto de comparación funcional:

| Herramienta | Rol en el pipeline | Licencia | Disponibilidad |
|---|---|---|---|
| PXDesign | Generacion de esqueletos de binder (difusion) | Apache 2.0 | Repositorio HF y codigo oficial |
| ProteinMPNN | Diseno de secuencia | no disponible | Pesos externos via script de descarga |
| AF2-IG | Prediccion de estructura y filtrado | no disponible | Pesos externos via script de descarga |
| Protenix | Prediccion de estructura y confianza | no disponible | Incluido en el repositorio |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo.
- No hay información sobre tasas de alucinación ni sobre la fiabilidad de los candidatos generados más allá de los filtros AF2-IG y Protenix.
- El pipeline completo requiere preparar pesos externos (AlphaFold2 y ProteinMPNN) mediante `scripts/download_tool_weights.sh`, además de configurar variables de entorno (`PXDESIGN_ROOT`, `TOOL_WEIGHTS_ROOT`, `PROTENIX_DATA_ROOT_DIR`).
- La inferencia completa requiere recursos GPU/DCU sustanciales; no se especifican requisitos mínimos de memoria.
- Pueden aparecer dependencias faltantes o problemas de versión que obliguen a instalar paquetes adicionales según `requirements.txt`.
- La licencia Apache 2.0 permite uso comercial, pero las herramientas externas integradas (AF2, ProteinMPNN) pueden tener sus propias restricciones de licencia no detalladas en la información disponible.
- Los idiomas listados (en, zh) corresponden a metadatos del repositorio; no se especifica soporte multilingüe del modelo en sí.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/PXDesign
- Paper (bioRxiv): https://www.biorxiv.org/content/10.1101/2025.08.15.670647v1
- Entorno online OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
