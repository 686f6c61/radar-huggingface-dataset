# yingchu83/CircuitRead

## Resumen

CircuitRead es un modelo vision-language especializado en la comprensión de esquemas de circuitos electrónicos. Desarrollado por Zhang Jianning (yingchu83), convierte imágenes de esquemáticos en grafos de circuito estructurados que preservan coordenadas: componentes, valores, coordenadas de pines y redes eléctricas. Está pensado para tareas downstream como trazado de nets, revisión de BOM y exportación a SPICE.

El sistema combina un modelo vision-language de 913,87 M de parámetros (basado en PaddleOCR-VL-1.8 con una rama nativa de topología de circuito) y codificación visual dispersa de 4,0 MP, junto con un frontend geométrico de 30,8 M de parámetros (U-Net de 10 canales a 1536 px con crossing pass-through, reconciliación de clústeres físicos y snapping de coordenadas). El entrenamiento requirió aproximadamente 20 horas de GPU A10 en preentrenamiento (240.000 ejemplos en 3 etapas) y unas 16 horas de H100 en postentrenamiento full-parameter en BF16.

Su relevancia radica en que aborda un dominio técnico concreto (EDA y OCR de esquemáticos) donde los modelos generalistas rinden peor: en el benchmark CircuitRead-Bench Mini 50 obtiene 84,80 de puntuación global frente a 82,90 de Gemini Neon o 77,90 de Qwen-4.0-Max, con un tiempo de ejecución de 2m 30s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (PaddleOCR-VL-1.8 + rama de topologia de circuito) + U-Net 10 canales (frontend geometrico) |
| Parametros totales | 913,87 M (VLM) + 30,8 M (U-Net) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 durante postentrenamiento) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CircuitRead es un sistema híbrido compuesto por dos módulos. El lector es un modelo vision-language de 913,87 M de parámetros construido sobre PaddleOCR-VL-1.8, al que se añade una rama nativa de topología de circuito y codificación visual dispersa de 4,0 MP. El frontend geométrico es una U-Net de 10 canales a 1536 px con crossing pass-through, que se acompaña de reconciliación de clústeres físicos y snapping de coordenadas para preservar la geometría del esquemático.

El entrenamiento se dividió en dos fases: preentrenamiento con aproximadamente 240.000 ejemplos en 3 etapas (unas 20 horas de GPU A10) y postentrenamiento multi-etapa full-parameter en BF16 (unas 16 horas de H100). El postentrenamiento incluyó refinamiento de la U-Net a 1536 px, SFT compacto component-first, GRPO on-policy con recompensa verificable y escalado a alta resolución de 4,0 MP. No se especifica en la información disponible si hubo RLHF o DPO convencionales; el uso de GRPO con recompensa verificable es la técnica de alineación documentada.

## Capacidades

- Conversión de imágenes de esquemáticos en grafos de circuito estructurados con componentes, valores, coordenadas de pines y redes eléctricas.
- Preservación de coordenadas (CoordEp 94,94 y CoordPairs 74,10 en el benchmark).
- Extracción de referencias (Refs, 98,81 de Micro-F1), valores (Values, 94,62), pines (Pins, 97,07) y nombres (Names, 83,23).
- Trazado de nets y extracción de redes eléctricas (Networks 68,40; Pairs 71,35).
- Exportación downstream a Markdown, HTML, SVG, BOM y SPICE (según el repositorio GitHub).
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento tipo thinking en la información disponible.

## Casos de uso

- Revisión automatizada de BOM: el modelo extrae referencias y valores de componentes del esquemático y los exporta a BOM, lo que permite validar listas de materiales frente al diseño antes de fabricación.
- Trazado de nets en verificación de diseño: al preservar coordenadas y redes eléctricas, permite reconstruir la conectividad y detectar nets abiertas o cortocircuitos en revisiones previas al layout.
- Exportación a SPICE para simulación: el pipeline genera borradores de netlist SPICE a partir de la imagen, útiles para simulaciones preliminares sin redibujar el esquemático.
- Digitalización de documentación heredada: convierte esquemáticos en papel o PDF escaneado en representaciones estructuradas consultables, con OCR especializado en símbolos y valores (Values 94,62 de Micro-F1).
- Indexación y búsqueda de bibliotecas de esquemáticos: al producir grafos con nombres de componentes y valores, se pueden indexar grandes repositorios para búsqueda semántica de circuitos.
- Asistencia en migración de diseños: la salida SVG/HTML permite comparar visualmente el esquemático original con el reconstruido para detectar discrepancias en procesos de rediseño.
- Control de calidad en pipelines EDA: integrado como paso previo a la importación en herramientas CAD, valida que los componentes y pines extraídos coinciden con la intención del diseño.

