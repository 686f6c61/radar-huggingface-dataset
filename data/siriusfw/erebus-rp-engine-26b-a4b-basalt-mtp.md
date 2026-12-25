# SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP

## Resumen

Erebus-RP-Engine-26B-A4B-Basalt-MTP es un modelo de generación de texto orientado a narrativa y rol (roleplay) publicado por SiriusFW el 18 de diciembre de 2026. Se construye como un merge en formato Basalt a partir de Naphula/Erebus-RP-Engine-26B-A4B (un modelo derivado de la familia Gemma 4 de 26B con arquitectura MoE A4B) al que se le incorpora la cabeza MTP (multi-token prediction) de google/gemma-4-26B-A4B-it-assistant.

El modelo está especializado en escritura creativa y de ficción en inglés: géneros como terror, romance, ciencia ficción, suspense, generación de tramas y sub-tramas, continuación de escenas y prosa vívida. La etiqueta "uncensored" indica que el ajuste elimina buena parte de los filtros de contenido estándar, algo relevante para escritura adulta o material sensible.

Es relevante porque demuestra una técnica de cuantización mixta orientada a despliegue local: núcleo denso en 8 bits y expertos MoE en 4 bits (NVFP4) o 8 bits (MXFP8), lo que permite, según el autor, ejecutar 64k de contexto en una GPU consumer de 16 GB (RTX 5060 Ti) a aproximadamente 60 tokens por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia de google/gemma-4-26B-A4B-it-assistant), con cabeza MTP de google/gemma-4-26B-A4B-it-assistant |
| Parametros totales | 26B (modelo base); tamaño del repo 45,9 GB |
| Parametros activos | A4B (aproximadamente 4B activos); cifra exacta no disponible |
| Longitud de contexto | 64k documentado en la prueba del autor |
| Tipos de cuantizacion | Núcleo denso en 8 bits; expertos en 4 bits (NVFP4) y 8 bits (MXFP8) |
| Idiomas soportados | Inglés (en); otros idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (librería `basalt`); GGUF no disponible |

## Arquitectura y entrenamiento

El modelo es un merge construido con mergekit / mergekit-exp a partir de dos componentes: el ajuste de rol Naphula/Erebus-RP-Engine-26B-A4B y la cabeza MTP de google/gemma-4-26B-A4B-it-assistant. La arquitectura de base es Gemma 4 en configuración MoE con aproximadamente 26B de parámetros totales y del orden de 4B activos por token (A4B). La cabeza MTP (multi-token prediction) permite predecir varios tokens por paso de decodificación, lo que se traduce en ganancias de velocidad de generación a costa de una gestión más compleja del estado de atención.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otros métodos de alineación. Las etiquetas del modelo mencionan mergekit, moe_della, karcher y unsloth, lo que sugiere un pipeline de merge experimental combinado con cuantización posterior con herramientas de Unsloth. La particularidad de despliegue más destacada es la cuantización mixta: capas densas en 8 bits y expertos MoE repartidos entre NVFP4 (4 bits) y MXFP8 (8 bits), formatos nativos de las GPU Blackwell y posteriores de NVIDIA.

## Capacidades

- Generación de texto narrativo y creativo en inglés: ficción, terror, romance, ciencia ficción, suspense y prosa vívida.
- Roleplay y roleplaying multi-turno con continuidad de personaje y escena.
- Generación de trama y subtramas (plot generation, sub-plot generation).
- Continuación de escenas (scene continue) y expansión de material existente.
- Escritura "uncensored": el modelo no aplica filtros estándar de contenido, por lo que puede producir lenguaje soez, violencia y contenido adulto.
- Contexto largo de hasta 64k tokens, útil para mantener consistencia en historias extensas.
- Predicción multi-token (MTP) para acelerar la inferencia.
- NO dispone, según la información disponible, de visión, audio, tool calling ni function calling documentados.

## Casos de uso

- Escritura de ficción interactiva y rol en línea: el modelo gestiona conversaciones multi-turno con personajes coherentes gracias a su ventana de 64k tokens y su ajuste específico en roleplay.
- Generación de novelas o relatos por capítulos: con 64k de contexto puede mantener el arco de personajes y la ambientación a lo largo de capítulos largos, y la etiqueta "scene continue" indica entrenamiento específico para continuar escenas.
- Creación de campañas de juegos de rol (TTRPG) de mesa: generación de tramas, subtramas, encuentros y descripciones de escenas para un director de juego que quiera improvisar contenido adaptado al estado de la partida.
- Escritura de género oscuro o para adultos: la naturaleza uncensored permite generar terror, suspense o romance explícito sin bloqueos, algo útil para autores de este tipo de ficción.
- Prototipado de experiencias conversacionales con personajes: uso en prototipos de chatbots o aplicaciones de entretenimiento con personalidad narrativa, con la advertencia de que el contenido no filtrado obliga a añadir moderación en capa de aplicación.
- Despliegue local en GPU consumer: la cuantización mixta (denso 8 bits, expertos NVFP4/MXFP8) permite ejecutar el modelo en una RTX 5060 Ti de 16 GB con 64k de contexto a ~60 tokens/s, ideal para autores o desarrolladores que quieren inferencia privada sin enviar datos a la nube.
- Generación de material de marketing narrativo o ficción corta para editoriales: publicación de borradores, sinopsis o tramas que luego un editor humano pule.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la cifra aportada por el autor: en una RTX 5060 Ti de 16 GB con cuantización MXFP8 y contexto de 64k se obtienen aproximadamente 60 tokens por segundo.

## Requisitos de hardware

- VRAM estimada: alrededor de 16 GB en el formato cuantizado mixto (núcleo denso 8 bits, expertos 4 bits NVFP4 u 8 bits MXFP8) con contexto de 64k, según la prueba del autor en RTX 5060 Ti de 16 GB. El repo completo sin cuantizar ocupa 45,9 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificado por el autor); cualquier GPU Blackwell o posterior para aprovechar NVFP4. GPUs de mayor VRAM (RTX 5090, H100, A100) pueden cargar el modelo con más margen de contexto o cuantizaciones de mayor precisión.
- GPU consumer: sí, cabe en una RTX 5060 Ti de 16 GB según el autor; con menos de 16 GB no hay datos documentados.
- Opciones de despliegue: librería `basalt` (la indicada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~60 tokens por segundo en RTX 5060 Ti 16 GB, MXFP8, 64k de contexto. Para otras configuraciones no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP | 26B (A4B) | 64k (documentado) | Apache 2.0 | Basalt cuantizado mixto |
| Naphula/Erebus-RP-Engine-26B-A4B (modelo origen) | 26B (A4B) | No disponible | No disponible | Depende del repositorio origen |
| google/gemma-4-26B-A4B-it-assistant | 26B (A4B) | No disponible | Términos de Gemma (no verificado en esta ficha) | Original de Google |

No hay datos de benchmarks ni de otros modelos de rol de tamaño comparable en la información disponible para una comparativa cuantitativa. La ventaja del modelo SiriusFW es su cuantización mixta y empaquetado en Basalt listo para ejecución local en 16 GB; la desventaja es la ausencia de benchmarks públicos y una licencia declarada (Apache 2.0) que conviene verificar frente a las condiciones de uso de Gemma 4 del modelo base.

## Limitaciones y advertencias

- Sesgos: al ser un ajuste de rol entrenado principalmente en inglés y sin datos de alineación documentados, es probable que reproduzca sesgos de género, raza y estereotipos propios de los corpus de ficción; no hay evaluación documentada.
- Alucinación: como todo modelo de lenguaje sin mecanismo de verificación, puede inventar hechos, nombres y coherencia interna en tramas largas; la ventana de 64k mitiga la pérdida de contexto pero no elimina la deriva narrativa.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia: la model card declara Apache 2.0, pero el modelo deriva de Gemma 4 de Google, cuyos términos de uso pueden imponer restricciones adicionales; conviene revisar ambos antes de uso comercial.
- Contenido: etiqueta "uncensored" y "swearing". En producción requiere moderación en capa de aplicación si el producto se expone a usuarios finales.
- Formato: solo se distribuye en Basalt; no hay GGUF ni soporte documentado en llama.cpp, Ollama o vLLM, lo que restringe las opciones de despliegue.
- Rendimiento: la única cifra de latencia/throughput disponible es una prueba anecdótica en una GPU concreta; no hay evaluación repetible publicada.
- Repositorio: 0 likes y 1379 descargas en el momento de la consulta; despliegue reciente (actualizado el 24 de diciembre de 2026), por lo que la comunidad aún no ha validado su comportamiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SiriusFW/Erebus-RP-Engine-26B-A4B-Basalt-MTP
- Modelo base de rol: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Cabeza MTP / modelo origen de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
