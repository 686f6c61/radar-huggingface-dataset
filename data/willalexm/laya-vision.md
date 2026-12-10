# willalexm/laya-vision

## Resumen

Laya Vision es un adaptador de decisión visual no autorregresivo desarrollado por el usuario willalexm (willalexm/laya-vision) sobre el backbone ModernVBERT/modernvbert. No es un modelo generativo: recibe una imagen y una pregunta tipada definida en tiempo de ejecución (choice, noul para sí/no, o score para escala ordenada) con entre 2 y 32 opciones en inglés, y devuelve una distribución de probabilidad calibrada sobre esas opciones en un único paso hacia delante.

El modelo se compone de un backbone congelado más un adaptador entrenable de unos 122 MB en safetensors que incluye LoRA de rango 8 sobre las proyecciones de atención de texto, un conector visión-texto ajustado, las últimas cuatro capas del encoder de texto y una cabeza de puntuación compartida sobre el token `<mask>`. La innovación principal es la ausencia de generación de texto libre: al no haber secuencia que decodificar, no existe deriva de formato ni necesidad de parsear la salida.

Es relevante por su enfoque "system-one": decisiones visuales rápidas (unos 59 ms de latencia mediana por imagen en una RTX 2060 Super), calibradas por temperatura por primitiva y con invariancia a la permutación de opciones en preguntas choice. Se entrenó íntegramente en una única GPU consumer de 8 GB (RTX 2060 Super), lo que lo convierte en un ejemplo de adaptación visual de bajo coste sobre un backbone compacto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer encoder ModernVBERT (LoRA + conector visión-texto + cabeza MLP de puntuación) |
| Parámetros totales | no disponible (adaptador de 122 MB en safetensors) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (resolución de imagen longest_edge=384) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (prompts de entrenamiento solo en inglés) |
| Licencia | apache-2.0 (backbone base bajo MIT) |
| Formato de pesos | safetensors (decision.safetensors) |

## Arquitectura y entrenamiento

El diseño parte de ModernVBERT/modernbert (rev 1d1bece9df23cb109642f3ee5d1ceb331a3d1ee5) como backbone congelado. Sobre él se entrena un adaptador que combina LoRA de rango 8 (alpha=16) aplicado a todas las proyecciones de atención de texto (Wqkv, Wo), un conector visión-texto ajustado, el fine-tuning de las últimas cuatro capas del encoder de texto y una cabeza de puntuación compartida con estructura LayerNorm → Linear(H, 256) → GELU → Linear(256, 1). Cada opción se prefija con el token `<mask>` dentro de un prompt estructurado (State, Question, Options); el backbone se ejecuta una sola vez sobre la imagen y el prompt, y la cabeza puntúa el estado oculto en cada posición `<mask>` para producir los logits de opción, normalizados con temperatura calibrada por primitiva (choice: 1.29, noul: 1.17, score: 0.99).

El entrenamiento se realizó en una campaña multisource sobre 100.000 decisiones, continuando desde un checkpoint local iteration-v4-final (54.989 fotos / 109.462 decisiones), usando cinco fuentes de decisión visual: VQAv2, VSR, VizWiz, GQA y TallyQA. Se aplicó deduplicación exacta por SHA-256 y perceptual por dHash con radio 4 en todas las fronteras de train, selección, calibración y test. Para preguntas choice no ordenadas, las opciones se ordenan canónicamente antes de la codificación y se des-permutan en la salida, eliminando el sesgo de orden de opción. No se menciona uso de RLHF ni DPO; el ajuste es supervisado con calibración posterior.

## Capacidades

- Decisión visual tipada en un solo paso: responde preguntas choice (selección entre opciones), noul (sí/no) y score (escala ordenada) devolviendo una distribución de probabilidad calibrada.
- Salida estructurada sin generación de texto: no hay texto libre que parsear ni deriva de formato.
- Calibración por temperatura por primitiva, con NLL calibrado reportado en los tests bloqueados.
- Invariancia a la permutación de opciones en preguntas choice no ordenadas.
- Razonamiento espacial básico (VSR), composición de escenas (GQA), fotos de usuario reales (VizWiz) y conteo (TallyQA, con rendimiento débil).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo de decisión de un solo paso).
- Capacidades multilingües: no, entrenado solo con prompts en inglés.
- Capacidades especiales: ninguna adicional (sin visión generativa, sin audio, sin modo thinking).

## Casos de uso

- Moderación de contenido visual con categorías definidas en runtime: el modelo puede recibir una imagen y una pregunta choice con opciones como "apto", "violento", "adulto" y devolver una distribución calibrada, lo que permite fijar umbrales de decisión sin parsear texto generado.
- Triaje de fotos enviadas por usuarios en soporte técnico: con preguntas noul ("¿se ve el producto dañado?") el modelo responde sí/no calibrado en un solo paso, adecuado para encaminar tickets automáticamente.
- Clasificación de imágenes en pipelines de datos: al aceptar 2-32 opciones en inglés definidas en tiempo de ejecución, se puede reutilizar el mismo adaptador para etiquetar lotes de imágenes con taxonomías cambiantes sin reentrenar.
- Verificación de relaciones espaciales en control de calidad visual: preguntas choice sobre posición relativa de objetos (por ejemplo, "¿el componente está a la izquierda del soporte?") aprovechan el rendimiento en VSR (58,19% en test image-disjoint).
- Encuestas y anotación asistida sobre fotografías de usuario: la primitiva score permite recoger valoraciones ordenadas calibradas (por ejemplo, calidad de imagen en una escala) con una sola pasada y sin sesgo de orden.
- Despliegue de bajo coste en hardware consumer: con ~59 ms de latencia mediana en una RTX 2060 Super y un adaptador de 122 MB, es viable en entornos con GPU de 8 GB para decisiones visuales en tiempo casi real.
- Filtrado previo en pipelines de VQA generativa: usar Laya Vision como primera etapa de decisión tipada para descartar o encaminar imágenes antes de invocar un modelo generativo mayor, reduciendo coste por consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre tests bloqueados image-disjoint, comparando el checkpoint seleccionado multisource-v1-mixed frente al baseline iteration-v4-final:

