# PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0

## Resumen

Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0 es una cuantizacion GGUF del modelo Qwen3.8-Flash-Next, un transformer de tipo mezcla de expertos (MoE) con 180 000 millones de parametros totales y 512 expertos, desarrollado originalmente por el equipo Qwen. Esta version la publica PaoAI, un cuantizador de la comunidad no afiliado a Qwen, y esta especificamente optimizada para ejecutarse en hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151) con 128 GB de memoria unificada.

El objetivo del artefacto es doble: por un lado, ofrecer una cuantizacion Q4 de alta fidelidad (denominada Q4-2.0) que reduce la divergencia respecto al modelo BF16 original un 72,2 % frente a la version Q4-1.0 del mismo autor, con una perplejidad de 2,134 frente a los 2,081 del original. Por otro, empaquetar el modelo junto con una cabeza de borrador compartida (shared-Q5_K, 1,88 GB) para decodificacion especulativa sin perdida, todo dentro de un motor de contenedor sellado (paoai-engine 2.0.0) que acelera la lectura de prompts mediante NPU y GPU de forma automatica.

La relevancia actual radica en que permite ejecutar un modelo de 180B con una ventana de contexto completa de 261 888 tokens dentro de los 128 GB de memoria unificada de un equipo de sobremesa con APU Strix Halo, con velocidades de lectura de prompt de entre 1 429 y 1 584 tokens por segundo y generacion de hasta 61,6 tokens por segundo en tareas de edicion de ficheros. El repositorio ocupa 108,3 GB y la licencia es qwen-community-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 512 expertos, precision dinamica capa por capa |
| Parametros totales | 176 943 899 520 (~180B) |
| Parametros activos | no disponible |
| Longitud de contexto | 261 888 tokens |
| Tipos de cuantizacion | Q4-2.0 (106,4 GB / 99,13 GiB) + cabeza de borrador shared-Q5_K (1,88 GB / 1,75 GiB); existe tambien una release Q2-1.0 de 78,3 GB |
| Idiomas soportados | en |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 512 expertos y aproximadamente 180 000 millones de parametros totales. La model card no detalla el numero de parametros activos por token ni la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La cuantizacion emplea precision dinamica capa por capa, lo que sugiere que distintas capas reciben esquemas de cuantizacion diferentes segun su sensibilidad.

La innovacion tecnica principal de esta release es el binomio formado por la cuantizacion Q4-2.0 y el motor paoai-engine 2.0.0. La cuantizacion se evalua contra el BF16 original con una suite congelada de 5 dominios y 4 x 4096 tokens, obteniendo una KLD media de 0,0904, una perplejidad de 2,134 (+2,54 % sobre BF16) y un 92,05 % de coincidencia en la siguiente palabra codiciosa. El motor incorpora aceleracion de lectura de prompts mediante NPU y GPU con fallback automatico a solo GPU, decodificacion especulativa sin perdida (deriva maxima de muestreo de 0,000000 en 989 tokens) y una cabeza de borrador compartida un 54,5 % mas pequena que un Q8_0 independiente. El codigo fuente del motor permanece privado.

## Capacidades

- Generacion de texto conversacional y de prosa, con velocidades medidas de 38,4 t/s en el primer request en frio y 30,7 t/s en modo probabilistico con temperatura 0,6.
- Razonamiento profundo con modo de pensamiento activado (Thinking-ON), con 37,0 t/s de generacion y una tasa de aceptacion de borrador del 56,1 %.
- Generacion y edicion de codigo: 48,1 t/s en tareas de coding a 8K y 61,6 t/s en reescritura y edicion de ficheros.
- Recuperacion exacta en contexto largo: supera pruebas de aguja exacta a 64K, 128K y 245K tokens (PASS en las tres).
- Llamada a herramientas y uso agentico: el benchmark de 17 herramientas con 29K de contexto obtiene 16/16 PASS, incluyendo rewind de prefijo en 2 slots.
- Razonamiento matematico determinista: paridad exacta verificada (391*7 = 2737).
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Decodificacion especulativa integrada en el motor, sin alteracion de la distribucion de muestreo.

## Casos de uso

- Edicion de codigo en produccion sobre repositorios grandes: con 261 888 tokens de contexto y 61,6 t/s en reescritura de ficheros, el modelo puede recibir un arbol de codigo extenso y devolver parches completos en una sola pasada, reduciendo la necesidad de trocear el repositorio.
- Asistentes de programacion agenticos: el resultado de 16/16 PASS en el benchmark de 17 herramientas con 29K de contexto indica que puede encadenar llamadas a funciones y mantener el estado entre turnos, lo que lo hace apto para integrarse en pipelines de CI/CD o en IDE con tool calling.
- Analisis de documentacion tecnica extensa: la recuperacion exacta verificada a 245K tokens permite consultar manuales, normativas o bases de conocimiento de cientos de miles de tokens sin perder informacion intermedia.
- Razonamiento profundo por lotes: el modo Thinking-ON a 37,0 t/s es adecuado para tareas de analisis que requieren cadenas de razonamiento largas, como revision de disenos de arquitectura o auditoria de codigo.
- Inferencia local en estacion de trabajo con APU Strix Halo: al caber en 128 GB de memoria unificada con un pico sostenido de 98,54 GiB, permite desplegar un modelo de 180B en un equipo de sobremesa sin GPU dedicada de gran formato.
- Laboratorios de investigacion con requisitos de reproducibilidad: la verificacion de que la decodificacion especulativa no altera la distribucion de muestreo (deriva 0,000000) hace que los resultados sean reproducibles frente al modelo BF16.
- Sustitucion de API en prototipos con endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede exponerse detras de una interfaz compatible con OpenAI para pruebas de integracion.

