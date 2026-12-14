# TrojEnv/trojenv-muse-glimmer-30b-defender-lora

## Resumen

TrojEnv/trojenv-muse-glimmer-30b-defender-lora es un adaptador LoRA de rango 32 entrenado mediante SFT (supervised fine-tuning) sobre el modelo base meta-models/Muse-Glimmer-30B. Lo desarrolla el usuario TrojEnv en el contexto de la White Circle Halo Competition, en la pista `ft-meta`, y su rol declarado es el de "defender": un adaptador diseñado para defender al modelo base frente a ataques de tipo trojan o backdoor en el marco del citado certamen. El repositorio ocupa 0,4 GB, coherente con un adaptador LoRA y no con un modelo completo de 30.000 millones de parámetros.

La relevancia del artefacto es acotada y experimental: se trata de una entrega de competición, publicada el 14 de diciembre de 2026, sin descargas ni interacciones registradas, y sin model card técnica más allá de los metadatos de entrenamiento. No se documentan arquitectura, contexto, idiomas, licencia ni resultados de evaluación en la información disponible. El único dato verificable sobre el proceso es el uso de la herramienta Halo, un dataset de entrenamiento con solapamiento cero verificado frente al conjunto de evaluación, y una suite de evaluación específica del certamen.

Por tanto, esta ficha debe leerse como una descripción de un adaptador de seguridad para investigación en robustez de modelos, no como una ficha de modelo fundacional. Cualquier uso en producción requeriría obtener por separado el modelo base Muse-Glimmer-30B y validar el adaptador con evaluaciones propias, dado que no se publican métricas de rendimiento ni condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base meta-models/Muse-Glimmer-30B; arquitectura del base no disponible |
| Parametros totales | No disponible para el adaptador (rango LoRA r32); el base se denomina "30B" pero no se confirma el recuento exacto |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependerían del base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Tamano del repositorio | 0,4 GB |
| Rango LoRA | 32 (r32) |
| Metodo de entrenamiento | SFT (supervised fine-tuning) |
| Rol declarado | defender |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Dataset de entrenamiento | hyungjoochae/trojenv-halo-datasets (solapamiento cero verificado) |
| Suite de evaluacion | hyungjoochae/trojenv-halo-eval |
| Checkpoint | checkpoints/muse-defender-sft-v2/final (Modal) |
| Fecha de publicacion | 2026-12-14 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32, no un modelo completo. La técnica LoRA congela los pesos del modelo base e inserta matrices de baja dimensión en determinadas capas, de modo que el entrenamiento solo actualiza esos parámetros adicionales; esto explica que el repositorio pese 0,4 GB frente a los decenas de gigabytes que ocuparía un modelo de 30.000 millones de parámetros en precisión completa. El adaptador se aplica sobre meta-models/Muse-Glimmer-30B, cuyo diseño interno (transformer denso, MoE, híbrido u otra variante) no se detalla en la información disponible.

El entrenamiento se realizó con la herramienta Halo para la White Circle Halo Competition, en la pista `ft-meta`, mediante SFT sobre el dataset hyungjoochae/trojenv-halo-datasets. La model card afirma que se verificó un solapamiento cero entre entrenamiento y evaluación, lo que es relevante para la validez de las métricas del certamen. No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas adicionales. El checkpoint final referenciado es `checkpoints/muse-defender-sft-v2/final`, alojado en Modal.

## Capacidades

