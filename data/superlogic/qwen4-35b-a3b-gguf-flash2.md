# SuperLogic/Qwen4-35B-A3B-GGUF-Flash2

## Resumen

Qwen4-35B-A3B-GGUF-Flash2 es un empaquetado optimizado del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mezcla de expertos (MoE) con 35.037.607.040 parametros totales y aproximadamente 3.000 millones de parametros activos por token (la designacion A3B indica 3B activos). Lo publica el usuario SuperLogic en Hugging Face como repositorio espejo de un repositorio canonico, y su interes no esta en los pesos en si, sino en el formato: reempaqueta una cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab en un layout denominado trunk-40 que carga directamente el motor propietario Flash2, junto con una cabeza borrador DFlash2 para decodificacion especulativa y un perfil de enrutamiento de expertos por capa.

El modelo base resuelve generacion de texto, razonamiento y edicion de codigo, con una ventana de contexto declarada de 307.200 tokens (ampliable a 524.288 con el ajuste adecuado). La propuesta de valor del repositorio es ejecutar un MoE de 35B en una GPU de portatil con 8 GB de VRAM manteniendo velocidades de decodificacion de tres cifras, algo que, segun la propia model card, solo se consigue con el motor Flash2 y una configuracion de flags concreta; con llama.cpp u Ollama se obtiene velocidad ordinaria.

Es relevante ahora porque demuestra una via practica de inferencia local de modelos grandes mediante cache de expertos en RAM, K/V residente parcialmente en VRAM y decodificacion especulativa con borrador de sufijos, con cifras medidas sobre hardware de consumo. La licencia del modelo base es Apache 2.0, y el repositorio admite solo ingles y chino como idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 |
| Parametros activos | Aproximadamente 3B (designacion A3B; cifra exacta no disponible) |
| Longitud de contexto | 307.200 tokens (512K con `--max-context 524288`) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (tronco); tabla de memoria PLE en IQ4_NL; K/V en fp16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards estandar y layout trunk-40 propietario para el motor Flash2) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parametros totales y activacion dispersa de aproximadamente 3B por token, lo que permite un coste de computo por token muy inferior al de un denso equivalente. El repositorio no entrena nada: parte de la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab y la reempaqueta en el layout trunk-40 que el motor Flash2 carga de forma nativa, anadiendo una cabeza borrador DFlash2 (suffix drafter) y un perfil de enrutamiento de expertos por capa que alimenta su cache. La model card insiste en que la numerica no cambia: es una release de layout y borrador, no una nueva cuantizacion.

La innovacion tecnica esta en el sistema de inferencia, no en los pesos. El motor combina decodificacion especulativa con un borrador de sufijos (coincidencia de n-gramas de 24 tokens, configurable via `QWEN4_SUFFIX_MIN/MAX_MATCH`), cache de expertos por capa residente en VRAM con el resto en RAM fijada (pinned), K/V en fp16 con 4096 celdas residentes y el resto en streaming, y una ventana de verificacion de 16 en lugar de 64. Segun las mediciones del autor, la ventana de lookup amplia (`--lookup-max-t 16 --lookup-sizes 4,8,12,16`) es la palanca principal en edicion de codigo, llevando de 128,9 a 200,3 tok/s, y la cache de expertos por capa eleva la tasa de acierto del 46% al 82%. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y prosa en ingles y chino.
- Razonamiento multi-paso y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Edicion de codigo sobre contexto ya visto, con rendimiento especialmente alto gracias al borrador de sufijos (200 tok/s en el ejemplo de edicion de 259 lineas HTML).
- Procesamiento de contextos muy largos: 247.855 tokens en vivo medidos, con salida no degradada segun el autor.
- Decodificacion especulativa integrada en el motor Flash2 (no disponible en runtimes genericos).
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles en este empaquetado.

## Casos de uso

