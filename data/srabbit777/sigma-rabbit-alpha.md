# SRABBIT777/SIGMA-RABBIT-ALPHA

## Resumen

SIGMA-RABBIT-ALPHA es una cuantización en formato GGUF publicada por el usuario SRABBIT777 a partir de MiniMax-M3.1-Flash, un modelo multimodal any-to-any desarrollado por MiniMax. El repositorio se presenta como una versión temprana del modelo que circuló de forma anónima bajo el nombre en clave "Space Bunny Alpha" antes de que MiniMax lo identificara oficialmente como una versión preliminar de M3.1 Flash. El modelo original maneja entradas de texto, imagen y vídeo, con una ventana de contexto declarada de 1 millón de tokens y soporte de tool calling.

La relevancia de esta ficha radica en que el artefacto publicado es una destilación práctica del modelo base en cuantizaciones extremas: el repositorio ocupa 140,9 GB y su cuantización más pequeña recomendada (IQ2_XXS) se reparte en cuatro partes. Con 426.186.370.176 parámetros totales según los safetensors del modelo base, se trata de un modelo de escala muy grande que solo es desplegable en configuraciones de memoria elevadas (192 GB de RAM o GPU de 32 GB combinada con 128 GB de RAM del sistema).

Conviene subrayar que el autor del repositorio no es el desarrollador del modelo: SRABBIT777 actúa como cuantizador, y la licencia aplicable es la MiniMax Community License, que restringe el uso a fines no comerciales. La model card incluye además referencias a una herramienta de evaluación propia ("StealthMark") cuyos resultados no constituyen benchmarks estándar de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (detalles de capas y atención no disponibles); el modelo base se distribuye con soporte de decodificación especulativa DSpark |
| Parametros totales | 426.186.370.176 (426,2 mil millones) |
| Parametros activos | no disponible (la model card menciona 60 capas de expertos, lo que sugiere arquitectura MoE, pero no se publica el número de parámetros activos) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF IQ2_XXS (en 4 partes); proyector multimodal mmproj en F16, Q8_0, Q6_K y Q4_K; draft DSpark en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (uso no comercial) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 140,9 GB |
| Entradas soportadas | Texto, imagen y vídeo |
| Tool calling | Si |
| Velocidad declarada | Aproximadamente 300 tokens/s en las pruebas del autor |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna más allá de lo que indica la model card: el modelo base es MiniMax-M3.1-Flash, con capacidad de procesar texto, imagen y vídeo (pipeline any-to-any) y una ventana de contexto de 1 millón de tokens. La referencia a `--n-cpu-moe 60` en el ejemplo de ejecución confirma que el modelo emplea mezcla de expertos (MoE) con 60 capas de expertos, lo que explica su tamaño de 426 mil millones de parámetros y la necesidad de descargar parte de los expertos a RAM del sistema durante la inferencia.

El repositorio incluye un modelo draft específico, `dspark-MiniMax-M3.1-Flash-Q8_0.gguf` (2,1 GB), pensado para decodificación especulativa con llama.cpp mediante los parámetros `--spec-type draft-dspark`. Según el autor, esta configuración aporta aproximadamente 1,5 veces más velocidad en tareas de código y matemáticas. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento declarado en las etiquetas del repositorio.
- Procesamiento de imágenes y vídeo como entrada, gracias al proyector multimodal mmproj incluido en varias precisiones.
- Tool calling y function calling, según la model card del modelo base.
- Contexto largo de hasta 1 millón de tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificación especulativa mediante el draft DSpark, con aceleración en código y matemáticas.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación previa.
- Asistencia sobre vídeo e imagen: el proyector multimodal permite describir, resumir o extraer información de material audiovisual, útil en tareas de moderación o catalogación de contenido.
- Generación de código en local: el draft DSpark acelera la inferencia en código y matemáticas, lo que lo hace adecuado para asistentes de programación autoalojados en entornos con hardware de gama alta.
- Agentes con tool calling: la combinación de contexto largo y llamadas a herramientas permite construir agentes que consultan APIs, ejecutan comandos y mantienen estado a lo largo de sesiones extensas.
- Investigación y experimentación con modelos abiertos de gran escala: el GGUF IQ2_XXS permite ejecutar un modelo de 426 mil millones de parámetros en máquinas de 192 GB, algo imposible con los pesos en precisión completa.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para medir la pérdida de calidad de IQ2_XXS frente al modelo base en tareas multimodales y de razonamiento.
- Procesamiento por lotes en servidores con GPU y RAM combinadas: el ejemplo de llama-server con `--n-cpu-moe 60` está pensado para despliegues donde la GPU no puede alojar todos los expertos.

