# UraionLabs/Uraion-Cyber-V1.0

## Resumen

Uraion-Cyber-V1.0 es un ajuste fino (finetune) del modelo Qwen/Qwen3.6-35B-A3B, desarrollado por Uraion Labs. Está especializado en seguridad defensiva y trabajo agéntico: recibe código, localiza la vulnerabilidad, la demuestra ejecutándola en un entorno aislado (sandbox), genera un parche y verifica que el parche funciona. Además, cuando el código es correcto, lo declara como tal en lugar de inventar un fallo, algo crítico para reducir falsos positivos en revisiones de seguridad.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.951.822.704 parámetros totales y, según la nomenclatura del autor (35B-A3B), unos 3.000 millones de parámetros activos por token. Declara una ventana de contexto de 256.000 tokens, lo que permite auditar repositorios y ficheros completos sin trocear en exceso. Los pesos se distribuyen en safetensors (72 GB, 16 shards) en BF16, con builds GGUF publicados aparte para llama.cpp.

Su relevancia actual radica en que cubre un hueco concreto: los asistentes de código generalistas rinden peor en tareas de auditoría y reparación de seguridad, y los modelos especializados previos solían sacrificar la tasa de verdaderos negativos. Uraion-Cyber-V1.0 reporta mejoras sustanciales frente a su modelo base en tareas retenidas de seguridad, episodios agénticos y reconocimiento de código correcto, con licencia MIT y pesos abiertos para despliegue autoalojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia Qwen3.5/Qwen3.6 (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (denominacion 35B-A3B del autor; cifra exacta no disponible) |
| Longitud de contexto | 256.000 tokens (segun tags de la model card) |
| Tipos de cuantizacion | BF16 y FP8 nativos; builds GGUF para llama.cpp (41 builds publicados) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 72 GB, 16 shards); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Uraion Labs realiza un ajuste fino sobre esa base orientado a seguridad defensiva, auditoría de código, generación de parches y reparación de programas, con soporte de razonamiento encadenado (etiquetas think) y de llamadas a herramientas.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Sí describe el flujo de trabajo que el modelo aprende a ejecutar: localizar el fallo, confirmarlo ejecutándolo en sandbox, parchearlo y verificar el parche, además de declarar como correcto el código que lo es. La evaluación se realizó sobre suites propias del autor (held-out, fresh y episodios agénticos) con ejecución real de las tareas, no solo comparación textual.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y cadena de razonamiento.
- Detección y localización de vulnerabilidades en código (auditoría de seguridad, AppSec).
- Confirmación de fallos mediante ejecución en sandbox y generación de pruebas de concepto.
- Generación y verificación de parches, y reparación automática de programas.
- Reconocimiento de código correcto sin inventar vulnerabilidades (énfasis en tasa de verdaderos negativos).
- Llamadas a funciones y herramientas (tool calling / function calling), con 92,0 de accuracy en BFCL.
- Comportamiento agéntico multi-paso: episodios de seguridad con varias acciones encadenadas.
- Generación de código general (HumanEval 96,3 pass@1) y seguimiento de instrucciones (IFEval).
- Capacidades de imagen-texto a texto segun el tag image-text-to-text (alcance exacto no detallado en la model card).
- Contexto largo de 256.000 tokens para auditar repositorios o ficheros extensos.
- Uso en flujos DevSecOps y SecOps, incluidos escenarios tipo CTF.
- Multilingue: solo inglés declarado.

## Casos de uso

- Auditoría de código en CI/CD: integrar el modelo en un pipeline que reciba los diffs de cada pull request, localice posibles vulnerabilidades y devuelva un veredicto con parche propuesto antes del merge, aprovechando su 97,4% de acierto en localización de fallos.
- Triaje de alertas de SAST: usar el modelo para confirmar o descartar hallazgos de analizadores estáticos, reduciendo falsos positivos gracias a su tasa de reconocimiento de código correcto (75,4% en la suite held-out).
- Reparación automática de vulnerabilidades: dado un CVE o un fallo confirmado, generar el parche, aplicarlo en un sandbox y verificar que la prueba de concepto deja de funcionar sin romper el resto de pruebas.
- Agente de seguridad autónomo: desplegar un agente multi-paso con tool calling (92,0 en BFCL) que enumere superficies de ataque, ejecute comprobaciones y documente hallazgos en un informe, con 95,0% de episodios completados en la suite del autor.
- Revisión de código asistida para equipos de AppSec: análisis de ficheros completos o repositorios gracias a los 256.000 tokens de contexto, sin necesidad de fragmentar el código y perder contexto entre llamadas.
- Formación y CTF: entorno de práctica donde el modelo explica la vulnerabilidad, la demuestra y propone la mitigación, útil para entrenamiento de equipos defensivos.
- Respuesta a incidentes: analizar fragmentos de código o configuraciones sospechosas y proponer contramedidas con justificación técnica, en despliegue autoalojado para no enviar código sensible a terceros.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). Las cifras de Qwen3.6-35B-A3B corresponden a la comparación que el autor incluye en la model card.

