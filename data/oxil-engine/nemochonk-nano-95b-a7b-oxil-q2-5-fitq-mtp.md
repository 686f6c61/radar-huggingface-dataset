# oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP

## Resumen

NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP es un paquete de cuantizacion de precision mixta para Apple Silicon, desarrollado por oxil-engine, que comprime el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (familia Mistral 5 Nano, arquitectura MoE de 95B parametros totales y 7B activos) hasta 34,94 GiB. El objetivo es ejecutar un modelo MoE de 95B con contexto nativo de 1M de tokens en Macs de 48 GB de memoria unificada, un espacio donde normalmente no caben los pesos oficiales en MXFP4+FP8 (59 GiB).

La cuantizacion emplea la tecnica OXIL FITQ v1.0 basada en trellis, transformada de Hadamard y compensacion Hessiana QTIP Block-16 LDLQ, con asignacion de precision por capas guiada por sensibilidad, alcanzando 2,60 bits por peso (bpw) de media en los expertos enrutados. Incluye ademas una cabeza especulativa MTP de profundidad 3 integrada, lo que permite decodificacion especulativa sin modelo borrador externo.

Su relevancia actual radica en que demuestra que un modelo de razonamiento de gran escala puede mantener fidelidad cercana al original (PPL de 5,165 frente a 4,867 nativo en 4.096 tokens, con un 90% de coincidencia Top-1) mientras reduce el consumo de memoria un 45%, habilitando inferencia local en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Dynamic Sparse Attention (DSA + Lightning Indexer), Gated DeltaProduct (H=3), Wide Residual de 3 flujos y cabeza especulativa MTP depth=3 integrada |
| Parametros totales | 95B (modelo base NemoChonk-Nano-95B-A7B) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1M nativo; evaluado en produccion hasta 524K con KV cache TQ4 |
| Tipos de cuantizacion | Expertos enrutados en trellis Q2.5 FITQ (2,60 bpw medio: 20x t2p5+LDLQ y 8x t2+LDLQ en w1; 19x t3 y 9x t2p5 en w2); tronco en FP8 E4M3+UE8M0 y BF16/FP32; MTP en MXFP4 nativo |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Shards propietarios OXIL Trellis (4 shards, 34,94 GiB totales); libreria trellis |

## Arquitectura y entrenamiento

El modelo base combina una mezcla de expertos con 28 capas y 512 expertos por capa (14.336 expertos enrutados en total), junto con proyecciones de atencion dispersa dinamica (8x DSA con Lightning Indexer) y capas Gated DeltaProduct (32x GDP, H=3) que aportan un mecanismo recurrente hibrido para el manejo de contexto largo. Las conexiones residuales emplean un esquema Wide Residual de 3 flujos. La cabeza MTP (Multi-Token Prediction) de profundidad 3 contiene 512 expertos adicionales y esta aislada en el shard 4 (3,18 GiB) para evitar solapamiento de residencia con el tronco de 31,8 GiB.

La cuantizacion OXIL FITQ v1.0 aplica compensacion Hessiana QTIP Block-16 Cholesky LDLQ (damp=0,01), calibrada sobre 4.096 tokens diversos en 8 dominios en MXFP4 nativo, con un signo compartido por capa (w1_isign) que aporta +7,5 dB de ganancia SQNR de activacion frente a trellis sin ponderar. Las proyecciones w2 se pulen por minimos cuadrados en FP32. La asignacion de precision es sensible a la capa: las capas sensibles tempranas, medias y finales reciben t2p5+LDLQ (20x), mientras que las capas profundas 48-64 usan t2+LDLQ (8x). No se dispone de informacion sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 1M de tokens nativo).
- Razonamiento avanzado con modo thinking (etiquetas think), configurable con effort=max.
- Generacion y comprension de codigo, con soporte de tool calling (etiquetas TOOL_CALLS).
- Razonamiento matematico y cientifico de nivel competitivo (AIME 2025, GPQA-Diamond, HLE).
- Uso de herramientas y agentes multi-paso, incluyendo tareas agenticas de contexto largo.
- Capacidades multilingues en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Decodificacion especulativa integrada mediante cabeza MTP depth=3, sin modelo borrador externo.
- Vision: no incluida en este paquete (los pesos ViT de 30 bloques, 3,11 GiB, se omiten; solo estan en el paquete nativo de 59,0 GiB).

