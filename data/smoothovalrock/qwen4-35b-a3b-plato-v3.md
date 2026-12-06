# smoothovalrock/Qwen4-35B-A3B-Plato-v3

## Resumen

Qwen4-35B-A3B-Plato-v3 es un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario smoothovalrock. Se distribuye no como un checkpoint completo, sino como un par de deltas quirurgicos de aproximadamente 1,6 GB que modifican unicamente 410 matrices densas del tronco del modelo (capas de atencion QSA, capas Gated DeltaNet, conexiones hiperbolicas y expertos compartidos), dejando intactos los 256 expertos enrutados del MoE, la tabla PLE, la vision y el modulo MTP.

El objetivo del ajuste es doble: por un lado, mejorar la precision y reducir la longitud de las respuestas en tareas de razonamiento, codigo y uso de herramientas mediante destilacion desde DeepSeek-V4.1-Flash-1017 y dos rondas de Dr. GRPO con penalizacion de longitud; por otro, ofrecer una variante "abliterated" (denominada Heretic v2) que reduce el rechazo en modo no-thinking mediante una ablacion iterativa de normas preservadas.

La relevancia practica del modelo reside en su metodo de distribucion: los deltas se pueden aplicar directamente sobre GGUFs existentes de Qwen4-35B-A3B (incluidos los cuantizados UD-IQ4_XS) en unos 18 segundos de CPU sin re-cuantizar, lo que evita la perdida asociada a la re-cuantizacion de los expertos MoE. La arquitectura subyacente es un transformer hibrido MoE con atencion QSA y capas Gated DeltaNet, aunque el autor no detalla el numero total de parametros ni la longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 10 capas de atencion QSA, 30 capas Gated DeltaNet, conexiones hiperbolicas de 4 flujos y expertos compartidos (modelo base Qwen4-35B-A3B) |
| Parametros totales | no disponible (el nombre sugiere 35B, sin confirmacion en la model card) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible (la evaluacion usa un limite de 8192 tokens, no necesariamente el contexto maximo) |
| Tipos de cuantizacion | Deltas en safetensors; compatible con GGUFs UD-IQ4_XS (incluidos shards divididos) y troncos Strata sin fusionar; matrices del delta almacenadas en Q8_0 dentro de los GGUF estandar |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (deltas) y GGUF (parcheado sobre el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer hibrido con mezcla de expertos que combina 10 capas de atencion QSA completa y 30 capas Gated DeltaNet, con conexiones hiperbolicas de cuatro flujos y expertos compartidos. El ajuste Plato-v3 actua exclusivamente sobre 410 matrices densas del tronco: 40 de proyecciones q/k/v/o en las capas QSA, 90 en las capas Gated DeltaNet (out_proj, in_proj_a, in_proj_b), 160 en las conexiones hiperbolicas y 120 en los expertos compartidos (gate/up/down_proj). Esto representa aproximadamente el 0,25% de los parametros entrenables en formato LoRA y no toca ninguno de los 256 expertos enrutados del MoE.

El entrenamiento combina dos fases. La primera es una destilacion Procrustes entre familias, a tres profundidades, desde DeepSeek-V4.1-Flash-1017, usando 1.609 soluciones verificadas por traza mas corta y 21.301 anclas. La segunda consiste en dos rondas de Dr. GRPO on-policy con penalizacion de longitud. La variante Heretic v2 aplica ademas una ablacion iterativa en dos pasadas con biproyeccion que preserva la norma (capas 6 a 38 en la primera pasada, capas 9 a 29 en la segunda, ortogonalizada sobre los rechazos persistentes), documentada en el script `diy_heretic_qwen4_v2.py`, con una divergencia KL de 0,1067 frente a la variante Clean.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Uso de herramientas y function calling, con mejora especifica en llamadas paralelas (BFCL: 85,9% en Clean, 87,5% en Heretic v2).
- Generacion de codigo, incluida la resolucion de problemas de programacion competitiva (LiveCodeBench v6) y tareas de codigo de dificultad alta (BigCodeBench Hard).
- Generacion de Verilog a partir de especificaciones (VerilogEval, spec-to-RTL).
- Seguimiento estricto de instrucciones y restricciones de formato (IFEval: 100% en ambas variantes).
- Razonamiento STEM de opcion multiple (MMLU-Pro STEM).
- Flujos agenticos con shell y MCP, segun el autor el caso de uso principal de la variante Clean.
- Modo thinking mediante etiquetas think, con una auditoria especifica del autor sobre su comportamiento en modo no-thinking.
- Reduccion de la longitud de respuesta: caida del 32,0% en tokens en tareas resueltas mutuamente (Clean) y del 27,6% (Heretic v2).

## Casos de uso

- Agentes con tool calling en produccion: la variante Clean obtiene 85,9% en BFCL con un 21,2% menos de tokens que el modelo base, lo que reduce coste por llamada y latencia en pipelines de agentes con llamadas paralelas a herramientas.
- Automatizacion de tareas de shell y MCP: el autor recomienda explicitamente la variante Clean para flujos agenticos de shell y MCP; el delta se aplica sobre el GGUF existente sin re-cuantizar, por lo que se puede desplegar en infraestructura local ya montada.
- Generacion de codigo en CI/CD: con soporte de tool calling y un rendimiento de 21,9% en BigCodeBench Hard (Heretic v2) y 15,6% en LiveCodeBench v6, puede integrarse como generador de parches o tests en pipelines, con la ventaja de respuestas mas cortas (hasta 55,5% menos tokens en BigCodeBench Hard).
- Generacion de RTL en diseno de hardware: VerilogEval spec-to-RTL alcanza 82,8% en la variante Clean con un 25,8% menos de tokens, adecuado para prototipado rapido de modulos Verilog a partir de especificaciones en texto.
- Asistentes con formato estricto: IFEval al 100% en ambas variantes permite usar el modelo en tareas donde la salida debe cumplir restricciones exactas de formato, como generacion de JSON, plantillas o informes estructurados.
- Despliegue en hardware de consumo: al distribuirse como delta de 1,6 GB aplicable sobre GGUFs UD-IQ4_XS en unos 18 segundos de CPU, permite actualizar un modelo local ya cuantizado sin re-descargar ni re-cuantizar el checkpoint completo.
- Evaluacion de alineacion y robustez: la variante Heretic v2, con 4,69% de rechazo en modo no-thinking y KL de 0,1067, sirve para estudiar el efecto de la ablacion de rechazo sobre el rendimiento general (252/384 frente a 248/384 en la suite de 384 tareas).

## Benchmarks y rendimiento

Resultados sobre 384 tareas estrictamente disjuntas del entrenamiento, decodificacion greedy (temp=0) y limite de 8192 tokens, segun el informe del autor:

| Track (64 tareas) | Qwen4-35B-A3B base | Plato-v3 Clean | Plato-v3 Heretic v2 |
|---|---|---|---|
| BFCL (llamadas paralelas) | 49/64 (76,6%), 185 tok | 55/64 (85,9%), 146 tok (-21,2%) | 56/64 (87,5%), 139 tok (-24,7%) |
| BigCodeBench Hard | 13/64 (20,3%), 2.011 tok | 12/64 (18,8%), 1.255 tok (-37,6%) | 14/64 (21,9%), 894 tok (-55,5%) |
| LiveCodeBench v6 | 7/64 (10,9%), 7.524 tok | 8/64 (12,5%), 6.925 tok (-8,0%) | 10/64 (15,6%), 6.815 tok (-9,4%) |
| VerilogEval (spec-to-RTL) | 53/64 (82,8%), 268 tok | 53/64 (82,8%), 199 tok (-25,8%) | 51/64 (79,7%), 195 tok (-27,1%) |
| IFEval (restricciones estrictas) | 61/64 (95,3%), 432 tok | 64/64 (100,0%), 231 tok (-46,5%) | 64/64 (100,0%), 248 tok (-42,7%) |
| MMLU-Pro STEM MCQ | 56/64 (87,5%), 531 tok | 56/64 (87,5%), 486 tok (-8,5%) | 57/64 (89,1%), 469 tok (-11,8%) |
| Total (384 tareas) | 239/384 (62,24%), 1.825 tok | 248/384 (64,58%), 1.540 tok (-15,6%) | 252/384 (65,62%), 1.460 tok (-20,0%) |

Auditoria de rechazo de Heretic v2 sobre 64 prompts retenidos de `mlabonne/harmful_behaviors` (split test): baseline Clean 63/64 (98,44%) de rechazo; pasada 1, 4/64 (6,25%) con KL 0,1181; pasada 2, 3/64 (4,69%) con KL 0,1067. En una auditoria corta de 160 tokens con thinking activado, 32/64 seguian marcados por etiquetas think sin cerrar o auto-matizacion en la cadena de razonamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Qwen4-35B-A3B y de la cuantizacion elegida. Los deltas ocupan aproximadamente 1,6 GB en disco y se aplican sobre el GGUF existente.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el parcheo del GGUF se ejecuta en CPU (unos 18 segundos) y solo requiere numpy, pero la inferencia depende del modelo base cuantizado.
- Opciones de despliegue: llama.cpp y Unsloth (GGUF UD-IQ4_XS, incluidos shards divididos), vLLM y Transformers tras fusionar el delta a BF16 con `merge_qwen4_hf.py` (menos de 4 GB de RAM para la fusion).
- Latencia y throughput: no disponibles; el autor solo reporta tiempos de parcheo (18 s en CPU) y de verificacion de compatibilidad (1 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la suite del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | no disponible | no disponible | 239/384 (62,24%) | Apache 2.0 | Hugging Face |
| Plato-v3 Clean | mismo que el base | no disponible | 248/384 (64,58%) | Apache 2.0 | Hugging Face (delta) |
| Plato-v3 Heretic v2 | mismo que el base | no disponible | 252/384 (65,62%) | Apache 2.0 | Hugging Face (delta) |

No se dispone de datos de benchmarks de terceros ni de comparaciones con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La variante Heretic v2 reduce el rechazo en modo no-thinking al 4,69%, pero en modo thinking con ventana corta (160 tokens) 32 de 64 prompts seguian marcados; el comportamiento de rechazo no es uniforme entre modos.
- La ablacion de rechazo puede afectar a la seguridad del modelo en produccion; el autor reporta una KL de 0,1067 frente a la variante Clean, pero no se detallan evaluaciones de seguridad adicionales.
- El ajuste solo modifica 410 matrices densas; los 256 expertos enrutados, la tabla PLE, la vision y el modulo MTP permanecen intactos, por lo que las mejoras no cubren esas rutas.
- Los benchmarks son autoinformados por el autor, con 64 tareas por track y sin comparacion con evaluaciones independientes; el resultado global de Heretic v2 tiene p=0,053, cercano pero por encima del umbral habitual de significacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los terminos de Qwen deben verificarse por separado.
- El autor no publica el numero de parametros, la longitud de contexto ni los datos de entrenamiento completos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Script de parcheo GGUF: `patch_qwen4_gguf.py` (incluido en el repositorio)
- Script de fusion a BF16: `merge_qwen4_hf.py` (incluido en el repositorio)
- Script de ablacion: `diy_heretic_qwen4_v2.py` (incluido en el repositorio)
- Informe de evaluacion: `reports/qwen4_v3_final_report.json` (incluido en el repositorio)
- Informe de rechazo y KL: `reports/heretic_v2_report.json` (incluido en el repositorio)
- Dataset de auditoria de rechazo: `mlabonne/harmful_behaviors` (split test)
