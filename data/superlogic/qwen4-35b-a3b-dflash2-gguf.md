# SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

Qwen4-35B-A3B-Dflash2-GGUF es un reempaquetado del modelo Qwen4-35B-A3B (arquitectura MoE, 35.037.607.040 parametros totales, desarrollado por Alibaba Qwen) publicado por el usuario SuperLogic. No es una nueva cuantizacion ni un modelo entrenado desde cero: toma los pesos GSQ-RCO IQ3_XXS de ISTA-DASLab, los reorganiza en un layout "trunk-40" para el motor propietario Strata/Flash2 y anade una cabeza drafter DFlash2 junto con un perfil de enrutamiento de expertos. La numerica de los pesos permanece inalterada.

El objetivo declarado es ejecutar un modelo de 35B con contexto de 128K y cache K/V en fp16 en hardware de gama consumer: el autor reporta 91,5 tok/s de decodificacion y mas de 1.300 tok/s de prefill en un portatil con RTX 4060 de 8 GB de VRAM y 32 GB de RAM, con una tasa de acierto de la cache de expertos en GPU del 88,2%. Para ello el motor emplea decodificacion especulativa de dos niveles, cache de expertos por capa y cuerpo K/V residente en RAM fijada.

El repositorio ofrece dos vias de uso: los shards GGUF estandar (compatibles con llama.cpp con soporte Qwen4) y los ficheros especificos del motor Strata/Flash2, que no son intercambiables entre si. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capa MTP y tabla de memoria n-gram / PLE; layout trunk-40 para el motor Flash2 |
| Parametros totales | 35.037.607.040 |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ3_XXS (tronco y pesos enrutados/densos), IQ4_NL (tabla de memoria n-gram / PLE), q4_0 (cabeza drafter DFlash2), BF16 (proyector de vision opcional) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards estandar y ficheros de motor), safetensors (checkpoint fuente del drafter) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35.037.607.040 parametros totales y aproximadamente 3B activos por token, lo que explica el sufijo A3B. Incluye una capa MTP (multi-token prediction) y una tabla de memoria n-gram / PLE que en la version original ocupa 40,96 GB en BF16 y aqui se re-cuantiza a IQ4_NL para dejarla en 11,5 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card de este repositorio solo describe el reempaquetado.

La innovacion de esta publicacion no esta en el entrenamiento sino en el runtime. El motor Strata/Flash2 aplica siete optimizaciones concretas: cache de expertos por capa (sube el acierto del 46% al 87% frente al orden de llegada por defecto), cuerpo K/V en RAM fijada con 173 MiB en VRAM y 2,5 GiB en host (permite pasar de 845 a 3.169 slots de expertos), K/V en fp16 en lugar de int8 (59,7 frente a 49,0 tok/s en el mismo prompt, porque int8 saca la atencion de los tensor cores), todos los expertos residentes en RAM (11,3 GiB, cero lecturas a disco), reserva de unos 300 MiB de VRAM para evitar paginacion WDDM, umbral de confianza del drafter en 0,7 y decodificacion especulativa de dos niveles (DFlash2 mas suffix-draft y lookup-chain) con una tasa de aceptacion del 60-68%.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 131.072 tokens.
- Razonamiento con modo de esfuerzo configurable (`--reasoning-effort xhigh` en llama-server).
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Vision opcional mediante el proyector `mmproj-BF16.gguf` (861 MB).
- Decodificacion especulativa integrada mediante la cabeza DFlash2 y drafting de dos niveles.
- Compatibilidad con clientes OpenAI (`/v1`) a traves del servidor del motor Strata.
- Inferencia local en hardware de gama consumer con 8 GB de VRAM y 32 GB de RAM.

## Casos de uso

