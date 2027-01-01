# zouyee/LLaVA-OneVision-2.5-4B-CUA-MLX-4bit

## Resumen

LLaVA-OneVision-2.5-4B-CUA-MLX-4bit es un fine-tune cuantizado en 4 bits para MLX del modelo multimodal LLaVA-OneVision-2.5-4B-Instruct (desarrollado por el equipo lmms-lab-encoder), publicado por el usuario zouyee. El modelo está especializado en tareas de Computer Use Agent (CUA) y grounding de interfaz gráfica (GUI-grounding) sobre macOS, con el objetivo de operar flujos de escritorio de forma rápida y ligera.

Su aportación principal es la emisión de acciones ultracompactas de una sola línea (`CLICK x y`, `RCLICK x y`, `TYPE text`, `HOTKEY k1+k2`, `ESCALATE_SLOW goal`, `SILENT`) en aproximadamente 4-10 tokens, lo que permite integrarlo en un bucle de agente de escritorio a 30 fps con el orquestador Fork-and-Commit del framework dmlx. Se distribuye ya fusionado en 4 bits (`group_size=64, affine`) para ejecutarse en Apple Silicon sin necesidad de recomprimir el modelo.

Es relevante para desarrolladores que quieran prototipar agentes de escritorio ligeros sobre macOS en hardware Apple, porque combina un backbone de visión-lenguaje de 4B con un protocolo de acciones muy reducido y un proceso de evaluación específico sobre ScreenSpot-v2 y ScreenSpot-Pro. El repositorio ocupa 4,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal visión-lenguaje: encoder visual OneVision-Encoder (ViT de 24 capas) + LLM de 32 capas con capas Qwen3.5 GDN+FullAttn; head de merger visual `visual.merger.mlp.{0,2}` |
| Parametros totales | No disponible (el nombre indica 4B, pero no se detalla el recuento verificado) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible; el currículo de tokens visuales cubre 480-1400 tokens por imagen |
| Tipos de cuantizacion | 4-bit MLX (`group_size=64`, esquema affine), pesos fusionados |
| Idiomas soportados | No disponible en la ficha; la evaluación sobre ScreenSpot-Pro reporta resultados separados EN/ZH |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato MLX), con `custom_code` y tipo de modelo `llava_onevision2_5` |

## Arquitectura y entrenamiento

El modelo es un fine-tune del backbone LLaVA-OneVision-2.5-4B-Instruct. La parte visual es un ViT OneVision-Encoder de 24 capas que permanece congelado durante el ajuste; el lado del lenguaje consta de 32 capas (Qwen3.5 GDN+FullAttn) y se ajustan las capas del LLM más las capas del merger visual `visual.merger.mlp.{0,2}`. El entrenamiento se realizó en BF16 puro y se exportó a 4 bits en formato MLX (`group_size=64`, affine) para ejecución en Apple Silicon.

Los datos de entrenamiento son subconjuntos curados de escritorio y macOS provenientes de `OS-Copilot/OS-Atlas-data`, `showlab/ShowUI-desktop` y `ServiceNow/GroundCUA`, con solapamiento nulo declarado con ScreenSpot-v2 y ScreenSpot-Pro. Se aplicó un currículo de tokens visuales multirresolución (480-1400 tokens) y un 35 % de aumento de datos de recorte con zoom sobre las coordenadas, orientado a mejorar el grounding fino en pantallas densas.

La salida está disciplinada al protocolo de acciones de una línea del repositorio dmlx (`tools/realtime_cua/protocol.py`), lo que permite una decodificación muy corta (en torno a 9-10 tokens de salida de media en ScreenSpot-v2 y ScreenSpot-Pro) y compatible con el orquestador `/v1/realtime` B=2 Fork-and-Commit.

## Capacidades

