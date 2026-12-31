# niruai/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B, un transformer compacto de tipo "looped transformer" desarrollado originalmente por Nanbeige y cuantizado por NIRU AI, un laboratorio independiente con sede en India orientado a la inferencia en dispositivos de borde. El modelo base cuenta con aproximadamente 3.000 millones de parametros no de embedding y unos 4.169 millones de parametros totales segun los metadatos del Hub, con una ventana de contexto de hasta 512K tokens (524.288).

La relevancia de esta publicacion radica en que ofrece 15 variantes GGUF con cuantizaciones desde BF16 (8,34 GB) hasta IQ1_M (1,27 GB), generadas con una matriz de importancia (imatrix.dat) para preservar calidad en rangos de baja precision. Esto permite ejecutar un modelo orientado a agentes, tool calling y razonamiento en telefonos Android via Termux, portatiles con 4-6 GB de RAM o GPUs de consumo, usando llama.cpp, Ollama o LM Studio.

El modelo esta publicado bajo licencia Apache 2.0, soporta ingles y chino, y dispone de modos de pensamiento hibridos (thinking y non-thinking), lo que lo hace adecuado tanto para tareas de razonamiento profundo como para respuestas de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (arquitectura `nanbeige`) |
| Parametros totales | 4.169.800.704 (~4B; ~3B no de embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (524.288) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q3_K_M, Q3_K_S, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix.dat para re-cuantizacion) |

## Arquitectura y entrenamiento

Nanbeige4.3-3B se describe como un Looped Transformer compacto orientado a agentes, construido sobre Nanbeige4.2-3B y mejorado mediante On-Policy Distillation (OPD) a partir de Nanbeige4.3-33B, aplicada entre las fases de SFT y RL. La arquitectura `nanbeige` esta soportada nativamente en versiones recientes de llama.cpp (>= v0.4.0), LM Studio y Ollama.

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni los metodos de alineacion empleados mas alla de la mencionada OPD entre SFT y RL. La model card si destaca la generalizacion cruzada entre distintos harnesses de agentes: CodeBuddy Code, DeepSeek Harness, Claude Code, Pi, Hermes Agent y OpenClaw. Las cuantizaciones se generaron directamente desde el GGUF BF16 usando una matriz de importancia (imatrix.dat, 5,74 MB) aplicable con `llama-quantize --imatrix`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking hibrido: `enable_thinking=True` (por defecto) para trazas de razonamiento completas y `enable_thinking=False` para modo non-thinking de baja latencia.
- Control de preservacion de razonamiento: `preserve_thinking=False` para chat y QA general; `preserve_thinking=True` para uso multi-turno de herramientas, tareas de oficina y agentes de codigo.
- Tool calling / function calling con `tools` y formato `tool_call_format="xml"` (recomendado) o `"json"`.
- Agentes multi-paso y generalizacion entre harnesses (CodeBuddy Code, DeepSeek Harness, Claude Code, Pi, Hermes Agent, OpenClaw).
- Programacion (coding) y uso de herramientas como fortalezas declaradas.
- Trabajo de oficina profesional e investigacion profunda (deep research).
- Capacidad de contexto largo de hasta 512K tokens para trazas de agente extensas.

## Casos de uso

