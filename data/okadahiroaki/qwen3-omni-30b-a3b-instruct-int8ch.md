# okadahiroaki/Qwen3-Omni-30B-A3B-Instruct-int8ch

## Resumen

Qwen3-Omni-30B-A3B-Instruct-int8ch es una cuantizacion INT8 del modelo multimodal Qwen3-Omni-30B-A3B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba y publicado en este repositorio por el usuario okadahiroaki. Se trata de un transformer MoE (Mixture of Experts) de tipo omni: procesa y genera texto, imagen, audio y video dentro de una misma arquitectura, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B).

La relevancia de esta ficha radica en que aplica cuantizacion INT8 en formato compressed-tensors (W8A8) exclusivamente a los expertos MoE enrutados, manteniendo el resto de pesos en su precision original. Esto reduce el tamano del checkpoint a 34,5 GB frente a los aproximadamente 60 GB del modelo base en BF16, facilitando el despliegue en GPUs de 48 GB o configuraciones multi-GPU mas economicas sin alterar las capas de atencion ni las proyecciones multimodales.

El modelo esta pensado para cargas de trabajo que combinan razonamiento, generacion de codigo, comprension de imagen/audio/video y uso de herramientas, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen3_omni_moe) |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 W8A8 (compressed-tensors); pesos INT8 per-channel simetrico min-max, activaciones INT8 per-token dinamico simetrico, solo en expertos MoE enrutados |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-Omni-30B-A3B-Instruct, un transformer con capas MoE en las que cada token activa un subconjunto reducido de expertos (~3B de 30B parametros). La variante "Omni" integra codificadores y proyecciones para modalidades adicionales (imagen, audio y video) junto con el decodificador de texto, lo que permite entrada y salida multimodal en un unico modelo. La model card de esta cuantizacion no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esa informacion corresponderia a la model card del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct.

La innovacion tecnica de este repositorio concreto es la estrategia de cuantizacion: solo se cuantizan los expertos MoE enrutados a INT8 (pesos per-channel simetricos con min-max y activaciones per-token dinamicas simetricas), dejando intactos el resto de pesos (atencion, embeddings, proyecciones multimodales, router, capas densas). Este enfoque reduce el checkpoint a 34,5 GB y aprovecha que los expertos concentran la mayor parte de los parametros, minimizando el impacto en precision sobre las capas mas sensibles del modelo.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Generacion y comprension de codigo.
- Razonamiento matematico.
- Comprension de imagen (vision).
- Comprension de audio y video (modelo omni).
- Soporte de tool calling / function calling (heredado del modelo Instruct).
- Uso en flujos de agentes y razonamiento multi-paso.
- Modo instruct con seguimiento de instrucciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Etiquetas think: la model card no las menciona en esta cuantizacion; consultar la del modelo base.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla, notas de voz o video corto junto con texto para resolver incidencias, aprovechando su naturaleza omni y el ahorro de VRAM de la cuantizacion INT8.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre tablas, graficos y formularios escaneados combinando vision y generacion de texto en una sola pasada.
- Asistentes de codigo en produccion: integracion en pipelines de CI/CD mediante tool calling para revisar diffs, generar tests o explicar errores de compilacion.
- Transcripcion y analisis de reuniones: procesamiento de audio con resumen, extraccion de acciones y preguntas de seguimiento dentro del mismo modelo.
- Moderacion de contenido audiovisual: clasificacion de clips y transcripciones con razonamiento textual sobre politicas, reduciendo la necesidad de varios modelos especializados.
- Agentes autonomos con herramientas: orquestacion de llamadas a APIs y busqueda web con razonamiento multi-paso, apoyandose en el modo Instruct.
- Analisis de video para vigilancia o accesibilidad: descripcion de escenas y generacion de subtitulos descriptivos en entornos con GPU de 48 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 34,5 GB en disco; en carga completa en GPU se necesita al menos ~36-40 GB de VRAM para pesos, mas overhead de activaciones y cache KV (no disponible en la informacion proporcionada).
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB o A6000 48GB para carga completa en una sola GPU; en consumer, no cabe en una RTX 4090 (24 GB) sin descarga a CPU o cuantizacion adicional.
- Configuraciones multi-GPU: posible reparto por tensor parallelism en 2x RTX 4090 (48 GB agregados) o 2x A6000.
- Opciones de despliegue: vLLM y TGI para servir en produccion (verificar soporte de compressed-tensors y del tipo qwen3_omni_moe); llama.cpp/Ollama no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Omni-30B-A3B-Instruct-int8ch (este) | 30B totales / ~3B activos, INT8 en expertos | no disponible | Texto, imagen, audio, video | Apache 2.0 | Hugging Face (repo de terceros) |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (base) | 30B totales / ~3B activos, BF16 | no disponible | Texto, imagen, audio, video | Apache 2.0 | Hugging Face (oficial) |
| Qwen2.5-Omni-7B | 7B | no disponible | Texto, imagen, audio, video | Apache 2.0 | Hugging Face (oficial) |

La comparativa con modelos de la misma categoria (omni multimodales con licencia permisiva) se limita a las variantes de la propia familia Qwen, ya que la informacion proporcionada no incluye referencias a alternativas equivalentes de otros laboratorios.

## Limitaciones y advertencias

- La cuantizacion INT8 solo afecta a los expertos MoE enrutados; el resto de pesos permanece en BF16, por lo que el ahorro de memoria es parcial y no equivale a un modelo completamente INT8.
- Al ser una cuantizacion de terceros (okadahiroaki), no existe validacion oficial de calidad ni benchmarks publicados que confirmen la degradacion respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas multimodales cuando las entradas son ambiguas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Idiomas soportados: no disponibles; conviene verificar la model card oficial antes de asumir cobertura multilingue.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base y a las licencias de los componentes multimodales que este integre.
- El repo tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de uso en produccion ni de soporte activo.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM exacta a partir del nombre.
- El pipeline no esta declarado en Hugging Face; es necesario configurar manualmente el procesador multimodal y el cargador de compressed-tensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/okadahiroaki/Qwen3-Omni-30B-A3B-Instruct-int8ch
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