## Benchmarks y rendimiento

CircuitRead-Bench Mini 50 (50 esquemáticos reales, 8 dominios de ingeniería, 5.000 remuestreos bootstrap, semilla 42):

| Modelo | Ajuste / esfuerzo | Harness | Válidos | Global (IC 95%) | Sin Geom | Tiempo | Coste |
|---|---|---|---|---|---|---|---|
| CircuitRead | 4.0 MP Sparse | Pipeline dedicado | 50/50 | 84,80 [81,56; 88,30] | 84,84 | 2m 30s | — |
| Gemini Neon | — | Gemini App | 50/50 | 82,90 [79,93; 85,58] | 89,05 | 41m 46s | — |
| Qwen-4.0-Max | Extra High | Qoder CN | 50/50 | 77,90 [74,77; 80,80] | 86,17 | 1h 23m | ~¥35,31 |
| Gemini Helium | — | Gemini App | 50/50 | 77,03 [72,88; 80,66] | 84,89 | < 20m | — |
| DeepSeek-V4.1-Flash-1214 | Max | DeepSeek Harness | 48/50 | 70,35 [66,59; 73,85] | 78,11 | 51m 30s | ¥5,27 |
| GLM-5.4 | Highest | ZCode Desktop | 35/50 | 49,17 [38,79; 59,30] | 54,21 | 2h 29m | ~¥75,93 |
| Tencent Hunyuan Hy4 Flash | High | WorkBuddy | 46/50 | 38,71 [34,03; 43,71] | 42,92 | 26m 18s | 15,19 créditos |

Micro-F1 por métrica (%): Refs 98,81 · Values 94,62 · Pins 97,07 · Networks 68,40 · Pairs 71,35 · Names 83,23 · CoordEp 94,94 · CoordPairs 74,10.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,0 GB en safetensors, lo que sugiere que la inferencia en BF16 puede requerir del orden de 4-6 GB de VRAM considerando activaciones y el frontend U-Net a 1536 px.
- GPU recomendadas: el autor documenta entrenamiento en A10 y H100; para inferencia se requiere GPU CUDA (Python 3.10+, torch>=2.5.1).
- Compatibilidad con GPU de consumo: no se especifica; por tamaño (≈945 M de parámetros totales) es plausible en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: el quickstart usa un script propio (`weights/infer.py`) con transformers==5.13.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el benchmark, el pipeline completo procesa 50 esquemáticos en 2m 30s (aproximadamente 3 s por imagen).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Global (Mini 50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CircuitRead | 913,87 M + 30,8 M | no disponible | 84,80 | Apache 2.0 | Hugging Face + GitHub |
| Gemini Neon | no disponible | no disponible | 82,90 | propietaria | Gemini App |
| Qwen-4.0-Max | no disponible | no disponible | 77,90 | propietaria | Qoder CN |
| DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | 70,35 | propietaria | DeepSeek Harness |

La comparativa se limita al benchmark publicado por el autor; no hay datos de parámetros, contexto ni licencia de los modelos propietarios comparados en la información disponible.

## Limitaciones y advertencias

- El modelo solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- Las métricas de redes eléctricas (Networks 68,40) y pares (Pairs 71,35) son notablemente inferiores a las de referencias y pines, lo que indica mayor riesgo de error en el trazado de conectividad.
- El benchmark CircuitRead-Bench Mini 50 está publicado por el propio autor; no hay validación independiente en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de PaddleOCR-VL-1.8, cuyas condiciones de licencia no se detallan en la información proporcionada.
- El despliegue requiere GPU CUDA y versiones específicas de dependencias (transformers==5.13.1, torch>=2.5.1); no hay soporte documentado para runtimes de inferencia habituales como vLLM u Ollama.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un modelo recién publicado sin adopción contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/yingchu83/CircuitRead
- GitHub: https://github.com/ZhangJ83/circuit-read
- Benchmark: https://github.com/ZhangJ83/circuit-read-bench#circuitread-bench-mini-50-排行榜
- Contacto: zhangjn83@mail2.sysu.edu.cn
