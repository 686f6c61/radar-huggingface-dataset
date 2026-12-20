# orca-zhang/SonicJev-27B

## Resumen

SonicJev-27B es un modelo multimodal de decisión y enrutamiento de herramientas (tool routing) desarrollado por orca-zhang, obtenido por destilación del modelo Cloudflare/clef-2 (57B) sobre la base Qwen/Qwen3.5-27B mediante fine-tuning. Su propósito no es generar texto libre, sino evaluar en una sola pasada de forward una entrada compuesta de texto, estado estructurado, imagen o vídeo de 4 fotogramas y emitir probabilidades calibradas sobre 24 vías de decisión (cabecera de lectura lineal `tool-route.json`), eliminando la latencia de decodificación token a token que consumen los LLM tradicionales al elegir una herramienta o clasificar una entrada.

El modelo pesa 26.895.998.464 parámetros (aproximadamente 27B) y se distribuye también en cuantizaciones GGUF comprimidas con la técnica SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), que combina energía de activación `imatrix` con priors de sensibilidad arquitectónica para producir variantes `IQ4_XS`, `IQ3_XS` e `IQ2_XS`. La variante de 27B publicada ocupa 10.123,1 MiB en GGUF `IQ2_XS` más 884,6 MiB de `mmproj`, y corre sobre `llama.cpp` y `llama-server` upstream sin parches de runtime.

Es relevante ahora porque propone un patrón distinto al habitual: sustituir la generación de JSON o prosa para enrutar herramientas por una lectura lineal de una sola pasada con latencias de milisegundos, lo que resulta atractivo para guardrails, clasificación multimodal y orquestación de agentes en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en Qwen3.5-27B con cabecera de lectura lineal de 24 vías (`tool-route.json`) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `IQ2_XS` (variante 27B publicada); el proyecto usa `IQ4_XS`, `IQ3_XS` e `IQ2_XS` según tamaño |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

SonicJev parte de Qwen/Qwen3.5-27B como modelo base (relación `finetune`) y se entrena mediante destilación supervisada desde Cloudflare/clef-2 (57B), usando las distribuciones de probabilidad suaves del profesor como objetivo en cuatro dominios: enrutamiento de herramientas, clasificación general y guardrails, clasificación de visión y razonamiento temporal sobre vídeo de 4 fotogramas. La innovación principal es la cabecera de lectura lineal de 24 vías: en lugar de generar tokens, el modelo evalúa la entrada completa en un único forward pass y devuelve probabilidades calibradas, eliminando la latencia de salida asociada a la decodificación autoregresiva.

La compresión se realiza con SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), que emplea la energía de activación calculada con `imatrix` junto con priors de sensibilidad por capa (`scripts/auto_quant_plan.py`) para asignar precisiones mixtas sin degradar la calibración de la cabecera de lectura. El resultado son GGUF compatibles con el formato `qwen35` upstream, ejecutables en `llama.cpp` y `llama-server` sin modificaciones del runtime. No se han publicado detalles sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Enrutamiento de herramientas (tool routing) en una sola pasada con probabilidades calibradas sobre 24 vías.
- Clasificación general y guardrails (evaluado en AG News, SST2, BBH, Financial PhraseBank, JudgeBench, RAGTruth, WinoGrande, JevBench, Banking77, MASSIVE 1.1 y DAIR Emotion).
- Clasificación de imágenes (evaluado en `beans` y `cifar10`).
- Razonamiento temporal sobre vídeo de 4 fotogramas.
- Entrada multimodal texto + imagen + vídeo (`image-text-to-text`).
- Capacidad multilingüe: inglés y chino declarados; evaluación zero-shot en `sib200` sobre 20 idiomas con 100,0% de acierto en la variante 27B (según la tabla publicada para 0.8B/2B/4B, con 93,0%/100,0%/100,0%).
- Modo de decisión de baja latencia (sin generación de tokens de salida).
- No se documenta soporte de tool calling generativo clásico ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo recibe la consulta del usuario y el estado estructurado de la conversación y devuelve la herramienta adecuada con probabilidad calibrada en un único forward pass, lo que reduce la latencia de orquestación a decenas de milisegundos frente a la generación de JSON.
- Guardrails y moderación en producción: clasifica entradas de texto e imagen en categorías de riesgo o políticas, con la ventaja de que la cabecera lineal permite umbrales de confianza ajustables sin depender de la fluidez del texto generado.
- Clasificación de imágenes en pipelines de contenido: etiqueta imágenes (evaluado en `beans` y `cifar10` con 100,0% en la variante 27B) para moderación, catalogación o filtrado previo antes de invocar modelos generativos más costosos.
- Análisis temporal de vídeo corto: con 4 fotogramas por entrada, detecta cambios o eventos temporales para alertas de seguridad, control de calidad en líneas de producción o verificación de acciones.
- Clasificación de intenciones y emoción en atención al cliente: las suites MASSIVE 1.1 (88,0%) y DAIR Emotion (68,0%) muestran su uso para enrutar tickets y detectar tono emocional antes de escalar a un agente humano o a un LLM generativo.
- Evaluación de fidelidad en sistemas RAG: la suite RAGTruth (68,0%) indica que puede actuar como filtro para detectar respuestas no fundamentadas antes de mostrarlas al usuario.
- Clasificación financiera y de sentimiento: Financial PhraseBank (74,0%) y AG News (98,0%) lo hacen adecuado para triaje de noticias y documentos financieros en pipelines de ingesta.

