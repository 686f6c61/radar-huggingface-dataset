# philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac

## Resumen

Wisp-3.8-180B-Max-EXL3-Mac es un empaquetado de cuantizacion del modelo Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) desarrollado por Qwen, distribuido por philipjohnbasile junto con un runtime propio llamado Kapitsa orientado a Apple Silicon. El paquete combina la cuantizacion densa de Nace AI con las proyecciones EXL3 y la tabla de n-gramas de beamster, y anade un binario arm64 y scripts de servicio para ejecutar el modelo localmente en Macs con memoria unificada. La designacion 2.6 bpw se refiere unicamente a los expertos enrutados; las proyecciones densas conservan una precision afin mixta.

El modelo resuelve el problema de servir un MoE de gran tamano en hardware de consumo Apple sin GPU dedicada, apoyandose en una tabla de embeddings de n-gramas de 32 GB que se lee desde disco bajo demanda con un presupuesto de page-pool de 8 GiB. El repositorio ocupa 77,4 GB y el sistema medido por el autor es un M5 Max con 40 nucleos GPU y 128 GiB de memoria unificada.

Es relevante porque demuestra un flujo completo de inferencia local con contexto configurado de 65.536 tokens, especulacion MTP nativa de dos tokens y un servidor compatible con la API de Chat Completions en loopback, lo que permite conectar clientes como Qwen Code. No obstante, el paquete tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es la qwen-community-1.0, que impone condiciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun tags del repositorio |
| Parametros totales | 25.959.006.099 (dato de safetensors); el nombre comercial indica 180B, discrepancia no aclarada en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (contexto configurado en la ejecucion medida) |
| Tipos de cuantizacion | EXL3 a 2,6 bpw en expertos enrutados; precision afin mixta en proyecciones densas; 4-bit segun tags |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | safetensors, con runtime propietario Kapitsa y tabla de n-gramas separada |

## Arquitectura y entrenamiento

La model card identifica el modelo como un MoE derivado de Qwen3.8-Flash-Next y describe el proceso de empaquetado, no el entrenamiento original. Qwen entreno el modelo base; Wisp ensamblo la cuantizacion densa de Nace AI con las proyecciones EXL3 y la tabla de n-gramas de beamster. El paquete incluye tres revisiones upstream del modelo base: Qwen/Qwen3.8-Flash-Next, nace-ai/Qwen3.8-Flash-Next-MLX-4bit y beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw.

La innovacion tecnica destacable no esta en el entrenamiento sino en el runtime: Kapitsa es un binario arm64 con firma ad-hoc que enlaza bibliotecas del sistema Apple, compila shaders Metal en la primera instalacion y mantiene un estado adaptativo KFlash independiente de la cache de prefijo en disco, que aparece deshabilitada. La tabla de embeddings de n-gramas de 32 GB se lee desde disco mediante pread acotado con un presupuesto de page-pool de 8 GiB, y el motor reserva un presupuesto de 54.000.000.000 bytes (50,29 GiB). El paquete usa especulacion MTP nativa de dos tokens. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante un endpoint compatible con Chat Completions en loopback (puerto 8080 por defecto).
- Razonamiento con esfuerzo configurable: la medicion del autor usa "medium reasoning effort".
- Reparacion de codigo: el panel de evaluacion son nueve tareas de code-repair.
- Integracion con cliente de codigo Qwen Code 0.29.3 mediante autenticacion OpenAI y URL base local.
- Especulacion MTP de dos tokens para acelerar la decodificacion.
- Contexto configurable de hasta 65.536 tokens en la ejecucion documentada.
- Servicio local con seleccion de puerto mediante WISP_PORT y volcado de configuracion con `--print-config`.
- No se documentan capacidades de vision, audio, tool calling explicito ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Desarrollo asistido en local: conectar Qwen Code 0.29.3 al endpoint de loopback permite autocompletar y reparar codigo en el proyecto abierto sin enviar datos a la nube, aprovechando el contexto de 65.536 tokens para incluir varios ficheros.
- Reparacion automatizada de tests: el modelo paso 5 de 9 tareas de un panel de code-repair con razonamiento medio y limite de 180 segundos, por lo que encaja en bucles de correccion sobre suites de tests fallidos.
- Prototipado de agentes de codigo en Mac: el servidor expone la API de Chat Completions en 127.0.0.1:8080, lo que permite integrarlo en scripts y herramientas que ya hablan el protocolo OpenAI.
- Evaluacion de cuantizaciones EXL3: util para investigadores que quieran medir el impacto de 2,6 bpw en expertos enrutados frente a precisiones mayores sobre el mismo modelo base.
- Procesamiento por lotes de documentos largos: el contexto de 65.536 tokens y la tasa de 68,16 tokens/s observada por el cliente permiten resumir o extraer informacion de documentos extensos en una sola pasada.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local sobre memoria unificada, los prompts y las respuestas no salen del equipo, lo que resulta adecuado para codigo propietario o datos sensibles.
- Pruebas de rendimiento en Apple Silicon: el paquete incluye mediciones reproducibles (RSS pico, tasa de decodificacion, intervalos de muestreo) utiles para comparar M5 Max con otros chips.

