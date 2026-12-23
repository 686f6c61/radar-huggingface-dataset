# zoria-lm/Zoria-OCR

## Resumen

Zoria-OCR es un adaptador LoRA (r=16, α=32) publicado por zoria-lm sobre el modelo multimodal Zoria-BF16, a su vez derivado de google/gemma-4-31B-it. Su tarea es el reconocimiento de texto manuscrito ucraniano (HTR) y OCR documental: recibe una fotografía o escaneo de página y devuelve un JSON con la lista de regiones detectadas, su caja delimitadora, su tipo (handwritten, printed, formula, table, annotation, image, graph) y el texto transcrito, todo en una sola pasada.

El adaptador se entrenó con el split train del dataset RUKOPYS (Ukrainian Catholic University) más 5.000 páginas del split silver, sin usar nunca las páginas de test. En el benchmark oficial RUKOPYS test (382 páginas, harness 1.1.0, lado largo 1568 px) obtiene un Composite de 0,880 como modelo único y 0,893 integrado en un pipeline híbrido con D-FINE y TrOCR, superando a Claude Sonnet 5.5, Claude Opus 4.8 y GPT-6 Luna según la model card.

Es relevante porque ofrece OCR manuscrito de alta precisión para ucraniano con licencia Apache 2.0, un idioma con pocos recursos y escasa cobertura en modelos generalistas, y porque el adaptador es ligero (0,4 GB de repositorio) y se puede servir sobre el modelo base con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal image-text-to-text (base: gemma-4-31B-it vía Zoria-BF16) |
| Parametros totales | 31B en el modelo base + LoRA r=16 (α=32) sobre q_proj, o_proj, gate_proj, up_proj, down_proj |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 40.960 tokens (configuración de despliegue en vLLM con --max-model-len 40960); max_soft_tokens de imagen: 1120 |
| Tipos de cuantizacion | no disponible de forma explícita; los autores reportan resultados con la versión FP8 de zoria-lm/Zoria |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Zoria-OCR no es un modelo independiente, sino un adaptador PEFT/LoRA de rango 16 y α=32 con dropout 0,05 aplicado a las proyecciones q_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Zoria-BF16, que a su vez parte de google/gemma-4-31B-it. El modelo procesa la imagen de la página (lado largo 1568 px, hasta 1120 soft tokens) y genera la salida estructurada como texto en formato JSON de regiones.

El entrenamiento usó el split train de RUKOPYS (1282 páginas, tras retirar 48 páginas de dev usadas para seleccionar hiperparámetros) y 5000 páginas del split silver; parte del texto de silver fue generado con Gemini por los autores del dataset, y se eliminaron páginas silver cuyas líneas coincidían con páginas de dev. Las páginas de test no se usaron. Se entrenó en BF16 durante 2 épocas (silver solo en la primera), con learning rate 1e-4, batch efectivo de 8 y 946 pasos sobre una única A100 80GB. Las respuestas se ajustaron al formato de los prompts del leaderboard (spec-npx-geom, spec-nfrac-geom).

## Capacidades

- Reconocimiento de texto manuscrito ucraniano (HTR) y texto impreso (OCR) a partir de imágenes de página.
- Detección de regiones con caja delimitadora y clasificación en siete tipos: handwritten, printed, formula, table, annotation, image y graph.
- Salida estructurada en JSON con regiones, tipo y texto, en una sola pasada.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con prompts de geometría que incorporan dimensiones de página (W, H).
- Soporte de despliegue mediante API compatible con OpenAI en vLLM, incluyendo carga del adaptador LoRA.
- Modo de razonamiento desactivado en la configuración de referencia (reasoning off); la model card no describe un modo de thinking activo para esta tarea.
- Capacidad multilingüe limitada: el adaptador está entrenado y evaluado únicamente en ucraniano.
- No se documentan capacidades de tool calling, agentes ni generación de código.

## Casos de uso

- Digitalización de archivos históricos: el modelo procesa escaneos de documentos de archivo (0,867 de Composite en la categoría archivo del test de RUKOPYS) y devuelve regiones tipificadas, lo que permite indexar texto manuscrito antiguo para búsqueda y preservación.
- Corrección de dictados y cuadernos escolares: con 0,893 en la categoría dictados y 0,874 en escuela, puede transcribir páginas de cuaderno y separar anotaciones del texto principal para herramientas educativas.
- Procesamiento de trabajos universitarios: la categoría universidad obtiene 0,877; el modelo extrae texto, fórmulas y tablas de apuntes y exámenes para alimentar sistemas de gestión documental académica.
- Pipeline híbrido de alta precisión: combinado con el detector Hukyl/dfine-egret-x-rukopys para cajas de línea y el TrOCR eldrar/cyrillic-large-handwritten-uk-rykopys para líneas no leídas, alcanza 0,893 de Composite, adecuado para proyectos de digitalización masiva donde se prioriza la exactitud sobre la simplicidad.
- Extracción de formularios y tablas en documentos administrativos: la clasificación de regiones tipo table, formula y annotation permite enrutar cada bloque a un postprocesado específico (por ejemplo, parseo de tablas o renderizado de fórmulas).
- Servicio OCR como API: desplegado con vLLM y el adaptador LoRA, expone un endpoint compatible con OpenAI que acepta imagen y prompt de geometría, integrándose en aplicaciones web de subida de documentos.
- Análisis de layout documental: las cajas y tipos de región permiten reconstruir la estructura de la página (imágenes, gráficos, anotaciones) para visores de documentos o sistemas de accesibilidad.

## Benchmarks y rendimiento

