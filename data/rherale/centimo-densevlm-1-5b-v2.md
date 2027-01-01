# RHerAle/Centimo-DenseVLM-1.5B-v2

## Resumen

Centimo-DenseVLM-1.5B-v2 es un modelo de visión-lenguaje (VLM) denso de 1.543 millones de parámetros, desarrollado por Ricardo Heredia Alessandrello (investigador independiente, Barcelona) y publicado en Hugging Face bajo el ID `RHerAle/Centimo-DenseVLM-1.5B-v2`. Combina el backbone de lenguaje `Qwen/Qwen2.5-1.5B-Instruct` con el codificador visual `google/siglip2-so400m-patch16-512` mediante el proyector MLP `d1omni_v` de `llama.cpp`, especializado en OCR de tickets y comprensión de documentos en español e inglés.

El modelo está diseñado para despliegue en el borde (edge AI): se distribuye en formato GGUF cuantizado (`Q4_K_M` para el backbone y `q8_0` para el proyector visual), ocupa 1,46 GiB en disco y alcanza un pico de RAM de 2,32 GiB en inferencia C++ pura sobre CPU x86, con una velocidad de decodificación de 16,97 tok/s en modo greedy. Es relevante para desarrolladores que necesitan extracción estructurada de datos de recibos en entornos con recursos limitados, sin GPU dedicada.

El modelo forma parte de la familia Centimo, donde actúa como control denso iso-encoder frente a la variante ternaria `Centimo-BitVLM-2B-v2`, compartiendo exactamente el mismo esquema de entrenamiento y dataset para permitir comparaciones controladas de rendimiento entre cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-1.5B-Instruct) + codificador visual SigLIP2-so400m-patch16-512 + proyector MLP d1omni_v |
| Parametros totales | 1.543.714.304 (backbone de lenguaje; el codificador visual se suma aparte en mmproj) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (según la configuración de evaluación; contexto nativo de Qwen2.5 hasta 128K) |
| Tipos de cuantizacion | Backbone: Q4_K_M (4 bits); proyector visual: q8_0 (8 bits) |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision-language estándar en la que un codificador visual SigLIP2 (`so400m-patch16-512`) procesa la imagen y su salida se proyecta mediante el proyector MLP `d1omni_v` (con unshuffle de píxeles 2x2) al espacio del backbone de lenguaje Qwen2.5-1.5B-Instruct. El entrenamiento replicó exactamente el mismo esquema que la variante ternaria `Centimo-BitVLM-2B-v2` para mantener el control experimental: 1.000 pasos de Stage-0 con normalización de escala `SGE-PA` sobre 16.000 tiles sintéticos, 200 pasos de warmup del proyector y 4.000 pasos de Stage-2 sobre 16.000 ejemplos.

El dataset de Stage-2 mezcló un 30% de tickets públicos de CORD-v2 (train) con un 70% de tickets sintéticos en español, sin incluir fotos reales de tickets españoles en entrenamiento. En la exportación se fusionaron 196 tensores LoRA del modelo de lenguaje y los 6 tensores LoRA superiores del codificador SigLIP2 en los pesos base antes de cuantizar el backbone a `Q4_K_M` y el proyector a `q8_0`.

## Capacidades

- Generación de texto y extracción estructurada de datos a partir de imágenes de tickets y documentos.
- OCR de recibos con salida en JSON compacto validado mediante esquema (gramática GBNF de 9 reglas para tickets españoles).
- Comprensión de documentos (document understanding) orientada a datos tabulares y campos como comercio, total, artículos, cantidades y precios.
- Soporte de conversación multi-turno y formato conversacional (pipeline `image-text-to-text`).
- Capacidades multilingües limitadas a español e inglés.
- Fundamento visual (visual grounding): el modelo muestra sensibilidad a la correspondencia entre ítems OCR ocultos y sus valores, con tasas de acierto del 60,9% / 29,5% frente a 2,6% / 0,0% en ítems intercambiados.
- Compatible con endpoints y despliegue en llama.cpp (incluye etiquetas de chat vía `--jinja`).

## Casos de uso

