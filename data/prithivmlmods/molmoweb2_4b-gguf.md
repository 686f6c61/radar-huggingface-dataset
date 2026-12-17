# prithivMLmods/molmoweb2_4B-GGUF

## Resumen

MolmoWeb2-4B es un agente web visual de código abierto desarrollado por el Allen Institute for AI (Ai2) junto con colaboradores académicos, publicado en diciembre de 2026. Se trata del checkpoint final de aprendizaje por refuerzo de la familia MolmoWeb2, ajustado a partir de Qwen/Qwen3.5-4B, y está diseñado para operar navegadores reales: recibe una instrucción en lenguaje natural, una captura de pantalla de 1280×720 y el historial de las 30 acciones más recientes, y emite una traza breve de razonamiento junto con una acción estructurada de navegador (clic, escritura, teclado, scroll, visita de URL, retroceso, espera o terminación) sobre una rejilla de coordenadas 0–1000.

El modelo tiene 4.326.350.848 parámetros de pesos (unos 5B incluyendo el codificador visual), una ventana de contexto de hasta 16.384 tokens y se distribuye bajo licencia Apache 2.0. Esta ficha cubre la versión GGUF publicada por prithivMLmods, que añade cuantizaciones con matriz de importancia (imatrix) y soporte de Multi-Token Prediction (MTP) para decodificación especulativa integrada en los propios pesos.

Su relevancia actual radica en que iguala o supera a agentes web abiertos de tamaño similar y compite con modelos de un orden de magnitud más grandes, con resultados como 89,1% en WebVoyager o 94,6% de tasa de rechazo en WebTailBench-Refusals, todo ello ejecutable en una única GPU de 16–24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con codificador visual; base Qwen/Qwen3.5-4B; soporte MTP (Multi-Token Prediction) |
| Parametros totales | 4.326.350.848 (~4,3B en pesos; ~5B incluyendo codificador visual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 16.384 tokens (historial de 30 acciones recientes) |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 87,9 GB con múltiples variantes); checkpoint original BF16 de 9,1 GB |

## Arquitectura y entrenamiento

MolmoWeb2-4B parte de Qwen/Qwen3.5-4B y añade un codificador visual para procesar capturas de pantalla. El entrenamiento se realizó en tres fases: dos etapas de ajuste supervisado sobre los conjuntos `MolmoWebMix2`, `MolmoWebMix2-VQA` y `MolmoWebMix2-Grounding` (la segunda etapa incluye trayectorias de rechazo de un paso con 4K ejemplos), seguidas de aprendizaje por refuerzo online con GRPO sobre sitios web en vivo de WebGym de Microsoft. La salida combina una traza corta de razonamiento con una llamada a herramienta estructurada (`left_click`, `type`, `key`, `scroll`, `visit_url`, `history_back`, `wait`, `terminate`) expresada en coordenadas 0–1000.

La versión GGUF de prithivMLmods incorpora dos innovaciones técnicas destacables. Por un lado, cuantización con matriz de importancia (imatrix), que calibra los pesos según su relevancia para reducir la pérdida de calidad en bits bajos. Por otro, MTP (Multi-Token Prediction) con repacking: los pesos incluyen cabeceras adicionales que predicen varios tokens futuros en una sola pasada, lo que permite decodificación especulativa sin necesidad de un modelo borrador separado, acelerando la inferencia local.

## Capacidades

- Generación de texto y razonamiento breve orientado a la toma de decisiones en entornos web.
- Comprensión de imágenes: procesa capturas de pantalla de 1280×720 para localizar elementos de interfaz.
- Soporte de tool calling / function calling con un esquema estructurado de acciones de navegador.
- Ejecución de agentes multi-paso: mantiene hasta 30 acciones previas en contexto para planificar el siguiente paso.
- Capacidad de rechazo de tareas (refusal) ante instrucciones no seguras o fuera de alcance.
- Operaciones de navegador: clic, escritura de texto, pulsaciones de teclado, scroll, navegación a URL, retroceso en el historial, espera y terminación explícita.
- Multilingüe limitado: solo inglés.
- Modo de razonamiento con traza corta (etiquetas think) antes de emitir la acción.

## Casos de uso

