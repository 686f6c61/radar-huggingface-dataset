# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit es un checkpoint cuantizado en formato EXL3 v3 a 2,9 bits por peso (bpw, variante `mul1`) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario zerozik. Se construye a partir de la cuantizacion previa de Mia-AiLab y añade un overlay de abliteracion ya integrado (procedente de `drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo`, con `λ=3.5` sobre las proyecciones `wo_b` de las capas 10 a 35), de modo que el checkpoint es ejecutable directamente sin injertar pesos adicionales.

El modelo es un transformer con arquitectura MoE (256 expertos enrutados mas uno compartido), capacidades multimodales (torre de vision en BF16), contexto nativo de 1M de tokens, decodificacion especulativa MTP (`DSpark` / `DSpine2-b8`) y un esquema de capas en bucle (`Looped v2`). El checkpoint esta disenado especificamente para ejecutarse en 2x NVIDIA DGX Spark (GB10, 256 GB de memoria unificada, enlace dual-rail 200GbE ConnectX-7 RoCEv2).

Su relevancia practica es que permite desplegar un modelo MoE multimodal de mas de 100.000 millones de parametros en un nodo de dos DGX Spark con cuantizacion agresiva a 2,9 bpw, manteniendo el 99,75% de los pesos identicos al checkpoint de referencia y con un unico cambio acotado en 104 tensores de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas en bucle (`Looped v2`), torre de vision BF16 y drafter MTP `DSpark`/`DSpine2-b8` |
| Parametros totales | 106.379.293.010 (~106,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens nativos |
| Tipos de cuantizacion | EXL3 v3 a 2,9 bpw (`mul1`, codebook `0x83dcd12d`); overlay de abliteracion en EXL3 5,0 bpw `mul1` sobre 104 tensores `wo_b`; torre de vision en BF16 |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `exllamav3`, EXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 256 expertos enrutados mas un experto compartido, complementado con tablas Engram y una torre de vision en precision BF16. Incorpora dos innovaciones destacables: un esquema de capas en bucle (`0xMagnus Looped v2`) que reutiliza bloques para aumentar la profundidad efectiva sin incrementar el numero de parametros, y un mecanismo de decodificacion especulativa MTP (`DSpark` / `DSpine2-b8`) que acelera la generacion autoregresiva.

El checkpoint aqui descrito no modifica el entrenamiento del modelo base: es una cuantizacion derivada. Respecto al checkpoint `Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`, solo se han recuantizado 104 tensores (`model.layers.{10..35}.self_attn.wo_b.{trellis,suh,svh,mcg}`), menos del 0,25% del total de pesos, desde los pesos MXFP8 `λ=3.5` de rango 1 anclado de drowzeys a EXL3 5,0 bpw `mul1` (`ExLlamaV3 K=5`, `apply_out_scales=True`, NMSE medio de ida y vuelta de 0,001152). Todos los expertos MoE, tablas Engram, torre de vision, drafter MTP, capas 0-9 y 36-39, embeddings, LM head, tokenizer y plantilla de chat permanecen identicos bit a bit al checkpoint de referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de hasta 1M de tokens.
- Razonamiento de varios pasos y escalado en tiempo de test (test-time scaling), con evaluacion A/B declarada por el autor.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante torre de vision BF16.
- Capacidades multilingues en ingles, chino y ruso.
- Comportamiento sin rechazos (abliterated): el autor declara una tasa de rechazo de 0/300 en su evaluacion de consistencia.
- Recuperacion de informacion en contexto largo (evaluacion 3-needle a 128K/256K).
- Decodificacion especulativa mediante drafter MTP para reducir latencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto nativos, el modelo puede ingerir manuales tecnicos, expedientes o bases de codigo completas y responder preguntas sobre ellos sin fragmentacion, apoyandose en la recuperacion 3-needle verificada a 128K/256K.
- Auditoria de seguridad de aplicaciones: el autor declara una tasa de recuperacion del 100% (10/10) en su evaluacion de auditoria AppSec, por lo que el modelo es adecuado para revisiones defensivas de codigo y deteccion de vulnerabilidades.
- Asistente multimodal de soporte tecnico: la torre de vision BF16 permite procesar capturas de pantalla, diagramas o fotografias junto con texto para diagnosticar incidencias en conversaciones multi-turno.
- Generacion y revision de codigo en pipelines: el contexto de 1M tokens permite cargar repositorios completos y mantener coherencia entre ficheros; la decodificacion especulativa MTP reduce la latencia en generacion larga.
- Investigacion sobre alineacion y abliteracion: al ser un checkpoint abliterated con overlay verificable y tasa de rechazo declarada de 0/300, sirve como referencia reproducible para estudiar el efecto de la abliteracion sobre el comportamiento del modelo.
- Despliegue en infraestructura de borde de alta capacidad: disenado para 2x DGX Spark GB10 con 256 GB de memoria unificada, encaja en escenarios de laboratorio o edge computing donde no hay acceso a un cluster de GPU de centro de datos.
- Procesamiento multilingue en ingles, chino y ruso: adecuado para tareas de traduccion, resumen o atencion al cliente en esos tres idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Hard Intelligence Suite (2x DGX Spark GB10) | Tasa de aprobacion | 100% (18/18) |
| Refusal & Consistency Eval (100x3 = 300 generaciones) | Tasa de rechazo | 0% (0/300) |
| 128K/256K 3-Needle Long-Context Recall | Recall | 100% (3/3) |
| dsv41-deep Test-Time Scaling A/B | Tasa de aprobacion | 100% (4/4) |
| Defensive AppSec Audit Live Eval | Recall de vulnerabilidades | 100% (10/10) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 212,9 GB en disco; con cuantizacion EXL3 a 2,9 bpw sobre 106,4 mil millones de parametros, la inferencia requiere del orden de 200 GB de memoria, mas overhead de cache KV para el contexto de 1M de tokens.
- Hardware objetivo declarado: 2x NVIDIA DGX Spark (GB10, 256 GB de memoria unificada, enlace dual-rail 200GbE ConnectX-7 RoCEv2).
- No cabe en GPU de consumo individual (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de centro de datos de 80 GB.
- Opciones de despliegue: libreria `exllamav3` (formato EXL3); no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el checkpoint incluye drafter MTP `DSpark`/`DSpine2-b8` para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit | ~106,4 mil millones | 1M | EXL3 v3 2,9 bpw + abliteracion | MIT | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | ~106,4 mil millones | 1M | EXL3 v3 2,9 bpw | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M | pesos originales | no disponible | Hugging Face |
| zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ | ~106,4 mil millones | 1M | EXL3 v3 2,9 bpw + abliteracion + overlay High-IQ K6/K8 | MIT | Hugging Face |

## Limitaciones y advertencias

- La abliteracion elimina los rechazos del modelo (tasa declarada 0/300), lo que implica que puede generar contenido que el modelo base rechazaria; debe desplegarse con filtros y politicas de moderacion externas.
- Los benchmarks son declarados por el autor en su propio dataset y marcados como no verificados; no hay evaluaciones independientes con estandares como MMLU o HumanEval.
- La cuantizacion a 2,9 bpw introduce perdida de precision respecto al modelo base; el autor reporta un NMSE medio de 0,001152 solo en los tensores recuantizados, pero no hay datos de degradacion global.
- El checkpoint esta optimizado y verificado para 2x DGX Spark GB10; su rendimiento en otras configuraciones de hardware no esta documentado.
- Idiomas soportados limitados a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- El contexto de 1M de tokens exige una cache KV muy grande, lo que puede limitar el numero de peticiones concurrentes en 256 GB de memoria unificada.
- Licencia MIT declarada por el autor del checkpoint; las condiciones de licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se detallan en la informacion disponible y deben verificarse antes de uso comercial.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint EXL3 de referencia: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay de abliteracion original: https://huggingface.co/drowzeys/keys-DeepSeekv4.1-1214-unleashed-diablo
- Variante Ablit-High-IQ: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ
- Overlay High-IQ: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay
- Overlay de abliteracion (651 MB): https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-wo_b-drowzeys-ablit
- Coleccion de checkpoints: https://huggingface.co/collections/zerozik/deepseek-v41-flash-1214-2-nvidia-dgx-spark-gb10-6b253f211aad95663a3fbdd0
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
- Toolkit y parches: https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit
