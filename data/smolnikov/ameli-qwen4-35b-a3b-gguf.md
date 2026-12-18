# smolnikov/Ameli-Qwen4-35B-A3B-GGUF

## Resumen

Ameli-Qwen4-35B-A3B es un ajuste fino (fine-tune) agentico y multimodal, en ruso e ingles, del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario smolnikov bajo licencia Apache-2.0. El modelo base es un transformer MoE de 35.000 millones de parametros totales con 3.000 millones activos, 256 expertos enrutados, una tabla de embeddings por capa (PLE) de 20.000 millones de parametros en formato n-gram y un codificador de vision nativo.

El modelo se distribuye en formato GGUF con dos checkpoints complementarios: v1.1 (por defecto, en la raiz del repositorio), orientado al rendimiento global en tareas agenticas y matematicas, y v1.4-soup (en el subdirectorio v1.4-soup/), un model soup en espacio delta FP32 que mejora el seguimiento de instrucciones y la generacion de codigo. Se entreno con LoRA SFT fusionado en 3D sobre MoE, seguido de RL con SAPO, GDPO y seleccion por cuantil de entropia, usando Unsloth y TRL 1.20.0, y se exporto con Betelgeuse v0.10.0.

Su relevancia actual radica en el equilibrio entre huella de memoria y capacidades: el trunk IQ4_XS (19,67 GB) mas la tabla PLE-Q4_0 (11,52 GB) suman 31,19 GB totales, lo que permite ejecutarlo en una GPU de portatil con 12 GB de VRAM y 32 GB de RAM mediante cache de expertos y cache KV en RAM. Ademas, declara un linaje de datos exclusivamente con licencias abiertas (Apache-2.0, MIT, CC-BY-4.0, ODC-By, OpenMDW-1.1) y filtrado n-gram contra conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados, tabla PLE n-gram por capa y codificador de vision nativo |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas a 128K de contexto |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M (trunk); Q4_0 (tabla PLE); Q8_0 y BF16 (proyector de vision mmproj) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B parametros totales con 3B activos por token, 256 expertos enrutados y una tabla de embeddings por capa (per-layer embedding, PLE) de tipo n-gram con 20B parametros que se mantiene congelada en Q4_0. Incluye un codificador de vision nativo con proyector multimodal separado (mmproj en Q8_0 o BF16).

El ajuste se realizo con LoRA SFT fusionado en 3D sobre los modulos MoE, seguido de un entrenamiento por refuerzo con SAPO, GDPO (con normalizacion normalize_then_sum), seleccion por cuantil de entropia superior (top_entropy_quantile=0.2) y RL con conciencia de longitud por dominio. El stack utilizado fue Unsloth y TRL 1.20.0, y la exportacion a GGUF se hizo con Betelgeuse v0.10.0. La variante v1.4-soup se construyo como un model soup en espacio delta FP32 de una sola pasada con la mezcla 0.40*v1.1 + 0.20*v1.2-IF + 0.40*v1.3-IFBench. Los datos de entrenamiento provienen exclusivamente de conjuntos con licencias abiertas y se aplico un filtrado estricto de n-gramas contra los conjuntos de evaluacion para evitar fugas. La model card cita tambien la decodificacion especulativa Sagittarius-A DFlash2 como mecanismo de aceleracion.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Razonamiento matematico y resolucion de problemas aritmeticos (GSM8K, MGSM, MATH-500).
- Generacion de codigo (HumanEval, MBPP).
- Seguimiento de instrucciones (IFEval, IFBench).
- Tool calling y function calling, con resultados en BFCL v3 Non-Live.
- Comportamiento agentico multi-paso (evaluado en Agent80).
- Capacidades multimodales de vision: pipeline image-text-to-text con codificador de vision nativo.
- Soporte de etiquetas think segun la model card.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente automatizada en ruso e ingles: el modelo puede mantener conversaciones multi-turno con contexto largo (se mencionan pruebas a 128K) y gestionar consultas con llamadas a herramientas para consultar pedidos o estados.
- Agentes de automatizacion con tool calling: su rendimiento en BFCL v3 (87,58% macro AST / 88,39% micro AST) lo hace adecuado para orquestar funciones externas en flujos de trabajo empresariales.
- Asistencia en programacion: la variante v1.4-soup alcanza 89,60% en HumanEval y 75,70% en MBPP+, lo que permite usarla como asistente de codigo en entornos de desarrollo integrado.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos.
- Resolucion de problemas matematicos en produccion: con 96,66% en GSM8K y 95,80% en MATH-500 (datos declarados por el autor), es viable para tutoria o validacion de calculos.
- Despliegue en portatiles con GPU de 12 GB: la combinacion trunk IQ4_XS + PLE-Q4_0 (31,19 GB) con cache de expertos y cache KV en RAM permite ejecutar el modelo en hardware de consumo con 32 GB de RAM.
- Pipelines de agentes multi-paso: el resultado Agent80 de 79/80 en v1.1 (Q4_K_M) respalda su uso en tareas de planificacion y ejecucion encadenada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | v1.1 | v1.4-soup |
|---|---|---|---|
| GSM8K | Accuracy (%) | 96,66 | 96,74 |
| MGSM (ru) | Accuracy (%) | 91,60 | no disponible |
| MATH-500 | Accuracy (%) | 95,80 | no disponible |
| BFCL v3 Non-Live | Macro AST (%) | 87,58 | no disponible |
| BFCL v3 Non-Live | Micro AST (%) | 88,39 | no disponible |
| BFCL parallel | - | no disponible | 89,5 |
| HumanEval+ | pass@1 base (%) | 87,80 | 89,60 |
| HumanEval+ | pass@1 plus (%) | 84,80 | no disponible |
| MBPP+ | pass@1 base (%) | 88,60 | no disponible |
| MBPP+ | pass@1 plus (%) | 74,30 | 75,70 |
| IFEval | Prompt Strict (%) | 73,94 | 77,08 |
| IFEval | Inst Strict (%) | 80,34 | 82,73 |
| IFBench | Prompt Strict (%) | 31,33 | no disponible |
| IFBench | Inst Strict (%) | 33,14 | no disponible |
| Agent80 | Aciertos | 79/80 (Q4_K_M) | 78/80 (Q4_K_M), 77/80 (IQ4_XS) |

