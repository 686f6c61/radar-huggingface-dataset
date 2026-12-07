# SuperLogic/Qwen4-35B-A3B-GGUF-Flash2

## Resumen

Qwen4-35B-A3B-GGUF-Flash2 es un paquete de pesos reempaquetados y un motor de inferencia asociado, publicado por el usuario SuperLogic, que toma como base el modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE, 35B parámetros totales y 3B activos segun la nomenclatura del nombre) y lo adapta para ejecutarse en hardware de consumo muy limitado. Concretamente, el autor afirma haber logrado 91,5 tok/s de decodificacion y mas de 1.300 tok/s de prefill en una RTX 4060 Laptop con 8 GB de VRAM y 32 GB de RAM, manteniendo un contexto de 128K con cache K/V en fp16.

El repositorio no contiene una cuantizacion nueva: los pesos proceden de la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab, reempaquetada en un layout "trunk-40" que el motor Flash2 (fork de Strata) carga directamente. Se anaden un cabezal de borrador DFlash2 para decodificacion especulativa en dos niveles, un perfil de enrutamiento de expertos por capa y un proyector de vision opcional en BF16. El interes practico esta en la ingenieria del motor (cache de expertos por capa, K/V residente en RAM fijada, umbral de confianza del borrador) mas que en el modelo en si.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse en una GPU consumer de 8 GB con velocidades interactivas, algo que hasta hace poco requeria hardware de datacenter. No obstante, conviene tratar las cifras como mediciones del autor en un unico equipo, no como resultados reproducidos de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun el nombre del modelo base, 35B totales / 3B activos); pesos reempaquetados en layout trunk-40 |
| Parametros totales | 446.571.248 en el fichero safetensors del cabezal borrador DFlash2; el modelo base se denomina 35B-A3B (no disponible el desglose exacto) |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (128K), segun configuracion del motor |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO) para el tronco; q4_0 para el cabezal DFlash2; BF16 para el proyector de vision |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | no disponible |
| Formato de pesos | GGUF (tronco), packs binarios propios (dense.bin, indices de expertos), safetensors (checkpoint fuente del borrador) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 3B parametros por token, lo que reduce el coste computacional por token a cambio de mantener una gran capacidad total. El repositorio no aporta informacion sobre el dataset de entrenamiento, el numero de tokens procesados ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se detallan aqui.

La innovacion de esta publicacion es de inferencia, no de entrenamiento. El tronco se reempaqueta en 40 capas ("trunk-40") con un indice de expertos y tablas de conversion, y se anade un cabezal de borrador DFlash2 que habilita decodificacion especulativa en dos niveles (DFlash2 mas suffix-draft y lookup-chain), con una tasa de aceptacion declarada del 60-68%. El motor implementa cache de expertos por capa (subiendo la tasa de acierto del 46% al 87%), mantiene el cuerpo K/V en RAM fijada (2,5 GiB en host, 173 MiB en VRAM) y conserva el K/V en fp16 porque int8 desvia la atencion de los tensor cores. Tambien fija un umbral de confianza del borrador en 0,7 para descartar ventanas erroneas sin coste de velocidad.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de vision opcional mediante el proyector `mmproj-BF16.gguf` (861 MB).
- Soporte multilingue limitado a ingles y chino.
- Decodificacion especulativa en dos niveles con aceptacion del 60-68% para acelerar la generacion.
- Ejecucion con contexto largo de hasta 128K tokens manteniendo cache K/V en fp16.
- Servicio compatible con la API de OpenAI (`/v1`) a traves del servidor incluido en el fork del motor.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles con GPU de 8 GB: el paquete esta disenado para correr en una RTX 4060 Laptop con 32 GB de RAM, lo que permite disponer de un MoE de 35B en un equipo personal sin GPU de datacenter.
- Asistentes de codigo en local: con contexto de 128K y velocidades interactivas (91,5 tok/s), el modelo puede mantener conversaciones largas sobre repositorios y generar fragmentos de codigo sin enviar datos a la nube.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Analisis de imagenes con el proyector de vision: tareas de descripcion, extraccion de texto o respuesta a preguntas sobre capturas y fotografias en entornos sin conectividad.
- Prototipado de agentes y pipelines: el servidor expone un endpoint compatible con OpenAI, lo que facilita integrarlo en frameworks existentes para pruebas de concepto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local, es adecuado para datos sensibles que no pueden salir de la maquina.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio documenta flags, tasas de aceptacion y callejones sin salida utiles para investigadores que estudien aceleracion de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas aportadas son de velocidad de inferencia, medidas por el autor en un unico equipo:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 91,5 tok/s | 10.974 tokens en 121 s, RTX 4060 Laptop 8 GB |
| Prefill | mas de 1.300 tok/s | Configuracion Flash2 |
| Acierto de cache de expertos en GPU | 88,2% | Perfil por capa activado |
| Aceptacion de decodificacion especulativa | 60-68% | DFlash2 + suffix-draft + lookup-chain |
| Contexto | 131.072 tokens | Cache K/V fp16, 2,5 GiB en RAM fijada |

Estas cifras no han sido verificadas de forma independiente y corresponden a un hardware y configuracion concretos.

## Requisitos de hardware

- VRAM: 8 GB o mas en GPU NVIDIA con arquitectura sm_89 o superior; el autor probo con driver 621.47.
- RAM: 32 GB recomendados (2,5 GiB para K/V, 12 GiB para expertos residentes y cache de paginas).
- GPU recomendadas: RTX 4060 Laptop (probada), RTX 4070/4080/4090 y GPUs de datacenter como A100 o H100 deberian funcionar con mayor margen, aunque no se documentan mediciones.
- Cabe en GPU consumer: si, el diseno esta orientado a 8 GB de VRAM; el tronco completo (15 GB) y el shard PLE (11 GB) residen en disco/RAM.
- Almacenamiento: unos 30 GB para pesos y shard PLE.
- Software: motor Strata compilado con CMake 4, Ninja, MSVC 14.4x y CUDA 12.6; Python 3.12+; Windows 10/11 o Linux.
- Opciones de despliegue: motor propietario `strata` del fork de zgsndzq; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91,5 tok/s de decodificacion y mas de 1.300 tok/s de prefill en la configuracion medida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificables de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo, el modelo base Qwen4-35B-A3B compite con otros MoE de tamano medio (por ejemplo, la familia Mixtral o Qwen3-MoE), pero este repositorio es un reempaquetado con motor propio y no una publicacion independiente del modelo, lo que limita la comparacion directa.

## Limitaciones y advertencias

- El repositorio no incluye el shard PLE (`...-00002-of-00002.gguf`, 11 GB); sin el, el modelo no funciona y hay que descargarlo de ISTA-DASLab.
- Las cifras de rendimiento proceden de una unica medicion del autor en una RTX 4060 Laptop; no hay reproduccion independiente.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- El motor es un fork propietario (Strata/Flash2) con flags especificos; no es compatible con el ecosistema estandar de GGUF (llama.cpp, Ollama).
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta publicacion.
- El cabezal DFlash2 "deriva" en Qwen4 segun el autor, lo que obliga a fijar un umbral de confianza de 0,7; sin ese ajuste la calidad de la decodificacion especulativa puede degradarse.
- Algunos flags son incompatibles entre si (por ejemplo, `--kv-grow` con `--ram-experts-gb`) y el cabezal MTP consume 1.991 MiB de VRAM, lo que lo hace inviable en 8 GB.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-GGUF-Flash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor y pasos de reproduccion (fork Flash2): https://github.com/zgsndzq/qwen4-35b-flash2
- Motor Strata original: https://github.com/Niko1221/Strata
