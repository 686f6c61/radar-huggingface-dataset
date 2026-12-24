# stdlogits/sprout

## Resumen

Sprout es una suite de tres modelos de lenguaje base densos de 853 millones de parámetros, de inicialización emparejada, desarrollada por Standard Logits como "organismos de interpretabilidad". Los tres comparten arquitectura, recuento de parámetros, inicialización y orden de datos de entrenamiento sobre DCLM (`HuggingFaceFW/dclm_100BT-shuffled`), y difieren únicamente en cómo se aplican las compuertas a sus capas de atención global GQA: GA (compuerta de salida), DGA (compuerta de salida más `SiLU(K)` antes de RMSNorm) y TGA (compuerta de salida más `SiLU(Q)` y `SiLU(K)` antes de RMSNorm).

La arquitectura es un híbrido de 16 capas con anchura `d_model` de 1536, organizado en cuatro celdas de 4 capas que combinan 12 capas de Gated DeltaNet (GDN) con 4 capas de GQA global sin codificación posicional (NoPE) en las posiciones L3, L7, L11 y L15. El objetivo es de interpretabilidad mecanicista: estudiar cómo la compuerta selectiva de `Q` y `K` alinea el espacio QK de GQA con su base de coordenadas sin degradar la pérdida de validación ni la precisión downstream.

La relevancia actual reside en que demuestra que es posible obtener "bases privilegiadas" nítidas en el espacio QK de atención mediante un cambio arquitectónico mínimo y sin coste apreciable en rendimiento. Los tres modelos se publican con telemetría completa de entrenamiento y evaluación, checkpoints intermedios y registros de log-probabilidades por documento bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer recurrente: 12 capas Gated DeltaNet (GDN) + 4 capas GQA global NoPE (L3, L7, L11, L15), 16 capas totales, ancho `d_model` 1536, 4 celdas de 4 capas |
| Parametros totales | 853.118.480 (densos, todos activos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) en los directorios `sprout-ga/`, `sprout-dga/`, `sprout-tga/`; safetensors no confirmado |
| Dimension de GDN | 16 cabezas × 128 dim de cabeza, convolución corta de anchura 4 |
| Dimension de GQA | 8 cabezas Q, 4 cabezas KV, 256 dim de cabeza, QK RMSNorm, compuerta de salida |
| FFN | SwiGLU denso, anchura oculta 6656 |
| Embeddings | GPT-NeoX no atados, vocabulario 50304 |
| Datos de entrenamiento | `HuggingFaceFW/dclm_100BT-shuffled`, mismo orden de documentos en las tres variantes |
| Checkpoints | 25× (17.5B tokens, `step=16,731`) y 50× (35.1B tokens, `step=28,370`), además de frontera pre-decay `step=12548` |
| Tamano del repositorio | 72,6 GB |

## Arquitectura y entrenamiento

Sprout es un modelo denso híbrido de 16 capas y `d_model` 1536, estructurado en cuatro celdas de 4 capas. Cada celda combina capas recurrentes de Gated DeltaNet (12 en total, con 16 cabezas de dimensión 128 y una convolución corta de anchura 4) con una capa de atención global GQA sin codificación posicional (NoPE) en las posiciones L3, L7, L11 y L15. Las capas GQA usan 8 cabezas Q y 4 cabezas KV de dimensión 256, con QK RMSNorm y compuerta de salida. El FFN es un SwiGLU denso de anchura oculta 6656 y los embeddings GPT-NeoX están desatados (vocabulario de 50304 entradas).

Las tres variantes comparten inicialización y orden de documentos sobre `HuggingFaceFW/dclm_100BT-shuffled`, difiriendo solo en la compuerta de las capas GQA: GA aplica únicamente compuerta de salida; DGA añade `SiLU(K)` antes de RMSNorm; y TGA añade `SiLU(Q)` y `SiLU(K)` antes de RMSNorm. El entrenamiento cubre dos horizontes documentados: 25× (17,5B tokens, `step=16,731`) y 50× (35,1B tokens, `step=28,370`), con checkpoints de frontera pre-decay en `step=12548` para continuación exacta. No se documentan fases de RLHF ni DPO; se trata de modelos base de preentrenamiento.

