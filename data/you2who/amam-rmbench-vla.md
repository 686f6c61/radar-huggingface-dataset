# you2who/AMAM-rmbench-vla

## Resumen

AMAM-rmbench-vla es un modelo de tipo vision-language-action (VLA) publicado por el usuario you2who dentro del proyecto AgentMem-Action-Model (AMAM), orientado a inferencia robótica sobre el benchmark rmbench. El repositorio contiene un export congelado de pesos de inferencia (versión `abs60000`), junto con configuración, tokenizer y metadatos de normalización del benchmark. No se trata de un checkpoint de entrenamiento ni de reanudación, sino de un artefacto listo para ejecutar inferencia con el protocolo específico de rmbench.

El modelo deriva de componentes OpenPI/PaliGemma, lo que sitúa su núcleo en una arquitectura transformer multimodal que combina un codificador visual con un modelo de lenguaje para producir acciones motoras. Con 3.353.433.872 parámetros y un tamaño de repositorio de 6,7 GB, es un modelo de escala media-alta que no cabe en GPUs de consumo convencionales sin cuantización o paralelización.

Su relevancia actual radica en la creciente línea de investigación de modelos fundacionales para robótica que unifican percepción visual, comprensión del lenguaje y generación de acciones. La licencia CC BY 4.0 para las contribuciones propias de AMAM, junto con la retención de licencias upstream (incluidas las condiciones de Gemma), condiciona su uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal VLA derivado de OpenPI/PaliGemma (codificador visual + modelo de lenguaje + cabeza de acciones) |
| Parametros totales | 3.353.433.872 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 (contribuciones AMAM); componentes upstream sujetos a sus propias licencias, incluidas las condiciones de Gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre componentes de OpenPI y PaliGemma, un patrón habitual en modelos VLA donde un codificador visual procesa observaciones y un backbone de lenguaje las fusiona con instrucciones para emitir acciones. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en el material proporcionado.

Un aspecto técnico destacable es que el repositorio incluye transformaciones específicas de observación y acción para el benchmark rmbench, y advierte que la normalización y el protocolo de ejecución no son intercambiables entre benchmarks. Esto implica que el modelo está acoplado a un pipeline de preprocesado concreto y que su uso fuera de ese protocolo requeriría reconstruir las transformaciones. La versión congelada `abs60000` corresponde a un export de inferencia, no a un checkpoint reanudable.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones, en el marco del pipeline VLA de OpenPI.
- Percepción visual integrada mediante el componente PaliGemma.
- Comprensión de instrucciones en lenguaje natural para guiar la política de acción.
- Inferencia autónoma sin necesidad del código de entrenamiento EVA ni de una descarga separada de la base Pi.
- Integración con el benchmark rmbench mediante transformaciones de observación y acción incluidas.
- Soporte de tool calling, agentes multi-paso, modo thinking, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación reproducible en el benchmark rmbench: el repositorio incluye normalización y protocolo de ejecución, por lo que sirve para reproducir resultados del paper en entornos controlados.
- Investigación en políticas VLA: permite estudiar cómo un backbone PaliGemma/OpenPI se comporta en tareas de manipulación sin reentrenar desde cero.
- Comparación de arquitecturas robóticas: al ser un export de inferencia congelado, facilita comparaciones justas contra otros modelos sobre el mismo protocolo de rmbench.
- Desarrollo de pipelines de percepción-acción: el modelo puede integrarse en un bucle de control donde las observaciones se transforman según la normalización incluida y se emiten acciones.
- Reproducción de experimentos del paper: los enlaces a código y proyecto permiten reconstruir el entorno de evaluación y contrastar cifras.
- Base para fine-tuning específico de tarea: aunque el export es de inferencia, los pesos safetensors pueden servir como punto de partida para adaptaciones, siempre respetando las licencias upstream.
- Docencia y divulgación: útil para ilustrar el funcionamiento de modelos VLA con un artefacto de tamaño manejable (6,7 GB) frente a alternativas mucho mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.353 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 13,4 GB solo para pesos; en fp16/bf16, unos 6,7 GB, más memoria para activaciones y buffers del codificador visual.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para inferencia cómoda en precisión nativa; GPUs con 24 GB (RTX 4090, A10G) podrían alojar los pesos en fp16 pero con margen limitado para activaciones.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en fp16 con batch pequeño; en GPUs de 12-16 GB requeriría cuantización, para la cual no se documentan formatos disponibles.
- Opciones de despliegue: el pipeline declarado es `robotics`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de acciones no encaja directamente en esos servidores de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AMAM-rmbench-vla | 3.353 M | no disponible | CC BY 4.0 + términos upstream (Gemma) | Hugging Face (este repo) |
| OpenPI (base Pi) | no disponible | no disponible | sujeta a licencia upstream | Referenciado por el autor |
| PaliGemma | no disponible en esta ficha | no disponible | términos Gemma | Público |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a procedencia y licencia.

## Limitaciones y advertencias

- Acoplamiento al benchmark: la normalización y el protocolo de ejecución son específicos de rmbench y no son intercambiables con otros benchmarks; usar el modelo fuera de ese pipeline puede producir acciones inválidas.
- Export de inferencia: no es un checkpoint reanudable ni incluye estado de optimizador, por lo que no sirve para continuar entrenamiento tal cual.
- Licencia compuesta: CC BY 4.0 cubre solo las contribuciones de AMAM; los componentes upstream (OpenPI, PaliGemma, Gemma) mantienen sus propios términos, que pueden restringir el uso comercial. Es obligatorio conservar los archivos de licencia incluidos.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe en las instrucciones.
- Sesgos y alucinación: no hay información publicada sobre sesgos, tasas de alucinación o robustez fuera de distribución.
- Contexto máximo no especificado: limita la planificación de conversaciones o instrucciones largas.
- Madurez: 51 descargas y 0 likes en el momento de la consulta; ecosistema pequeño y poca validación comunitaria independiente.
- Fecha de creación futura en los metadatos (2026): conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/you2who/AMAM-rmbench-vla
- Modelo VLM relacionado: https://huggingface.co/you2who/AMAM-rmbench-vlm
- Dataset de anotaciones: https://huggingface.co/datasets/you2who/AMAM-rmbench-annotations
- Código: https://github.com/utomm/AgentMem-Action-Model
- Proyecto: https://agent-mem-action-model.github.io/
- Paper: https://arxiv.org/abs/2609.11308
