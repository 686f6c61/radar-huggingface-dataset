# qwerteleven11/Ergo-1.1T-DFD-37B-Unstitched

## Resumen

Ergo-1.1T-DFD-37B-Unstitched es un experimento de investigación abierta publicado por el usuario qwerteleven11 en Hugging Face. El objetivo del proyecto es comprimir el modelo Mixture-of-Experts Amazon-FMR/Ergo (aproximadamente 1,1 billones de parámetros totales, 626 GB en MXFP4) en un modelo denso de unos 36,8B parámetros (aproximadamente 21-25 GB en 4 bits) mediante destilación funcional capa a capa sin datos reales de entrenamiento. La técnica combina la preservación del experto compartido de DeepSeekMoE, el consenso ponderado sobre los 256 expertos enrutados, la sonda con ruido gaussiano isotrópico (data-free probing) y un ajuste final QLoRA para el cosido entre capas.

La primera fase del experimento (colapsar las 63 capas MoE, cada una con 256 expertos, en MLPs densos usando solo ruido calibrado) alcanzó una similitud coseno de 0,91-0,97 por capa en una única RTX 5090, con un tiempo de unos 90 segundos por capa. La segunda fase (cosido extremo a extremo entre capas) se ha estancado en una meseta de pérdida de aproximadamente 7,2-7,4, produciendo texto roto o repetitivo, según reconoce el propio autor.

El repositorio se presenta explícitamente como un trabajo en curso y una llamada a la colaboración comunitaria, no como un modelo listo para producción. El autor publica código, hallazgos y registros de fallos para que la comunidad ayude a resolver el cuello de botella del cosido final. La relevancia del proyecto radica en su propuesta: si se resolviera el problema, cualquier usuario con una GPU de consumo de 24-32 GB podría comprimir MoEs abiertos de más de 1 billón de parámetros en modelos densos de 35-47B desplegables localmente, sin necesidad de clústeres empresariales ni corpus de preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de un MoE (Amazon-FMR/Ergo); backbone `ErgoForCausalLM` con experto compartido preservado y 63 capas MoE colapsadas a MLPs densos de 8192 -> 24576 -> 8192 |
| Parametros totales | ~36,8B (modelo denso resultante); modelo origen ~1,1T |
| Parametros activos | No aplica (el resultado es denso); el MoE origen activa Top-8 de 256 expertos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (modelo origen); 4 bits (~21-25 GB) para el denso resultante; QLoRA para el ajuste de cosido |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio ocupa 76,0 GB; el modelo origen se distribuye en MXFP4) |

## Arquitectura y entrenamiento

El proyecto parte de un MoE disperso en inferencia (Top-8 de 256 expertos enrutados) que, sin embargo, requiere más de 600 GB de memoria para alojar todos los expertos. La propuesta desacopla la compresión estructural de la alineación con datos mediante cuatro componentes: primero, se preserva intacto el experto compartido (siempre activo) del esquema DeepSeekMoE, de modo que el modelo no pierda su "autopista" representacional y solo se compriman los 256 expertos enrutados. Segundo, en lugar de imitar el enrutamiento discreto Top-8, se consultan los 256 expertos simultáneamente y se calcula un consenso suave ponderado al 50/50 por la energía de activación (norma L2) de cada experto y por los logits de afinidad del router nativo. Tercero, la sonda es data-free: cada capa normalizada se interroga de forma independiente con ruido gaussiano isotrópico y se entrena un bloque denso estudiante para replicar el consenso de los 256 expertos. Cuarto, tras destilar las 63 capas de forma aislada, se cosen en el backbone oficial y se ajustan con QLoRA para eliminar la fricción entre capas.

El entrenamiento no utiliza corpus de texto real, sino ruido gaussiano isotrópico como entrada de sonda. La fase 1 reporta una fidelidad funcional de 0,9187 de similitud coseno en la capa 1 y de 0,947-0,972 desde la capa 2 en adelante, con unos 90 segundos por capa en una RTX 5090. La fase 2 (cosido extremo a extremo con QLoRA) arrancó con una pérdida de entropía cruzada de 353,4 y descendió hasta aproximadamente 7,3, pero se estancó en el rango 7,2-7,4. El autor identifica cuatro hipótesis para el estancamiento: el desajuste de distribución entre el ruido gaussiano y las activaciones reales anisotrópicas (con `up_proj` y `out_norm` congelados por límites de VRAM); el desajuste de ganancia frente al experto compartido intacto (factor de escala del router de raíz de 8, aproximadamente 2,8284, con un perfil de varianza distinto al del enrutamiento Top-8); las restricciones extremas de hardware (32 GB de VRAM y un vocabulario de 262.144 tokens, con `embed_tokens` y `lm_head` sin cuantizar consumiendo 8,6 GB); y la falta de datos reales para la alineación final.

## Capacidades

- El modelo resultante no está funcional: según la propia model card, el cosido final produce texto roto o repetitivo con pérdida estancada en ~7,2-7,4.
- Generación de texto: no verificada en el estado actual del experimento.
- Razonamiento y matemáticas: no verificados.
- Generación de código: no verificada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Capacidad teórica del enfoque: si se resolviera el cosido, el modelo denso de ~36,8B podría ejecutarse en una GPU de consumo de 24-32 GB, lo que permitiría desplegar localmente un derivado de un MoE de 1,1T.

## Casos de uso

- Investigación en compresión de modelos: el repositorio sirve como banco de pruebas reproducible para estudiar la destilación funcional sin datos y el colapso de MoE a denso, con código y registros de fallos abiertos.
- Reproducción del experimento de destilación capa a capa: investigadores con una GPU de 32 GB pueden replicar la fase 1 (consenso de 256 expertos con ruido gaussiano) y medir la similitud coseno por capa.
- Desarrollo de técnicas de cosido entre capas: el cuello de botella documentado (meseta de pérdida ~7,3) es un problema concreto sobre el que la comunidad puede proponer variantes de QLoRA, adaptadores en `up_proj` y `out_norm`, o recalibración del factor de escala del router.
- Estudio del desajuste ruido gaussiano versus activaciones reales: el proyecto documenta empíricamente cómo la anisotropía de las activaciones reales degrada la alineación de bloques destilados con ruido isotrópico.
- Análisis de eficiencia de memoria en vocabularios grandes: el caso del vocabulario de 262.144 tokens y los 8,6 GB de `embed_tokens` y `lm_head` ofrece un estudio de caso sobre cuantización selectiva de capas de embedding en GPUs de consumo.
- Docencia y formación en sistemas MoE: el material permite ilustrar el funcionamiento del enrutamiento Top-8, los expertos compartidos y las diferencias de varianza entre enrutamiento discreto y consenso suave.
- Despliegue en producción: no recomendado en el estado actual, dado que el modelo no genera texto coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas del proceso de destilación: similitud coseno por capa de 0,9187 (capa 1) y 0,947-0,972 (capas 2-63), reducción de huella del 96% (de 626 GB a ~36,8B parámetros, ~21-25 GB en 4 bits), y evolución de la pérdida de cosido de 353,4 a ~7,3 con meseta en 7,2-7,4.

## Requisitos de hardware

- VRAM estimada para inferencia: ~21-25 GB en cuantización de 4 bits para el modelo denso de ~36,8B; el modelo origen MoE requiere más de 600 GB.
- GPU recomendadas: el autor trabajó en una única RTX 5090 (32 GB); para el modelo origen se necesitaría un clúster con GPUs de 80 GB (A100, H100) o superior.
- Cabe en GPU de consumo: sí, en el rango de 24-32 GB (RTX 4090, RTX 5090) para el denso resultante, siempre que se resuelva el cosido; el MoE origen no cabe.
- Opciones de despliegue: no disponible; la model card no documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es el coste de destilación de ~90 segundos por capa en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-1.1T-DFD-37B-Unstitched | ~36,8B densos (derivado de ~1,1T MoE) | No disponible | Experimental, cosido no convergido | No disponible | Hugging Face (repo de 76,0 GB) |
| Amazon-FMR/Ergo (origen) | ~1,1T totales, Top-8 de 256 expertos | No disponible | Modelo base funcional | No disponible | Referenciado en la model card |
| Alternativas densas de ~30-40B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo no es funcional: el cosido extremo a extremo se estanca en pérdida ~7,2-7,4 y genera texto roto o repetitivo, según reconoce el autor.
- No es apto para producción ni para uso en aplicaciones reales en su estado actual.
- Licencia no disponible: se desconoce si el uso comercial está permitido; además, la licencia del modelo origen Amazon-FMR/Ergo condiciona la del derivado.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Riesgo elevado de alucinación y de salidas incoherentes por el estado incompleto del entrenamiento.
- Sesgos conocidos: no documentados, pero heredables del modelo origen y del proceso de destilación sin datos reales.
- Dependencia de ruido gaussiano isotrópico como sonda: no reproduce la distribución anisotrópica de las activaciones reales, lo que introduce un sesgo estructural en los bloques destilados.
- Restricciones de hardware documentadas: 32 GB de VRAM y vocabulario de 262.144 tokens limitan qué capas se pueden ajustar (por ejemplo, `up_proj` y `out_norm` quedaron congelados).
- Posible desajuste de escala por el factor de enrutamiento de raíz de 8 (~2,8284) aplicado sobre un consenso suave con perfil de varianza distinto al Top-8.
- El repositorio ocupa 76,0 GB, lo que exige espacio de almacenamiento considerable para su descarga y reproducción.
- Fecha de creación del repositorio: 2026-12-06; el proyecto está en evolución y puede cambiar sin aviso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwerteleven11/Ergo-1.1T-DFD-37B-Unstitched
- Referencia DeepSeekMoE (Dai et al., 2024): https://arxiv.org/abs/2401.06066
- Referencia Every Expert Matters (Zhang et al., 2025): https://arxiv.org/abs/2502.12947
- Referencia ZSKD / DeepInversion (Nayak et al., 2019; Yin et al., 2020): no disponible enlace directo en la información proporcionada
- Referencia MoE-to-Dense (Krafton AI, 2025): no disponible enlace directo en la información proporcionada
- Referencia QLoRA (Dettmers et al., 2023): no disponible enlace directo en la información proporcionada