- Grounding de interfaz gráfica: localización de elementos (botones, campos, iconos) en pantallas de escritorio y devolución de coordenadas para hacer clic o clic derecho.
- Emisión de acciones compactas de una línea (`CLICK`, `RCLICK`, `TYPE`, `HOTKEY`, `ESCALATE_SLOW`, `SILENT`) en 4-10 tokens.
- Encadenamiento de acciones para agentes multi-paso sobre escritorio (Fork-and-Commit, dos etapas con reescalado 0.45x).
- Razonamiento de visión-lenguaje heredado del backbone OneVision-2.5-4B para interpretar capturas de pantalla.
- Seguimiento de un protocolo estricto de formato (100 % de cumplimiento del formato 1 línea en las evaluaciones reportadas).
- Capacidades multilingües: la evaluación reporta subconjuntos EN y ZH sobre ScreenSpot-Pro; no se detalla la cobertura completa de idiomas.
- No se han documentado capacidades de tool calling genérico, código, matemáticas, visión de vídeo ni audio en la información disponible.

## Casos de uso

- Automatización de tareas repetitivas en escritorio macOS: el modelo lee capturas y emite acciones `CLICK`/`TYPE` para completar flujos como rellenar formularios o cambiar preferencias, con respuestas de ~10 tokens que permiten operar a alta cadencia.
- Agente de escritorio en tiempo real con dmlx: integrado en el orquestador `/v1/realtime` B=2 Fork-and-Commit, se usa como System 1 rápido para proponer la siguiente acción en bucle a 30 fps sobre Apple Silicon.
- Grounding para desarrolladores de herramientas de accesibilidad: localizar el elemento objetivo en una captura y devolver coordenadas para scripts de automatización de UI sin modelo de visión adicional.
- Investigación en CUA (Computer Use Agents): el modelo sirve como baseline cuantizado de 4B para comparar técnicas de currículo visual, zoom-crop y refinamiento en dos etapas sobre ScreenSpot-v2 y ScreenSpot-Pro.
- Prototipado en portátiles Apple Silicon: al estar ya fusionado en 4 bits MLX y ser Apache-2.0, permite validar un pipeline de Computer Use en un Mac sin GPU dedicada ni infraestructura cloud.
- Selección de acciones de bajo coste en pipelines híbridos: emitir `ESCALATE_SLOW` cuando la tarea requiere un modelo más grande, usando el modelo como filtro rápido para no invocar al System 2 en cada paso.
- Evaluación de grounding multilingüe EN/ZH: aprovechable como referencia para tareas de localización de elementos en interfaces con textos en chino e inglés.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del autor. Las variantes comparadas son el backbone base (`LLaVA-OneVision-2.5-4B-Instruct`) y el fine-tune CUA-LoRA.

| Benchmark | Variante | Precision | Formato estricto 1 linea | L2 medio | Tokens de salida medios |
|---|---|---:|---:|---:|---:|
| ScreenSpot-v2 desktop | Base OV2.5-4B | 76,05 % | 80,8 % | 0,0329 | 11,0 |
| ScreenSpot-v2 desktop | CUA-LoRA (1 pasada) | 93,41 % | 100,0 % | 0,0301 | 9,6 |
| ScreenSpot-Pro macOS | Base OV2.5-4B | 23,71 % | 70,6 % | 0,1170 | 11,3 |
| ScreenSpot-Pro macOS (EN / ZH) | Base OV2.5-4B | EN 17,14 % / ZH 30,29 % | — | — | — |
| ScreenSpot-Pro macOS | CUA-LoRA (1 pasada) | 45,71 % | 100,0 % | 0,1197 | 9,8 |
| ScreenSpot-Pro macOS (EN / ZH) | CUA-LoRA (1 pasada) | EN 52,00 % / ZH 39,43 % | — | — | — |
| ScreenSpot-Pro macOS | CUA-LoRA (2 etapas 0,45x) | 61,43 % | 100,0 % | 0,1086 | 19,8 |
| ScreenSpot-Pro macOS (EN / ZH) | CUA-LoRA (2 etapas 0,45x) | EN 65,71 % / ZH 57,14 % | — | — | — |

