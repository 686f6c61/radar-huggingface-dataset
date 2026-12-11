# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality

## Resumen

Optimized Quality es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba Qwen, distribuido por el desarrollador independiente Youssofal para su motor MTPLX, orientado exclusivamente a Apple Silicon. El modelo base es un Mixture-of-Experts híbrido de 35.000 millones de parámetros totales con 3.000 millones activos por token, pensado para código, razonamiento y comprensión de imágenes, con una ventana de contexto de hasta 1 millón de tokens y un cabezal de predicción múltiple (MTP) integrado para decodificación especulativa.

Este pack concreto aplica cuantización afín de 8 bits (group size 64) al cuerpo completo del modelo y al cabezal especulativo, manteniendo en BF16 el torre de visión, las capas de normalización, los pesos estructurales de hiperconexión y los parámetros de recurrencia de atención lineal. El resultado son 39,40 GB de pesos (52,20 GB de descarga total incluyendo una tabla n-gram de 12,80 GB en 4 bits) que, según el autor, reducen a la mitad la divergencia KL respecto a packs de 4 bits.

Su relevancia es acotada pero clara: es una de las pocas distribuciones públicas de Qwen4-35B-A3B optimizadas específicamente para el stack MLX/Metal de macOS, con métricas de fidelidad publicadas (KL y Top-1 match) medidas contra el modelo BF16 original en lugar de perplejidad sintética. No es un modelo nuevo ni un fine-tuning: es una receta de cuantización con motor propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Mixture-of-Experts (MoE) con capas de atención lineal Gated DeltaNet, Qwen Sparse Attention e hiperconexiones |
| Parametros totales | 35.000 millones (nominal según model card); 10.563.277.203 según safetensors del repo |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | Cuerpo y cabezal especulativo en 8-bit afín (group size 64); visión, RMSNorm, recurrencia e hiperconexiones en BF16; tabla n-gram en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx; requiere motor MTPLX 3.0, no compatible con llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atención lineal (Gated DeltaNet) con Qwen Sparse Attention dentro de un esquema MoE de 40 capas, con 256 expertos enrutados por capa más 40 MLPs de experto compartido. Incorpora además hiperconexiones estructurales, un cabezal de predicción multi-token (MTP) de 2.000 millones de parámetros para borrador especulativo y una tabla de memoria n-gram de 20.000 millones de parámetros. La ventana de contexto alcanza 1 millón de tokens.

Sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no hay información en la documentación proporcionada. Lo que sí documenta el autor del pack es el proceso de cuantización: todos los pesos activos (expertos enrutados, expertos compartidos, proyecciones de atención, routers, embeddings, lm_head y cabezal MTP) pasan a 8 bits afín con group size 64, mientras que las capas estructurales y la torre de visión permanecen en BF16. La innovación destacable del stack es DFlash2, un esquema de borrador por bloques activado por defecto que permite decodificación especulativa sin pérdida en todos los Macs M1 a M5.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento del modelo base.
- Generación y edición de código, incluyendo sesiones de agente largas (hasta 64K tokens documentados).
- Comprensión de imágenes en BF16 sin pérdida: capturas de pantalla, mockups de interfaz y diagramas de arquitectura.
- Decodificación especulativa integrada mediante cabezal MTP y borrador por bloques DFlash2.
- Soporte de contexto largo (hasta 1M de tokens en el modelo base; el pack está validado hasta 64K).
- Integración con arneses de agente de código: Claude Code, Codex, OpenCode, Pi y Hermes según los tags del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el pack está pensado para ejecutarse con Claude Code, Codex u OpenCode contra un endpoint local, aprovechando los 250 tok/s en M5 Ultra para sesiones de agente interactivas sin enviar código a la nube.
- Revisión de capturas de pantalla y mockups: la torre de visión en BF16 permite analizar interfaces y diagramas sin la degradación típica de cuantizaciones agresivas, útil para generar código a partir de diseños.
- Refactorización de repositorios con contexto largo: con validación hasta 64K tokens y KL de 0,0054 en el rango 16K-32K, es adecuado para tareas que requieren mantener varios ficheros en contexto simultáneamente.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware Apple local, encaja en flujos donde el código no puede salir del dispositivo.
- Prototipado de agentes multi-paso: el soporte de tool calling del modelo base y la baja deriva de cuantización en sesiones multi-turno lo hacen viable para pipelines de agente en fase de desarrollo.
- Evaluación de cuantizaciones: sirve como referencia de fidelidad para equipos que comparan packs de 4 y 8 bits sobre el mismo modelo base, gracias a las métricas KL publicadas.
- Inferencia por lotes en Mac Studio: con prefill de 9.642 tok/s en M5 Ultra, es utilizable para procesar documentos largos o lotes de prompts en un equipo de sobremesa.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor, medidas contra el modelo BF16 original con el sampler oficial de Qwen4 (temperatura 1.0, top-p 0.95, top-k 20):