## Casos de uso

- Agentes de programacion locales: el modelo soporta tool calling y agentes multi-paso con 96,7% (29/30) en tareas agenticas de contexto largo, por lo que puede integrarse en flujos tipo Claude Code u OpenCode sobre Macs de 48 GB sin depender de la nube.
- Analisis de repositorios y documentos extensos: con contexto nativo de 1M y KV cache TQ4 de 1,85 GiB a 524K tokens, puede procesar bases de codigo completas o libros tecnicos en una sola pasada con 100% de acierto en NIAH (2/2).
- Razonamiento matematico y cientifico asistido: sus resultados en AIME 2025 (83,33% global, 100% en las 25 completadas) y MATH-500 (90%) lo hacen adecuado para tutoria o generacion de soluciones paso a paso en entornos sin conexion.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y 10 idiomas, desplegable en local para sectores con requisitos de privacidad (salud, legal, banca).
- Generacion de codigo en pipelines de CI/CD: con 94% en MBPP+ base y 53,9 tok/s en modo coding greedy, puede generar tests, revisiones o parches en entornos de integracion continua locales.
- Investigacion academica y prototipado de agentes: permite experimentar con un MoE de 95B en un solo equipo de escritorio, con throughput de 81,3 tok/s en batching continuo B=4, sin costes de API.
- Evaluacion comparativa de tecnicas de cuantizacion: el paquete publica metricas detalladas de KL y PPL frente al modelo nativo, sirviendo como referencia reproducible para estudiar el impacto de cuantizaciones agresivas en modelos MoE.

## Benchmarks y rendimiento

Resultados medidos en Apple M1 Max de 64 GB (GPU de 32 nucleos, macOS 27.0.1) con OXIL Direct Metal 4, kv=tq4, configuracion oficial de muestreo (effort=max, temp=1,0, top_p=1,0, min_p=0,005):

| Benchmark | Nativo MXFP4 (referencia) | OXIL-Q2.5-FITQ-MTP global | OXIL-Q2.5-FITQ-MTP completado |
|---|---|---|---|
| MMLU-Pro | 83% | 85,0% | 88,54% |
| AIME 2025 | 88% | 83,33% | 100,0% (25/25) |
| GPQA-Diamond | 81% | 72,0% | 92,31% |
| HLE Text-Only | 24,6% | 14,0% | 25,00% |
| GSM8K | no disponible | 98,0% | no disponible |
| MATH-500 | no disponible | 90,0% (10/10 nivel 5) | no disponible |
| MBPP+ base | no disponible | 94,0% | no disponible |
| Tool use agentico de contexto largo | no disponible | 29/30 (96,7%) | no disponible |

Metricas de fidelidad frente al modelo nativo (evaluacion de 4.096 tokens retenidos en WikiText-2, codigo, matematicas y multilingue):

| Metrica | Nativo MXFP4+FP8 (63,33 GiB) | OXIL-Q2.5-FITQ-MTP (34,94 GiB) | OXIL-Q3-MTP (44,17 GiB) |
|---|---|---|---|
| PPL | 4,867 | 5,165 (+6,14%) | 5,247 |
| KL media | 0 | 0,0704 | 0,0844 |
| KL mediana | 0 | 0,0206 | no disponible |
| Top-1 | 100% | 90,0% | 88,6% |
| Top-5 | 100% | 99,6% | no disponible |

En evaluacion de 256 tokens en 4 dominios: PPL de 4,310 (+2,26% frente a 4,214 nativo) y KL media de 0,0391, con 100% de coincidencia Top-5.

