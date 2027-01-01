# pierpaolo/Agnes-3.1-Flash-Basalt

## Resumen
Agnes-3.1-Flash-Basalt es un pack experimental de un solo archivo del modelo Agnes-AI/Agnes-3.1-Flash (revision `1dee682a8f3fd044fe6fc58c4306cb39124db1e5`, licencia Apache-2.0), distribuido por pierpaolo para el motor de inferencia Basalt. El pack emplea arquitectura `qwen4exp` con forma `kA3b` y esta pensado para el motor Basalt en el commit `eda2743a1` (con un pequeno parche en Python).

El modelo es un transformer de tipo MoE con 48 bloques (36 GDN y 12 QSA), expertos enrutados en NVFP4 sin calibrar, proyecciones densas en int8 y cabezal de salida en int8. El pack es de 37,8 GB e incluye el drafter MTP nativo, el tower de vision y un tokenizador con 12 tokens de control `<|agnes_*|>`. La longitud de contexto declarada en el servidor de ejemplo es de 262.144 tokens.

Es relevante por ser una prueba de concepto de empaquetado extremo en NVFP4 para motores no convencionales: con una sola RTX 5090 de 32 GB se mantienen los 12.288 expertos en VRAM (20,25 GiB) a 262.144 de contexto, con un pico de 28,7 GiB y prefill caliente de 27,9-32,1 K tok/s. El pack es experimental y no forma parte del registro oficial de modelos de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE, forma `kA3b`), 48 bloques (36 GDN + 12 QSA), top-8 + 1 experto compartido por 48×256 expertos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 + 1 shared sobre 48×256 expertos) |
| Longitud de contexto | 262.144 tokens (declarado en la configuracion de servicio del pack) |
| Tipos de cuantizacion | Expertos NVFP4 sin calibrar (escala UE4M3 por-16, E2M1 mas cercano); proyecciones densas `dense_i8`; head `head_i8`; hyper-connections `hc_fp8`; tabla n-gram IQ4_NL (10,73 GiB); KV int8 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (modelo base), MIT (Basalt y parche) |
| Formato de pesos | single-file `.basalt` (37.825.693.374 B, sha256 `17c8c940a62b6f14b00f51c59b392cd4b6f88bdb36607c5e21887cf785c9c669`) + perfil `qwen4exp-48x256.prof` + parche `agnes-flash.patch` |

## Arquitectura y entrenamiento
Agnes-3.1-Flash-Basalt hereda la arquitectura del modelo base Agnes-AI/Agnes-3.1-Flash: un transformer MoE con 48 bloques compuestos por 36 capas GDN y 12 capas QSA, con 48×256 expertos enrutados y top-8 mas un experto compartido. El pack reempaqueta los pesos del checkpoint en un archivo `.basalt` con expertos enrutados en NVFP4 sin calibrar (escala UE4M3 por cada 16 valores y E2M1 al mas cercano), proyecciones densas y cabezal de salida en int8, hyper-connections en FP8 y una tabla n-gram IQ4_NL de 10,73 GiB. Ademas incluye un drafter MTP nativo con vocabulario propio, el tower de vision, el tokenizador con los 12 tokens de control `<|agnes_*|>` y metadatos de protocolo de chat `agnes`.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni si el modelo base paso por RLHF o DPO. La innovacion tecnica del pack es el empaquetado NVFP4 con perfil de expertos aprendido (`qwen4exp-48x256.prof`, 12.288 pares ordenados requeridos por el servidor) y la decodificacion especulativa via MTP nativo (`--spec 8`). El pack no ha sido integrado en el registro `models.json` de Basalt y el parche no esta upstreamed.

## Capacidades
- Generacion de texto en ingles con modo de chat con protocolo `agnes` (turno de sistema identitario y niveles de esfuerzo `xhigh` por defecto y `medium`).
- Razonamiento en multi-paso mediante niveles de esfuerzo de razonamiento.
- Capacidad de vision: el pack incluye el tower de vision y el chat de imagen esta cableado; el video sigue el pipeline de Qwen4 pero no se ha probado en este pack.
- Decodificacion especulativa con MTP nativo (`--spec 8`).
- Contexto extendido de hasta 262.144 tokens con KV en int8.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Multilingue: solo ingles declarado.