- Extracción de tickets en puntos de venta (POS) con CPU only: el modelo cabe en 1,46 GiB en disco y 2,32 GiB de RAM pico, lo que permite ejecutarlo directamente sobre terminales de tienda sin GPU, generando JSON compacto con campos de comercio, total y artículos.
- Digitalización de archivos de gastos en pymes: procesamiento por lotes de fotos de recibos para generar registros estructurados contables, usando la gramática GBNF para garantizar un 97,01% de JSON válido.
- Análisis de gastos en aplicaciones móviles o embebidas: el modelo puede integrarse en apps de finanzas personales que capturan tickets con la cámara del móvil y extraen ítems, cantidades y precios localmente.
- Automatización de contabilidad con reconciliación: con un 77,61% de coincidencia exacta en total y un 16,42% de reconciliación en el conjunto ES67, es adecuado para flujos donde se prioriza validación estructurada sobre precisión perfecta.
- Investigación comparativa de cuantizaciones: sirve como control denso iso-encoder para evaluar el impacto de técnicas ternarias (BitVLM) manteniendo constantes arquitectura, dataset y esquema de entrenamiento.
- Clasificación de ítems de ticket por categoría (cat_id 0..14): el esquema JSON incluye categorización de artículos, útil para informes de gasto por tipo de producto.
- Procesamiento de documentos con requisitos estrictos de privacidad: al ejecutarse 100% localmente en llama.cpp sin llamadas a APIs externas, cumple con escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

Evaluación C++ nativa con `llama-mtmd-cli` (N = 67 tickets españoles reales, decodificación greedy, 8 hilos CPU x86):

| Metrica | Valor |
|---|---|
| Disco | 1,46 GiB |
| RAM pico | 2,32 GiB |
| Tiempo mediano de pared | 50,7 s |
| Decodificación mediana | 16,97 tok/s |
| JSON válido | 97,01% |
| Price F1 | 59,77% |
| NP-F1 | 27,51% |
| Total Exact | 77,61% |
| Reconciliado | 16,42% |

Métricas PyTorch GPU (media ± desviación estándar de 2 semillas, {42, 123}):

| Benchmark | Metrica | Valor |
|---|---|---|
| CORD-v2 test (N = 100) | Price F1 / NP-F1 | 78,31 ± 1,92% / 65,81 ± 2,84% |
| ES 67 real (N = 67) | Price F1 / NP-F1 | 56,80 ± 1,49% / 28,12 ± 0,26% |
| ES 67 real (N = 67) | Total Exact | 76,12 ± 0,00% |
| Supermercado (N = 48) / No supermercado (N = 19) | NP-F1 | 29,96 ± 0,52% / 23,48 ± 2,23% |
| Ítems de catálogo sintético (n = 68) / Ítems no vistos (n = 220) | NP-F1 | 46,40 ± 1,53% / 19,63 ± 0,59% |
| Visual grounding, 2 ítems OCR ocultos (N = 39) | Drop-Price / Drop-NP (Coincidencia vs Intercambio vs Blanco) | 60,9 / 29,5% vs 2,6 / 0,0% vs 0,0 / 0,0% |
| Visual grounding, total oculto + 1 ítem (N = 51) | Drop-Price / Drop-NP (Coincidencia vs Intercambio vs Blanco) | 52,9 / 29,4% vs 4,9 / 0,0% vs 0,0 / 0,0% |

Respecto al checkpoint PyTorch GPU seed-42, la build C++ desplaza Price F1 en +1,92 pp (p = 0,3268) y NP-F1 en -0,80 pp (p = 0,6833). En el benchmark ABBA intercalado de 20 tickets, las ejecuciones sin restricciones y con GBNF producen idénticos JSON válido, Price F1 y NP-F1 (delta = 0,00 pp, p = 1,0000).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explícita de GPU; el modelo se evalúa en CPU (pico de RAM 2,32 GiB).
- GPU recomendadas: no disponible (no se han publicado resultados de evaluación en GPU para esta build cuantizada).
- Cabida en GPU de consumo: con 1,46 GiB en disco, cabe holgadamente en cualquier GPU con más de 2-3 GiB de VRAM (RTX 3050, RTX 4060, etc.), aunque no se han publicado benchmarks específicos en GPU para esta build.
- Opciones de despliegue: llama.cpp (incluido `llama-mtmd-cli`), formato GGUF compatible con Ollama y servidores de llama.cpp; endpoints compatibles según tags del Hub.
- Latencia y throughput estimados: 50,7 s de tiempo mediano de pared y 16,97 tok/s de decodificación mediana en CPU x86 de 8 hilos; ejemplos de 256 tokens de salida máxima.