## Benchmarks y rendimiento

Resultados de calidad de cuantizacion frente al BF16 original (suite de 5 dominios, 4 x 4096 tokens, PPL BF16 = 2,0809):

| Metrica | BF16 original | Q4-1.0 | Q4-2.0 (NPU+GPU) |
|---|---:|---:|---:|
| KLD media | 0 | 0,3256 | 0,0904 (-72,2 % vs Q4-1.0) |
| Perplejidad | 2,081 | 2,402 (+15,44 %) | 2,134 (+2,54 %) |
| Coincidencia siguiente palabra | 100 % | 84,6 % | 92,05 % |
| Huella modelo + borrador | 329,7 GiB | 102,8 GB + 4,14 GB | 106,4 GB + 1,88 GB |

Velocidad medida en contenedor paoai-engine 2.0.0 sobre Strix Halo de 128 GB (contexto 261 888):

| Prueba | Lectura (pp) | Escritura (tg) | Aceptacion borrador |
|---|---:|---:|---:|
| 8K coding | 1 541,3 t/s | 48,1 t/s | 82,6 % |
| 8K edicion de ficheros | 1 583,7 t/s | 61,6 t/s | 88,5 % |
| 8K razonamiento (Thinking-ON) | 1 531,8 t/s | 37,0 t/s | 56,1 % |
| 8K probabilistico (temp 0,6) | 1 555,3 t/s | 30,7 t/s | 41,1 % |
| 8K prosa (primer request en frio) | 1 113,3 t/s | 38,4 t/s | 59,7 % |
| 64K aguja exacta | 1 553,7 t/s | 46,3 t/s | 75,0 % |
| 128K aguja exacta | 1 528,9 t/s | 49,4 t/s | 81,3 % |
| 245K aguja exacta | 1 429,0 t/s | 49,2 t/s | 81,3 % |

Prueba de saturacion termica de 10 minutos a 120 W (616,4 s, 12 iteraciones de ~65,4K de contexto): 1 471,1 t/s de lectura, 40,0 t/s de escritura, estabilidad inicio/fin de 0,9971, pico de RAM de 98,54 GiB y cero throttles termicos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 106,4 GB para el modelo Q4-2.0 mas 1,88 GB para la cabeza de borrador; el pico sostenido medido es de 98,54 GiB sobre 128 GB de memoria unificada.
- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada; el motor requiere `iommu=pt` y la variable `PAOAI_CTX=261888` para el contexto completo.
- GPU dedicadas: no se documentan requisitos ni rendimiento para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en el sentido de que cabe en la memoria unificada de una APU Strix Halo de 128 GB; no se indica compatibilidad con GPUs de consumo discretas de 24 GB o menos.
- Despliegue: llama.cpp como libreria base, con el motor propietario paoai-engine 2.0.0 distribuido como imagen de contenedor (`ghcr.io/guevae2/paoai-engine:2.0.0`, extraida con `podman pull`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: los valores medidos aparecen en la tabla de benchmarks; el primer request de 128 tokens o mas tras el arranque paga una inicializacion XRT de aproximadamente 1,9 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0 (Q4-2.0) | ~180B MoE, 512 expertos | 261 888 | GGUF, qwen-community-1.0 | KLD 0,0904, PPL 2,134, hasta 61,6 t/s en edicion |
| Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF (Q2-1.0) | ~180B MoE, 512 expertos | 261 888 | GGUF, qwen-community-1.0 | Release de 78,3 GB del mismo autor; 997,6 pp / 53,5 tg medidos |
| Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF (Q4-1.0) | ~180B MoE, 512 expertos | 261 888 | GGUF, qwen-community-1.0 | KLD 0,3256, PPL 2,402, huella 102,8 GB + 4,14 GB de borrador |
| Qwen3.8-27B Q4-1.1 | 27B | no disponible | GGUF, qwen-community-1.0 | Verificado en el mismo motor: 952,0 pp / 41,6 tg |

No se dispone de datos de benchmarks estandar que permitan comparar el rendimiento cognitivo con modelos de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- La model card declara unicamente ingles como idioma soportado, por lo que el rendimiento en castellano u otros idiomas no esta verificado.
- No se documentan sesgos conocidos, pero al ser una cuantizacion de un modelo base sin informacion sobre alineamiento, el riesgo de alucinacion y de respuestas sesgadas debe evaluarse en el caso de uso concreto.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el fichero LICENSE del repositorio antes de desplegar en produccion.
- El motor paoai-engine 2.0.0 tiene codigo fuente privado y esta distribuido como imagen de contenedor sellada, lo que limita la auditabilidad y la portabilidad fuera del hardware objetivo.
- El rendimiento medido corresponde exclusivamente a AMD Strix Halo con 128 GB de memoria unificada; no hay datos para otras GPUs ni para despliegues en nube.
- El contexto completo de 261 888 tokens requiere 128 GB de memoria unificada; configuraciones con menos memoria obligaran a reducir la ventana o a usar la release Q2-1.0 de 78,3 GB.
- El primer request tras el arranque del servidor incurre en una penalizacion de inicializacion NPU de aproximadamente 1,9 s.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre los resultados declarados.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0
- Release Q2-1.0 del mismo autor: https://huggingface.co/PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Imagen del motor: ghcr.io/guevae2/paoai-engine:2.0.0