- Edicion de codigo asistida en local: el modelo mantiene el contexto del fichero y el suffix drafter acelera las reescrituras sobre codigo ya visto, lo que encaja en tareas iterativas de refactorizacion sobre una GPU de 8 GB.
- Analisis de repositorios o documentos largos: con 300K tokens de contexto se puede cargar un arbol de codigo o un corpus documental extenso y hacer preguntas sobre el sin trocear, manteniendo 111 tok/s de decodificacion.
- Asistente de programacion embebido en IDE: el motor Flash2 corre en un portatil con RTX 4060 de 8 GB y 32 GB de RAM, por lo que es viable como backend local sin depender de la nube.
- Generacion de documentacion tecnica bilingue (ingles/chino): el modelo cubre ambos idiomas de forma nativa, util para equipos con documentacion en chino y entregables en ingles.
- Chat de soporte tecnico con contexto de manuales: la ventana larga permite inyectar manuales completos y mantener conversaciones multi-turno con historial extenso.
- Prototipado de agentes con contexto acumulado: la combinacion de contexto largo y velocidad estable permite mantener trazas de herramientas y resultados intermedios sin truncar.
- Investigacion sobre inferencia eficiente: el repositorio documenta flags, efectos medidos y callejones sin salida (K/V int8, `--kv-grow` en Windows), lo que lo hace util como banco de pruebas reproducible.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del autor sobre una RTX 4060 Laptop de 8.188 MiB, Ryzen 7 8845H y 32 GB DDR5, con Windows 11 y driver 621.47. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor medido | Condiciones |
|---|---|---|
| Prefill | 1.300+ tok/s | Prompts cortos |
| Prefill en contexto largo | 650 tok/s | Prompt de 247K tokens |
| Chat / prosa | 110 tok/s | 2.529 tokens en 27 s |
| Edicion de codigo | 200 tok/s | Edicion real de 259 lineas HTML, 2,18x sobre generacion nueva |
| Contexto 300K | 111,5 tok/s estable | 247.855 tokens vivos (80% de 307.200) |
| Acierto de cache de expertos | 71,6% | Perfil de 300K |
| Acierto de cache con slots por capa | 46% a 82% | Flag `--expert-cache-per-layer` |
| K/V int8 (descartado) | 37,5 tok/s frente a 91,8 tok/s fp16 | Decodificacion 2x mas lenta |

## Requisitos de hardware

- VRAM: 8 GB o mas en GPU NVIDIA (sm_89 o superior); probado con 8.188 MiB en RTX 4060 Laptop.
- RAM: 32 GB recomendados (2,5 GiB de K/V, 12 GiB de expertos y cache de paginas); con `--ram-experts-gb 12` se cubren 11,3 GiB y se evitan lecturas de fichero por peticion.
- GPU recomendadas: RTX 4060 Laptop, RTX 4070, RTX 4080, RTX 4090 y GPUs de datacenter A100/H100 si se busca mayor paralelismo; el requisito minimo es 8 GB de VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con el motor Flash2; con llama.cpp u Ollama los shards estandar cargan pero sin las velocidades medidas.
- Despliegue: motor Flash2 (repositorio GitHub del autor) para el layout trunk-40; llama.cpp u otro runtime compatible con Qwen4 para los shards de `standard/`. Ollama y TGI no estan confirmados para el layout propietario.
- Software: Windows 10/11 o Linux, Python 3.12+, CUDA con `cublas64_12.dll` o wheels cu12/cu13; el zip de release incluye el motor compilado.
- Disco: aproximadamente 30 GB para pesos y shard PLE; el repositorio completo ocupa 62,4 GB.
- Latencia y throughput: ver tabla de benchmarks; las cifras dependen del motor y de los flags documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF-Flash2 | 35B totales, ~3B activos | 307.200 (512K configurable) | Apache 2.0 | Hugging Face, motor Flash2 en GitHub | Optimizado para 8 GB de VRAM con motor propietario |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible en la informacion | Apache 2.0 | Hugging Face | Pesos originales sin empaquetado ni drafter |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible en la informacion | Apache 2.0 (heredada) | Hugging Face | Cuantizacion IQ3_XXS de origen, sin layout trunk-40 |
| MoE densos de 30-35B (generico) | 30-35B | Variable | Variable | Variable | No disponible comparativa concreta de rendimiento |

## Limitaciones y advertencias

- Las velocidades de 200 tok/s y 111 tok/s a 300K no se obtienen con runtimes genericos: requieren el motor Flash2 y los flags documentados; con llama.cpp u Ollama el rendimiento es ordinario.
- El layout trunk-40, la cabeza DFlash2 y el perfil de expertos no son intercambiables con los shards de `standard/`; mezclar ambos rompe la carga.
- Solo se declaran ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No hay datos publicados de benchmarks de calidad; las cifras son de velocidad, no de acierto.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en contextos muy largos si la informacion relevante queda fuera de la ventana efectiva.
- La cuantizacion IQ3_XXS es agresiva (3 bits) y puede degradar tareas de razonamiento fino o matematicas frente a los pesos en BF16.
- El motor Flash2 es software de terceros con dependencias CUDA y de driver concretas; `--kv-grow` no funciona en Windows por falta de VMM y el K/V int8 duplica la latencia.
- El repositorio es un espejo; conviene verificar el repositorio canonico antes de fijar una version en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el motor Flash2 puede tener condiciones propias no detalladas en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/SuperLogic/Qwen4-35B-A3B-GGUF-Flash2
- Repositorio canonico: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO IQ3_XXS: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
- Motor Strata (credito parcial): https://github.com/Niko1221/Strata