- Inferencia local en portatil de gama media: con una RTX 4060 de 8 GB y 32 GB de RAM se puede servir el modelo a 91,5 tok/s medidos, lo que permite asistentes de codigo o chat en una maquina personal sin GPU de datacenter.
- Procesamiento de documentos largos: la ventana de 128K con cache K/V en fp16 permite resumir o extraer informacion de contratos, informes o codebases completos en una sola pasada sin truncar el contexto.
- Servicio de chat compatible con OpenAI: el motor expone `/v1` en el puerto 18080, de modo que cualquier cliente compatible con la API de OpenAI puede apuntarse sin cambios de codigo.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 128K y decodificacion rapida en hardware barato abarata las iteraciones de desarrollo de pipelines multi-paso.
- Analisis de imagenes asistido: con el proyector de vision opcional se pueden procesar capturas, diagramas o documentos escaneados junto a texto en la misma conversacion.
- Despliegue en entornos con RAM amplia pero VRAM escasa: la estrategia de expertos residentes en RAM (11,3 GiB) y K/V en host permite aprovechar servidores sin GPU dedicada potente.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye el motor, la configuracion y los pasos de reproduccion, por lo que sirve como banco de pruebas reproducible de DFlash2 y cache de expertos.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad del autor, no benchmarks de calidad:

| Metrica | Valor | Hardware |
|---|---|---|
| Decodificacion | 91,5 tok/s | RTX 4060 Laptop, 8 GB VRAM, 32 GB RAM |
| Tokens generados en la prueba | 10.974 en 121 s | mismo equipo |
| Prefill | mas de 1.300 tok/s | mismo equipo |
| Acierto de cache de expertos en GPU | 88,2% | mismo equipo |
| Tasa de aceptacion del drafter | 60-68% | mismo equipo |
| K/V fp16 frente a int8 | 59,7 frente a 49,0 tok/s | mismo prompt |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB es el minimo declarado y medido para la ruta del motor Flash2; la ruta GGUF estandar con llama.cpp requiere cargar 27 GB de shards (15,5 + 11,5 GB) entre VRAM y RAM.
- RAM: 32 GB recomendados para el par estandar de shards; el motor reserva 2,5 GiB de K/V en host y 11,3 GiB de expertos en RAM.
- GPU recomendadas: RTX 4060 Laptop (8 GB) es el caso medido; cualquier GPU consumer con 8 GB o mas deberia funcionar con el motor; para llama.cpp estandar conviene una GPU con 16-24 GB o descarga parcial a CPU.
- Cabe en GPU consumer: si, con 8 GB de VRAM usando el motor Strata/Flash2.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, PR ggml-org/llama.cpp#33626) para los shards estandar; motor Strata/Flash2 (compilacion CMake con CUDA) para la ruta rapida; servidor compatible con OpenAI en ambos casos.
- Latencia y throughput: 91,5 tok/s de decodificacion y mas de 1.300 tok/s de prefill medidos en RTX 4060 Laptop; no hay datos para otras GPU.
- Nota: la cabeza MTP consume 1.991 MiB de VRAM en este montaje y `--kv-grow` no puede coexistir con `--ram-experts-gb`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dflash2-GGUF (este) | 35B totales, 3B activos | 128K | Apache 2.0 | GGUF + motor Strata | Optimizado para 8 GB VRAM |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible en la informacion | Apache 2.0 | safetensors | Pesos originales sin reempaquetar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales, 3B activos | no disponible | no disponible | GGUF | Cuantizacion GSQ-RCO IQ3_XXS de origen |
| Modelos MoE de ~30-40B con ~3B activos de otros fabricantes | rango similar | variable | variable | variable | No se dispone de datos comparativos de rendimiento en la informacion |

No hay datos de benchmarks de calidad que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo base de Qwen, cabe esperar los sesgos habituales de sus datos de entrenamiento, no verificables aqui.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La ruta rapida (91,5 tok/s) depende de un motor propietario (Strata/Flash2) y de ficheros de layout no intercambiables con GGUF estandar; migrar entre ambas vias requiere descargar conjuntos de pesos distintos.
- Los shards estandar requieren un build de llama.cpp con soporte Qwen4 (PR #33626), que puede no estar en releases estables.
- El rendimiento medido corresponde a un unico equipo (RTX 4060 Laptop); no hay garantia de que se reproduzca en otras GPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de la cuantizacion GSQ-RCO de ISTA-DASLab antes de desplegar en produccion.
- La cabeza MTP consume 1.991 MiB de VRAM y algunas flags del motor son incompatibles entre si (`--kv-grow` con `--ram-experts-gb`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor y pasos de reproduccion: https://github.com/zgsndzq/qwen4-35b-flash2
- Imagen de la medicion: https://raw.githubusercontent.com/zgsndzq/qwen4-35b-flash2/main/docs/images/qwen4-35b-a3b-rtx4060-8gb-91tps.png
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
