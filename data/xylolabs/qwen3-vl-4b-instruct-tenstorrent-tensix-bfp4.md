# Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4` es una exportación cuantizada y empaquetada en tiles del modelo visión-lenguaje `Qwen/Qwen3-VL-4B-Instruct`, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el runtime `tensix-runner`. No es un modelo nuevo: reproduce la arquitectura y los pesos de Qwen3-VL-4B-Instruct en formatos `bfloat4_b` y `bfloat8_b` propietarios de Tensix, lo que reduce el repositorio a 4,1 GB.

El paquete resuelve un problema de despliegue: llevar un modelo multimodal de 4B parámetros a hardware de inferencia sin GPUs (NPUs Tensix) con un nivel bajo de pérdida de calidad. Según la model card, la cuantización reparte MLP en `bfloat4_b`, atención en `bfloat8_b` y el resto en `bf16`, con una divergencia media de KL frente a BF16 de 0,0284. El modelo hereda el contexto nativo de 256K tokens de la familia Qwen3-VL y se distribuye bajo licencia Apache 2.0.

Es relevante porque combina tres piezas poco habituales: cuantización de bloques flotantes de 4 bits (BFP4) orientada a hardware, empaquetado en tiles nativos de Tensix y una cuantización multimodal que conserva el encoder visual y la torre de texto. No obstante, el repositorio solo declara los idiomas `en` y `ko` en sus etiquetas y el autor lo describe como proyecto comunitario no afiliado a Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) de la familia Qwen3-VL; variante densa, no MoE |
| Parametros totales | No disponible (el dato sin verificar del recuento del Hub no permite inferir el tamaño de los pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256.000 tokens nativos, ampliables a 1.000.000 según la model card de Qwen3-VL |
| Tipos de cuantizacion | MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en `bf16` (formato BFP de Tensix); el repo incluye la carpeta `bfp4-packed/` |
| Idiomas soportados | Declarados en el repositorio: `en`, `ko`. La model card upstream de Qwen3-VL menciona soporte de OCR en 32 idiomas, pero no figura como idioma declarado en este repo |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en tiles de Tensix (carpeta `bfp4-packed/`); admite desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-VL-4B-Instruct, tiene tres innovaciones arquitectónicas documentadas en la model card upstream: Interleaved-MRoPE, que reparte las frecuencias de embeddings posicionales entre tiempo, ancho y altura para el razonamiento sobre vídeo de horizonte largo; DeepStack, que fusiona características de varios niveles del ViT para mejorar el alineamiento entre imagen y texto; y alineamiento texto-marca temporal, que sustituye a T-RoPE para localizar eventos de vídeo con precisión de marca temporal. La versión Instruct admite además modo thinking opcional, tal como describe Qwen.

Sobre el entrenamiento del modelo base, la información proporcionada no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; la model card solo indica «broader, higher-quality pretraining». La intervención de Xylolabs es puramente de compresión y empaquetado: no hay fine-tuning, sino una cuantización de bloque con granularidad por capa (MLP a 4 bits, atención a 8 bits) y reordenación de los pesos al layout de tiles de Tensix, con una pérdida de fidelidad medida de 0,0284 de KL media frente a BF16.

## Capacidades

- Generación de texto y comprensión de imágenes en un flujo unificado (`image-text-to-text`).
- Comprensión de vídeo con razonamiento temporal y localización de eventos mediante marcas temporales.
- Percepción espacial: posiciones de objetos, puntos de vista y oclusiones; grounding 2D y 3D para razonamiento espacial y agentes encarnados.
- OCR ampliado a 32 idiomas en la versión upstream, con robustez ante baja luz, desenfoque y rotación.
- Razonamiento multimodal en STEM y matemáticas, con análisis causal y respuestas basadas en evidencia.
- Agentes visuales capaces de operar interfaces gráficas de escritorio y móvil: reconocimiento de elementos y llamada a herramientas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Modo thinking opcional mediante etiquetas think (propiedad del Qwen3-VL Instruct original).
- Ejecución sobre NPUs Tenstorrent mediante `tensix-runner` v0.2.0 o superior.

## Casos de uso

- Automatización de interfaces de escritorio y móvil: un agente visual que recibe capturas de pantalla, identifica elementos interactivos y encadena acciones; el modelo está diseñado específicamente para operar GUIs y llamar a herramientas.
- Extracción de estructura de documentos y OCR multilingüe: escaneos con baja luz, desenfoque o inclinación, con detección de jerarquía de documento, usando el soporte de OCR ampliado a 32 idiomas de la versión upstream.
- Análisis de vídeo largo en borde: con 256K tokens de contexto nativo y marcas temporales alineadas a texto, puede indexar vídeos de varias horas en un nodo con NPU Tensix sin GPU dedicada.
- Generación de código a partir de prototipos visuales: convertir una captura de una interfaz en HTML, CSS y JavaScript o en un diagrama Draw.io, útil en pipelines de diseño a código.
- Razonamiento sobre gráficos y tablas científicas: análisis causal sobre figuras de artículos en un hardware de bajo consumo de 75-205 W según el número de chips.
- Despliegue en entornos con restricciones de suministro de GPU: la ruta Blackhole p300c con 1 chip ofrece generación a 98-125 tok/s con 75-205 W de TDP, alternativa en nodos de borde o en centros de datos con NPUs Tensix.
- Clasificación y descripción de productos o flora y fauna: la mejora de pretrain multimodal apunta a reconocimiento amplio de entidades visuales, utilizable en catálogos y sistemas de campo.

## Benchmarks y rendimiento

La model card incluye medidas del camino de texto en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, reloj de fábrica, batch 1, decodificación trazada, MTP off, `ttnn 0.83.0`, 32/32 coincidencias greedy):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.264,75 | 98,00 | 81,92 | 98,45 | 75,3 | 0,765 |
| `bfp4-packed/` | 2 | 4.980,52 | 109,39 | 95,80 | 123,67 | 118,7 | 0,960 |
| `bfp4-packed/` | 4 | 5.789,30 | 125,93 | 113,82 | 145,88 | 204,7 | 1,403 |

