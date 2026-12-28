# reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF

## Resumen

DualMinded-Qwen3-1.7B-GGUF es la version cuantizada en formato GGUF de DualMinded-Qwen3-1.7B, un modelo de lenguaje de 2,03 mil millones de parametros desarrollado por Convergent Intelligence LLC (division de investigacion) y publicado por el usuario reaperdoesntknow. Se trata de un ajuste fino (SFT) de la arquitectura Qwen3-1.7B orientado a razonamiento estructurado mediante un esquema de tres fases: exploracion libre, autocritica adversarial y sintesis de respuesta.

El modelo resuelve el problema de obtener cadenas de razonamiento mas limpias y verificables en modelos pequenos: en lugar de depender de heuristicas para separar el razonamiento de la respuesta, utiliza directamente la columna `thinking` de trazas de razonamiento de Claude Opus 4.6 filtradas (dataset Opus-4.6-Reasoning-3000x-filtered). Esto produce transiciones cognitivas mas definidas entre las fases de exploracion, examen critico y respuesta final.

Su relevancia actual radica en que ofrece capacidades de razonamiento deliberativo en un modelo de 1,7B parametros ejecutable en CPU, GPUs de consumo y dispositivos edge, gracias a las cuantizaciones GGUF (F16, Q8_0, Q5_K_M, Q4_K_M) que reducen el peso hasta aproximadamente 1,1 GB en Q4_K_M. El repositorio acumula 6740 descargas y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-1.7B) con esquema de razonamiento en tres fases: explore, examine y response |
| Parametros totales | 2.031.739.904 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16 (~3,4 GB), Q8_0 (~1,8 GB), Q5_K_M (~1,3 GB), Q4_K_M (~1,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y sigue una cadena de destilacion y ajuste: Qwen3-1.7B, DistilQwen3, Disctil, checkpoint TKD-512 y finalmente DualMind SFT v2 sobre datos Opus-4.6-Reasoning. La base TKD (Topological Knowledge Distillation) proviene de un proceso de destilacion sobre datos de razonamiento fisico a partir de Qwen3-30B-A3B-Thinking. Sobre esa base compartida con la familia DualMind, el ajuste SFT diverge: DualMind se entrena con LogicInference_OA y DualMinded lo hace con Opus-4.6-Reasoning-3000x-filtered.

La innovacion principal es el esquema de fases de cognitivas explicitas: etiquetas como `explore` para el razonamiento sin restricciones (derivado de las trazas `thinking` de Opus 4.6), `examine` para la autocritica adversarial y `response` para la sintesis limpia. No se ha documentado uso de RLHF o DPO en la informacion disponible. La model card menciona fundamentos matematicos (Discrepancy Calculus y Topological Knowledge Distillation) preservados a traves de la cuantizacion, aunque no se detallan en la ficha del repositorio GGUF.

## Capacidades

- Generacion de texto y razonamiento deliberativo estructurado en tres fases (exploracion, examen critico y respuesta).
- Razonamiento extendido y derivacion creativa gracias al entrenamiento con trazas de Opus 4.6.
- Resolucion de problemas matematicos y fisicos de caracter formal o estructurado (herencia del entrenamiento TKD en datos de fisica y del linaje DualMind).
- Razonamiento paso a paso con autocritica adversaria integrada.
- Conversacion multi-turno basica (etiqueta conversational en el Hub).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingues limitadas: unicamente ingles declarado.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso

- Razonamiento local en dispositivos edge: con cuantizacion Q4_K_M (~1,1 GB) el modelo puede ejecutarse en CPUs de portatiles, Raspberry Pi o dispositivos sin GPU dedicada mediante llama.cpp, Ollama o LM Studio.
- Asistente de resolucion de problemas matematicos y fisicos: el esquema explore-examine-response permite obtener cadenas de razonamiento verificables en tareas de derivacion formal, aprovechando la base de destilacion sobre datos de fisica.
- Prototipado de agentes de autocritica: la fase `examine` esta disenada para generar criticas adversariales sobre la propia cadena de razonamiento, lo que sirve para experimentar con arquitecturas de verificacion interna en modelos pequenos.
- Investigacion en destilacion de conocimiento: el modelo forma parte de una cadena documentada (DistilQwen, TKD, DualMind) que puede reproducirse o compararse en estudios academicos sobre distillation y convergent-intelligence.
- Integracion en pipelines de generacion con restricciones de latencia: con ~1,8 GB en Q8_0 y ejecucion en GPU de consumo, es viable para aplicaciones de inferencia local con flujos conversacionales cortos.
- Educacion y demostraciones tecnicas: su tamano reducido y las cuantizaciones disponibles facilitan ejecutarlo en portatiles para ensenar tecnicas de razonamiento estructurado sin depender de servicios en la nube.
- Evaluacion comparativa DualMind frente a DualMinded: comparte pesos TKD, por lo que puede usarse en experimentos que aisen el efecto de los datos SFT (LogicInference frente a Opus) sobre el perfil cognitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: F16 ~3,4 GB de peso (~4-5 GB con overhead de contexto); Q8_0 ~1,8 GB; Q5_K_M ~1,3 GB; Q4_K_M ~1,1 GB.
- GPUs recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (p. ej. GTX 1650), aunque la model card recomienda Q8_0 para GPU; modelos como RTX 3060, RTX 4060 o RTX 4090 lo ejecutan con amplio margen. GPUs de datacenter (A100, H100) no son necesarias ni aprovechables por el tamano.
- Cabe en GPU consumer: si, desde cuantizaciones Q4_K_M (1,1 GB) y en practicamente cualquier GPU con 2 GB o mas; Q8_0 requiere alrededor de 2-3 GB con contexto.
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run reaperdoesntrun/DualMinded-1.7B`), LM Studio y cualquier runtime compatible con GGUF. La model card no menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible.
- Parametros de generacion recomendados: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (la model card insiste en este valor para evitar bucles de enumeracion), num_predict entre 512 y 1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Perfil |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B-GGUF | ~2,03B | No disponible | GGUF | Apache 2.0 | Opus 4.6 reasoning traces, tres fases |
| DualMind-GGUF | ~2,03B (mismo linaje TKD) | No disponible | GGUF | Apache 2.0 | LogicInference_OA, logica formal y pruebas estructuradas |
| DualMinded-Qwen3-1.7B | ~2,03B | No disponible | Safetensors (BF16) | Apache 2.0 | Version fuente sin cuantizar del mismo modelo |
| Qwen3-1.7B | ~2,03B | No disponible | Safetensors / GGUF (no confirmado en la informacion) | Apache 2.0 (no verificado en la fuente) | Modelo base original |

La comparativa directa mas relevante es con las otras variantes de la familia DualMind, que comparten la misma base TKD y difieren solo en los datos SFT. No se dispone de numeros de benchmarks para comparar rendimiento cuantitativo con alternativas externas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicios de capacidades en castellano u otros idiomas.
- Riesgo de bucles de enumeracion: la model card advierte explicitamente de que es necesario un repeat_penalty de 1.3 para evitarlos.
- La fase `examine` (autocritica) no garantiza eliminacion de alucinaciones; es un mecanismo de generacion, no un verificador formal.
- La cuantizacion GGUF, aunque la model card afirma que preserva las propiedades estructurales, introduce perdidas inherentes frente a la version BF16/JA16.
- La informacion sobre el modelo es escasa: no hay benchmarks, no se documenta longitud de contexto y el pipeline no esta especificado.
- El repositorio tiene muy pocas interacciones sociales (1 like frente a 6740 descargas) y la documentacion metodologica remite a papers con DOI el propio autor; la validacion independiente es limitada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de trazas de razonamiento de Claude Opus 4.6, cuyas condiciones de uso del proveedor podrian afectar al cumplimiento en entornos comerciales; conviene revisar el origen de los datos antes de desplegarlo en produccion.
- No se documenta soporte de tool calling, agentes, vision ni function calling, lo que limita su uso en aplicaciones agenticas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Modelo fuente (Safetensors): https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante DualMind (LogicInference): https://huggingface.co/reaperdoesntknow/DualMind
- DualMind-GGUF: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- Metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