No hay resultados de MMLU, HumanEval, GSM8K ni otras evaluaciones generalistas en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 4,5 GB, correspondiente a los pesos ya fusionados en 4 bits MLX; no se ha publicado una estimación de VRAM ni de memoria unificada en la ficha.
- Tipo de modelo `llava_onevision2_5` y librería MLX: el acceso a los pesos está orientado a Apple Silicon; no se indican requisitos de GPU NVIDIA.
- No cabe esperar inferencia en GPUs CUDA (A100, H100, RTX 4090) sin reconversión a formato GGUF u otro runtime; no se ha publicado ese procedimiento.
- Opciones de despliegue: `dmlx` con `/v1/realtime` y el orquestador B=2 Fork-and-Commit, según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican throughput ni latencia en la ficha. La única métrica de coste disponible es la longitud de salida (9,6 tokens en ScreenSpot-v2 y 9,8 tokens en ScreenSpot-Pro con 1 pasada), que sugiere un bucle rápido si el runtime MLX acompaña; el claim de 30 fps es del pipeline dmlx, no una medición del modelo.
- No se aportan números de memoria unificada por máquina Apple (M1, M2, M3, M4), por lo que no se puede confirmar qué modelos de Apple Silicon lo ejecutan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding / CUA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaVA-OneVision-2.5-4B-CUA-MLX-4bit (este) | 4B (no verificado) | no disponible; 480-1400 tokens visuales | ScreenSpot-v2 93,41 %, ScreenSpot-Pro 61,43 % (2 etapas) | Apache-2.0 | MLX 4-bit, Apple Silicon |
| LLaVA-OneVision-2.5-4B-Instruct (base) | 4B (no verificado) | no disponible | ScreenSpot-v2 76,05 %, ScreenSpot-Pro 23,71 % | no disponible en la ficha | Safetensors (BF16) |
| CUA-LoRA (variante de entrenamiento del autor) | 4B sobre el mismo backbone | no disponible | ScreenSpot-v2 93,41 %, ScreenSpot-Pro 45,71 % (1 pasada) | Apache-2.0 en este fine-tune | LoRA no publicada como repo separado |
| Otros modelos CUA de 4B como UI-TARS, ShowUI o OS-Atlas | no disponibles en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La única comparativa con cifras verificables es con el backbone base y con la variante LoRA de una pasada del propio autor; frente a modelos CUA externos de tamaño similar no hay datos en la información disponible.

## Limitaciones y advertencias

- El modelo está afinado específicamente para escritorio macOS; el comportamiento en Windows, Linux, móvil o interfaces no nativas no está evaluado.
- El alcance está limitado a grounding y acciones de bajo nivel: no se ha documentado razonamiento generalista, generación de código, matemáticas ni herramientas externas.
- La precisión en ScreenSpot-Pro macOS, incluso en la variante de dos etapas (61,43 %), indica que el error es considerable en pantallas de alta densidad y con interfaces complejas; no es apto para automatizaciones críticas sin verificación posterior.
- La evaluación por idioma es desigual: en ScreenSpot-Pro la variante de una pasada pasa de 52,00 % en EN a 39,43 % en ZH, indicando sesgo hacia el inglés.
- Riesgo de alucinación en coordenadas y en el tipo de acción; el formato de una línea reduce la variabilidad textual pero no elimina los clics erróneos.
- El formato de salida está acoplado al protocolo de dmlx (`CLICK`, `RCLICK`, `TYPE`, `HOTKEY`, `ESCALATE_SLOW`, `SILENT`); usar el modelo fuera de ese runtime requiere replicar el parser de `tools/realtime_cua/protocol.py`.
- Licencia Apache-2.0 en este repositorio, pero no se explicita la licencia del modelo base ni de los datasets de entrenamiento (OS-Atlas-data, ShowUI-desktop, GroundCUA); conviene verificarla antes de uso comercial.
- El recuento de parámetros no está verificado en la ficha y la cuantización 4-bit introduce pérdida de precisión no cuantificada frente al BF16.
- El repo tiene cero descargas y cero likes en el momento de la consulta; es un lanzamiento sin validación comunitaria.
- No hay información sobre sesgos demográficos, robustez ante interfaces inusuales ni comportamiento en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zouyee/LLaVA-OneVision-2.5-4B-CUA-MLX-4bit
- Modelo base: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- Repositorio dmlx (pipeline de entrenamiento, exportador MLX 4-bit y runtime Apple Silicon): https://github.com/zouyee/dmlx
- Dataset OS-Atlas-data: https://huggingface.co/OS-Copilot/OS-Atlas-data
- Dataset ShowUI-desktop: https://huggingface.co/showlab/ShowUI-desktop
- Dataset GroundCUA: https://huggingface.co/ServiceNow/GroundCUA
