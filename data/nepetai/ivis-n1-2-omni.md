# nepetai/Ivis-N1.2-Omni

## Resumen

Ivis-N1.2-Omni (identificado en la model card como Ivis-N1.2-Nano) es un modelo multimodal de generación de texto desarrollado por la empresa nepetai, con un diseño híbrido que combina capas de atención Transformer con capas Mamba Selective SSM y bloques de mezcla de expertos (MoE) dispersos. Está orientado a tres idiomas nativos (árabe, inglés y japonés) además de código y razonamiento matemático, y declara soporte de visión mediante un codificador visual propio.

El modelo se presenta como una arquitectura eficiente de tipo "2B A1.3B": aproximadamente 2.010 millones de parámetros totales según la model card, con unos 1.305 millones activos por token gracias al enrutamiento Top-1 de sus capas MoE. El repositorio de Hugging Face declara 2.824.627.496 parámetros en los safetensors, una discrepancia con la cifra de la model card que conviene tener en cuenta al planificar el despliegue. Su ventana de contexto declarada es de 128.000 tokens y el vocabulario es reducido (13.752 tokens), lo que sugiere una tokenización específica para los idiomas cubiertos.

Es relevante ahora porque propone un enfoque poco habitual en modelos abiertos de pequeño tamaño: atención híbrida Transformer-Mamba, MoE con expertos de dimensión reducida y contexto largo, todo bajo licencia Apache-2.0. No obstante, la información publicada es escasa en cuanto a datos de entrenamiento, benchmarks y detalles de evaluación, por lo que su adopción en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer-Mamba-MoE (18 capas de atención GQA + 6 capas Mamba Selective SSM + 4 capas MoE) |
| Parametros totales | 2.010.071.296 según model card; 2.824.627.496 según safetensors del repo |
| Parametros activos | 1.305.370.880 (Top-1 routing, 8 expertos por capa MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible (solo safetensors publicados) |
| Idiomas soportados | Árabe, inglés, japonés (además de código y matemáticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con custom_code) |

Otros datos técnicos declarados: dimensión oculta 2048, dimensión intermedia FFN 5324, dimensión de expertos 4096, 32 cabezas de consulta con 8 cabezas de clave/valor (GQA), 24 capas totales, vocabulario de 13.752 tokens. Tamaño del repositorio: 140,1 GB.

## Arquitectura y entrenamiento

La arquitectura es híbrida y unificada. De las 24 capas, 18 son de atención Transformer con Grouped-Query Attention (32 cabezas de consulta, 8 de clave/valor) y 6 son capas Mamba Selective SSM intercaladas cada cuatro capas. Sobre esta columna vertebral se insertan 4 capas de mezcla de expertos con 8 expertos cada una y enrutamiento Top-1, es decir, cada token activa un único experto por capa MoE. Esta combinación busca reducir el coste de inferencia manteniendo capacidad, algo coherente con la relación entre parámetros totales y activos (aproximadamente un 65 % activo por token).

La model card indica que el modelo parte de una base propia (nepetai/Ivis-N1.2-nano-base) e incluye un codificador visual para el soporte multimodal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se detallan innovaciones adicionales como decodificación especulativa o variantes de atención lineal más allá del uso de Mamba.

## Capacidades

- Generación de texto y conversación multi-turno en árabe, inglés y japonés.
- Razonamiento matemático y resolución de problemas paso a paso (los ejemplos de la model card incluyen ecuaciones lineales).
- Generación de código, con ejemplos de funciones en Python.
- Comprensión visual: la model card declara un codificador de visión (VL) y el pipeline multimodal, aunque no se detallan tareas concretas evaluadas.
- Modo de razonamiento interno: las etiquetas think aparecen asociadas al tag "reasoning" del modelo.
- Capacidades de agente: el tag "agent" sugiere orientación a flujos multi-paso, aunque no se documenta soporte explícito de tool calling o function calling.
- Contexto largo de hasta 128.000 tokens para documentos extensos o historiales de conversación amplios.

## Casos de uso

- Atención al cliente en árabe: el modelo puede gestionar conversaciones multi-turno con historiales largos gracias a su ventana de 128.000 tokens y a su entrenamiento nativo en árabe, lo que reduce la degradación típica de modelos multilingües genéricos en este idioma.
- Asistencia documental con contexto largo: análisis y resumen de contratos, informes o expedientes extensos en árabe o inglés sin truncar el contenido, aprovechando la ventana de contexto y el bajo coste por token del enrutamiento Top-1.
- Generación de código en pipelines de desarrollo: producción de funciones y fragmentos en Python u otros lenguajes a partir de descripciones, integrable en asistentes de IDE o revisión automatizada, con la salvedad de validar la calidad del código generado.
- Tutoría matemática: resolución guiada de problemas paso a paso con explicaciones intermedias, útil en plataformas educativas en árabe donde escasean modelos abiertos con buen soporte nativo.
- Procesamiento de documentación técnica en japonés: traducción y extracción de información de manuales o fichas técnicas, cubriendo el tercer idioma nativo declarado.
- Prototipado de asistentes multimodales: experimentación con entrada de imagen y texto (descripción de capturas, extracción de datos de figuras) en entornos de investigación, dado el soporte VL declarado.
- Despliegue en infraestructura modesta: al tener unos 1.300 millones de parámetros activos por token, es candidato para servir en una sola GPU de gama alta o en configuraciones con cuantización una vez generados los pesos GGUF (no publicados actualmente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (bf16/fp16): en torno a 5,6 GB si se atiende a los 2.824 millones de parámetros de los safetensors, o unos 4 GB según la cifra de 2.010 millones de la model card; hay que sumar la memoria del codificador visual y la caché KV para contextos largos.
- Con contexto de 128.000 tokens, la caché KV crece de forma significativa; para secuencias muy largas se recomienda GPU con 24 GB o más (RTX 4090, L40S, A100 40 GB).
- En cuantización de 8 bits cabría en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080); en 4 bits, en GPUs de 8-12 GB, siempre que se generen pesos cuantizados (no publicados en el repo).
- Opciones de despliegue: al usar custom_code y no incluir GGUF, el camino natural es transformers con confianza en el código remoto, o bien vLLM/TGI si la arquitectura híbrida Mamba-MoE está soportada por dichos motores (no confirmado). llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles. El diseño Top-1 con 1,3B parámetros activos sugiere un coste por token inferior al de un modelo denso de 2B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ivis-N1.2-Omni | 2,0-2,8B totales / 1,3B activos | 128.000 | Árabe, inglés, japonés | Apache-2.0 | Híbrido Transformer-Mamba-MoE con VL |
| Qwen2.5-3B | 3,1B densos | 32.768 (128K en variantes) | Multilingüe amplio | Apache-2.0 | Denso, ampliamente soportado en motores de inferencia |
| Llama 3.2 3B | 3,2B densos | 128.000 | Multilingüe (8 idiomas oficiales) | Llama 3.2 Community | Sin árabe ni japonés como idiomas oficiales |
| Gemma 2 2B | 2,6B densos | 8.192 | Multilingüe | Gemma Terms | Contexto corto, sin visión en esta variante |

La comparación cuantitativa de rendimiento no es posible porque Ivis no publica benchmarks. Frente a los alternativos, su ventaja diferencial es el soporte nativo de árabe y japonés con contexto largo y licencia permisiva; su desventaja es la falta de ecosistema (sin GGUF, sin integración confirmada en vLLM) y de evaluación pública.

## Limitaciones y advertencias

- No hay benchmarks publicados ni evaluación independiente; el rendimiento real es desconocido.
- Discrepancia entre los parámetros declarados en la model card (2,01B) y los safetensors del repositorio (2,82B), lo que puede afectar a la estimación de memoria y al diseño del despliegue.
- El modelo usa custom_code, por lo que requiere ejecutar código remoto del autor (trust_remote_code) con el riesgo de seguridad asociado.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware consumer y en motores ligeros.
- El vocabulario de 13.752 tokens es muy reducido; puede penalizar la eficiencia en textos con caracteres poco frecuentes o en otros idiomas no cubiertos.
- Idiomas soportados limitados a árabe, inglés y japonés; no se garantiza un comportamiento correcto en castellano u otras lenguas.
- Riesgo de alucinación y de sesgos no evaluado: no hay información sobre datos de entrenamiento, filtrado ni ajuste por preferencias.
- El soporte de tool calling y de agentes no está documentado con detalle, solo aparece como tag.
- Aunque la licencia es Apache-2.0, conviene revisar los términos de la base (nepetai/Ivis-N1.2-nano-base) antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nepetai/Ivis-N1.2-Omni
- Modelo base: https://huggingface.co/nepetai/Ivis-N1.2-nano-base
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
