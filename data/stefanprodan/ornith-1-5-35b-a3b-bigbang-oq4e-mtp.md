# stefanprodan/Ornith-1.5-35B-A3B-BigBang-oQ4e-mtp

## Resumen

Ornith-1.5-35B-A3B-BigBang-oQ4e-mtp es una cuantizacion de 4 bits en formato oMLX (oQ4e) del modelo EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP, un fine-tune de Qwen3.6-35B-A3B al que se le ha injertado la cabeza MTP (multi-token prediction) de una capa del propio Qwen3.6. El modelo base lo desarrolla ornith-ai, el injerto MTP es obra de EryriLabs y la cuantizacion y el runtime Lightning MTP corren a cargo de oMLX. Esta version concreta la publica stefanprodan y esta pensada para Apple Silicon, en concreto para un Mac Studio M2 Max de 96 GB, como modelo de uso diario para tareas agenticas de GitOps en OpenCode con el servidor Flux MCP.

Tecnicamente es un transformer MoE con 35.951.822.704 parametros totales y unos 3B activos por token, 256 expertos con 8 activos, torre de vision y ventana de contexto de 262.144 tokens. La cuantizacion es afina de 4 bits con grupo de 64, pero con 311 overrides por tensor (195 tensores a 8 bits, 113 a 5 bits y 3 a 6 bits) elegidos por la pasada de sensibilidad de oMLX, lo que deja el payload en 21,61 GB repartidos en 5 shards de safetensors.

Su relevancia es doble: por un lado demuestra que un MoE de 35B con vision y contexto de 256k puede caber y rendir en hardware de consumo Apple Silicon; por otro, el uso de la cabeza MTP con decodificacion especulativa (Lightning MTP) eleva el decode a 63-91 tok/s en turnos agenticos, con una tasa de aceptacion de borradores del 87%. La licencia es MIT, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE con torre de vision y cabeza MTP de una capa) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (256 expertos, 8 activos) |
| Longitud de contexto | 262.144 tokens (max_model_len) |
| Tipos de cuantizacion | Afina 4 bits, grupo 64, con 311 overrides por tensor (195 a 8 bits, 113 a 5 bits, 3 a 6 bits) |
| Idiomas soportados | no disponible (la calibracion usa oqe_code_multilingual) |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 21,61 GB; ~20,3 GB residentes), libreria mlx |
| Modelo base | EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP |
| Runtime previsto | oMLX 0.6.4 en Apple Silicon (mlx-lm carga solo los pesos de texto e ignora la cabeza MTP) |
| Calibracion | oMLX `oqe_code_multilingual`, imatrix mejorada |
| Modalidad | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo qwen3_5_moe: 35B parametros totales con aproximadamente 3B activos por token, repartidos en 256 expertos de los que se activan 8. Incorpora una torre de vision (pipeline image-text-to-text) y una cabeza MTP de una sola capa con 42 tensores `language_model.mtp.*`, conservada del modelo fuente durante la conversion. La arquitectura hibrida GDN que menciona la model card explica que TurboQuant KV penalice el decode en contexto largo en este modelo concreto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; la model card solo describe el proceso de cuantizacion, no el preentrenamiento ni el fine-tune. La innovacion tecnica destacable es el injerto de la cabeza MTP y su explotacion mediante Lightning MTP en oMLX: decodificacion especulativa con profundidad de borrador 3 por defecto, que alcanza 2,59 tokens por ciclo de verificacion y un 87% de aceptacion de borradores. La conversion se hizo con oMLX 0.6.4 (`/admin/api/oq/start`, nivel 4, grupo 64, enhanced, preserve_mtp). El chat template es el del modelo fuente y renderiza las definiciones de herramientas antes del mensaje de sistema, lo que permite reutilizar el bloque de herramientas de OpenCode entre sesiones mediante la cache de prefijo.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 262.144 tokens; se han verificado sesiones de mas de 120k tokens.
- Razonamiento agentico multi-paso: la suite de seis pruebas de GitOps con hasta 14 llamadas a herramientas se resuelve con 18/18 aciertos.
- Tool calling y function calling, con el bloque de herramientas renderizado antes del mensaje de sistema y cacheable por prefijo.
- Capacidades multimodales de imagen a texto gracias a la torre de vision conservada en la cuantizacion.
- Modo thinking activado por defecto en el template.
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP), con profundidad de borrador configurable.
- Capacidades multilingues: la calibracion se hizo con un dataset code-multilingual, pero no se detallan los idiomas soportados.
- Orientado a tareas de agente con servidores MCP (Flux MCP como caso de referencia).

