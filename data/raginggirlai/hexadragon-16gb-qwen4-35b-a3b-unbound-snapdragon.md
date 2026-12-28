# RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon

## Resumen

HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon es una cuantización GGUF del modelo Qwen4-35B-A3B-Unbound (release v2.0) de nokeep, preparada por RagingGirlAI para ejecutar un modelo MoE de gran tamaño en equipos con 16 GB de memoria, con foco en portátiles Qualcomm Snapdragon X con Linux ARM64. El modelo base es un Qwen4-35B-A3B en formato MoE, sin censura ni salvaguardas, multimodal (image-text-to-text) y multilingüe (inglés, chino y otros idiomas).

La ficha técnica del repositorio indica 55.518.065.792 parámetros totales en los metadatos del Hub, aunque el nombre del modelo y el diseño MoE apuntan a un modelo de 35B con aproximadamente 3B parámetros activos por token (dato no confirmado explícitamente en la model card). El repositorio ocupa 24,0 GB y se divide en dos ficheros GGUF: el modelo principal (11,6 GB) y una tabla n-gram (11,5 GB) que, según el autor, debe permanecer en SSD y no cargarse en RAM. Se acompaña de un proyector de visión Q8_0 (0,6 GB) y un modelo draft (0,2 GB) para decodificación especulativa.

Su relevancia radica en dos aspectos: por un lado, demuestra una técnica de cuantización agresiva (IQ2_S, receta procedente de un proceso de mejora recursiva denominado RSI) que permite cargar modelos de decenas de miles de millones de parámetros en 16 GB; por otro, incluye un motor propio (HexaDragon-16GB) que usa CPU y NPU de Snapdragon X de forma conjunta, con despliegue estándar también posible mediante llama.cpp b13489 o superior.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) sobre transformer; multimodal image-text-to-text |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | aproximadamente 3B según la nomenclatura "A3B" (no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens en el ejemplo de lanzamiento (`-c 32768`); máximo no especificado |
| Tipos de cuantizacion | IQ2_S (modelo principal), Q8_0 (proyector de visión); modelo draft a 2,0 bits en formato propietario `.hd16` |
| Idiomas soportados | inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior); proyector de visión GGUF; draft en formato `.hd16` para el motor propio |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B en su variante Unbound, una arquitectura MoE (Mixture of Experts) de la familia Qwen4 con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del repositorio. Es multimodal (entrada de imagen y texto) y multilingüe. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicó RLHF, DPO u otras técnicas de alineamiento; tampoco confirma mecanismos como atención lineal o decodificación especulativa nativa en el modelo base. Sí indica que la variante "Unbound" es una versión sin censura ni salvaguardas.

La cuantización es el principal aporte técnico del repositorio. Se emplea una receta denominada "RSI" (recursive self-improvement), en la que un agente automatizado construye una versión, la evalúa, aprende y genera la siguiente iteración. La receta aplicada corresponde al build `RSI16-486`, heredada del modelo hermano Chiseled, ya que el autor considera que Unbound es técnicamente el mismo modelo. El resultado se reparte en dos ficheros GGUF: el modelo principal a IQ2_S (11,6 GB) y una tabla n-gram de 11,5 GB que el motor consulta desde el SSD mediante `--lazy-mode on` para no consumir RAM. El repositorio incluye además un motor propio escrito en Rust, HexaDragon-16GB (versiones `engine-omarchy-v1` y `engine-omarchy-v2`), que combina CPU y NPU de Snapdragon X bajo Linux (probado en Omarchy) y utiliza un modelo draft de 2,0 bits con decodificación especulativa. La versión para Windows (`engine-windows`) está vacía y el autor solicita colaboradores para portarla.

## Capacidades

