# ziouf/Qwen4-35B-A3B-Uncensored-Loom

## Resumen

Qwen4-35B-A3B-Uncensored-Loom es un paquete de despliegue en formato Loom (`recipe`) publicado por el usuario ziouf para el modelo OpenUncensored/Qwen4-35B-A3B-Uncensored. No se trata de un modelo entrenado desde cero, sino de un port que empaqueta el programa Loom, la configuracion y el lock de origenes para cargar los pesos desde el GGUF fuente Q4_K_M. El modelo base es un transformer con arquitectura MoE de la familia Qwen4, con 35 mil millones de parametros totales y 3 mil millones activos por token.

La arquitectura interna se identifica como `qwen4exp`, con 40 capas, dimension oculta de 2048, 16 cabezas de atencion con 2 cabezas KV, dimension de cabeza 256, FFN MoE de 512 y vocabulario de 248.320 tokens. El contexto nativo declarado es de 1.048.576 tokens, con un pool KV de 1.218.560 posiciones. Incorpora decodificacion especulativa mediante un drafter MTP de profundidad 3 y vision a traves de un proyector mmproj en BF16.

La relevancia de esta ficha reside en que el paquete esta especificamente orientado a hardware Strix Halo con ROCm, y su estado de validacion es parcial: las pruebas de kernel arrojan 52/54 correctas, con dos fallos atribuidos a un bug de driver GPU documentado, y la equivalencia token a token frente a llama.cpp permanece sin verificar. El modelo esta etiquetado como "uncensored" y soporta ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer MoE, 40 capas, hidden 2048, 16/2 cabezas de atencion, head_dim 256, MoE ffn 512) |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 1.048.576 tokens nativos (pool KV de 1.218.560 posiciones) |
| Tipos de cuantizacion | Q4_K_M (GGUF fuente); proyector de vision en BF16 |
| Idiomas soportados | Ingles, frances |
| Licencia | no disponible |
| Formato de pesos | GGUF fuente (Q4_K_M + mmproj + mtp); paquete Loom (`model.json` + config + lock de origenes) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con mezcla de expertos (MoE). La configuracion declarada incluye 40 capas, dimension oculta de 2048, 16 cabezas de atencion con 2 cabezas KV (GQA), dimension de cabeza 256, FFN MoE de 512 y un vocabulario de 248.320 tokens. Con 35B parametros totales y 3B activos por token, el coste computacional por token se mantiene bajo en comparacion con un modelo denso del mismo tamano, a costa de requerir memoria para todos los expertos.

El paquete incorpora decodificacion especulativa mediante un drafter MTP (multi-token prediction) de profundidad 3, lo que permite generar varios tokens por paso de verificacion. Tambien incluye un proyector de vision mmproj en BF16 para entrada de imagenes. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. El autor del port no documenta estos extremos en la model card.

## Capacidades

- Generacion de texto en ingles y frances.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4, sin benchmarks publicados en esta ficha).
- Entrada de vision: soporta imagenes mediante el proyector mmproj BF16.
- Decodificacion especulativa con drafter MTP de profundidad 3, orientada a reducir latencia.
- Soporte de tool calling y bucles de agente: la validacion incluye una prueba de agent tool-loop de 6 turnos con `golden_match` superada.
- Contexto largo de hasta 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Modelo etiquetado como "uncensored": el autor no aplica restricciones de contenido adicionales sobre el modelo base.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin fragmentacion.
- Asistentes conversacionales multi-turno: el pool KV de 1.218.560 posiciones permite mantener historiales largos sin truncar, adecuado para atencion al cliente o asistencia tecnica sostenida.
- Procesamiento de documentos con imagenes: el proyector mmproj BF16 habilita tareas de extraccion de informacion de capturas, formularios escaneados o diagramas combinadas con texto.
- Pipelines de agentes con tool calling: la validacion superada del bucle de herramientas de 6 turnos respalda su uso en flujos de agente que invocan funciones externas de forma iterativa.
- Despliegue en hardware Strix Halo: el paquete esta optimizado para ROCm en esta plataforma, con la recomendacion explicita de usar `--pool_backing=fixed` para evitar el fallo conocido de `gpu.event_wait`.
- Generacion de codigo asistida: con 3B parametros activos, el coste por token es contenido, lo que permite integrarlo en entornos de desarrollo con latencia interactiva.
- Traduccion y generacion bilingue ingles-frances: el modelo declara soporte para ambos idiomas, util en entornos corporativos francoparlantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta el estado de validacion del port:

| Prueba | Resultado |
|---|---|
| Tests unitarios de kernel | 52/54 correctos (2 fallos por `DATA_LOSS gpu.event_wait`, ROCm/hrx-system#3624) |
| Consistencia (determinismo + concurrencia == secuencial) | PASS |
| Equivalencia de decodificacion especulativa | PASS (6/6 completaciones identicas) |
| Bucle de herramientas de agente | PASS (6 turnos, `golden_match`) |
| Golden token a token frente a llama.cpp | No verificado (ningun build de llama.cpp disponible carga `qwen4exp`) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo se distribuye en Q4_K_M, por lo que los pesos ocupan aproximadamente 20 GB, a lo que hay que sumar el pool KV para contexto largo y el proyector de vision BF16.
- GPU recomendadas: el paquete esta orientado especificamente a AMD Strix Halo con ROCm; no se documentan otras plataformas validadas.
- Cabe en GPU de consumo: no confirmado; el autor solo valida el entorno Strix Halo.
- Opciones de despliegue: `loom-fetch` para adquirir los pesos y `loom-serve` para servir el modelo (`--model=<dir>/model.json --listen=127.0.0.1:8002 --pool_backing=fixed`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; de hecho, se indica que ningun build de llama.cpp probado carga la arquitectura `qwen4exp`.
- Latencia y throughput: no disponibles; el autor indica que publicara una ficha de rendimiento cuando exista un build de llama.cpp compatible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La equivalencia token a token frente a llama.cpp no esta verificada; no hay garantia de que las salidas coincidan con la implementacion de referencia.
- Dos tests de kernel fallan por un bug de driver ROCm documentado (`DATA_LOSS gpu.event_wait`), reproducible en GPU inactiva; no son fallos de correccion, pero afectan a la estabilidad en produccion.
- El uso de `--pool_backing=elastic` provoca perdida de datos en Strix Halo; es obligatorio usar `--pool_backing=fixed`.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- El modelo esta etiquetado como "uncensored", lo que implica ausencia de filtros de contenido y riesgo de generar material inapropiado o danino; requiere moderacion externa en produccion.
- Solo se declaran idiomas ingles y frances; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- El paquete depende de un GGUF fuente fijado (`81a0b3d8`); cambios en el repositorio de origen pueden romper la reproducibilidad.
- El ecosistema de despliegue es muy restringido: requiere el SDK hrx-loom 0.3.0 y no hay soporte confirmado en runtimes estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ziouf/Qwen4-35B-A3B-Uncensored-Loom
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF fuente: `OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF` @ `81a0b3d8`
- Incidencia de driver ROCm: ROCm/hrx-system#3624