## Casos de uso

- GitOps agentico con OpenCode y Flux MCP: el modelo consulta el estado del cluster, lee documentacion de API y traza pipelines de entrega en varios pasos con hasta 14 llamadas a herramientas, que es exactamente el escenario para el que fue construido y medido.
- Auditoria de clusters a JSON: a partir de la salida de herramientas MCP, el modelo estructura inventarios y hallazgos en JSON con un presupuesto de 12 llamadas, con un tiempo mediano de 130,2 s en M2 Max.
- Asistente de documentacion de APIs: lee especificaciones y responde preguntas de versionado o endpoints encadenando busquedas (prueba agt3, 10 llamadas, 62,8 s medianos).
- Catalogacion de patrones de repositorio: identifica convenciones y plantillas en un conjunto de repositorios, tarea en la que este build supero al de referencia pyros-vault (3/3 frente a 2/3).
- Analisis de imagenes tecnicas: al conservar la torre de vision, puede interpretar diagramas, capturas de paneles o esquemas junto a texto en la misma conversacion.
- Sesiones largas de ingenieria: con 262k de contexto y mas de 120k verificados, es adecuado para mantener el hilo de un repositorio o un cluster completo durante una sesion de trabajo sin truncar.
- Prototipado local en Apple Silicon: al ocupar unos 20,3 GB residentes, permite tener el modelo cargado en un Mac Studio de 96 GB junto al resto del entorno de desarrollo.

## Benchmarks y rendimiento

Suite agentica de seis pruebas de GitOps (servidor Flux MCP contra un cluster de fixture, OpenCode 1.18.29, oMLX 0.6.4, tres repeticiones por prueba, un solo modelo residente, cache limpiada una vez por suite), sobre Mac Studio M2 Max de 96 GB:

| Prueba (presupuesto de llamadas) | Este build | pyros-vault oQ4e | Mediana de tiempo, este build |
|---|---|---|---|
| agt1 respuesta desde contexto (0) | 3/3 | 3/3 | 7,1 s |
| agt2 busqueda de version (3) | 3/3 | 3/3 | 15,9 s |
| agt3 lectura de doc de API (10) | 3/3 | 3/3 | 62,8 s |
| agt4 auditoria de cluster a JSON (12) | 3/3 | 3/3 | 130,2 s |
| agt5 catalogo de patrones de repo (10) | 3/3 | 2/3 | 120,1 s |
| agt6 traza de pipeline de entrega (14) | 3/3 | 3/3 | 177,2 s |
| **Aciertos** | **18/18** | **17/18** | suite 24,4 min frente a 24,9 min |