- Agentes de programacion en local: el modelo soporta tool calling en formato XML/JSON y generaliza entre harnesses como Claude Code o CodeBuddy Code, por lo que puede integrarse en flujos de edicion de codigo asistida ejecutados en el portatil del desarrollador con la variante Q4_K_M (2,57 GB).
- Asistente de terminal en telefonos Android: con las variantes IQ2_M (1,66 GB) o IQ3_XXS (1,78 GB) y llama.cpp en Termux, se puede desplegar un asistente conversacional con tool calling en dispositivos con 2-3 GB de RAM libre.
- Automatizacion de tareas de oficina multi-turno: activando `preserve_thinking=True` y `enable_thinking=True`, el modelo mantiene trazas de razonamiento entre turnos, adecuado para flujos de documentos, hojas de calculo y correo.
- Investigacion profunda asistida: la ventana de 512K tokens permite alimentar el modelo con grandes volumenes de documentacion y mantener el hilo de analisis sin truncar el contexto.
- Chat de baja latencia en produccion: con `enable_thinking=False`, el modelo responde sin traza de razonamiento, util para atencion al cliente o asistentes embebidos donde la latencia importa mas que la profundidad.
- Servidor de inferencia en GPU de consumo: la variante Q6_K (3,42 GB) o Q4_K_M (2,57 GB) cabe en GPUs como RTX 4090 o incluso RTX 3060 de 12 GB, sirviendo peticiones concurrentes con llama.cpp u Ollama.
- Pipelines de CI/CD con validacion de codigo: el modelo puede invocarse como herramienta de revision o generacion de parches mediante function calling dentro de un pipeline automatizado, aprovechando su soporte de agentes multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de Nanbeige/Nanbeige4.3-3B para resultados completos de benchmarks y detalles de destilacion.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamano del archivo GGUF mas 1-2 GB adicionales para la ventana de contexto (mas si se usan trazas de agente largas).
- Rangos por cuantizacion: BF16 8,34 GB; Q8_0 4,43 GB; Q6_K 3,42 GB; Q4_K_M 2,57 GB (recomendado por defecto); Q3_K_M 2,17 GB; IQ3_XXS 1,78 GB; IQ2_M 1,66 GB; IQ1_M 1,27 GB (experimental).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por tamano, las variantes Q4_K_M y Q6_K son aptas para GPUs de consumo con 6-8 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o superiores usando cuantizaciones Q4_K_M o Q6_K; las variantes IQ2/IQ3 estan pensadas para moviles con 2-4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (>= v0.4.0), Ollama, LM Studio (con llama.cpp >= v0.4.0) y Termux en Android.
- Ajustes recomendados: activar Flash Attention y cuantizacion de KV cache a Q8_0 para contexto largo o entornos con poca memoria; usar `--no-repack` en CPU para reducir el pico de RAM a costa de algo de velocidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-GGUF (este) | ~4B totales (~3B no embedding) | 512K | Apache 2.0 | GGUF (15 cuantizaciones) | Looped Transformer, thinking hibrido, tool calling XML/JSON |
| Nanbeige4.3-3B (base) | ~4B totales | 512K | Apache 2.0 | Safetensors (presumible) | Modelo original sin cuantizar por NIRU AI |
| Nanbeige4.3-33B | 33B (segun nombre) | no disponible | no disponible | no disponible | Modelo teacher usado en la destilacion OPD |

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoria para una comparativa cuantitativa.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero es inherente a modelos de ~3B parametros no embedding; conviene validar salidas en produccion.
- Cuantizaciones agresivas: las variantes IQ2_XS, IQ2_XXS e IQ1_M advierten explicitamente de perdida de calidad notable o "caida mas fuerte" en el caso de IQ2_XXS; IQ1_M se etiqueta como experimental.
- Memoria: llama.cpp puede asignar un buffer de repacking en CPU que eleva el pico de RAM por encima del tamano del archivo; usar `--no-repack` si la memoria es critica.
- Contexto largo: el contexto de 512K requiere memoria adicional significativa; se recomienda Flash Attention y KV cache Q8_0.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y aviso de la licencia.
- Soporte de harnesses: la generalizacion se declara sobre harnesses concretos (CodeBuddy Code, DeepSeek Harness, Claude Code, Pi, Hermes Agent, OpenClaw); otros harnesses no estan verificados en la informacion disponible.
- Formato de tool calling: se recomienda XML; el formato JSON tambien esta soportado pero no se detalla su madurez.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Instagram de NIRU AI: https://www.instagram.com/niruailab
