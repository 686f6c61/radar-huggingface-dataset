# onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-GGUF es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario onemunanoyo en Hugging Face. Se trata de un ajuste fino orientado a la "abliteración" (eliminación de mecanismos de rechazo o alineación de seguridad) del modelo base, empaquetado en formato GGUF para su uso con herramientas de inferencia local como llama.cpp u Ollama. La model card es extremadamente escasa: solo declara licencia, datasets de ajuste y modelo base, sin información sobre arquitectura, contexto o capacidades.

El modelo base, Qwen4-35B-A3B, es presumiblemente un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y alrededor de 3.000 millones de parámetros activos por token, siguiendo la convención de nomenclatura de la familia Qwen (el sufijo "A3B" indica parámetros activos). No obstante, esta información no está confirmada en la documentación proporcionada y debe tratarse como inferencia a partir del nombre.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el repositorio no presenta descargas ni interacciones, la model card no documenta el proceso de entrenamiento ni los datos utilizados más allá de dos datasets de la organización heretic-org, y no se han publicado benchmarks. Es un artefacto de la comunidad, no un lanzamiento oficial, y su evaluación rigurosa requeriría pruebas empíricas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer MoE, segun nomenclatura del modelo base) |
| Parametros totales | no disponible (presumiblemente ~35B por el nombre del modelo base) |
| Parametros activos | no disponible (presumiblemente ~3B por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no especificados en la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo. A partir del identificador del modelo base (Qwen/Qwen4-35B-A3B) se puede inferir que se trata de un transformer con mezcla de expertos (MoE), con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, pero esta información no está confirmada en la documentación disponible. El proceso de cuantización a GGUF tampoco se detalla: no se especifican los niveles de cuantización incluidos ni la herramienta utilizada.

El ajuste fino se realizó sobre dos datasets de la organización heretic-org: Semantic-Harmless y Semantic-Harmful. La denominación "Abliterated" sugiere una técnica de abliteración, que consiste en identificar y neutralizar las direcciones de activación asociadas al rechazo de peticiones en el espacio latente del modelo, de modo que el modelo deje de negarse a responder a ciertos tipos de prompts. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto: capacidad heredada del modelo base, no documentada explícitamente en la model card.
- Razonamiento y código: presumiblemente presente por herencia del modelo base Qwen4, sin confirmación documental.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking (etiquetas think): no disponible.
- Visión o audio: no disponible.
- Comportamiento "abliterado": el ajuste busca reducir o eliminar los rechazos del modelo base ante peticiones que este consideraría sensibles, aunque el alcance exacto no está documentado.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la abliteración afecta a la tasa de rechazo y a la calidad de las respuestas, comparándolo con el modelo base en un entorno controlado.
- Evaluación de robustez de salvaguardas: útil para probar la eficacia de filtros externos y clasificadores de contenido que se desplieguen por delante del modelo en un pipeline de producción.
- Inferencia local en hardware de consumo: al estar en formato GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de gama alta o incluso CPU, siempre que el nivel de cuantización elegido encaje en la memoria disponible.
- Experimentación con MoE cuantizados: permite medir el rendimiento real de un MoE de ~35B en cuantizaciones bajas y comparar velocidad y calidad frente a modelos densos de tamaño similar.
- Generación de texto creativo sin restricciones temáticas: para proyectos de ficción o guion donde el autor necesita explorar temas oscuros o controvertidos sin que el modelo se niegue a continuar.
- Estudio de datasets de preferencias: los datasets Semantic-Harmless y Semantic-Harmful pueden analizarse para entender qué tipos de contenido se consideran dañinos y cómo se construyen los pares de preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que no se especifican los niveles de cuantización incluidos. Como referencia orientativa para un modelo de ~35B en GGUF: una cuantización Q4_K_M requeriría del orden de 20-22 GB de VRAM, y una Q8_0 en torno a 37-38 GB; estas cifras son estimaciones basadas en el tamaño nominal y no están confirmadas para este repositorio.
- GPU recomendadas: no disponible en la model card. Por tamaño, un modelo de este tipo encajaría en A100 40/80 GB, H100, o en configuraciones multi-GPU consumer.
- ¿Cabe en GPU de consumo? Depende del nivel de cuantización: las cuantizaciones más agresivas (Q3, Q4) podrían caber en una RTX 4090 de 24 GB; las de mayor precisión requerirían varias GPU o offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no son opciones directas para GGUF sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated (este) | no disponible (~35B totales, ~3B activos segun nombre) | no disponible | apache-2.0 | GGUF | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos (segun nombre) | no disponible | no disponible | no disponible | Hugging Face (oficial Qwen) |
| Otros modelos abliterados de la comunidad | variable | variable | variable | habitualmente GGUF/safetensors | Hugging Face |

La comparación con alternativas concretas no puede completarse con rigor porque la model card no aporta datos de rendimiento ni especificaciones del modelo base más allá del identificador. Se recomienda consultar la ficha oficial de Qwen/Qwen4-35B-A3B para obtener parámetros, contexto y benchmarks verificables.

## Limitaciones y advertencias

- La model card es prácticamente vacía: no hay información sobre arquitectura, contexto, idiomas, datos de entrenamiento ni evaluación. Cualquier uso en producción requiere validación empírica previa.
- El ajuste "abliterado" elimina o reduce los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido dañino, ilegal o inseguro. No es adecuado para aplicaciones orientadas al público sin filtros externos robustos.
- Riesgo elevado de alucinación y de respuestas incorrectas: no hay benchmarks que permitan estimar la degradación respecto al modelo base.
- Sesgos conocidos: no documentados; los sesgos del modelo base y los introducidos por los datasets de ajuste no se han analizado.
- Restricciones de licencia: la licencia declarada es apache-2.0, que permite uso comercial, pero el autor no detalla si los datasets de ajuste imponen condiciones adicionales. Verificar antes de un despliegue comercial.
- El repositorio no tiene descargas ni interacciones, lo que impide validar la calidad del artefacto por parte de la comunidad.
- La fecha de creación indicada (2026-12-04) es futura respecto a la información disponible; conviene verificar la integridad del repositorio.
- No se especifican los niveles de cuantización incluidos, por lo que el usuario debe inspeccionar los archivos del repositorio antes de planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Semantic-Harmless: https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Dataset Semantic-Harmful: https://huggingface.co/datasets/heretic-org/Semantic-Harmful