La innovación técnica principal es la alineación de base del espacio QK. En las tres variantes, las familias de unidades no GQA muestran bases privilegiadas fuertes (0,0 % de unidades muertas en 24 documentos de validación retenidos, 6144 tokens): curtosis mediana de 35–317 en neuronas MLP, 11–54 en GDN OV, 3,3–5,1 en GDN QK y 9–30 en GQA OV, frente a controles de rotación ortogonal aleatoria. Al compuertar `Q` y `K`, TGA obtiene curtosis medianas de hasta 6,82 en `Q` (capa L3) y reduce el desalineamiento rotacional, elevando `top5_dot` del 13–19 % de GA hasta el 19,6–39,5 % de TGA, todo ello sin degradar la pérdida de validación.

## Capacidades

- Generación de texto autoregresiva en inglés con ventana de 4096 tokens.
- Modelo base de preentrenamiento: no incluye ajuste por instrucciones ni modo conversacional.
- Razonamiento de sentido común y comprensión lectora de múltiples opciones: evaluado en HellaSwag, PIQA, ARC-E, ARC-C, Winogrande, BoolQ, OBQA, SciQ y LAMBADA.
- Capacidades de interpretabilidad mecanicista: bases privilegiadas en MLP, GDN y GQA, con métricas publicadas de curtosis y `top5_dot` por capa.
- Pares de características Q↔K directamente emparejados en canales de cabeza compartidos en la variante TGA.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Multilingüe: no disponible; solo inglés declarado.

## Casos de uso

- Investigación en interpretabilidad mecanicista: comparar las tres variantes de compuerta (GA, DGA, TGA) usando los registros de log-probabilidades por documento y las métricas de curtosis para estudiar cómo se forman las bases privilegiadas en capas de atención.
- Estudios controlados de ablación arquitectónica: al compartir inicialización, recuento de parámetros y orden de datos, las diferencias observadas pueden atribuirse únicamente al esquema de compuerta, lo que permite aislar el efecto de `SiLU(Q)` y `SiLU(K)`.
- Análisis de circuitos y características en GQA: TGA ofrece pares Q↔K emparejados en canales de cabeza compartidos, lo que facilita proyectos de localización causal y edición de características.
- Base para experimentos de alineación de base: el modelo sirve como sustrato para probar si las bases privilegiadas mejoran técnicas de diccionario disperso, SAE o visualización de neuronas.
- Docencia e investigación reproducible: los checkpoints intermedios y la telemetría completa permiten reproducir curvas de entrenamiento y evaluar técnicas de interpretabilidad sin coste de entrenamiento.
- Referencia para el diseño de arquitecturas híbridas recurrentes-atención: el 25 % de capas GQA global con NoPE y el 75 % de GDN constituyen un punto de partida con datos públicos de rendimiento downstream.
- Benchmarking interno de pipeline: los registros `figures/downstream-*/standard.{16731,28370}.json` permiten construir comparativas emparejadas de modelos pequeños sin volver a ejecutar evaluaciones.

## Benchmarks y rendimiento

Evaluación zero-shot (`acc_norm` cuando aplica, `acc` en caso contrario; se incluye también `ppl` en LAMBADA).

### Horizonte 25× (17,5B tokens, `step=16,731`)

| Modelo | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc / ppl) | Media 9 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout GA | 2,679 | 50,0 | 70,3 | 55,2 | 27,4 | 56,9 | 57,4 | 35,0 | 79,2 | 55,8 / 7,86 | 54,1 % |
| Sprout DGA | 2,679 | 50,8 | 71,5 | 53,9 | 27,6 | 53,4 | 52,3 | 34,2 | 78,3 | 56,1 / 7,96 | 53,1 % |
| Sprout TGA | 2,680 | 50,4 | 70,7 | 56,3 | 27,7 | 56,1 | 57,3 | 34,4 | 80,7 | 54,9 / 8,12 | 54,3 % |

### Horizonte 50× (35,1B tokens, `step=28,370`)

