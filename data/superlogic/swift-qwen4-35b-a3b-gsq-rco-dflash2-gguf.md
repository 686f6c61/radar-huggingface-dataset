# SuperLogic/Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF es un empaquetado GGUF de SuperLogic sobre el modelo Swift-Qwen4-35B-A3B de UkisAI, un derivado de razonamiento eficiente de Qwen4-35B-A3B (arquitectura MoE, 35.037.607.040 parametros totales segun metadatos del Hub, con 3B activos por token segun el sufijo A3B). El paquete no introduce pesos nuevos: reorganiza los pesos cuantizados GSQ-RCO IQ3_XXS en una disposicion "trunk-40" y anade una cabeza borrador DFlash2, un perfil de enrutamiento de expertos y un proyector de vision, todo orientado a ejecutarse en el motor propietario Flash2.

Su relevancia practica es que promete ejecutar un MoE de 35B con contexto de 300K en una GPU de portatil de 8 GB de VRAM (RTX 4060 Laptop, sm_89) con decodificacion especulativa por sufijo para edicion de codigo. Conviene subrayar que las cifras de velocidad (~110 tok/s en chat, ~200 tok/s en ediciones de codigo) solo se obtienen con el motor Flash2 y su configuracion concreta; en llama.cpp, Ollama o LM Studio estos pesos rinden a velocidad ordinaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con cabeza borrador DFlash2 y drafter de copia por sufijo |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3B (indicado por el sufijo A3B; no detallado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens configurados (300K segun la model card; 247K tokens vivos medidos) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO), IQ4_NL para tabla PLE / n-gram, q4_0 para la cabeza DFlash2, BF16 para el proyector de vision |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout trunk-40 propietario + shard GGUF estandar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Alibaba Cloud con 35B parametros totales y aproximadamente 3B activos por token. Sobre esa base, UkisAI publico Swift, un ajuste fino orientado a "razonamiento eficiente": segun su model card original, reduce un 54,2% los tokens de pensamiento (mediana en Terminal-Bench 2.1) y mejora respecto al base en +7,0 pp en Terminal-Bench, +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026. Fue entrenado para esfuerzo de razonamiento `xhigh`. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

La aportacion de esta release es de ingenieria de inferencia, no de entrenamiento: los pesos se reorganizan en el layout trunk-40 que lee el motor Flash2, se anade una cabeza borrador DFlash2 (`dflash2-q4_0-sel4.pack`), un perfil de enrutamiento de expertos (`expert-profile-40x256.bin`) para la cache por capas, y un drafter de copia de 24 gramos junto con decodificacion especulativa. La configuracion usa K/V en fp16 con 4096 celdas residentes y ventana WIN 16. El proyector de vision (`mmproj-BF16.gguf`) es el mismo del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo de pensamiento eficiente (etiquetas think) entrenado para esfuerzo `xhigh`.
- Programacion y edicion de codigo, con soporte especifico para ediciones tipo copiar-pegar mediante el drafter de sufijo.
- Matematicas y tareas de razonamiento de competicion (AIME 2026 segun la model card de Swift).
- Razonamiento agente y multi-paso (Terminal-Bench 2.1).
- Capacidades de vision a traves del proyector `mmproj-BF16.gguf`.
- Servidor compatible con rutas de API OpenAI chat, Anthropic messages y Responses.
- Contexto largo de hasta 262.144 tokens configurados.

## Casos de uso

