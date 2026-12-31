# Xylolabs/MiniCPM-o-5_5-MLX-8bit

## Resumen
MiniCPM-o-5_5-MLX-8bit es una cuantización en 8 bits del modelo MiniCPM-o 5.5 de OpenBMB, publicada por Xylolabs en formato MLX para su ejecución en Apple Silicon. El modelo original es un modelo agente omni-modal nativo de conversación full-duplex, construido sobre una arquitectura MoE de 35B parámetros totales con 3B activos (35B-A3B), que integra entrada de texto, imagen y audio grabado, y genera únicamente texto.

Esta variante cuantizada a 8 bits reduce el peso del checkpoint a 38,581 GB y conserva los pesos de enrutamiento en BF16, lo que permite ejecutar el modelo en Macs con Apple Silicon mediante la librería `mlx` y el adaptador `mlx-vlm`. La relevancia actual radica en que acerca un modelo omni-modal de categoría SOTA (según el autor original, el mejor entre modelos por debajo de 100B parámetros en tareas de streaming) a hardware de consumo y a flujos de trabajo locales, manteniendo una fidelidad alta respecto a la conversión BF16 sin cuantizar.

La ficha describe la variante publicada por Xylolabs, pero incluye las especificaciones del modelo base cuando la información disponible lo permite. Los datos no presentes en la información proporcionada se marcan explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) de tipo transformer, según el modelo base 35B-A3B; detalles internos de capas no disponibles |
| Parametros totales | 35B (modelo base, arquitectura 35B-A3B); recuento de la variante cuantizada no verificado |
| Parametros activos | 3B (modelo base, 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también variantes de 4, 5 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), con adaptador Python `minicpmo55_mlx-0.1.0-py3-none-any.whl` |

Datos adicionales de la variante: tamaño del repositorio 38,6 GB; tamaño de pesos 38,581 GB; librería `mlx`; pipeline `image-text-to-text`; modelo base `openbmb/MiniCPM-o-5_5` (revisión `34ee18cb`).

## Arquitectura y entrenamiento
El modelo base MiniCPM-o 5.5 emplea una arquitectura MoE de 35B parámetros totales y 3B activos (35B-A3B), orientada a interacción omni-modal full-duplex. Según la model card del autor original, el modelo combina comprensión de audio, imagen y texto con razonamiento y llamada a herramientas, y extiende el esquema Omni-Flow a un OmniAgent-Flow que usa multiplexación por división temporal para compartir una única línea temporal entre vídeo en directo, audio, habla, razonamiento y llamadas a herramientas.

La innovación técnica destacada por OpenBMB es Lookahead Expert Scheduling 2.0 (LES 2.0), que amplía la planificación anticipada de expertos desde la decodificación hasta el prefill. Según la información proporcionada, las optimizaciones on-device reducen la huella de memoria un 82 % (de 42,4 a 7,58 GiB) y la latencia P95 de decisión a nivel de fotograma de 2,28 s a 0,88 s en un M4 iPad. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

La variante de Xylolabs es una cuantización post-entrenamiento a 8 bits en formato MLX; conserva los pesos de enrutamiento en BF16. El adaptador acepta texto, imágenes y audio grabado, y genera solo texto.

## Capacidades
- Generación de texto a partir de entradas multimodales (texto, imagen, audio grabado).
- Comprensión omni-modal: audio, imagen y texto, con capacidad de visión-lenguaje heredada de MiniCPM-V 4.7 según el autor original.
- Llamada a herramientas (tool calling) nativa en modo full-duplex, con acción en tiempo real mientras el usuario habla.
- Comportamiento de agente multi-paso mediante OmniAgent-Flow y multiplexación temporal de eventos.
- Interacción full-duplex: escucha, observación y habla simultáneas con razonamiento y acción.
- Modo de razonamiento controlable: el ejemplo de la model card usa `enable_thinking=False` en la plantilla de chat, lo que indica soporte de etiquetas think.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Generación de audio o voz: la variante MLX indica explícitamente que genera solo texto; el modelo base se describe como capaz de hablar, pero la variante cuantizada no lo expone.

## Casos de uso
- Asistente de voz local en Mac con Apple Silicon: el modelo puede gestionar conversaciones full-duplex con audio grabado y texto, ejecutándose en local con pesos MLX de 8 bits y sin depender de la nube.
- Agente de escritorio con llamada a herramientas: integrado con CPM-o Desktop y con Codex o Claude Code, el modelo puede lanzar tareas en segundo plano mientras mantiene una conversación en directo, gracias a su soporte nativo de tool calling full-duplex.
- Análisis de vídeo y audio en directo: el esquema OmniAgent-Flow permite observar flujos de vídeo y audio mientras razona y responde, adecuado para vigilancia, accesibilidad o asistencia en reuniones.
- Atención al cliente automatizada: el modelo base está diseñado para conversaciones multi-turno con interrupciones y redirecciones; la variante MLX permite prototipar estos flujos en local antes de desplegar en servidor.
- Evaluación de modelos omni-modales en investigación: la variante 8 bits sirve para reproducir resultados del modelo base en hardware de consumo con una fidelidad del 97,23 % de top-1 respecto a BF16.
- Generación de descripciones e interacción imagen-texto: el pipeline `image-text-to-text` permite construir interfaces de pregunta-respuesta sobre imágenes con pesos MLX en Mac.
- Prototipado de agentes con control de interacción personalizable: mediante DuFlex, el desarrollador define qué observa el agente, cuándo habla o actúa en silencio y qué herramientas usa, lo que facilita iterar diseños de agente sin infraestructura frágil.

