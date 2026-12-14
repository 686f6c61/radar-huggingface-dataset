# totakestuff/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje multimodal nativo y orientado a tareas agénticas, publicado con pesos abiertos por Moonshot AI. Se presenta como el primer miembro de la serie K3.1 y como un modelo de clase 3T (aproximadamente 3 billones de parámetros), post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios. La ficha de Hugging Face analizada corresponde a una copia alojada por el usuario `totakestuff`, no al repositorio oficial de Moonshot AI.

La arquitectura es un transformer de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados por token, 93 capas y una ventana de contexto de 1 millón de tokens. Combina dos mecanismos de atención: 69 capas KDA (atención lineal) y 24 capas Gated DSA (atención dispersa con índice), lo que busca hacer viable el procesamiento de contextos muy largos sin un coste cuadrático completo.

Su relevancia actual reside en la combinación de tres factores poco frecuentes en modelos abiertos: escala de clase 3T con activación relativamente baja (104B), multimodalidad nativa (entrada de imagen y texto) y un enfoque explícito hacia flujos agénticos, generación de código, creación 3D e investigación financiera. El repositorio pesa 1,56 TB, lo que condiciona por completo su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, con 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8 T (2,8 billones) |
| Parametros activos | 104 B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | Pesos en 8 bits (tag `8-bit`, `compressed-tensors`); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (licencia propia, `license: other`) |
| Formato de pesos | safetensors (con `compressed-tensors` y `custom_code`) |

Otros datos técnicos declarados en la model card: 93 capas totales (1 densa), dimensión de atención 7168, 96 cabezas de atención, dimensión de cabeza de índice DSA 128, 32 cabezas de índice DSA, top-K DSA de 2048, dimensión latente MoE 3584, dimensión oculta por experto 3072, 896 expertos con 16 seleccionados por token y 2 expertos compartidos, y vocabulario de 160K tokens.

## Arquitectura y entrenamiento

El modelo es un transformer MoE con enrutamiento disperso: 896 expertos, de los que se activan 16 por token más 2 expertos compartidos, sobre una dimensión latente de 3584 y una dimensión oculta por experto de 3072. La composición de atención es híbrida: 69 capas usan KDA (atención lineal, presumiblemente una variante de atención con estado recurrente o kernelizado) y 24 capas usan Gated DSA, una atención dispersa con índice que selecciona un top-K de 2048 posiciones mediante 32 cabezas de índice de dimensión 128. Esta mezcla es la que permite sostener un contexto de 1 millón de tokens con un coste de atención subcuadrático en la mayoría de capas.

El post-entrenamiento se describe como aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream, partiendo de Kimi K3. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o RL con verificación. Tampoco se especifican innovaciones de decodificación como decodificación especulativa. La información disponible sobre el proceso de entrenamiento es, por tanto, limitada a la descripción cualitativa del post-entrenamiento.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 1 millón de tokens.
- Entrada multimodal nativa de imagen y texto (pipeline `image-text-to-text`).
- Generación de código, con mejoras declaradas en tareas de programación respecto a Kimi K3.
- Creación 3D: la model card cita mejoras sustanciales en este dominio.
- Investigación financiera y precisión factual como áreas de mejora declaradas.
- Capacidades agénticas: razonamiento multi-paso y ejecución de tareas encadenadas.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere soporte para despliegue vía API compatible con OpenAI.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Análisis de repositorios completos: con 1 millón de tokens de contexto, el modelo puede ingerir un monorepo de tamaño medio y responder preguntas de arquitectura, dependencias o deuda técnica sin trocear el código en fragmentos que pierdan coherencia global.
- Agentes de automatización de oficina: al ser multimodal y agéntico, puede interpretar capturas de pantalla o documentos escaneados y encadenar acciones sobre herramientas externas, útil en flujos RPA donde la entrada no es texto limpio.
- Investigación financiera asistida: la model card declara mejoras en este dominio; un analista podría cargar informes anuales, transcripciones de resultados y series de datos en una sola ventana y pedir comparativas entre ejercicios.
- Generación de código en producción: adecuado para pipelines de CI/CD que requieran revisión de parches, generación de tests o migraciones de API, siempre que se despliegue en infraestructura con suficiente VRAM y se valide la salida.
- Creación 3D y prototipado: dado el énfasis declarado en creación 3D, puede emplearse para generar descripciones estructuradas de escenas, scripts de modelado procedural o especificaciones de assets a partir de bocetos.
- Procesamiento de documentación técnica extensa: manuales de miles de páginas, normativa o contratos pueden caber en una sola ventana, lo que simplifica la extracción de cláusulas y la respuesta con citas.
- Asistentes conversacionales de dominio: con contexto largo y multimodalidad, puede mantener conversaciones con historial extenso y referencias a imágenes adjuntas por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente afirma mejoras cualitativas en coding, creación 3D, investigación financiera y precisión factual respecto a Kimi K3, sin cifras.

## Requisitos de hardware

- El repositorio ocupa 1,56 TB en pesos de 8 bits, por lo que la inferencia requiere un clúster multi-GPU con al menos varios nodos; no es desplegable en una sola GPU.
- VRAM estimada: no disponible con precisión, pero el tamaño del repo (1,56 TB) implica que se necesita un sistema con capacidad de almacenamiento y memoria agregada del orden de terabytes para cargar los pesos completos.
- GPU recomendadas: no disponible en la información proporcionada; por escala, se requerirían aceleradores de centro de datos (H100/H200, A100 80GB en agregados) en configuración multi-nodo.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) ni en estaciones de trabajo con 4 u 8 GPUs de 80 GB.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code` y `compressed-tensors`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro (esta ficha) | 2,8 T / 104 B | 1 M | Si (imagen-texto) | `kimi-k3.1-pro` (propia) | Pesos abiertos en HF (copia de terceros) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento o licencia con modelos alternativos concretos.

## Limitaciones y advertencias

- El repositorio analizado pertenece al usuario `totakestuff`, no a Moonshot AI; conviene verificar la integridad de los pesos frente al repositorio oficial antes de cualquier uso en producción.
- La licencia es propia (`kimi-k3.1-pro`, marcada como `other`); no se detallan en la información disponible las restricciones de uso comercial, por lo que es imprescindible revisar el texto completo de la licencia.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de error factual.
- El tamaño de 1,56 TB y la escala de 2,8 T de parámetros hacen inviable el despliegue fuera de infraestructura de centro de datos, lo que limita su uso a organizaciones con recursos considerables.
- La ventana de 1 millón de tokens no garantiza el mismo rendimiento en todo el rango; no se han publicado evaluaciones de degradación por posición (needle-in-a-haystack u otras).
- No se confirma soporte de tool calling ni de modo thinking, pese al enfoque agéntico declarado.
- Al ser una versión 8 bits, puede existir una pérdida de calidad frente a los pesos originales en precisión completa; no se documenta la magnitud de esa pérdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/totakestuff/Kimi-K3.1-Pro
- Organización oficial en Hugging Face: https://huggingface.co/moonshotai
- Repositorio oficial de referencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
