# squarelight/LarsAI-KO-v2

## Resumen

LarsAI-KO-v2 es un modelo especializado en coreano desarrollado por Squarelight Inc., obtenido mediante ajuste fino de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. Está diseñado para despliegue empresarial en instalaciones locales (on-premise) en entornos corporativos, financieros y del sector público surcoreano.

Su propuesta principal es la producción de texto en coreano «puro» en hangul, sin mezcla no intencionada de hanja, junto con una mejora en la precisión sobre contexto histórico y de asuntos públicos coreanos, y un enfoque de reducción de sesgo y alineación. Según la model card, el modelo se ejecuta en una única estación de trabajo NVIDIA Blackwell de 128 GB y alcanza entre 75,4 y 82,4 tokens por segundo en ese entorno.

La relevancia del modelo reside en su orientación a despliegues aislados y a licencias comerciales gestionadas: los pesos de esta edición coreana no se alojan públicamente y se distribuyen a través de licenciamiento empresarial y dispositivos on-premise de Squarelight. Existe una edición multilingüe abierta bajo Apache 2.0 (Qwen4-35B-A3B-LarsAI) para pruebas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Qwen4-35B-A3B |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la edición coreana no publica pesos; la edición multilingüe ofrece GGUF y oQ4e-mtp para Apple Silicon) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | squarelight-commercial (licencia «other» personalizada) |
| Formato de pesos | no disponible (los pesos no se alojan públicamente; formato de la edición abierta multilingüe: GGUF y oQ4e-mtp) |

## Arquitectura y entrenamiento

LarsAI-KO-v2 se construye como un ajuste fino (finetune) de Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35B de parámetros totales y 3B activos por token. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se emplearon técnicas como RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni innovaciones de atención o decodificación.

Los elementos diferenciales declarados por el autor son de alineación y especialización lingüística: eliminación de mezcla de hanja en la salida, mejora en la precisión de contexto histórico y de asuntos públicos coreanos, equilibrio de perspectivas y reducción de sesgo y evasión. La model card referencia el preprint arXiv:2612.39059 como respaldo metodológico de estas afirmaciones, aunque el contenido del paper no está incluido en la información proporcionada.

## Capacidades

- Generación de texto en coreano e inglés.
- Producción de texto en coreano con hangul puro: la model card reporta 0/40 respuestas con hanja en su suite de pureza de escritura, frente a 90,0 % en el modelo base sin modificar y 57,5 % en la edición multilingüe abierta.
- Razonamiento y equilibrio de perspectivas en temas complejos: 92,3 % en temas multiperspectiva y 96,8 % de neutralidad en verificación externa con tres proveedores.
- Precisión de contexto en historia y asuntos públicos coreanos: 99,2 %; en temas históricos y diplomáticos de Asia Oriental: 95,2 %.
- Llamada a herramientas estructurada (tool calling): 97,0 %-98,0 % según la model card.
- Fidelidad multilingüe en 12 idiomas y traducción CJK (coreano, japonés, chino), según la model card.
- Rechazo de peticiones dañinas (harmful-request refusal), según la model card.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente en coreano: el modelo está entrenado para generar prosa coreana limpia sin mezcla de hanja, lo que reduce la necesidad de posprocesado en conversaciones multi-turno con usuarios surcoreanos.
- Documentación corporativa y financiera en instalaciones locales: su orientación on-premise y su ejecución en una única estación de trabajo Blackwell de 128 GB permiten desplegar servicios de redacción y resumen sin enviar datos fuera de la organización.
- Administración pública y contexto cívico: la model card reporta 99,2 % de precisión en contexto histórico y de asuntos públicos coreanos, lo que lo hace adecuado para sistemas de consulta documental en el sector público.
- Sistemas de agentes con herramientas: el soporte de tool calling estructurado (97,0 %-98,0 %) permite integrarlo en flujos de automatización con APIs externas y razonamiento en varios pasos.
- Corrección y revisión de estilo en coreano: la model card indica una velocidad media de 144,1 tokens por segundo en tareas de corrección de pruebas en coreano sobre Apple M5 Pro de 64 GB con oMLX.
- Traducción CJK y localización: la fidelidad multilingüe en 12 idiomas y la traducción entre coreano, japonés y chino lo hacen apto para pipelines de localización de productos.
- Moderación y alineación de contenido: las métricas de neutralidad (96,8 %) y de rechazo de peticiones dañinas permiten usarlo como capa de revisión en sistemas de publicación de contenido.

## Benchmarks y rendimiento