- Edicion de codigo asistida en portatil: con el drafter de sufijo y el motor Flash2, el modelo puede aplicar ediciones copiar-pegar sobre archivos grandes a ~200 tok/s en una GPU de 8 GB, lo que lo hace viable para entornos de desarrollo sin estacion de trabajo dedicada.
- Asistente de terminal y automatizacion agente: su buen resultado en Terminal-Bench 2.1 y el modo de razonamiento eficiente permiten encadenar comandos y decisiones multi-paso con menos tokens de pensamiento, reduciendo coste y latencia.
- Analisis de repositorios completos: el contexto de 262.144 tokens permite cargar varios archivos o un modulo entero y hacer preguntas de arquitectura o refactorizacion sin trocear manualmente.
- Atencion al cliente bilingue ingles-chino: conversaciones multi-turno con contexto largo, sirviendo por las rutas OpenAI o Anthropic del servidor incluido.
- Documentacion tecnica y resumenes de codigo: generacion de explicaciones y comentarios sobre bases de codigo extensas aprovechando la ventana de contexto.
- Tareas de vision en local: con el proyector BF16 puede procesar imagenes (capturas, diagramas) junto a texto, aunque no se detallan benchmarks de vision.
- Prototipado de agentes con tool calling en entornos con recursos limitados: al caber en 8 GB de VRAM y exponer API compatible con OpenAI, sirve para probar flujos de agentes en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta release en la informacion disponible. La model card cita cifras de la model card original de Swift respecto al base Qwen4-35B-A3B:

| Metrica | Diferencia frente al base |
|---|---|
| Tokens de pensamiento (mediana, Terminal-Bench 2.1) | -54,2% |
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |

Rendimiento de inferencia medido en RTX 4060 Laptop (8 GB, sm_89) con el motor Flash2, configuracion heredada de la release Dflash2 del modelo base:

| Escenario | Velocidad |
|---|---|
| Chat / prosa | ~110 tok/s |
| Ediciones de codigo (copiar-pegar) | ~200 tok/s |
| Contexto 300K | 247K tokens vivos, ~111 tok/s |

Estas cifras son el envelope del modelo base Dflash2, no un benchmark independiente de Swift.

## Requisitos de hardware

- VRAM: 8 GB o mas en GPU NVIDIA (sm_89 o superior probado); la cache de expertos ocupa ~3 GiB tras el primer arranque.
- RAM: 32 GB recomendados (cache K/V, expertos y page cache).
- GPU recomendadas: RTX 4060 Laptop 8 GB (medido); cualquier NVIDIA con 8 GB o mas y sm_89+.
- Disco: ~30 GB.
- Sistema y Python: Windows 10/11 o Linux; Python 3.12+.
- Despliegue acelerado: exclusivamente con el motor Flash2 (repositorio GitHub `zgsndzq/qwen4-35b-flash2`), usando `llmserver-swift.json` y los archivos raiz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`).
- Despliegue estandar: el shard `standard/` es un GGUF normal que funciona en llama.cpp, Ollama, LM Studio, Unsloth, Strata o cualquier runtime compatible con Qwen4, pero a velocidad ordinaria, sin las cifras de 110/200 tok/s.
- Latencia y throughput: los indicados en la tabla de benchmarks; no hay datos adicionales de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF (esta release) | 35B totales, ~3B activos | 262.144 | Apache-2.0 | Requiere motor Flash2 para las velocidades anunciadas |
| UkisAI/Swift-Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache-2.0 | Modelo base; sin layout trunk-40 ni drafter DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache-2.0 | Modelo original de Alibaba Cloud; sin el ajuste de razonamiento eficiente |

No se dispone de datos de benchmarks comparativos directos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las velocidades de ~110 y ~200 tok/s no se obtienen con pesos GGUF en runtimes genericos; solo con el motor Flash2 y sus flags. En llama.cpp, Ollama o LM Studio el rendimiento es ordinario.
- Los archivos raiz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`) no son intercambiables con los shards de `standard/`.
- El shard `standard/` necesita emparejarse con el shard 1 del repositorio de UkisAI para funcionar en runtimes estandar.
- Solo se han realizado pruebas de aplicacion (carga, servicio de las tres rutas de API y respuestas correctas); no hay evaluacion independiente de calidad de Swift en esta release.
- Idiomas limitados a ingles y chino; no se garantiza rendimiento en castellano.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de razonamiento, conviene validar salidas en produccion.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el motor Flash2 es un componente externo con su propia licencia y requisitos de instalacion.
- El primer arranque tarda varios minutos en llenar la cache de expertos (~3 GiB de VRAM); es comportamiento esperado.
- Requiere Python 3.12+ y DLLs CUDA colocadas en `bin/` o referenciadas en la configuracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