Rendimiento de inferencia medido: 245,6 tok/s en prefill de 1K, 222,8 tok/s en prefill de 16K, 53,9 tok/s en coding greedy (thinking=off), 81,3 tok/s con batching continuo B=4, y en contexto de 524K con NIAH 2/2: 130,7 tok/s de prefill y 23,1 tok/s de decode con 1,85 GiB de KV cache TQ4 y 0,0 MB de swap.

## Requisitos de hardware

- VRAM/RAM unificada: 34,94 GiB totales (31,8 GiB de tronco + 3,2 GiB de shard MTP/embeddings); requiere Mac de 48 GB o superior, con unos 13,1 GiB libres para macOS y KV cache TQ4 de 128K-524K sin swap.
- GPU recomendadas: Apple Silicon M1 a M6 (macOS 14+; Metal 4 en macOS 26+). Los benchmarks se midieron en un M1 Max de 64 GB con GPU de 32 nucleos.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 48 GB o mas; no esta disenado para GPU NVIDIA.
- Opciones de despliegue: runtime propietario OXIL (instalable via Homebrew), con servidor compatible con las APIs de Anthropic (/v1/messages) y OpenAI (/v1/chat/completions), lo que permite conectarlo a clientes como Claude Code u OpenCode. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 245,6 tok/s de prefill a 1K; 53,9 tok/s de decode en coding greedy; 81,3 tok/s con B=4; 23,1 tok/s de decode a 524K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP (este) | 95B totales / 7B activos | 1M nativo, 524K evaluado | 34,94 GiB | mistral-5-ecosystem-open-weight-license | Texto, codigo, razonamiento y tool calling; sin vision; para Mac 48 GB+ |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | 1M nativo | 59,0 GiB | mistral-5-ecosystem-open-weight-license | Paquete oficial MXFP4+FP8 con Vision ViT de 30 bloques; para Mac 96-128 GB+; KL=0 |
| NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP | 95B totales / 7B activos | 1M nativo | 44,17 GiB | mistral-5-ecosystem-open-weight-license | Cuantizacion 3-bit afina con MSE-clipping; PPL 5,247 y KL 0,0844; para Mac 64 GB+ |

## Limitaciones y advertencias

- Alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; la cuantizacion Q2.5 introduce una degradacion medible (PPL +6,14%, 90% Top-1 frente al nativo), lo que puede aumentar ligeramente la tasa de errores en tareas de razonamiento.
- Sin vision: este paquete omite los pesos ViT (3,11 GiB); las tareas multimodales requieren el paquete nativo de 59,0 GiB.
- Rendimiento en benchmarks variable: en HLE Text-Only el resultado global cae al 14,0% (frente a 24,6% nativo) porque solo se completaron el 25% de las preguntas; en GPQA-Diamond el global es 72,0% frente a 81% nativo. Las cifras "completado" son mas altas, pero reflejan una muestra parcial.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license; es necesario revisar los terminos para uso comercial y redistribucion antes de desplegar en produccion.
- Ecosistema cerrado: depende del runtime propietario OXIL y del formato trellis; no es portable a vLLM, llama.cpp u otros motores estandar, lo que limita la portabilidad a GPU NVIDIA o entornos Linux.
- Hardware limitado: requiere Apple Silicon con Metal 4 y al menos 48 GB de memoria unificada; no hay soporte documentado para otros aceleradores.
- Contexto: aunque el contexto nativo es de 1M, las evaluaciones publicadas llegan a 524K; el comportamiento mas alla de esa longitud no esta verificado.
- Datos de entrenamiento no disponibles: no se documenta la composicion del dataset ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos sistematicos.

## Enlaces

- Hugging Face: https://huggingface.co/oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q2.5-FITQ-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Paquete Q3 alternativo: https://huggingface.co/oxil-engine/NemoChonk-Nano-95B-A7B-OXIL-Q3-MTP
- Runtime OXIL: https://oxil.dev
- Instalacion via Homebrew: `brew install zach0028/oxil/oxil`
- Licencia: LICENSE.md en el repositorio de Hugging Face