## Benchmarks y rendimiento

| Medicion | Resultado | Metodologia |
|---|---:|---|
| Tareas de reparacion de codigo superadas | 5 de 9 | Panel de desarrollo de nueve tareas, razonamiento medio, limite de 180 s por tarea |
| Tasa observada por el cliente | 68,16 tokens/s | Mediana de las medianas de nueve tareas; incluye prefill y ida y vuelta HTTP |
| Tasa de decodificacion nativa | 82,55 tokens/s | Mediana sobre 194 peticiones Kapitsa, midiendo generacion tras el prefill |
| RSS pico del proceso | 49,891 GiB | Monitor del host con 1.540 intervalos de muestreo, sin crecimiento de swap |
| Presupuesto del motor | 54.000.000.000 bytes (50,29 GiB) | Configuracion de la ejecucion |
| Contexto configurado | 65.536 tokens | Un solo slot, especulacion MTP de dos tokens, pread acotado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor advierte que una cache nueva y un hardware frio pueden producir tiempos distintos, y que la calidad con contexto lleno y el comportamiento en Macs fisicos de 64 GiB o 96 GiB requieren mediciones separadas.

## Requisitos de hardware

- Espacio en disco: aproximadamente 78 GB para la descarga, mas espacio libre para macOS y la cache del runtime; se recomienda SSD local.
- Memoria: el sistema medido tenia 128 GiB de memoria unificada. El pico de proceso de 49,891 GiB supera el proxy historico de 54 GiB de RSS usado para cribar candidatos en hardware de 64 GiB, por lo que un Mac de 64 GiB no esta validado.
- Hardware probado: M5 Max con 40 nucleos GPU, macOS 27.2.1, arm64.
- GPU dedicadas: no aplica; el runtime es especifico de Apple Silicon y enlaza bibliotecas del sistema Apple.
- Opciones de despliegue: runtime Kapitsa incluido (`sh serve.sh`), servidor en loopback puerto 8080, variable WISP_PORT para cambiar puerto, WISP_CACHE_DIR para la cache. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Compilacion desde fuente: Xcode Command Line Tools y CMake 3.24 o superior; el build usa `-DKAPITSA_GIT=4f3ec6b` y se compila con `-j 1`.
- Latencia y throughput: 82,55 tokens/s de decodificacion nativa y 68,16 tokens/s observados por el cliente en el hardware medido; la primera instalacion puede tardar por la compilacion de shaders Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp-3.8-180B-Max-EXL3-Mac | 25.959.006.099 (safetensors) | 65.536 tokens configurados | EXL3 2,6 bpw en expertos, mixta en densas | qwen-community-1.0 | Repositorio HF con 0 descargas |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | pesos originales | qwen-community-1.0 | Modelo base en HF |
| nace-ai/Qwen3.8-Flash-Next-MLX-4bit | no disponible | no disponible | MLX 4-bit | no disponible | Repositorio HF |
| beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw | no disponible | no disponible | 2,6 bpw con proyecciones EXL3 | no disponible | Repositorio HF |

Los tres modelos comparables son los propios predecesores del paquete, por lo que la comparativa mide variantes de cuantizacion del mismo modelo base y no alternativas de otros fabricantes. No se dispone de datos de rendimiento de esas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre comercial indica 180B pero los safetensors declaran 25.959.006.099 parametros; conviene verificar la configuracion real antes de dimensionar hardware.
- Solo Apple Silicon: el binario es arm64, enlaza bibliotecas del sistema Apple y tiene firma ad-hoc; no funciona en Linux, Windows ni GPU NVIDIA.
- Hardware no validado: el comportamiento en Macs de 64 GiB y 96 GiB, y la calidad con el contexto lleno, no se han medido.
- Rendimiento modesto en codigo: 5 de 9 tareas de reparacion superadas en el panel del autor, con razonamiento medio y limite de 180 s.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos: no se aporta informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- Licencia: qwen-community-1.0 impone condiciones adicionales al uso comercial; es necesario revisar LICENSE y NOTICE.md antes de desplegar en produccion.
- Dependencia de disco: la tabla de n-gramas de 32 GB se lee bajo demanda, por lo que un SSD lento puede degradar la latencia.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-04), sin validacion externa de la comunidad.
- Cache de prefijo deshabilitada y estado KFlash adaptativo, lo que hace que los tiempos varian entre ejecuciones en frio y en caliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Wisp-3.8-180B-Max-EXL3-Mac
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/de4b8e4d43b917e7706784d8bb445c9af86a3540
- Variante MLX 4-bit: https://huggingface.co/nace-ai/Qwen3.8-Flash-Next-MLX-4bit
- Variante Sushi 2.6bpw: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw
- Documentacion de autenticacion de Qwen Code: https://github.com/QwenLM/qwen-code/blob/eec27c5d01c76665b6d712d5e3f3cf213d083672/docs/users/configuration/auth.md
- Manifiesto de release: release-manifest.json (incluido en el repositorio)
- Atribuciones: NOTICE.md (incluido en el repositorio)
- Licencia del modelo: LICENSE (incluido en el repositorio)
- Avisos del runtime: runtime/THIRD_PARTY_NOTICES (incluido en el repositorio)
