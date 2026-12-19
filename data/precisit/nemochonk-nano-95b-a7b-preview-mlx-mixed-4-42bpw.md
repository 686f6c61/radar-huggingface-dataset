# precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw es una cuantización mixta de precisión del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario precisit en Hugging Face. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parámetros totales con 6,7B activos, ventana de contexto de 1M tokens y un codificador de visión Pixtral de 30 capas. Esta variante está optimizada para Apple Silicon mediante la librería MLX y reduce el checkpoint nativo de 58,94 GiB a 49,00 GiB, con un tamaño efectivo de 4,42 bits por parámetro.

La propuesta técnica clave es que mantiene los 56 expertos enrutados del MoE en su formato nativo QAT MXFP4 sin modificar, y aplica una asignación de bits guiada por sensibilidad (algoritmo SegKGB, de tres ejes: inglés, código y matemáticas) sobre la espina dorsal densa siempre activa. El resultado es una reducción de casi 10 GiB de memoria residente y un aumento de velocidad de decodificación del 78,5 % frente al checkpoint nativo, con una fidelidad medida de KL = 0,01616 nats y un 93,67 % de coincidencia top-1.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de casi 100B parámetros en un Mac de 64 GB de memoria unificada, algo inviable con el checkpoint nativo, que supera el límite de memoria cableada de 56 GiB en Apple Silicon. La cuantización está pensada para el ecosistema mlx-vlm con soporte de Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con codificador de visión Pixtral de 30 capas; 40 bloques con 32 capas de estado constante Gated Delta Product y 8 capas MQA DSA |
| Parametros totales | 95,2B (85,5B en expertos enrutados) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (hasta 512K con KV en BF16 o 1M con KV en Q8 en un Mac de 64 GB) |
| Tipos de cuantizacion | Mixta: MXFP4@32 en expertos enrutados, 4@128, 4@64, 5@64, 6@64 y 8@64 en la espina dorsal, 8@64 en el codificador de visión Pixtral; tamaño efectivo 4,42 bits/parámetro |
| Idiomas soportados | Inglés, francés, alemán, español, sueco, chino y japonés (según etiquetas de la model card) |
| Licencia | mistral-5-ecosystem (etiqueta `other` con archivo LICENSE.md) |
| Formato de pesos | safetensors (formato MLX), 12 shards, 2.242 tensores, 52.613.341.630 bytes (49,000 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 95,2B parámetros totales y 6,7B activos. La arquitectura combina 40 bloques, de los cuales 32 usan Gated Delta Product con estado constante (28,7 MB fijos en total) y solo 8 capas almacenan KV con MQA DSA (10,0 KiB/token en BF16 o 5,0 KiB/token en Q8). Esta estructura de estado híbrido es lo que permite alcanzar la ventana de contexto de 1M tokens con un presupuesto de memoria reducido. El codificador de visión es Pixtral de 30 capas.

El checkpoint nativo de Mistral ya almacena los 85,5B parámetros de expertos enrutados en MXFP4 QAT, pero mantiene la espina dorsal densa siempre activa (6,7B parámetros: lm_head, expertos compartidos, capas FFN densas, atención Gated Delta Product y DSA) en BF16/FP8, además de una torre de visión en BF16 de 3,11 GiB. Esta variante de precisit deja los 56 expertos enrutados byte a byte sin tocar en su MXFP4 nativo y cuantiza la torre de visión a 8@64, asignando el resto del presupuesto de bits mediante SegKGB, un método de cuantización minimax de tres ejes con seis sondas Rao-Blackwellizadas de KL-Fisher VJP y ponderación por margen de decisión (β = 1,0). Se mantienen sin cuantizar todas las normas, Conv1d, routers MoE, proyecciones de residuo ancho, indexadores dispersos DSA y parámetros de decaimiento/beta de Gated Delta Product.

## Capacidades

- Generación de texto conversacional en siete idiomas (inglés, francés, alemán, español, sueco, chino y japonés).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`, con valor "low" en las evaluaciones publicadas).
- Generación de código y matemáticas: los benchmarks reportados incluyen HumanEval (92,2 % pass@1) y GSM8K (98,0 %).
- Comprensión de imágenes mediante el codificador de visión Pixtral de 30 capas (pipeline image-text-to-text).
- Soporte de tool calling y function calling (etiqueta `tool-calling` en la model card).
- Contexto largo de hasta 1M tokens, con recuperación de aguja verificada a 64K en KV Q8.
- Capacidad multimodal imagen-texto a texto, con cuantización específica de la torre de visión a 8@64.
- Compatibilidad con el ecosistema mlx-vlm y soporte de Mistral 5.

## Casos de uso

- Asistente local en Mac de 64 GB: el modelo cabe residente en 49,00 GiB con unos 7,0 GiB de margen para KV, lo que permite ejecutar un MoE multimodal de 95B parámetros en hardware de consumo Apple Silicon sin conexión a la nube. Es adecuado porque el checkpoint nativo (58,94 GiB) supera el límite de memoria cableada de 56 GiB de estos equipos.
- Análisis de documentos extensos con imágenes: la ventana de 1M tokens y el codificador Pixtral permiten procesar informes, contratos o manuales técnicos con figuras y tablas en una sola pasada, con recuperación de información verificada a 64K.
- Generación y revisión de código en local: con 92,2 % en HumanEval y soporte de tool calling, puede integrarse en flujos de asistencia de programación sobre Apple Silicon, manteniendo los datos en el dispositivo.
- Razonamiento matemático asistido: el 98,0 % en GSM8K lo hace apto para resolución de problemas aritméticos y explicación paso a paso en aplicaciones educativas o de cálculo financiero.
- Agentes multi-paso con herramientas: el soporte de tool calling y el contexto largo permiten construir agentes que encadenan llamadas a APIs y consultas a bases de conocimiento extensas en una única sesión.
- Atención al cliente multilingüe: los siete idiomas soportados y la conversación multi-turno con contexto largo permiten gestionar diálogos prolongados con historial extenso sin truncar.
- Prototipado de investigación en visión-lenguaje: el pipeline image-text-to-text y la cuantización de la torre de visión a 8@64 facilitan experimentos de VLM en un portátil, con 4/4 sondas de visión superadas frente al modelo nativo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local vía MLX, es adecuado para sectores con restricciones de envío de datos a terceros.

## Benchmarks y rendimiento

Fidelidad exacta sobre 32.768 tokens frente al profesor nativo de 58,94 GiB (64 × 512 tokens por dominio):

| Dominio | PPL nativo | PPL 4,42bpw (Δ) | KL (nats) | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| `en` | 8,471 | 8,577 (+0,107) | 0,01793 | 92,17 % |
| `sv` | 4,869 | 4,911 (+0,042) | 0,01538 | 93,58 % |
| `code` | 3,146 | 3,156 (+0,010) | 0,01475 | 95,21 % |
| `recent2026` | 4,877 | 4,942 (+0,064) | 0,01656 | 93,73 % |
| **Global** | — | — | **0,01616** (p95 = 0,0569) | **93,67 %** |

Capacidades en vivo en Apple M5 Max de 128 GB con mlx 0.33.0, decodificación greedy:

| Métrica | Nativo (58,94 GiB) | Mixto 4,42bpw (49,00 GiB) | Mixto 3,52bpw (39,00 GiB) |
|---|---:|---:|---:|
| RAM de carga activa | 57,05 GiB | 49,00 GiB | 39,00 GiB |
| Prefill / decode 1K BF16-KV | 1.848,0 / 46,98 tok/s | 1.937,7 / 83,87 tok/s | 1.941,1 / 84,85 tok/s |
| Prefill / decode 16K Q8-KV | 1.474,8 / 43,11 tok/s | 1.483,0 / 70,74 tok/s | 1.482,7 / 71,17 tok/s |
| Prefill / decode 64K Q8-KV | 1.297,9 / 38,71 tok/s | 1.299,7 / 59,47 tok/s | 1.299,8 / 59,83 tok/s |
| Recuperación de aguja 64K Q8-KV | PASS | PASS | PASS |
| Sondas de visión Pixtral 30L | 4/4 | 4/4 (8@64) | 4/4 (4@64) |
| GSM8K (100, greedy) | 97,0 % (97/100) | 98,0 % (98/100) | 98,0 % (98/100) |
| HumanEval (64, pass@1) | 90,6 % (58/64) | 92,2 % (59/64) | 92,2 % (59/64) |

El tráfico activo por token de decodificación es de aproximadamente 3,53 GB/token, frente a los 8–10 GB/token de la espina dorsal nativa en BF16/FP8, lo que explica el aumento del 78,5 % en velocidad de decodificación.

## Requisitos de hardware

- VRAM/memoria unificada: 49,00 GiB residentes para el checkpoint de 4,42bpw; pico de 55,7 GiB con KV BF16 a 1K y 59,6 GiB con KV Q8 a 64K. El checkpoint nativo requiere 57,05 GiB residentes y llega a 68,2 GiB de pico a 64K, superando el límite de 56 GiB cableados de un Mac de 64 GB.
- Hardware objetivo: Apple Silicon con 64 GB de memoria unificada como mínimo para esta variante; las pruebas de rendimiento se hicieron en un Apple M5 Max de 128 GB.
- Margen de KV en un Mac de 64 GB: unos 7,0 GiB, suficientes para hasta 512K tokens con KV en BF16 o 1M tokens con KV en Q8.
- No está pensado para GPU NVIDIA: el formato es MLX y la librería es mlx, orientada exclusivamente a Apple Silicon.
- Opciones de despliegue: mlx-vlm con soporte de Mistral 5 (carga el checkpoint sin modificaciones). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible para esta variante.
- Latencia y throughput: 83,87 tok/s de decodificación a 1K con KV BF16, 70,74 tok/s a 16K y 59,47 tok/s a 64K con KV Q8 en M5 Max; prefill de aproximadamente 1.938, 1.483 y 1.300 tok/s respectivamente.
- Presupuesto de contexto: 32 de los 40 bloques usan estado constante Gated Delta Product (28,7 MB fijos en total), y solo 8 capas almacenan KV MQA DSA a 10,0 KiB/token en BF16 o 5,0 KiB/token en Q8.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw (esta variante) | 95,2B / 6,7B | 1M | mistral-5-ecosystem | Hugging Face, formato MLX, 49,00 GiB | Cuantización mixta para Apple Silicon; 83,87 tok/s a 1K en M5 Max |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (nativo) | 95,2B / 6,7B | 1M | mistral-5-ecosystem | Hugging Face, 58,94 GiB | Checkpoint de referencia en MXFP4+MXFP8+BF16; 46,98 tok/s a 1K en M5 Max; no cabe en Mac de 64 GB |
| NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw (variante del mismo autor) | 95,2B / 6,7B | 1M | mistral-5-ecosystem | Hugging Face, 39,00 GiB | Más agresiva en bits; 84,85 tok/s a 1K; mismo resultado en GSM8K y HumanEval según la tabla publicada |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: KL global de 0,01616 nats, con un 93,67 % de coincidencia top-1 frente al modelo nativo; no es una réplica exacta del profesor.
- Los benchmarks publicados son de alcance limitado: GSM8K con 100 ejemplos y HumanEval con 64 ejemplos en decodificación greedy, no evaluaciones exhaustivas.
- Las pruebas de rendimiento se hicieron en un Apple M5 Max de 128 GB; en un Mac de 64 GB el margen de KV baja a unos 7,0 GiB y el contexto máximo práctico depende de la precisión de KV elegida.
- El modelo está atado al ecosistema MLX y Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama en esta variante.
- La licencia `mistral-5-ecosystem` (etiqueta `other`) no está detallada en la información disponible; es necesario consultar el LICENSE.md del repositorio antes de cualquier uso comercial.
- El número de descargas es 0 y el modelo se creó el 19 de diciembre de 2026, por lo que no hay historial de uso en producción ni validación comunitaria.
- La cuantización de la torre de visión a 8@64 mantiene 4/4 sondas de visión, pero no se documentan evaluaciones de visión más amplias.
- El recuento de parámetros del repositorio no está verificado según la propia información de Hugging Face; las cifras de tamaño provienen de la model card y del tamaño del repositorio (52,6 GB).
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Visualización de la asignación de bits (TensorLens): https://tensorlens.dev/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw
- Imagen OG de asignación de bits: https://og.tensorlens.dev/latest/og-v1/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-4.42bpw.png
- Licencia (referenciada en la model card): LICENSE.md dentro del repositorio del modelo