- Automatización de tareas repetitivas de navegador: rellenar formularios, consultar portales internos o extraer datos de páginas web mediante instrucciones en lenguaje natural, aprovechando la rejilla de coordenadas 0–1000 para interactuar con elementos visuales.
- Agentes de compra y comparación de precios: el modelo puede navegar por tiendas, buscar productos y completar flujos de compra en entornos de prueba, con la tasa de rechazo de 94,6% en WebTailBench-Refusals como salvaguarda ante acciones no permitidas.
- Testing de interfaces web: generar trayectorias sintéticas de usuario para validar flujos de UI en pipelines de QA, usando las acciones estructuradas como registro reproducible.
- Asistentes de accesibilidad: convertir instrucciones habladas o escritas en acciones de navegador para personas con dificultades motoras, con el historial de 30 acciones como memoria de contexto.
- Investigación en agentes web: servir como línea base abierta y reproducible (Apache 2.0) para comparar estrategias de RL y ajuste supervisado en tareas de navegación real.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (2,62 GB) o IQ4_NL (2,71 GB) permiten ejecutar el agente en GPUs de consumo o incluso en portátiles, manteniendo calidad cercana a BF16 según la model card.
- Automatización de tareas administrativas en portales públicos: consulta de expedientes, descarga de documentos o seguimiento de trámites, con la ventana de 16.384 tokens para mantener el contexto de sesiones largas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| WebVoyager | 89,1% |
| Online-Mind2Web (juez GPT-6 Luna) | 60,3% |
| DeepShop | 62,4% |
| Odysseys (media por rúbrica) | 55,3% |
| Odysseys (perfecto) | 30,5% |
| WebTailBench-Refusals (tasa de rechazo) | 94,6% |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2 GB (IQ2_XXS, 1,68 GB de pesos) y ~9 GB (BF16, 8,67 GB de pesos), más overhead de contexto y codificador visual.
- GPU recomendadas: una única GPU de 16–24 GB (por ejemplo, RTX 4090, A10G, L4) para BF16 según la model card; GPUs de consumo de 8–12 GB para cuantizaciones IQ4_XS/IQ4_NL.
- Cabe en GPU de consumo: sí, con cuantizaciones de 2 a 4 bits (IQ3/IQ4) en tarjetas de 6–8 GB.
- Opciones de despliegue: vLLM, SGLang y Transformers (checkpoint original); llama.cpp, llama-cli y Ollama para los GGUF; compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card indica que MTP acelera la inferencia local mediante decodificación especulativa integrada, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento web | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-4B | ~4,3B (~5B con visión) | 16.384 | 89,1% WebVoyager; 60,3% Online-Mind2Web | Apache 2.0 | GGUF y BF16 en Hugging Face |
| MolmoWeb2-2B | ~2B | No disponible | No disponible | Apache 2.0 | Hermanos de la familia |
| MolmoWeb2-9B | ~9B | No disponible | No disponible | Apache 2.0 | Hermanos de la familia |
| MolmoWeb2-27B | ~27B | No disponible | No disponible | Apache 2.0 | Hermanos de la familia |

La model card indica que MolmoWeb2-4B supera a agentes web abiertos de tamaño similar y rivaliza con modelos un orden de magnitud mayores, pero no se proporcionan cifras concretas de esos competidores en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; las instrucciones en otros idiomas pueden degradar el rendimiento.
- El modelo está especializado en tareas de navegador; su rendimiento en generación de texto general, código o matemáticas no está documentado.
- Riesgo de alucinación en la interpretación de capturas de pantalla ambiguas o interfaces dinámicas; la rejilla 0–1000 puede fallar en elementos pequeños o superpuestos.
- Las cuantizaciones de 2 bits (IQ2_XXS, IQ2_XS, IQ2_S, Q2_K) presentan pérdida de calidad notable según la propia model card; se recomienda IQ4_XS o IQ4_NL para producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se entrenó con datos de sitios web en vivo (WebGym) y conjuntos de Ai2; conviene revisar las condiciones de esos datasets para usos derivados.
- El despliegue como agente autónomo requiere supervisión humana: aunque la tasa de rechazo es alta (94,6%), no es del 100% y existen riesgos de acciones no deseadas en sitios reales.
- El repo GGUF ocupa 87,9 GB por incluir todas las variantes; descargar solo el archivo necesario.
- No hay datos publicados de latencia ni throughput, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/molmoweb2_4B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_4B
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Modelo base de partida: https://huggingface.co/Qwen/Qwen3.5-4B