## Benchmarks y rendimiento
La model card de la variante Xylolabs publica métricas de fidelidad frente a la conversión MLX BF16 sin cuantizar de OpenBMB MiniCPM-o 5.5, evaluadas en WikiText-2, chat y texto reservado, con MLX CUDA sobre NVIDIA H200:

| Cuantizacion | Tamano (GB) | Mean KL ↓ | Mean top-1 ↑ |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 22,455 | 0,032283 | 93,82 % |
| Xylolabs MLX 5-bit | 26,501 | 0,013843 | 96,12 % |
| Xylolabs MLX 6-bit | 30,528 | 0,010693 | 96,85 % |
| Xylolabs MLX 8-bit | 38,581 | 0,008531 | 97,23 % |

El autor original de MiniCPM-o 5.5 declara resultados SOTA entre modelos omni-modales de menos de 100B parámetros: 76,6 en Omni-StreamingEval, 86,4 en FDB v1.5 y 60,0 en FDB v3, superando a Doubao-Seed-Realtime-1.0 (61,5), GPT-Live-1 (80,1) y Gemini 4 Live (59,0) respectivamente, según la información proporcionada. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para esta variante.

## Requisitos de hardware
- VRAM o memoria unificada estimada para inferencia: los pesos de 8 bits ocupan 38,581 GB; el modelo base se describe ejecutándose en un M4 iPad con una huella de memoria de 7,58 GiB tras optimizaciones LES 2.0, aunque esa cifra corresponde a un entorno on-device específico y no a la variante MLX de 8 bits.
- GPU recomendadas: Apple Silicon (Mac con chip M-series) para la librería MLX; la evaluación de fidelidad se realizó con MLX CUDA sobre NVIDIA H200.
- Cabe en GPU de consumo: en Mac con memoria unificada de al menos 48 GB; en GPUs NVIDIA de consumo no está confirmado, ya que la variante está empaquetada para MLX.
- Opciones de despliegue: `mlx` y `mlx-vlm` con el adaptador `minicpmo55_mlx-0.1.0-py3-none-any.whl`; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles para la variante MLX 8-bit; el autor original reporta latencia P95 de decisión a nivel de fotograma de 0,88 s en M4 iPad con LES 2.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 (base, OpenBMB) | 35B-A3B MoE | no disponible | SOTA omni-modal <100B según autor (76,6 Omni-StreamingEval) | Apache 2.0 | Hugging Face |
| Xylolabs MiniCPM-o-5_5-MLX-8bit | 35B-A3B (cuantizado 8 bits) | no disponible | Top-1 97,23 % frente a BF16; KL 0,008531 | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs MiniCPM-o-5_5-MLX-6bit | 35B-A3B (cuantizado 6 bits) | no disponible | Top-1 96,85 %; KL 0,010693; 30,528 GB | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs MiniCPM-o-5_5-MLX-4bit | 35B-A3B (cuantizado 4 bits) | no disponible | Top-1 93,82 %; KL 0,032283; 22,455 GB | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos suficientes para comparar con otros modelos omni-modales de terceros en parámetros, contexto y licencia dentro de la información proporcionada.

## Limitaciones y advertencias
- La variante MLX 8-bit genera solo texto: no reproduce la salida de voz del modelo base, pese a que este se describe como capaz de hablar.
- La cuantización introduce degradación respecto a BF16: 97,23 % de top-1 y KL medio de 0,008531, medidos en WikiText-2, chat y texto reservado; el impacto en tareas omni-modales no está cuantificado en la información disponible.
- Los pesos de enrutamiento se mantienen en BF16, lo que condiciona el tamaño final del checkpoint (38,581 GB).
- Requiere Apple Silicon y la librería MLX; no hay constancia de soporte para GPUs NVIDIA en esta variante, aunque la evaluación de fidelidad se hizo con MLX CUDA en H200.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe más allá de lo que indique el modelo base.
- Longitud de contexto: no disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos; deben revisarse LICENSE y NOTICE del repositorio.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que la variante es reciente y poco validada por la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5/tree/34ee18cb3b8aa669e401bb21311d606e22bf51d1
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm-o-5_5-mlx-8bit/
- Variante 4-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
- Variante 5-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-5bit
- Variante 6-bit: https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-6bit
- Resultados detallados de fidelidad: BENCHMARKS.md y accuracy-by-size.csv en el repositorio
- Repositorio GitHub de OpenBMB MiniCPM-o: https://github.com/OpenBMB/MiniCPM-o
- Documentación de DuFlex: https://github.com/OpenBMB/MiniCPM-o/blob/main/docs/DuFlex_en.md
- CPM-o Desktop: https://github.com/OpenBMB/CPM-o-Desktop
- Blog de OpenBMB sobre MiniCPM-o 5.5: https://openbmb-dev.modelbest.co/en/model/minicpm-o-5-5
- Playground global: https://platform.modelbest.ai/playground/duplex
- Playground CN: https://platform.modelbest.cn/playground/duplex
- Guía de API global: https://platform.modelbest.ai/console/docs/api/o5_5
- Guía de API CN: https://platform.modelbest.cn/console/docs/api/o5_5
- Referencias arXiv citadas en las etiquetas: arXiv:2604.27393 y arXiv:2408.01800