- Generación multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text) mediante el proyector de visión Q8_0 incluido.
- Razonamiento y generación de texto en inglés y chino, con cobertura multilingüe adicional.
- Modo conversacional (`conversational` en metadatos), orientado a diálogos multi-turno.
- Diseño MoE con unos 3B parámetros activos, lo que reduce el coste computacional por token frente a modelos densos del mismo tamaño.
- Compatibilidad con llama.cpp estándar (b13489 o superior) mediante GGUF, lo que permite usar las utilidades habituales del ecosistema (llama.cpp, herramientas compatibles con GGUF).
- Decodificación especulativa mediante draft model de 0,2 GB para acelerar la generación en el motor propio.
- Ejecución parcial con carga perezosa de la tabla n-gram desde SSD para ajustarse a 16 GB de memoria.
- Variante "uncensored" sin salvaguardas ni filtros de contenido integrados.
- Soporte de agentes y function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles Snapdragon X con 16 GB: el paquete GGUF y el motor HexaDragon permiten cargar un modelo MoE de ~35B parámetros activando ~3B por token, algo inviable con cuantizaciones estándar de mayor precisión en ese rango de memoria.
- Asistente conversacional offline: el modo conversacional y el contexto configurable de 32.768 tokens permiten mantener sesiones largas sin conexión, útil en entornos con restricciones de red o privacidad.
- Análisis de imágenes en el dispositivo: el proyector de visión Q8_0 permite enviar capturas, diagramas o fotos junto a una pregunta, con resultados generados localmente sin salida de datos.
- Desarrollo de aplicaciones multilingües en inglés y chino: el soporte documentado de ambos idiomas y la etiqueta multilingual lo hacen adecuado para aplicaciones que mezclan peticiones en inglés y chino en un mismo flujo.
- Experimentación con cuantización extrema y RSI: investigadores interesados en técnicas de compresión agresiva pueden reproducir y evaluar la receta IQ2_S sobre un MoE de 35B y comparar contra cuantizaciones convencionales.
- Prototipado de agentes sin restricciones de contenido: al ser una variante uncensored, se puede usar en investigación sobre comportamiento de modelos sin filtros, siempre con las debidas precauciones y en entornos aislados.
- Evaluación de decodificación especulativa en hardware ARM: el par modelo principal + draft `.hd16` permite medir aceleración de generación en el motor propio sobre NPU + CPU de Snapdragon X.
- Servicio local con llama-server: el ejemplo de la model card lanza llama-server con proyector de visión y contexto de 32K, suficiente para exponer el modelo como API local en una red interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria mínima del sistema: 16 GB de RAM, según el nombre del repositorio y la propia model card; 3,1 GB fijos medidos bajo Linux.
- Carga de ficheros: el modelo principal (11,6 GB) se coloca en RAM en la medida en que haya espacio; la tabla n-gram (11,5 GB) permanece en SSD con `--lazy-mode on`, no en RAM.
- Con 32 GB de memoria, el autor recomienda `HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon` en lugar de este paquete.
- Hardware objetivo principal: ordenadores Snapdragon X con 16 GB, Linux (probado en Omarchy), usando CPU y NPU conjuntamente mediante el motor propio HexaDragon.
- GPUs recomendadas (A100, H100, RTX 4090, etc.): no especificadas en la información disponible; el foco del repositorio es ARM64 y Snapdragon, no CUDA.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el autor indica que son GGUF ordinarios para llama.cpp, que también puede ejecutarse en otros dispositivos no Snapdragon.
- Opciones de despliegue:
  - llama.cpp b13489 o superior con `llama-server` (ejemplo incluido en la model card).
  - Motor propio HexaDragon-16GB v2 (`engine-omarchy-v2`) para Linux Snapdragon; v1 (`engine-omarchy-v1`) usa formato propietario y no lee el GGUF.
  - Port para Windows (`engine-windows`) no disponible; el autor busca colaboradores.