## Casos de uso
- Evaluacion de tecnicas de cuantizacion en motores de inferencia: el pack sirve como banco de pruebas para medir fidelidad de NVFP4 sin calibrar frente a la referencia BF16 (KLD medio 0,0411 en el subconjunto de calidad, 21 conversaciones y 2.120 tokens del asistente).
- Inferencia de contexto largo en una unica GPU consumer: con 262.144 tokens de contexto manejados en una RTX 5090 de 32 GB y 28,7 GiB de pico en un prompt de 261.097 tokens, es adecuado para resumen de documentos extensos y analisis de repositorios completos.
- Procesamiento de imagenes con chat multimodal: el pack incluye el tower de vision y el chat de imagen cableado; se usaria para preguntas y respuestas sobre imagenes dentro del mismo flujo de chat.
- Prototipado de pipelines de agentes y asistentes conversacionales: el protocolo de chat `agnes` con turnos de sistema y niveles de esfuerzo permite simular despliegues de asistente en modo `medium` o `xhigh`.
- Generacion de codigo en local con baja latencia: la decodificacion MTP da 608-907 tok/s en prompts cortos de prosa y codigo, suficiente para tareas interactivas de autocompletado o generacion asistida.
- Validacion de parches sobre motores no upstreamed: util para equipos que quieran evaluar la aplicacion del parche `agnes-flash.patch` sobre Basalt `eda2743a1` antes de proponer mejoras upstream.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD medio frente a referencia BF16 (subconjunto de calidad) | 0,0411 |
| Ruido de piso de la referencia BF16 | 0,0064 |
| Prefill caliente (RTX 5090 32 GB, contexto 262.144) | 27,9-32,1 K tok/s |
| Decode con MTP (prompts cortos de prosa/codigo) | 608-907 tok/s |
| Decode bruto | 353 tok/s |
| VRAM de expertos residentes | 20,25 GiB |
| Pico de VRAM en prompt de 261.097 tokens | 28,7 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 20,25 GiB solo para los 12.288 expertos residentes; 28,7 GiB de pico medido en un prompt de 261.097 tokens con KV int8 y perfil de expertos cargado.
- GPU recomendada: RTX 5090 de 32 GB es la unica configuracion reportada como valida para el despliegue con todos los expertos en VRAM y contexto completo.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB con `--ple-io ram` y KV int8.
- Opciones de despliegue: motor Basalt en el commit `eda2743a1` con el parche `agnes-flash.patch`; comando de ejemplo `bin/basalt serve Agnes-Basalt/Agnes-3.1-Flash-NVFP4.basalt --kv int8 --max-context 262144 --ple-io ram --vision dynamic --spec 8`.
- Latencia y throughput: prefill 27,9-32,1 K tok/s; decode MTP 608-907 tok/s en prompts cortos; decode bruto 353 tok/s.

## Comparativa con modelos similares

| Modelo | Arquitectura / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-Basalt | `qwen4exp`, 48 bloques MoE, pack NVFP4 | 262.144 | KLD 0,0411 frente a BF16; 608-907 tok/s decode MTP | Apache-2.0 / MIT | Hugging Face, experimental, no en registro de Basalt |
| Agnes-AI/Agnes-3.1-Flash | Modelo base BF16 | no disponible | Referencia BF16 del pack | Apache-2.0 | Hugging Face |
| Otros modelos NVFP4 de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar con modelos equivalentes de otros autores en la informacion disponible.

## Limitaciones y advertencias
- Expertos NVFP4 sin calibrar (no se ejecuto `--expert-stats`); la calidad puede degradarse frente al BF16 de referencia (KLD 0,0411 frente a un piso de 0,0064).
- Las capas 16-27 almacenan tres copias identicas del bloque de 4 capas sin deduplicar, con un coste extra de 3,4 GiB en VRAM y disco.
- El pack no esta en el registro `models.json` de Basalt y el parche no se ha upstreamed; requiere aplicar el parche sobre el commit `eda2743a1`.
- Multiples funcionalidades no estan probadas: el video sigue el pipeline de Qwen4 pero no se valido en este pack.
- Soporte linguistico limitado a ingles.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0 en el modelo base y MIT en Basalt y el parche; no se declaran restricciones adicionales para uso comercial, pero al ser un prototipo experimental no hay garantia de calidad en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/pierpaolo/Agnes-3.1-Flash-Basalt
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Motor Basalt: https://github.com/jesdga95/basalt
- Write-up con tareas, throughput, memoria y fidelidad de cuantizacion: https://gist.github.com/PierpaoloPernici/fd4850a71b9942e31430f77664f53700