## Benchmarks y rendimiento

### Benchmarks multimodales y de enrutamiento

| Modelo | Base | Cuantización SLIM-Q | Tamaño GGUF | `mmproj` | Throughput (`llama-bench`) | Tool-Route (`eval.json`) | General (`ag_news`+`sst2`) | Vision (`beans`+`cifar10`) | Video temporal (4 fotogramas) |
|---|---|---|---|---|---|---|---|---|---|
| SonicJev-0.8B | Qwen3.5-0.8B | `IQ3_XS` | 427,5 MiB | 195,5 MiB | L4 `pp256/tg32`: 18.107,5 / 297,9 tok/s | 7/11 (63,6%) | 16/20 (80,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| SonicJev-2B | Qwen3.5-2B | `IQ4_XS` | 1.173,4 MiB | 637,3 MiB | L4 `pp256/tg32`: 10.579,4 / 168,7 tok/s | 9/11 (81,8%) | 18/20 (90,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| SonicJev-4B | Qwen3.5-4B | `IQ4_XS` | 2.483,2 MiB | 641,3 MiB | L4 `pp256/tg32`: 4.930,1 / 83,3 tok/s | 10/11 (90,9%) | 19/20 (95,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| SonicJev-9B | Qwen3.5-9B | `IQ3_XS` | 4.097,8 MiB | 875,6 MiB | A100 `pp512`: 4.020,6 tok/s | 11/11 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| **SonicJev-27B** | Qwen3.5-27B | `IQ2_XS` | 10.123,1 MiB | 884,6 MiB | A100 CUDA (sin cifra publicada) | 11/11 (100,0%) | 19/20 (95,0%) | 20/20 (100,0%) | 20/20 (100,0%) |

### 10 suites de decisión (`n=50` por suite)

| Modelo | BBH | Financial PhraseBank | JudgeBench | RAGTruth | WinoGrande | JevBench (hard) | Banking77 | MASSIVE 1.1 | AG News | DAIR Emotion |
|---|---|---|---|---|---|---|---|---|---|---|
| Original Jev (publicado) | 94,3% | 77,0% | 78,6% | 77,3% | 90,7% | 74,1% | 80,3% | 81,7% | 91,0% | 48,0% |
| SonicJev-0.8B (`IQ3_XS`) | 45,8% | 32,0% | 44,0% | 38,0% | 50,0% | 26,0% | 32,0% | 56,0% | 90,0% | 82,0% |
| SonicJev-2B (`IQ4_XS`) | 60,4% | 48,0% | 70,0% | 44,0% | 52,0% | 22,0% | 42,0% | 54,0% | 98,0% | 46,0% |
| SonicJev-4B (`IQ4_XS`) | 54,2% | 62,0% | 74,0% | 38,0% | 62,0% | 24,0% | 22,0% | 72,0% | 94,0% | 60,0% |
| SonicJev-9B (`IQ3_XS`) | 64,6% | 62,0% | 80,0% | 40,0% | 66,0% | 24,0% | 22,0% | 84,0% | 98,0% | 62,0% |
| **SonicJev-27B (`IQ2_XS`)** | 72,9% | 74,0% | 72,0% | 68,0% | 82,0% | 34,0% | 34,0% | 88,0% | 98,0% | 68,0% |

### Comparativa de latencia (máquina común: CPU de 8 hilos y RTX 4060)

| Modelo | Tamaño en disco | CPU 8 hilos `p50` | RTX 4060 CUDA `p50` | Latencia vs. SonicJev-0.8B (CPU / GPU) | Tool-Route (`eval.json`) | General (20) | Compatibilidad y modalidades |
|---|---|---|---|---|---|---|---|
| SonicJev-0.8B (`IQ4_XS`) | 495,0 MiB | 169,9 ms/req | 17,19 ms/req | 1,00x / 1,00x | 8/11 (72,7%) | 18/20 (90,0%) | GGUF `qwen35` upstream; texto + imagen + vídeo (A100 `llama-bench`: `pp256=12.635,3`, `tg32=475,0` tok/s) |
| SonicJev-2B (`IQ3_XS`) | 1.020,6 MiB | 245,1 ms/req | 33,11 ms/req | 1,44x / 1,93x más lento | 10/11 (90,9%) (GGUF) | 16/20 (80,0%) | GGUF `qwen35` upstream; texto + imagen + vídeo |
| SonicJev-4B (`IQ3_XS`) | 2.063,4 MiB | 562,4 ms/req | 62,42 ms/req | no disponible (tabla truncada) | no disponible | no disponible | GGUF `qwen35` upstream; texto + imagen + vídeo |

No se han publicado resultados de latencia para la variante 27B en CPU ni en RTX 4060 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante 27B en `IQ2_XS` ocupa 10.123,1 MiB (~9,9 GiB) de pesos GGUF más 884,6 MiB (~0,86 GiB) de `mmproj`, lo que sitúa el requisito mínimo en torno a 11-12 GiB de VRAM si se carga el proyector multimodal.
- GPU recomendadas: A100 o H100 para servidores de producción; en consumer GPU, modelos de 12-16 GiB (RTX 4070 Ti Super, RTX 4080, RTX 4090) pueden alojar la variante 27B `IQ2_XS` con el `mmproj`, y la RTX 4060 (8 GiB) no tiene margen suficiente para esta variante (la comparativa de latencia con RTX 4060 solo cubre 0.8B, 2B y 4B).
- Cabe en consumer GPU: sí, en tarjetas de 12 GiB o superiores con la cuantización `IQ2_XS`; en 8 GiB no se recomienda.
- Opciones de despliegue: `llama.cpp` y `llama-server` upstream (formato GGUF `qwen35` sin parches), y `transformers` con safetensors para la versión sin cuantizar.
- Latencia y throughput estimados: no disponibles para la variante 27B; en modelos hermanos, la 9B alcanza 4.020,6 tok/s de `pp512` en A100 y la 0.8B 12.635,3 tok/s de `pp256` en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-Route (`eval.json`) | General (20) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SonicJev-27B (`IQ2_XS`) | ~27B | no disponible | 11/11 (100,0%) | 19/20 (95,0%) | Apache 2.0 | Hugging Face, GGUF en `llama.cpp` |
| SonicJev-9B (`IQ3_XS`) | ~9B | no disponible | 11/11 (100,0%) | 20/20 (100,0%) | Apache 2.0 | Hugging Face, GGUF en `llama.cpp` |
| SonicJev-4B (`IQ4_XS`) | ~4B | no disponible | 10/11 (90,9%) | 19/20 (95,0%) | Apache 2.0 | Hugging Face, GGUF en `llama.cpp` |
| Original Jev (Cloudflare/clef-2, 57B) | 57B | no disponible | no disponible | no disponible | no disponible | Referencia de destilación; no es un modelo abierto comparable directamente |

La comparativa relevante es dentro de la propia familia SonicJev: la variante 9B iguala o supera a la 27B en las suites de enrutamiento y generales con menos de la mitad de tamaño en disco (4.097,8 MiB frente a 10.123,1 MiB), mientras que la 27B mejora en BBH (72,9% frente a 64,6%), WinoGrande (82,0% frente a 66,0%), RAGTruth (68,0% frente a 40,0%) y Financial PhraseBank (74,0% frente a 62,0%).

## Limitaciones y advertencias

- El modelo está especializado en decisión y enrutamiento, no en generación de texto libre; no debe usarse como LLM conversacional general.
- Los resultados en JevBench (hard) son bajos en toda la familia (34,0% en la 27B, 24,0% en la 9B), lo que indica dificultad en casos adversariales de enrutamiento.
- Banking77 (34,0%) y JevBench (34,0%) muestran un rendimiento limitado en clasificación de intenciones bancarias y casos difíciles, por debajo del Original Jev (80,3% y 74,1%).
- La cuantización `IQ2_XS` de la variante 27B es agresiva; aunque SLIM-Q preserva la calibración de la cabecera de lectura, puede degradar ligeramente tareas de razonamiento (BBH 72,9% frente a 94,3% del Original Jev).
- Idiomas soportados declarados: inglés y chino; el resto de idiomas no están garantizados aunque la evaluación `sib200` sobre 20 idiomas reporte buenos resultados en las variantes pequeñas.
- No se han publicado datos sobre sesgos, alucinación en modo generativo ni comportamiento fuera de las suites evaluadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el cumplimiento de la licencia del modelo base Qwen3.5-27B.
- La información de la model card está parcialmente truncada (la tabla de latencia se corta en la fila de 4B), por lo que faltan datos de rendimiento de la variante 27B en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-27B
- Hugging Face (variante 2B): https://huggingface.co/orca-zhang/SonicJev-2B
- GitHub: https://github.com/orca-zhang/SonicJev
- README en chino: https://github.com/orca-zhang/SonicJev/blob/master/README_zh.md
- Licencia: https://github.com/orca-zhang/SonicJev/blob/master/LICENSE
- ModelScope: https://modelscope.cn/models/orcazhang/SonicJev-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