Resultados en RUKOPYS test (scorer oficial rukopys-eval, harness 1.1.0, dataset v3.0, 382 páginas, lado largo 1568 px), verificados por el mantenedor del leaderboard:

| Sistema | Composite ↑ | DetF1 ↑ | ClassAcc ↑ | RegionCER ↓ | PageCER ↓ |
|---|---|---|---|---|---|
| Zoria OCR (modelo único) | 0,880 | 0,839 | 0,980 | 0,139 | 0,105 |
| Zoria OCR + D-FINE + TrOCR (híbrido) | 0,893 | 0,914 | 0,960 | 0,096 | 0,126 |

Composite = 0,15·DetF1 + 0,05·ClassAcc + 0,30·(1 − RegionCER) + 0,50·(1 − PageCER).

Desglose por fuente (modelo único / híbrido): archivo 0,867 / 0,887; dictados 0,893 / 0,918; escuela 0,874 / 0,873; universidad 0,877 / 0,874.

Según la model card, el modelo único (0,880) es la mejor opción abierta con el prompt estándar del leaderboard entre las que no vieron el test, por delante de Qwen3.8-Flash-Next (125B, 0,843), y supera a Claude Sonnet 5.5, Claude Opus 4.8 y GPT-6 Luna; el híbrido (0,893) supera además a Claude Opus 5.5 y Gemini 3 Flash. El mejor pipeline publicado anteriormente tenía 0,872.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB, pero la inferencia requiere cargar el modelo base de 31B parámetros.
- VRAM estimada: en BF16, alrededor de 62 GB solo para pesos (más overhead de activaciones y KV cache); en FP8, aproximadamente 31 GB de pesos. No hay cifras oficiales de VRAM publicadas.
- GPU recomendadas: los autores entrenaron en una A100 80GB; para inferencia en BF16 se necesita al menos una A100 80GB o H100; en FP8 puede caber en GPUs de 40-48 GB.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16 ni FP8 sin cuantización adicional; no se documentan pesos GGUF ni cuantizaciones de 4 bits.
- Despliegue: vLLM 0.33.0 con --enable-lora --max-lora-rank 16 y --mm-processor-kwargs '{"max_soft_tokens": 1120}', sobre la versión FP8 de zoria-lm/Zoria; el adaptador también es compatible con PEFT.
- Latencia y throughput: no disponibles; la model card solo indica que en 2 de las 382 páginas de test la respuesta se truncó por el límite de tokens (16384 en la ejecución de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento RUKOPYS (Composite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zoria-OCR (único) | 31B + LoRA r16 | 40.960 tokens | 0,880 | Apache 2.0 | Abierto en Hugging Face |
| Zoria-OCR + D-FINE + TrOCR | 31B + LoRA + detectores | 40.960 tokens | 0,893 | Apache 2.0 (adaptador) | Abierto (tres modelos) |
| Qwen3.8-Flash-Next | 125B | no disponible | 0,843 | no disponible | Abierto según la model card |
| Claude Sonnet 5.5 | no disponible | no disponible | inferior a 0,880 (sin cifra exacta) | Propietaria | API cerrada |
| Claude Opus 4.8 | no disponible | no disponible | inferior a 0,880 (sin cifra exacta) | Propietaria | API cerrada |
| GPT-6 Luna | no disponible | no disponible | inferior a 0,880 (sin cifra exacta) | Propietaria | API cerrada |

## Limitaciones y advertencias

- Errores en fórmulas complejas, tablas y caligrafía muy ilegible; la model card recomienda revisar manualmente el resultado en documentos importantes.
- La segmentación de líneas puede diferir de la referencia: dos líneas pueden fusionarse en una región o una línea dividirse en dos (DetF1 de 0,839 en el modelo único).
- En 2 de las 382 páginas de test la salida se truncó por el límite de tokens; páginas muy densas pueden requerir límites de generación mayores.
- El modelo solo cubre ucraniano; no hay evaluación en otros idiomas ni en texto latino.
- El adaptador depende del modelo base de 31B: los requisitos de cómputo son altos para un uso ocasional, y no hay versiones cuantizadas publicadas.
- Parte del texto de entrenamiento del split silver fue generado con Gemini, lo que puede introducir sesgos o errores heredados de ese modelo.
- Licencia Apache 2.0 para el adaptador; el dataset RUKOPYS se distribuye bajo CC BY 4.0 y el modelo base Gemma 4 tiene su propia licencia, por lo que conviene revisar las condiciones de uso comercial de la base.
- Riesgo de alucinación en regiones con poco contraste o ruido: el modelo puede transcribir texto inexistente, por lo que en producción se recomienda validación o umbral de confianza.
- No se han publicado datos de sesgos demográficos ni de robustez frente a dominios distintos de los cuadernos, dictados, documentos escolares, universitarios y de archivo del dataset RUKOPYS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zoria-lm/Zoria-OCR
- Modelo base Zoria-BF16: https://huggingface.co/zoria-lm/Zoria-BF16
- Modelo Zoria (FP8): https://huggingface.co/zoria-lm/Zoria
- Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Scorer rukopys-eval: https://huggingface.co/UkrainianCatholicUniversity/rukopys-eval
- Leaderboard RUKOPYS: https://huggingface.co/spaces/UkrainianCatholicUniversity/rukopys-leaderboard
- Detector D-FINE: https://huggingface.co/Hukyl/dfine-egret-x-rukopys
- TrOCR cirílico: https://huggingface.co/eldrar/cyrillic-large-handwritten-uk-rykopys
- Canal de Telegram: https://t.me/zoria_lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