| Modelo | Val loss | HellaSwag | PIQA | ARC-E | ARC-C | Winogrande | BoolQ | OBQA | SciQ | LAMBADA (acc / ppl) | Media 9 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sprout GA | 2,597 | 55,5 | 72,7 | 58,2 | 29,7 | 57,2 | 59,0 | 36,0 | 82,3 | 59,6 / 6,66 | 56,7 % |
| Sprout DGA | 2,595 | 55,9 | 72,6 | 59,3 | 30,6 | 59,7 | 62,5 | 34,8 | 83,5 | 58,8 / 6,76 | 57,5 % |
| Sprout TGA | 2,596 | 55,0 | 72,5 | 58,9 | 29,3 | 59,4 | 59,1 | 35,8 | 83,2 | 58,3 / 6,84 | 56,8 % |

Diferencias emparejadas con varianza inversa combinada en las 9 tareas a 50×: DGA − GA `+0,41 ± 0,20 pp` (`z = +2,0`, 6/9 positivas); TGA − GA `-0,33 ± 0,20 pp` (`z = -1,7`, 4/9 positivas); TGA − DGA `-0,76 ± 0,20 pp` (`z = -3,8`, 1/9 positivas).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión FP16/BF16: aproximadamente 1,7 GB solo para pesos (853M × 2 bytes), más caché KV y activaciones; la cifra exacta no está publicada.
- En cuantización de 8 bits cabría en torno a 0,9 GB de pesos; en 4 bits, en torno a 0,45 GB. No se documentan formatos de cuantización disponibles en la información proporcionada.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4–8 GB de VRAM en FP16 debería poder ejecutar inferencia de un solo lote.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) con margen amplio para secuencias de hasta 4096 tokens, aunque la viabilidad exacta depende de la longitud de contexto y del soporte de las capas Gated DeltaNet.
- Opciones de despliegue: los checkpoints son PyTorch (`.pt`); no hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida GDN/GQA requeriría implementaciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Sprout GA/DGA/TGA | 853M (denso) | 4096 | MIT | Checkpoints PyTorch públicos en HF | Media 9 tareas 56,7–57,5 % a 50× |
| Qwen2.5-0.5B | 494M (denso) | 32.768 | Apache 2.0 | HF, vLLM, llama.cpp, Ollama | No comparable en la información disponible |
| Gemma 2 2B | 2.600M (denso) | 8192 | Gemma Terms of Use | HF, vLLM, Ollama | No comparable en la información disponible |
| SmolLM2-1.7B | 1.700M (denso) | 8192 | Apache 2.0 | HF, llama.cpp, Ollama | No comparable en la información disponible |

No se han publicado comparaciones directas con modelos de la misma categoría en la información disponible. La comparativa de los tres modelos Sprout entre sí se detalla en la sección de benchmarks.

## Limitaciones y advertencias

- Modelo base de preentrenamiento: no está ajustado para instrucciones ni diálogo; las respuestas directamente a preguntas serán completaciones de texto, no asistentes.
- Solo inglés declarado: el rendimiento en otros idiomas, incluido el castellano, no está evaluado ni soportado oficialmente.
- Ventana de contexto de 4096 tokens, corta en comparación con modelos contemporáneos de 32K o más.
- Riesgo de alucinación típico de un modelo de 853M y 35B tokens de entrenamiento, sin fase de alineación documentada (sin RLHF/DPO).
- Sesgos: no se documentan análisis de sesgo ni de toxicidad; el dataset DCLM es web filtrado y puede arrastrar sesgos de su fuente.
- La utilidad principal es de investigación en interpretabilidad, no de producción: los tres modelos están pensados como organismos de estudio y no como productos.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el autor no declara garantías ni soporte.
- Formato de pesos no confirmado como safetensors y arquitectura híbrida con Gated DeltaNet: el despliegue se complica en toolchains estándar que solo soportan transformers clásicos.
- La compuerta de salida y la compuerta de `Q`/`K` requieren implementación fiel para reproducir resultados; no se documenta si existe una rama `Transformers` oficial.
- Los números de benchmarks corresponden a checkpoints concretos (25× y 50×); el rendimiento en los checkpoints pre-decay no está tabulado.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/sprout
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/dclm_100BT-shuffled
- Directorios de variantes: `sprout-ga/`, `sprout-dga/`, `sprout-tga/` dentro del repositorio de Hugging Face
- Registros de evaluación: `figures/downstream-*/standard.{16731,28370}.json`
- Paper, blog y repositorio adicionales: no disponibles en la información proporcionada.