## Benchmarks y rendimiento

La model card incluye resultados de StealthMark 1.8.10, una herramienta de evaluación propia del autor del modelo base, no benchmarks estándar de la comunidad. Se reproducen tal cual, sin interpretación adicional:

| Prueba | Resultado |
|---|---|
| StealthMark (puntuación global) | 45,5 |
| General Intelligence | 35,7 |
| Visual Intelligence | 64,4 |
| Selfie | 78,9 |
| Raccoon | 74,3 |
| Beach | 67,8 |
| Mona Lisa | 49,9 |
| Ground Truth | 42,7 |
| Foresight | 35,8 |
| Latch | 34,4 |
| Newton's Mirror | 24,9 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización IQ2_XXS ocupa 135 GB en cuatro partes; con `--n-cpu-moe 60` los 60 expertos residen en RAM del sistema, por lo que la VRAM necesaria depende del número de capas que se mantengan en GPU.
- Configuraciones recomendadas por el autor: máquina de 192 GB de RAM, o GPU de 32 GB combinada con 128 GB de RAM del sistema.
- GPU de consumo: una RTX 4090 (24 GB) no es suficiente por sí sola para el modelo completo; requeriría descarga masiva de expertos a RAM y un sistema con al menos 128 GB.
- Mac con 192 GB de memoria unificada: el autor indica que puede omitirse el parámetro `--n-cpu-moe`.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de `--mmproj` para multimodal y `--spec-type draft-dspark` para decodificación especulativa; otros runners (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput: aproximadamente 300 tokens/s según las pruebas del autor; el draft DSpark aporta alrededor de 1,5 veces más velocidad en código y matemáticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SIGMA-RABBIT-ALPHA (esta ficha) | 426,2 mil millones | 1M tokens | Texto, imagen, vídeo | MiniMax Community License (no comercial) | GGUF en Hugging Face |
| MiniMax-M3.1-Flash (modelo base) | 426,2 mil millones | 1M tokens | Texto, imagen, vídeo | MiniMax Community License (no comercial) | Pesos en Hugging Face |
| Otras alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento comparativo con otros modelos de la misma escala, por lo que no es posible establecer una comparación cuantitativa más allá de la relación con el modelo base.

## Limitaciones y advertencias

- Licencia no comercial: la MiniMax Community License restringe el uso comercial; cualquier despliegue en producción con fines lucrativos requiere verificar los términos con MiniMax.
- Cuantización extrema: IQ2_XXS es la cuantización más agresiva recomendada por el autor y puede degradar la calidad en tareas de razonamiento y matemáticas frente al modelo base.
- Requisitos de memoria muy elevados: 135 GB de pesos más el proyector multimodal y el draft, lo que excluye la mayoría de estaciones de trabajo convencionales.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento uniforme fuera del inglés.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de error en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Procedencia del repositorio: el publicador (SRABBIT777) no es el desarrollador del modelo; la trazabilidad de la cuantización depende de la confianza en el autor del GGUF.
- Resultados de StealthMark: son métricas propietarias del ecosistema del modelo base y no comparables con benchmarks estándar.
- Fecha de creación futura (2026-12-08): conviene verificar la vigencia y el estado del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SRABBIT777/SIGMA-RABBIT-ALPHA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia: https://huggingface.co/stealth-model/space-bunny-alpha/blob/main/LICENSE
- Guía del modelo: https://spacebunnyalpha.com/
- Comparativa con la versión final: https://stealthmodels.com/compare/minimax-m3.1-flash-vs-space-bunny-alpha
- Prueba de conteo de tokens: https://spacebunnyalpha.com/#tokenizer-comparison
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio del autor de la herramienta de evaluación: https://stealthmodels.com/