## Comparativa con modelos similares

| Modelo | Tipo / Cuantización | Disco | RAM pico (C++) | Tiempo medio | Price F1 (ES67) | NP-F1 (ES67) | Total Exact | Reconciliado | Licencia |
|---|---|---|---|---|---|---|---|---|---|
| Centimo-BitVLM-2B-v2 | 1,58-bit `TQ2_0` + mmproj-q8_0 | 1,67 GiB | 2,14 GiB | 51,8 s | 58,39% | 32,87% | 86,57% | 13,43% | Apache 2.0 |
| **Centimo-DenseVLM-1.5B-v2** (este) | 4-bit `Q4_K_M` + mmproj-q8_0 | 1,46 GiB | 2,32 GiB | 50,7 s | 59,77% | 27,51% | 77,61% | 16,42% | Apache 2.0 |
| Centimo-Qwen2.5-VL-3B-Receipts | 4-bit `Q4_K_M` + mmproj-Q8_0 | 2,58 GiB | 4,49 GiB | 104,3 s | 86,62% | 82,92% | 67,16% | 44,78% | No disponible en la información |
| Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0 | Text-only `TQ2_0` | 0,76 GiB | N/A | N/A | N/A | N/A | N/A | N/A | No disponible en la información |

El modelo de 1,5B denso ocupa menos disco que la variante BitVLM (1,46 vs 1,67 GiB) y decodifica ligeramente más rápido en CPU (50,7 vs 51,8 s), mientras que BitVLM obtiene mejor Total Exact (86,57% vs 77,61%) y NP-F1 (32,87% vs 27,51%). La variante de 3B (`Qwen2.5-VL-3B-Receipts`) es sustancialmente superior en calidad de extracción (Price F1 86,62%, NP-F1 82,92%, Reconciliado 44,78%) a cambio de 2,58 GiB de disco y 4,49 GiB de RAM.

## Limitaciones y advertencias

- Entrenado sin fotos reales de tickets españoles (solo CORD-v2 y tickets sintéticos); el rendimiento en tickets reales españoles es sensiblemente inferior (NP-F1 27,51% frente a 65,81% en CORD-v2).
- Alta tasa de no-reconciliación (16,42%) y NP-F1 moderado (27,51%), lo que limita su uso en flujos donde la exactitud en nombres de artículos sea crítica.
- Rendimiento reducido en ítems no vistos durante entrenamiento (NP-F1 19,63% frente a 46,40% en catálogo sintético).
- Rendimiento inferior en tickets de no supermercado (NP-F1 23,48%) frente a supermercado (29,96%).
- Riesgo de alucinación en campos no presentes o ambiguos en la imagen; se recomienda activar la gramática GBNF para forzar el esquema JSON.
- Idiomas soportados limitados a español e inglés; no disponible para otros idiomas.
- Contexto de evaluación limitado a 4096 tokens; aunque el backbone soporta contextos mayores, no se han validado con este fine-tuning.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El modelo está especializado en tickets; su uso como VLM generalista no está respaldado por los benchmarks publicados.
- Las diferencias frente a BitVLM-2B no alcanzan significación estadística tras ajuste de Holm-20 (p entre 0,2849 y 1,0000) con el tamaño de test empleado (N = 67).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RHerAle/Centimo-DenseVLM-1.5B-v2
- Modelo base de lenguaje: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo base visual: https://huggingface.co/google/siglip2-so400m-patch16-512
- Preprint en Zenodo: https://doi.org/10.5281/zenodo.25774824
- DOI de concepto: https://doi.org/10.5281/zenodo.25774823
- Variante ternaria comparada: https://huggingface.co/RHerAle/Centimo-BitVLM-2B-v2
- Variante de 3B: https://huggingface.co/RHerAle/Centimo-Qwen2.5-VL-3B-Receipts
- Variante text-only: https://huggingface.co/RHerAle/Centimo-BitNet-1.58b-2B-ES-Receipts-v2.0
- Paper relacionado: https://doi.org/10.5281/zenodo.25774274
- Perfil del autor en LinkedIn: https://www.linkedin.com/in/ricardoherediaalessandrello
- ORCID del autor: https://orcid.org/0009-0006-7448-736X