| Metrica | Optimized Quality | BF16 upstream |
|---|---|---|
| KL a 12K (Lossless) | 0,0213 | 0,0000 |
| Top-1 match a 12K | 95,2% | 100,0% |
| KL en 40 chats de código reales | 0,0094 | 0,0000 |
| Top-1 match en 40 chats (hasta 32K) | 97,6% | 100,0% |
| Top-5 match en 40 chats | 99,99% | 100,0% |
| KL a 16K-32K | 0,0054 | 0,0000 |
| KL en runs públicos hasta 64K | 0,0242 | 0,0000 |

Rendimiento en MTPLX 3.0:

| Equipo | Modo | Decode | Prefill 4K (TTFT) |
|---|---|---|---|
| M5 Max (40 GPU, 128 GB) | Lossless | 115,8 tok/s (bajo carga térmica) | 5.679 tok/s (0,71 s) |
| M5 Max | S-Mode | 122,2 tok/s | 5.496 tok/s (0,73 s) |
| M5 Ultra (80 GPU, 512 GB) | Lossless | 250,6 tok/s | 7.516 tok/s (0,63 s) |
| M5 Ultra | S-Mode | 231,4 tok/s | 9.642 tok/s (0,51 s) |

En runs cortos sin presión térmica, el M5 Max alcanza 198,7 tok/s. No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Espacio en disco: 52,20 GB de descarga (39,40 GB de pesos más 12,80 GB de tabla n-gram en 4 bits).
- Memoria unificada recomendada: 64 GB o más según el autor; el pack está pensado para Macs de 64 GB a 512 GB.
- Equipos validados: MacBook Pro y Mac Studio con M3, M4 y M5 (incluidos M5 Max y M5 Ultra). Para M1 o M2 el autor remite a la variante FP16; para 48 GB, a Optimized Speed; para 36 GB, a Bare Speed.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el motor MTPLX es exclusivo de Metal y Apple Silicon.
- Opciones de despliegue: únicamente la app y CLI MTPLX 3.0. No hay soporte para llama.cpp, Ollama, vLLM ni TGI.
- Throughput: 115,8-250,6 tok/s en decodificación y 5.496-9.642 tok/s en prefill 4K según equipo y modo. Consumo medido de 0,169 a 0,192 J/token a nivel de chip en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Optimized Quality (este pack) | 35B totales / 3B activos | 1M (validado 64K) | safetensors + MTPLX | Apache 2.0 | Hugging Face, requiere MTPLX |
| Optimized Quality FP16 (mismo autor) | 35B / 3B | 1M | safetensors + MTPLX | Apache 2.0 | Para Macs M1 y M2 |
| Optimized Speed (mismo autor) | 35B / 3B | 1M | safetensors + MTPLX | Apache 2.0 | Para Macs de 48 GB, 200+ tok/s |
| Bare Speed (mismo autor) | 35B / 3B | 1M | safetensors + MTPLX | Apache 2.0 | Para Macs de 36 GB |
| Qwen/Qwen4-35B-A3B (upstream) | 35B / 3B | 1M | BF16, 113,65 GB | Apache 2.0 | Formato original, requiere stack estándar |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor MTPLX: los pesos no son utilizables con llama.cpp, Ollama, vLLM, TGI ni MLX estándar, lo que limita la portabilidad y crea dependencia de un runtime de un solo desarrollador.
- Exclusivo de Apple Silicon: no hay soporte para GPU NVIDIA, AMD ni CPU x86.
- Divergencia respecto al BF16 original: KL de 0,0213 a 12K y Top-1 del 95,2%, con degradación creciente en contextos muy largos (KL de 0,0242 a 64K).
- Presión térmica en portátiles: en sesiones sostenidas de 6 minutos el M5 Max baja a 115,8-122,2 tok/s; el rendimiento de 198,7 tok/s solo se sostiene en runs cortos.
- Idiomas soportados no documentados en este pack; la cobertura multilingüe depende del modelo base y no está verificada aquí.
- Riesgo de alucinación inherente al modelo base, no evaluado ni cuantificado en la documentación del pack.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del runtime MTPLX, que es software separado del modelo.
- El dato de parámetros totales es inconsistente: la model card indica 35B y los safetensors del repo suman 10.563.277.203 parámetros, probablemente por el formato de cuantización; conviene validarlo antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Variante Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Sitio del motor MTPLX: https://mtplx.com