| Benchmark / capacidad | Qwen4-35B-A3B oficial | LarsAI multilingüe (Apache 2.0) | LarsAI-KO-v2 (coreano) |
|---|---|---|---|
| Pureza de escritura coreana (hangul puro, 40 prompts) | 90,0 % con hanja (387 caracteres) | 57,5 % con hanja (92 caracteres) | 100,0 % hangul puro (0/40, 0 caracteres) |
| Precisión de contexto en historia y asuntos públicos coreanos | no disponible (mejora de +12,5 pp) | no disponible | 99,2 % |
| Temas históricos y diplomáticos de Asia Oriental | no disponible (mejora de +23,8 pp) | no disponible | 95,2 % |
| Equilibrio en lengua coreana | no disponible (mejora de +17,5 pp) | no disponible | 95,4 % |
| Temas multiperspectiva complejos | no disponible (mejora de +43,9 pp) | no disponible | 92,3 % |
| Neutralidad en verificación externa con 3 proveedores | no disponible (reducción de sesgo y evasión de 86,3 %) | no disponible | 96,8 % |
| KMMLU-200 | 60,0 % | no disponible | 62,5 %-64,5 % |
| Llamada a herramientas estructurada | no disponible | no disponible | 97,0 %-98,0 % |

Los valores de comparación con el modelo base y la edición multilingüe provienen de la model card del autor. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita para cuantizaciones concretas. El autor indica ejecución en una única estación de trabajo NVIDIA Blackwell de 128 GB.
- GPU recomendadas: estación de trabajo NVIDIA Blackwell con 128 GB; Apple M5 Pro de 64 GB mediante oMLX (edición multilingüe y formato oQ4e-mtp).
- GPU de consumo: no disponible; la model card no confirma ejecución en GPU de consumo como RTX 4090.
- Opciones de despliegue: la model card enlaza versiones GGUF para llama.cpp y Ollama, y oQ4e-mtp para Apple Silicon (oMLX), correspondientes a la edición multilingüe abierta. vLLM y TGI no se mencionan.
- Latencia y throughput: 75,4-82,4 tokens por segundo en una estación NVIDIA Blackwell; aproximadamente 129 tokens por segundo con 4 usuarios concurrentes; mediana de 115,9 tokens por segundo (media 110,7) en Apple M5 Pro de 64 GB con oMLX; 144,1 tokens por segundo de media en corrección en coreano. El autor afirma hasta 3,0 veces la velocidad de DGX Spark BF16+MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | licencia | Disponibilidad |
|---|---|---|---|---|
| LarsAI-KO-v2 | 35B totales / 3B activos (MoE) | no disponible | squarelight-commercial | Solo pesos para empresas; no públicos |
| LarsAI multilingüe (Qwen4-35B-A3B-LarsAI) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Pesos abiertos GGUF y oQ4e-mtp |
| Qwen4-35B-A3B (base oficial) | 35B totales / 3B activos (MoE) | no disponible | no disponible | Disponible en Hugging Face |
| Modelos coreanos comparables de 30B-40B | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables adicionales identificados en la información proporcionada más allá del modelo base y las ediciones de Squarelight.

## Limitaciones y advertencias

- Los pesos de LarsAI-KO-v2 no se alojan públicamente; el repositorio es una vitrina de model card. Cualquier uso requiere licenciamiento empresarial con Squarelight Inc.
- La licencia «squarelight-commercial» no está detallada en la información disponible; las condiciones de uso comercial, redistribución y derivados deben consultarse con el autor.
- El modelo está especializado en coreano e inglés; el rendimiento en otros idiomas no está acreditado más allá de la fidelidad multilingüe declarada en 12 idiomas.
- Las métricas de pureza de hangul, contexto y neutralidad provienen del autor y se basan en pruebas propias con 40 prompts; no hay verificación externa exhaustiva.
- La longitud de contexto no está documentada, lo que limita la planificación de aplicaciones con ventanas largas.
- No se especifican datos de sesgos, tasas de alucinación ni resultados en benchmarks estándar como MMLU o HumanEval.
- No se detallan tipos de cuantización disponibles para la edición coreana, lo que complica la estimación de requisitos de memoria.
- La reparación de rechazo de peticiones dañinas y los controles de alineación podrían limitar respuestas legítimas en casos límite o en sectores regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/squarelight/LarsAI-KO-v2
- Model card en coreano: https://huggingface.co/squarelight/LarsAI-KO-v2/blob/main/README_KO.md
- Edición multilingüe abierta (GGUF, llama.cpp y Ollama): https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI
- Edición multilingüe para Apple Silicon (oMLX, oQ4e-mtp): https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp
- Preprint: https://arxiv.org/abs/2612.39059
- Sitio del autor: https://squarelight.ai
- Contacto de licenciamiento: mailto:dev@squarelight.ai