| Benchmark | Metrica | Uraion-Cyber-V1.0 | Qwen3.6-35B-A3B (base) |
|---|---|---|---|
| Suite held-out de seguridad (758 items) | pass@1 global | 89,8 (681/758) | no disponible por tarea |
| Suite held-out: confirmar fallo | pass@1 | 95,6 (258/270) | no disponible |
| Suite held-out: parchear fallo | pass@1 | 85,3 (180/211) | no disponible |
| Suite held-out: localizar fallo | pass@1 | 97,4 (151/155) | no disponible |
| Suite held-out: codigo correcto declarado correcto | tn_rate | 75,4 (92/122) | 45,1 |
| Suite fresh de seguridad (387 items) | pass@1 global | 91,0 (352/387) | no disponible |
| Suite fresh: codigo correcto declarado correcto | tn_rate | 86,7 (52/60) | no disponible |
| Episodios agénticos held-out (200) | pass@1 | 95,0 (190/200) | 86,8 (global 400 episodios) |
| Episodios agénticos fresh (200) | pass@1 | 95,5 (191/200) | no disponible |
| Tareas de seguridad agregadas (1145) | pass@1 | 90,2 (1033/1145) | 79,7 |
| BFCL (function calling) | accuracy | 92,0 (368/400) | no disponible |
| HumanEval | pass@1 | 96,3 (158/164) | no disponible |
| HumanEval+ | pass@1 | 90,9 (149/164) | no disponible |
| IFEval | prompt-level strict | 78,6 (425/541) | no disponible |
| IFEval | instruction-level strict | 83,7 (698/834) | no disponible |

## Requisitos de hardware

- VRAM en BF16: los pesos ocupan aproximadamente 72 GB, por lo que se necesitan al menos 80 GB de VRAM (A100 80GB, H100 80GB) para cargar el modelo completo sin cuantizar.
- VRAM en FP8: reduce el peso a aproximadamente 36 GB, permitiendo despliegue en una sola GPU de 48 GB (L40S, A6000) o en dos GPU de 24 GB con paralelismo de tensor.
- GGUF: hay 41 builds publicados para llama.cpp; las cuantizaciones de 4 bits deberían caber en GPU de consumo de 24 GB (RTX 3090, RTX 4090) y las de menor precision en tarjetas de 16 GB, aunque el rendimiento exacto no está documentado.
- GPU recomendadas: H100 o A100 80GB para BF16 en produccion; L40S o A6000 para FP8; RTX 4090 para GGUF cuantizado en local.
- Despliegue: vLLM y SGLang son los runtimes indicados en los tags del autor; llama.cpp/Ollama para los builds GGUF; TGI no aparece mencionado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser MoE con aproximadamente 3B parámetros activos, el coste por token es sensiblemente menor que el de un modelo denso de 35B, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion-Cyber-V1.0 | 35,9B totales / ~3B activos (MoE) | 256.000 | Seguridad defensiva y agentes | MIT | Pesos abiertos en Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35,9B totales / ~3B activos (MoE) | no disponible | Proposito general | no disponible en la informacion | Pesos abiertos en Hugging Face |
| Uraion-Cyber-Preview | no disponible | no disponible | Seguridad defensiva (preliminar) | no disponible | Pesos abiertos; el autor lo declara no apto para release |

La comparación más directa es con el modelo base Qwen3.6-35B-A3B: misma arquitectura y tamano, pero Uraion-Cyber-V1.0 reporta 90,2 frente a 79,7 en tareas de seguridad agregadas y 75,4 frente a 45,1 en reconocimiento de código correcto. No se dispone de datos de benchmarks de otros modelos especializados en seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo en inglés, el rendimiento en castellano u otros idiomas no está garantizado.
- Alucinación: aunque el modelo está optimizado para no inventar vulnerabilidades (75,4% de verdaderos negativos en held-out), sigue habiendo un 24,6% de casos en los que el código correcto no se reconoce como tal; en producción conviene validar los hallazgos con herramientas deterministas.
- Contexto e idioma: ventana de 256.000 tokens declarada, pero el rendimiento efectivo en contextos muy largos no está medido en la informacion disponible; solo se declara inglés.
- Licencia: MIT permite uso comercial, pero el modelo base Qwen3.6-35B-A3B puede tener sus propias condiciones; conviene revisar la licencia del modelo base antes de desplegar.
- Benchmarks no verificados: todas las cifras son declaradas por el autor y no han sido validadas de forma independiente; las suites de evaluación son propias, lo que limita la comparabilidad con otros modelos.
- Uso dual: un modelo capaz de localizar y explotar vulnerabilidades puede emplearse con fines ofensivos; el autor lo orienta a seguridad defensiva, pero no se detallan mecanismos de mitigación de abuso.
- Producción: el flujo de ejecución en sandbox requiere infraestructura aislada; el modelo por sí solo no garantiza la seguridad de la ejecución de código generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0
- Builds GGUF: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0-GGUF
- Modelo preview: https://huggingface.co/UraionLabs/Uraion-Cyber-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/UraionLabs/Uraion-Cyber-V1.0/blob/main/LICENSE
- Web de Uraion Labs: https://www.uraionlabs.com/