Rendimiento del servidor en turnos agenticos (medianas por prueba): prefill de 426 a 557 tok/s y decode de 63 a 91 tok/s con Lightning MTP a 2,59 tokens por ciclo de verificacion y 87% de aceptacion de borradores. El build de pyros-vault midio 420-557 tok/s de prefill y 61-92 tok/s de decode el mismo dia. En contexto largo, por encima de 100k tokens, la referencia del mismo equipo es de unos 280 tok/s de prefill y 45 tok/s de decode. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: unos 20,3 GB residentes para el payload de 21,61 GB; el modelo se probo en un Mac Studio M2 Max de 96 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el entorno de referencia es M2 Max de 96 GB. No hay datos de despliegue en A100, H100 o RTX 4090 para este build concreto.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada holgada; el formato es MLX y no esta pensado para CUDA.
- Opciones de despliegue: oMLX 0.6.4 en Apple Silicon, que es el unico runtime que explota la cabeza MTP mediante Lightning MTP. mlx-lm carga los pesos de texto pero ignora la cabeza MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 426-557 tok/s y decode de 63-91 tok/s en turnos agenticos; en contexto largo, unos 280 tok/s de prefill y 45 tok/s de decode. TurboQuant KV desactivado mejora el decode un 21% en esta arquitectura hibrida GDN, a costa de un 10% de prefill.
- Ajustes medidos: `mtp_enabled` a true con profundidad de borrador 3; profundidad 6 sube un 16% los tokens por ciclo pero no mejora el tiempo de pared. Temperatura 1.0, top_k 0 y top_p 0.95 rindieron mejor que temperatura 0.7 con top_k 20 en la suite agentica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Rendimiento en la suite |
|---|---|---|---|---|---|
| Este build (stefanprodan oQ4e) | 35B totales, ~3B activos | 262.144 | MLX safetensors, 4 bits con overrides | MIT | 18/18, decode 63-91 tok/s |
| pyros-vault Ornith-1.5-35B-A3B-BigBang-oQ4e-mtp | 35B totales, ~3B activos | 262.144 | MLX safetensors, 4 bits con overrides | MIT | 17/18, decode 61-92 tok/s |
| pyros-vault Ornith-1.5-35B-A3B-BigBang-oQ6e-mtp | 35B totales, ~3B activos | 262.144 | MLX safetensors, 6 bits | MIT | no disponible |
| pyros-vault Ornith-1.5-35B-A3B-BigBang-oQ8e-mtp | 35B totales, ~3B activos | 262.144 | MLX safetensors, 8 bits | MIT | no disponible |

Los tres builds hermanos comparten fuente y receta de conversion; la unica diferencia entre este y el oQ4e de pyros-vault es que tensores promociona por encima de 4 bits la pasada de sensibilidad. La diferencia de un acierto en la suite entra dentro de la varianza entre repeticiones segun el autor. No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion de 4 bits con overrides selectivos: puede degradar calidad frente al modelo fuente en tareas no cubiertas por la calibracion `oqe_code_multilingual`.
- La cabeza MTP solo se aprovecha en oMLX con Lightning MTP; en mlx-lm se ignora y se pierde la aceleracion por decodificacion especulativa.
- El formato MLX limita el despliegue a Apple Silicon; no hay artefactos para CUDA ni para runtimes tipo vLLM o llama.cpp.
- Los benchmarks son una suite agentica propia de GitOps sobre un cluster de fixture, no benchmarks academicos estandar; no deben extrapolarse a otras tareas sin validacion.
- La muestra de evaluacion es pequena (seis pruebas, tres repeticiones) y la diferencia de un acierto frente al build de referencia esta dentro de la varianza, segun el propio autor.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base o del fine-tune.
- No se detallan los idiomas soportados; el soporte multilingue no esta verificado.
- TurboQuant KV esta desactivado en la configuracion medida porque penaliza el decode un 21% en esta arquitectura hibrida GDN; activarlo cambia el perfil de rendimiento.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo fuente y del fine-tune de EryriLabs antes de desplegar en produccion.
- El repositorio tiene muy poca traccion (28 descargas, 0 likes) y una unica fuente de evaluacion, la del propio autor de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanprodan/Ornith-1.5-35B-A3B-BigBang-oQ4e-mtp
- Modelo base: https://huggingface.co/EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP
- Build hermano oQ4e de pyros-vault: https://huggingface.co/pyros-vault/Ornith-1.5-35B-A3B-BigBang-oQ4e-mtp
- Build hermano oQ6e de pyros-vault: https://huggingface.co/pyros-vault/Ornith-1.5-35B-A3B-BigBang-oQ6e-mtp
- Build hermano oQ8e de pyros-vault: https://huggingface.co/pyros-vault/Ornith-1.5-35B-A3B-BigBang-oQ8e-mtp
- Repositorio de oMLX: https://github.com/jundot/omlx
- Organizacion ornith-ai: https://huggingface.co/ornith-ai
- Organizacion EryriLabs: https://huggingface.co/EryriLabs