Calidad de cuantización frente a BF16:

| Carpeta | Formatos | Tamaño (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | MLP `bfloat4_b`, atención `bfloat8_b`, resto `bf16` | 4,136 | 0,0284 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la información disponible. La model card upstream de Qwen3-VL enlaza gráficas comparativas de rendimiento multimodal y de texto puro, pero los valores numéricos no aparecen en la información suministrada.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c medido; Wormhole mencionado como marca registrada), no GPUs NVIDIA o AMD.
- Repositorio de pesos: 4,1 GB en total, cifra consistente con el paquete `bfp4-packed/` de 4,136 GB.
- VRAM estimada para inferencia: no disponible; el modelo no está pensado para GPU convencional. La versión BF16 original de Qwen3-VL-4B-Instruct, en cambio, exige aproximadamente 8-10 GB de memoria.
- Rendimiento medido en Blackhole: 75,3 W con 1 chip y 204,7 W con 4 chips; eficiencia de 0,765 J/token con 1 chip y 1,403 J/token con 4.
- Escalado con chips: tg128 sube de 98,00 tok/s (1 chip) a 109,39 (2) y 125,93 (4); la decodificación con 4096 tokens de contexto sube de 81,92 a 113,82 tok/s.
- Software: `tensix-runner` v0.2.0 o superior, `ttnn 0.83.0`, y `tensix-bfp-gptq` para desempaquetar a BF16.
- No cabe en GPU de consumo como tal: los pesos están empaquetados en tiles Tensix y requieren desempaquetado previo para usarse en otros backends; opciones de despliegue convencionales como vLLM, llama.cpp o Ollama no están documentadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Formato | Licencia | Notas |
|---|---|---|---:|---|---|---|
| Qwen3-VL-4B-Instruct (upstream) | 4B | 256K (1M ampliable) | GPU convencional | safetensors BF16 | Apache 2.0 | Referencia de calidad; sin cuantización BFP |
| Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4 | 4B (heredados) | 256K (1M ampliable) | Tensix NPUs | safetensors en tiles BFP4/BFP8 | Apache 2.0 | KL 0,0284 frente a BF16; 4,1 GB |
| Qwen3-VL-4B-Instruct-Tenstorrent-Tensix (variante no BFP4) | 4B | 256K | Tensix NPUs | empaquetado | Apache 2.0 | Mencionada en la ruta de descarga de la model card |

La búsqueda no devuelve valores de benchmarks de tareas de esta cuantización frente a otras alternativas, por lo que la comparativa se limita a parámetros, contexto, licencia y soporte de hardware.

## Limitaciones y advertencias

- Cobertura de idiomas declarada limitada a inglés y coreano; aunque el modelo base upstream menciona OCR en 32 idiomas, el tag de idiomas de este repositorio solo incluye `en` y `ko`.
- El repositorio no está afiliado a Tenstorrent Inc.; es un proyecto comunitario y el soporte depende de `tensix-runner` v0.2.0 o superior.
- Los pesos están empaquetados en tiles de Tensix: no son un checkpoint estándar de transformers utilizable directamente en vLLM o llama.cpp sin desempaquetar a BF16.
- Riesgo de alucinación en tareas de OCR y grounding 2D/3D durante la compresión a BF16 desde formatos BFP4/BFP8; la pérdida de 0,0284 de KL media puede concentrarse en capas concretas.
- Sin resultados de benchmarks de tareas (MMLU, HumanEval, OCRBench, etc.) publicados en el repositorio, la decisión de aplicar la cuantización BFP4 en producción debe respaldarse con evaluación propia.
- El aviso sobre el recuento de parámetros sin verificar del Hub impide derivar el tamaño real de los pesos originales.
- Licencia Apache 2.0 compatible con uso comercial, siempre que se respeten los avisos del `LICENSE` y `NOTICE` del repositorio.
- Las pruebas de rendimiento se han realizado en el camino de texto (batch 1, sin MTP); no hay datos publicados del camino de visión ni del modo thinking en este hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Run book del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias arXiv declaradas en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
