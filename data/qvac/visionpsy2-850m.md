# qvac/VisionPsy2-850M

## Resumen

VisionPsy2-850M es un modelo de lenguaje y visión (VLM) de aproximadamente 850 millones de parámetros desarrollado por Tether AI Research (Tether Data, S.A. de C.V.) dentro del ecosistema QVAC. Está construido sobre el backbone lingüístico Qwen3.5-0.8B y un codificador visual nativo Qwen3.5 Vision Transformer, y está pensado para inferencia en dispositivo (edge), con un consumo de memoria muy contenido y latencias bajas en móviles de gama alta.

El modelo resuelve el problema de llevar capacidades multimodales de gama alta a dispositivos con recursos limitados. Según la model card, alcanza una media normalizada de 69,30 sobre 26 benchmarks públicos en modo no-thinking, lo que lo sitúa como el mejor modelo por debajo de 4B parámetros en la evaluación interna del autor, superando a rivales de hasta 5 veces su tamaño como Qwen3.5-2B o LFM3-VL-2B.

Su relevancia actual radica en la combinación de contexto largo (131.072 tokens), resolución de imagen dinámica y un envelope de memoria de aproximadamente 1.209 MiB de RSS pico en un Samsung Galaxy S26+ a 512×512, con un TTFT de 0,22 s en iPhone 17. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (Gated DeltaNet linear attention + full attention en proporción 3:1) con vision encoder Qwen3.5 ViT y conector spatial patch merger |
| Parametros totales | 852.985.920 (~850M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | bfloat16 nativo; builds GGUF desde BF16 hasta 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF (repo separado VisionPsy2-850M-GGUF) |

## Arquitectura y entrenamiento

El backbone lingüístico es el decoder de Qwen3.5-0.8B, con 24 capas que combinan atención lineal Gated DeltaNet y atención completa en una proporción 3:1. El codificador visual es un Vision Transformer nativo de Qwen3.5 con 12 capas, parches de 16×16 y tamaño oculto de 768. La conexión entre ambos módulos se realiza mediante un spatial patch merger que aplica un downsampling espacial 2×2 seguido de una proyección MLP de dos capas (3072 → 1024). La resolución de imagen es dinámica y nativa, generando entre 64 y 16.384 tokens visuales por imagen.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que la evaluación se realizó en modo no-thinking con el harness VLMEvalKit y que las respuestas abiertas se puntuaron con un juez LLM (Qwen3.6-27B). La innovación destacable es la combinación de atención lineal híbrida con un encoder visual nativo en un modelo sub-1B, orientada a reducir el coste de memoria y latencia en dispositivo.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- Comprensión de documentos, OCR y parsing de tablas y gráficos (DocVQA, TextVQA, ChartQA, OCRBench, OmniDocBench).
- Percepción visual general: reconocimiento de escenas, objetos y relaciones espaciales (MMBench, MME, SEEDBench, RealWorldQA, BLINK).
- Razonamiento y conocimiento visual: MMMU, AI2D, ScienceQA, MathVista, MMVet.
- Seguimiento de instrucciones multimodales (MM-IFEval) y evaluación de alucinación visual (POPE F1).
- Soporte de resolución de imagen dinámica con hasta 16.384 tokens visuales por imagen.
- Contexto largo de 131.072 tokens para conversaciones multi-turno o documentos extensos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la model card indica evaluación en modo no-thinking; no se detalla si existe modo thinking explícito.

## Casos de uso

- Digitalización de documentos en movil: el modelo puede procesar facturas, formularios y tickets con OCR y parsing de tablas directamente en el dispositivo, gracias a su footprint de ~1,2 GiB de RAM y a su capacidad DocVQA.
- Asistencia visual para accesibilidad: descripción de escenas, lectura de texto en imágenes y respuesta a preguntas sobre el entorno en tiempo real, aprovechando el TTFT de 0,22 s en iPhone 17.
- Análisis de gráficos y reportes financieros: interpretación de ChartQA y extracción de tendencias en capturas de dashboards, adecuado por su rendimiento en Document & OCR (77,8 de media normalizada).
- Verificación de contenido visual en apps de campo: comprobación de estado de equipos o productos mediante fotos, con razonamiento visual (Reasoning & Knowledge 63,6) y contexto largo para historiales.
- Chat multimodal multi-turno en el borde: conversaciones que alternan imágenes y texto con hasta 131.072 tokens de contexto, útil para soporte técnico guiado por capturas.
- Filtrado y moderación de imágenes: uso de POPE (F1 73,2) para detectar objetos alucinados o inconsistentes en pipelines de revisión automática.
- Asistente educativo offline: resolución de problemas de ciencia y matemáticas visuales (ScienceQA, MathVista) sin conexión, adecuado para entornos con conectividad limitada.

## Benchmarks y rendimiento

Resultados publicados en la model card (modo no-thinking, harness VLMEvalKit, media normalizada sobre 26 benchmarks):

| Modelo | Parametros | Document & OCR | Visual Perception | Reasoning & Knowledge | Instruction Following | Media global |
|---|---|---|---|---|---|---|
| VisionPsy2-850M | 0,85B | 77,8 | 67,5 | 63,6 | 73,2 | 69,30 |
| Qwen3.5-2B | 2,02B | 77,3 | 66,3 | 64,3 | 70,4 | 69,25 |
| LFM3-VL-2B | 1,92B | 76,4 | 69,1 | 59,6 | 70,4 | 68,36 |
| LFM2.5-VL-3B | 3B | no disponible | no disponible | no disponible | no disponible | 67,41 |
| MiniCPM-V-4.7-1B | 1,55B | 70,8 | 65,0 | 61,1 | 72,7 | 66,27 |
| InternVL3.5-2B | 2B | no disponible | no disponible | no disponible | no disponible | 65,00 |
| Gemma4-E4B | 4B | no disponible | no disponible | no disponible | no disponible | 64,17 |
| Qwen3.5-0.8B | 0,87B | 70,1 | 57,8 | 51,0 | 62,7 | 59,70 |
| InternVL3.5-1B | 1,06B | 68,3 | 55,8 | 52,9 | 61,7 | 58,90 |
| Gemma4-E2B-it | 2,30B | 60,3 | 55,3 | 54,0 | 71,8 | 57,63 |
| Perception-LM-1B | 1B | no disponible | no disponible | no disponible | no disponible | 54,08 |

Resultados individuales destacados en la comparativa intra-clase: DocVQA 95,55 (frente a 92,28 de Qwen3.5-0.8B y 92,67 de AndesVL-0.6B) y TextVQA 85,90 (frente a 79,52 de InternVL3.5-1B). La model card reporta una tasa de victoria del 100% (26/26) frente a rivales directos de su clase de peso.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,2 GiB de RSS pico en Samsung Galaxy S26+ a 512×512 (según model card); en bfloat16 los pesos ocupan aproximadamente 1,7 GB.
- GPU recomendadas: no especificadas en la información disponible; el modelo está orientado a dispositivos edge (iPhone 17, Galaxy S26+).
- Cabe en GPU de consumo: sí, por tamaño (menos de 1B parámetros); modelos como RTX 4090 o superiores pueden ejecutarlo con holgura, aunque no se aportan cifras concretas.
- Opciones de despliegue: Transformers, vLLM, llama.cpp (builds GGUF) y QVAC SDK.
- Latencia y throughput: TTFT de 0,22 s en iPhone 17 y 2,08 s en Galaxy S26+; decodificación de 98,4 tok/s en iPhone 17 y 74,9 tok/s en Galaxy S26+.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 26 benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisionPsy2-850M | 0,85B | 131.072 | 69,30 | Apache 2.0 | Hugging Face + GGUF |
| Qwen3.5-0.8B | 0,87B | no disponible | 59,70 | no disponible | Hugging Face |
| InternVL3.5-1B | 1,06B | no disponible | 58,90 | no disponible | Hugging Face |
| MiniCPM-V-4.7-1B | 1,55B | no disponible | 66,27 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son de evaluación interna del autor con harness propio; no se dispone de verificación independiente.
- No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos.
- Riesgo de alucinación visual inherente a los VLM; la model card reporta POPE F1 de 73,2, pero no se aportan análisis cualitativos de fallos.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá del inglés sin verificación.
- No se confirma soporte de tool calling ni de agentes multi-paso.
- El modo thinking no está documentado; las cifras corresponden a modo no-thinking.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3.5-0.8B) y de los componentes derivados.
- Las cifras de latencia y memoria corresponden a dispositivos concretos (iPhone 17, Galaxy S26+) y a resolución 512×512; pueden variar en otros hardware y resoluciones.

## Enlaces

- Hugging Face: https://huggingface.co/qvac/VisionPsy2-850M
- GGUF: https://huggingface.co/qvac/VisionPsy2-850M-GGUF
- Repositorio de código: https://github.com/tether-ai-research/qvac-visionpsy2
- Página de modelos de Tether AI Research: https://qvac.tether.io/models
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