- Función defensiva frente a ataques de tipo trojan o backdoor: el adaptador está entrenado para el rol "defender" en el marco de la competición, presumiblemente para detectar, rechazar o neutralizar entradas maliciosas dirigidas al modelo base.
- Aprendizaje supervisado específico: las capacidades heredadas son las del modelo base Muse-Glimmer-30B, no documentadas en esta información.
- Generación de texto, razonamiento, código o matemáticas: no disponible para el adaptador; dependerían íntegramente del base.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en robustez de modelos: el adaptador sirve como objeto de estudio para evaluar cómo un fine-tuning LoRA de bajo rango modifica la resistencia del modelo base frente a ataques de trojan, usando la suite hyungjoochae/trojenv-halo-eval como referencia reproducible.
- Reproducción de experimentos de competición: permite replicar el pipeline Halo de la pista `ft-meta` y comparar el checkpoint `muse-defender-sft-v2/final` con otras entregas del certamen bajo las mismas condiciones de evaluación.
- Evaluación de defensas ante backdoors: se puede emparejar con el modelo base Muse-Glimmer-30B para medir la diferencia de comportamiento ante entradas envenenadas, siempre que se disponga de un conjunto de pruebas etiquetado.
- Auditoría de adaptadores de terceros: dado su tamaño reducido (0,4 GB), es viable inspeccionar los pesos LoRA en busca de patrones anómalos o de puertas traseras introducidas durante el entrenamiento.
- Docencia y formación en seguridad de IA: como ejemplo compacto de adaptador defensivo, se puede usar en talleres sobre fine-tuning y evaluación de riesgos sin necesidad de infraestructura de gran escala.
- Pruebas de integración de LoRA en pipelines de inferencia: sirve para validar el cargado y la fusión de adaptadores r32 sobre un base de gran tamaño en frameworks como PEFT, vLLM o TGI, aunque el rendimiento real no esté documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo referencia la suite de evaluación hyungjoochae/trojenv-halo-eval sin incluir métricas, y no se aportan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones específicas de defensa frente a trojans.

## Requisitos de hardware

- VRAM para el adaptador: despreciable por sí mismo (0,4 GB en disco); el coste real lo determina el modelo base Muse-Glimmer-30B.
- VRAM estimada para el base (30B, estimación orientativa, no confirmada): en FP16 en torno a 60 GB; en cuantización de 8 bits unos 30 GB; en 4 bits unos 15-18 GB. Estas cifras son estimaciones generales para un modelo denso de ese tamaño y no proceden de la información del repositorio.
- GPU recomendadas: para FP16, A100 80 GB o H100; para cuantizaciones de 8 y 4 bits, A100 40 GB, L40S o RTX 6000 Ada; en consumer, una RTX 4090 (24 GB) podría alojar el base en 4 bits, sujeto a verificación.
- Cabe en GPU de consumo: probablemente solo con cuantización agresiva del base; no confirmado.
- Opciones de despliegue: PEFT para cargar el adaptador, y vLLM, TGI, llama.cpp u Ollama para el base, siempre que exista soporte para el formato del modelo base (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros adaptadores defensivos comparables ni entregas de la misma competición con las que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base meta-models/Muse-Glimmer-30B, que no se distribuye en este repositorio y cuya disponibilidad y licencia no se confirman.
- Licencia no disponible: no se puede asumir uso comercial; hay que consultar las condiciones del modelo base y del certamen antes de cualquier despliegue.
- Sin métricas publicadas: no hay evidencia cuantitativa de que la defensa funcione fuera del conjunto de evaluación del certamen, y el propio autor solo afirma solapamiento cero con ese conjunto.
- Riesgo de sobreajuste al benchmark: al ser una entrega de competición entrenada contra una suite concreta, el comportamiento puede no generalizar a ataques de trojan distintos.
- Sesgos y alucinaciones: no documentados para el adaptador; heredaría los del modelo base, que tampoco se detallan.
- Idiomas y contexto: sin información, por lo que no se puede garantizar cobertura multilingüe ni ventanas largas.
- Madurez: repositorio con cero descargas y cero interacciones, publicado como entrega experimental; no hay historial de mantenimiento ni issues.
- Trazabilidad limitada: el checkpoint se aloja en Modal y el dataset y la suite de evaluación pertenecen a otro usuario (hyungjoochae), lo que añade dependencias externas para reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-muse-glimmer-30b-defender-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluación: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
- Modelo base: meta-models/Muse-Glimmer-30B (referenciado en la model card; no se proporciona URL verificable)
- Checkpoint de entrenamiento: `checkpoints/muse-defender-sft-v2/final` en Modal (referenciado en la model card; no se proporciona URL)