## Requisitos de hardware

- VRAM estimada: el trunk IQ4_XS ocupa 19,67 GB; la tabla PLE-Q4_0 ocupa 11,52 GB; el proyector de vision Q8_0 ocupa 614 MB (BF16: 903 MB). Total IQ4_XS + PLE-Q4_0: 31,19 GB. El trunk Q4_K_M ocupa 22,19 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (rendimiento medido de 287-296 tok/s con Sagittarius-A DFlash2), RTX 5070 Ti Laptop de 12 GB (45 tok/s medidos a 128K de contexto con cache de expertos y cache KV en RAM).
- Cabe en GPU de consumo: si, en GPUs de portatil con 12 GB de VRAM y 32 GB de RAM del sistema, mediante las optimizaciones de Betelgeuse.
- Opciones de despliegue: formato GGUF compatible con llama.cpp; la model card menciona Betelgeuse v0.10.0 y Sagittarius-A DFlash2. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 287-296 tok/s en RTX PRO 6000 Blackwell; 45 tok/s en RTX 5070 Ti Laptop 12 GB a 128K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B | 35B totales / 3B activos | 128K (mencionado en pruebas) | Ver tabla de benchmarks | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; el unico punto de referencia es el modelo base Qwen/Qwen4-35B-A3B, del que no se incluyen metricas.

## Limitaciones y advertencias

- Solo se declaran capacidades en ruso e ingles; no hay evidencia de soporte para otros idiomas.
- Los benchmarks son datos declarados por el autor y no estan verificados (verified: false).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos especificos sobre tasas de alucinacion.
- El rendimiento en IFBench es bajo en comparacion con IFEval (31,33% / 33,14% frente a 73,94% / 80,34%), lo que sugiere dificultades en instrucciones complejas o poco comunes.
- El contexto de 128K solo se menciona en pruebas de rendimiento, no como especificacion oficial confirmada.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base Qwen4-35B-A3B.
- El despliegue en GPUs de 12 GB depende de mecanismos especificos (cache de expertos y cache KV en RAM de Betelgeuse), por lo que otros backends pueden requerir mas memoria.
- Los parametros del recuento no estan verificados y no deben inferirse tamanos de pesos o VRAM a partir de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Betelgeuse: https://github.com/Betelgeuse-AI/Betelgeuse
- Sagittarius-A DFlash2: https://huggingface.co/Betelgeuse-AI/sagittarius-a