- Latencia y throughput: no disponible cifra concreta. La model card menciona que la decodificación especulativa con el draft model "hace la escritura más rápida", pero sin números; la lectura desde SSD es descrita como más lenta que la memoria RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Renderizado / formato | Licencia | Foco |
|---|---|---|---|---|---|
| HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon (este) | 55.518.065.792 totales (Hub), ~3B activos por nomenclatura | 32.768 tokens en ejemplo | GGUF IQ2_S + proyector visión Q8_0 + draft `.hd16` | Apache 2.0 | 16 GB, Snapdragon X / ARM64 Linux |
| Qwen4-35B-A3B-Unbound (modelo base, nokeep) | no disponible en la información | no disponible | safetensors y otros según distribución original | Apache 2.0 (hereda la del repositorio) | modelo base sin cuantizar; mismo modelo, sin recorte de memoria |
| HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon (hermano del autor) | no disponible | no disponible | GGUF (paquete para 32 GB) | Apache 2.0 | misma familia, orientado a equipos con 32 GB de memoria |
| HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon (hermano del autor) | no disponible | no disponible | GGUF con receta RSI16 propia | Apache 2.0 | fuente de la receta RSI16-486; sujeto a mediciones completas |

No se dispone de otros modelos de referencia de la misma categoría (MoE ~35B cuantizados para 16 GB en ARM) en la información proporcionada, por lo que la comparativa se limita a los modelos directamente relacionados en el propio repositorio.

## Limitaciones y advertencias

- El modelo base es "uncensored": no incluye salvaguardas y, según la model card, sus respuestas pueden ser incorrectas, ofensivas o dañinas. No es apto para producción orientada al público sin filtros adicionales.
- La cuantización IQ2_S es extremadamente agresiva: aunque no se publican benchmarks en este repositorio, el autor advierte de que las mediciones completas se hicieron sobre el modelo Chiseled y que Unbound solo fue "comprobado brevemente". La degradación de calidad respecto al modelo base no está cuantificada.
- La tabla n-gram de 11,5 GB debe permanecer en SSD; cargarla en RAM rompería el presupuesto de 16 GB. La lectura desde SSD introduce latencia mayor que RAM.
- No hay port a Windows del motor propio: en Snapdragon con Windows no se puede usar `engine-windows` (directorio vacío). En Linux fuera de ARM64 o en otras plataformas sólo queda llama.cpp si el hardware lo permite.
- El modelo draft `.hd16` es específico del motor HexaDragon; en llama.cpp no se aprovecha directamente.
- Riesgo de alucinación y sesgos: no hay documentación sobre evaluación de seguridad, sesgos o alucinaciones; el pipeline es generativo y sin alineamiento, por lo que los riesgos habituales de modelos abiertos sin RLHF aplican con más fuerza.
- Idiomas: la ficha declara inglés, chino y "multilingual" sin especificar el resto; no hay evaluación de calidad por idioma, especialmente en castellano.
- Licencia Apache 2.0, permisiva para uso comercial; no obstante, la variante "uncensored" traslada toda la responsabilidad de contenido al operador.
- La `inference: false` en los metadatos del Hub indica que el modelo no está habilitado para inferencia gestionada por Hugging Face; requiere despliegue propio.
- La información del tamaño de parámetros en Hub (55,5B) y el nombre del modelo (35B-A3B) no coinciden; conviene verificar el dato real antes de dimensionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sitio del autor del modelo base: https://nokeep.ai
- Modelo hermano para 32 GB: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo hermano Chiseled (origen de la receta RSI16): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/LICENSE
- Créditos: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/NOTICE
- Motor HexaDragon v2 para Omarchy/Linux: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-omarchy-v2
- Guía del motor v2: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/engine-omarchy-v2/README.md
- Motor v1 (formato propietario): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-omarchy-v1
- Guía del motor v1: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/engine-omarchy-v1/README.md
- Motor para Windows (vacío, se buscan colaboradores): https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-windows
- Foro de comunidad del repo: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon/discussions
- Omarchy (distribución Linux citada por el autor): https://omarchy.org