| Test bloqueado | Decisiones | Acc baseline | Acc seleccionada | NLL bruto baseline | NLL bruto seleccionado | NLL calibrado seleccionado |
|---|---:|---:|---:|---:|---:|---:|
| VSR (relaciones espaciales) | 885 | 51,30% | 58,19% | 0,7802 | 0,6751 | 0,6749 |
| VizWiz (fotos de usuario) | 1.603 | 77,04% | 78,35% | 0,5494 | 0,5062 | 0,5020 |
| GQA (composicional) | 1.278 | 54,85% | 55,09% | 0,9416 | 0,9172 | 0,8912 |
| TallyQA (conteo) | 995 | 19,70% | 20,60% | 2,3426 | 2,3086 | 2,3145 |

Progresión local previa del baseline iteration-v4-final sobre su test bloqueado de 1.000 fotos: precisión de 62,89% a 66,34% y NLL macro bruto de 1,0128 a 0,9516, con latencia mediana de 58,6 ms por foto en una RTX 2060 Super. El autor advierte que estas cifras son precisiones de respuesta mayoritaria tipada, no puntuaciones oficiales de leaderboards VQA de extremo abierto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 122 MB y el backbone ModernVBERT es compacto, por lo que el conjunto encaja con holgura en GPUs de 8 GB según el propio entrenamiento del autor.
- GPU recomendadas: RTX 2060 Super (8 GB) es la referencia de entrenamiento e inferencia reportada; GPUs superiores (RTX 3090, RTX 4090, A100, H100) deberían funcionar sin problema.
- Cabe en GPU consumer: sí, al menos en RTX 2060 Super de 8 GB, con latencia mediana de ~59 ms por imagen única.
- Opciones de despliegue: transformers con torch, safetensors, huggingface_hub y pillow; el repositorio incluye laya_vision.py para cargar el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~59 ms de latencia mediana por foto única en RTX 2060 Super; throughput por lotes no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Laya Vision (willalexm) | Adaptador de decisión visual no autorregresivo | Adaptador 122 MB sobre ModernVBERT | Imagen longest_edge=384 | Salida calibrada tipada, sin generación | apache-2.0 | Hugging Face |
| Modelos VQA generativos (p. ej. familia LLaVA) | VLM generativo | Miles de millones | Contexto largo, resolución variable | Generación de texto libre | variables | Hugging Face |
| Jev (TypeSafe) | Modelo system-one de decisión | no disponible | no disponible | Decisiones tipadas calibradas | no disponible | Blog de TypeSafe |
| Laya (NandhaKishorM) | Diseño de marcadores de opción | no disponible | no disponible | Inspiración del diseño de opciones | no disponible | GitHub |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; los modelos citados se incluyen por afinidad de enfoque (decisión tipada frente a generación libre), no por paridad de parámetros o benchmarks.

## Limitaciones y advertencias

- Conteo débil: TallyQA queda en 20,60% de precisión; el encoder de visión permanece congelado a 384 px, lo que limita el conteo fino y la lectura de texto pequeño.
- Solo inglés: los prompts de entrenamiento son únicamente en inglés; no hay soporte multilingüe documentado.
- Las métricas son precisiones de respuesta mayoritaria tipada, no puntuaciones oficiales de leaderboards VQA de extremo abierto; no deben compararse directamente con resultados generativos.
- Solapamiento de preentrenamiento desconocido entre ModernVBERT y benchmarks públicos COCO/VG, aunque el autor aplicó deduplicación exacta y perceptual en todas las particiones de fine-tuning.
- Riesgo de alucinación: al ser un modelo de decisión calibrada, el riesgo se manifiesta como confianza mal calibrada en opciones incorrectas, especialmente en dominios alejados de los datos de entrenamiento (VQAv2, VSR, VizWiz, GQA, TallyQA).
- Sesgos conocidos: no documentados explícitamente; al entrenar sobre fotos de usuario y datasets públicos, puede heredar sesgos de esas fuentes.
- Restricciones de licencia: adaptador bajo apache-2.0 y backbone bajo MIT, lo que en principio permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento para despliegues en producción.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas que requieran generación de texto o diálogo abierto.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: madurez y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/willalexm/laya-vision
- Modelo base: https://huggingface.co/ModernVBERT/modernvbert
- Repositorio de inspiración Laya: https://github.com/NandhaKishorM/laya
- Blog de TypeSafe sobre Jev y modelos system-one: https://typesafe.ai/blog/introducing-system-one-models-and-jev
