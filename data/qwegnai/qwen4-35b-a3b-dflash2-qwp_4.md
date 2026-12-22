# qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4

## Resumen

Qwen4-35B-A3B-DFlash2-QWP_4 es un paquete de pesos cuantizados de un modelo borrador (*drafter*) para decodificacion especulativa por difusion de bloques, derivado de `incoai/Qwen4-35B-A3B-DFlash2` y publicado por el usuario `qwegnai`. No es un modelo generativo autonomo: es un borrador de 5 capas y 395,2 M de parametros que acelera la inferencia de los modelos objetivo de la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 M de parametros totales y 3.000 M activos, segun la nomenclatura del nombre) dentro del motor Qwegn.

El paquete usa el contenedor propietario QWP1 (`model.qwp`) y la cuantizacion SHVQ4_G32, con 8,53 bits por parametro y un tamano de 401,73 MiB. Su relevancia reside en que permite decodificacion especulativa con verificacion exacta de la distribucion del modelo objetivo (sin perdida de calidad) sobre Apple Silicon, con aumentos de velocidad medidos de hasta el 144,7 % frente a decodificacion serial en un M5 Max.

La ficha describe un artefacto de infraestructura de inferencia, no un modelo de proposito general: no genera respuestas por si mismo y solo es util junto a un modelo objetivo compatible y al runtime Qwegn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador DFlash-2 de difusion de bloques, 5 capas, transformer con GQA y atencion de ventana deslizante |
| Parametros totales | 395.158.784 (395,2 M) |
| Parametros activos | No aplica (no es MoE; el modelo objetivo Qwen4-35B-A3B si es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el borrador; el contexto efectivo lo fija el modelo objetivo |
| Tipos de cuantizacion | SHVQ4_G32 (36 tensores, 65,01 % de los parametros) y BF16 (45 tensores, 34,99 %); 8,53 bits/parametro |
| Idiomas soportados | Ingles y chino (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (`model.qwp`, 81 tensores, 421.246.297 bytes); no es safetensors, GGUF ni MLX |

Parametros adicionales de arquitectura: `hidden = 2048`, `intermediate = 6144` con SiLU, 16 cabezas Q y 2 cabezas KV (GQA), `head_dim = 128`, `rope_theta = 10.000.000`, `block_size = 8`, `mask_token_id = 248077`, `target_layer_ids = [19, 23, 27, 31, 35]`, `conv_kernel_size = 2`, `conv_group_size = 16`, `selector_rank = 256`, `selector_top_k = 16`. Comparte embeddings y `lm_head` con el modelo objetivo. SHA-256 de `model.qwp`: `ab760bc17ebd2cde3ef6928e02549588f113e07ab4830630865eb26af17294db`.

## Arquitectura y entrenamiento

El borrador emplea una arquitectura DFlash-2 de difusion de bloques: en lugar de predecir un unico token por paso, propone un bloque de `block_size = 8` tokens de forma paralela y el modelo objetivo verifica la propuesta con verificacion exacta de su distribucion. Las cinco capas del borrador consumen caracteristicas ocultas de las capas 19, 23, 27, 31 y 35 del modelo objetivo (`target_layer_ids`), lo que explica que solo sea valido para la familia Qwen4-35B-A3B. Incluye un modulo selector de rango 256 con top-k 16 y capas convolucionales de kernel 2 agrupadas de 16 en 16.

Los datos de entrenamiento del borrador original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El paquete publicado es una cuantizacion del checkpoint `incoai/Qwen4-35B-A3B-DFlash2` (revision `c5a9152602aa9af9165e518f1df3aa09688217fe`); no se documenta un reentrenamiento. La innovacion tecnica destacable es la combinacion de decodificacion especulativa con verificacion exacta (la salida coincide con la decodificacion serial, con cero asignaciones en regimen estable) y la preservacion en BF16 del 34,99 % de los parametros para mantener la tasa de aceptacion.

## Capacidades

- Decodificacion especulativa de bloques de hasta 8 tokens para modelos objetivo Qwen4-35B-A3B, con verificacion exacta de la distribucion del objetivo.
- Aceleracion de generacion de codigo, matematicas y prosa tecnica, con tasas de aceptacion medidas de tau = 5,80 en codigo y tau = 5,00 en matematicas sobre `Qwen4-35B-A3B-QAT-QWP_4`.
- Funcionamiento en modo greedy (temperatura 0) y en modo estocastico con GPU (T=1.0, tau = 4,64; T=0.7, hasta 113,3 tok/s).
- Compatibilidad con contextos largos del modelo objetivo: 362,4 tok/s en prompts predecibles de 65.400 tokens y 212,8 tok/s en modo estocastico a esa misma longitud.
- Soporte de servidor HTTP en el runtime Qwegn (250,4 tok/s en `q4` y 234,7-246,0 tok/s en `f16`).
- Ejecucion nativa en Apple Silicon M1-M5 mediante Metal 4 (y Metal 3.2 en M1-M4).
- No dispone de capacidad autonoma de generacion de texto, razonamiento, vision, tool calling ni agentes: esas capacidades pertenecen al modelo objetivo.

## Casos de uso

- Servidor de inferencia de baja latencia en Mac: desplegar el borrador junto a `Qwen4-35B-A3B-QAT-QWP_4` en Qwegn v0.52.1 o superior para servir generacion de codigo a 250,4 tok/s por HTTP en modo `q4`, con verificacion exacta que garantiza salida identica a la decodificacion serial.
- Asistentes de programacion locales: la tasa de aceptacion de tau = 5,80 en prompts de codigo reduce el coste por token emitido en autocompletado y generacion de funciones, sin enviar codigo a servicios externos.
- Razonamiento matematico interactivo: con tau = 5,00 en matematicas y 258,2 tok/s en modo greedy, es adecuado para tutoria o resolucion paso a paso en estaciones de trabajo Apple.
- Procesamiento de documentos largos: 362,4 tok/s en prompts predecibles de 65.400 tokens permite resumir o extraer informacion de contratos y expedientes extensos en local.
- Evaluacion de modelos en investigacion: permite comparar tasas de aceptacion (tau) entre distintos packs objetivo (`QAT-QWP_4`, `QAT-QWP-Mixed`, `QWP_4`) con el mismo borrador y aislar el efecto de la cuantizacion del objetivo.
- Generacion estocastica controlada: en modo T=1.0 alcanza 254,1 tok/s y en T=0.7 puro 113,3 tok/s (+380 %), util para tareas creativas o de muestreo diverso donde no se requiere greedy.
- Integracion en pipelines de CI o pruebas: al ser un paquete de 401,73 MiB con hash SHA-256 publicado, se puede versionar y verificar la integridad del artefacto en entornos de integracion continua.

## Benchmarks y rendimiento

Rendimiento medido en un Apple M5 Max (Mac17,6, CPU de 18 nucleos, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, macOS 27.3, `--kv-mode q4 --temperature 0 --no-thinking`, prompts CLI greedy de 384 tokens):

| Modelo objetivo | Serial (d=0) | MTP-3 nativo | DFlash-2 greedy (d=7, exacto) | DFlash-2 estocastico T=1.0 | Mejora sin perdida |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QAT-QWP_4 | 123,4 tok/s | 184,6 tok/s (tau=1,97) | 301,9 tok/s CLI (tau=5,80); 250,4 HTTP q4; 362,4 a 65K | 254,1 tok/s (tau=4,64); 212,8 a 65K | +144,7 % greedy |
| Qwen4-35B-A3B-QAT-QWP-Mixed | 105,0 tok/s | 159,5 tok/s (tau=1,94) | 199,0 tok/s codigo (tau=3,54); 208,5 matematicas; 175,2 a 4K | 229,4 tok/s (tau=4,71) | +89,5 % greedy; +118,5 % T=1.0 |
| Qwen4-35B-A3B-QWP_4 (PTQ) | 136,4 tok/s | 199,6 tok/s (tau=1,96) | 193,0 tok/s (tau=2,68); hasta 223,4 en matematicas | No disponible | +41,5 % greedy |

Otros datos: pico especulativo de 424,3-433,0 tok/s; 190,6 tok/s en Apple9 `.gpr96Pro`; 228,9 tok/s simulado en Apple9 con `w=6` sobre PTQ; tau = 2,93-3,02 en los packs QAT v2. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto es un borrador y la calidad la determina el modelo objetivo.

## Requisitos de hardware

- VRAM/memoria: el paquete ocupa 401,73 MiB en disco; en memoria unificada de Apple Silicon debe sumarse al modelo objetivo (Qwen4-35B-A3B cuantizado) y a la cache KV.
- GPU recomendadas: Apple Silicon M1-M5 con Metal 4 (Metal 3.2 en M1-M4). Las mediciones publicadas corresponden a un M5 Max de 40 nucleos GPU y 128 GB.
- GPU de consumo: no hay soporte documentado para GPU NVIDIA o AMD; el formato QWP1 no carga en CUDA.
- Opciones de despliegue: exclusivamente el motor Qwegn (v0.48.0+, verificado en v0.52.1), instalable con `brew install --cask qwegnai/tap/qwegn`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: 301,9 tok/s en codigo y 258,2 tok/s en matematicas sobre QAT-QWP_4 en M5 Max; 250,4 tok/s por HTTP; pico de 424,3-433,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-QWP_4 (este) | 395,2 M (borrador) | Ventana 2048 en el borrador | Hasta 301,9 tok/s en M5 Max (tau=5,80) | Apache 2.0 | QWP1, solo Qwegn |
| incoai/Qwen4-35B-A3B-DFlash2 | No disponible | No disponible | No disponible | No disponible | Checkpoint original, formato no disponible |
| MTP-3 nativo (Variational) | Integrado en el objetivo | El del objetivo | 184,6-199,6 tok/s (tau=1,94-1,97) | La del objetivo | Incluido en el runtime |
| Decodificacion serial (d=0) | No aplica | El del objetivo | 105,0-136,4 tok/s | No aplica | Cualquier runtime compatible |

Frente al MTP-3 nativo, DFlash-2 multiplica por 2,5-3 la tasa de aceptacion (tau 5,80 frente a 1,97) y casi duplica el throughput. No se dispone de comparativas con borradores de otras familias (EAGLE, Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo Qwen4-35B-A3B compatible y el runtime Qwegn no produce salida util.
- Dependencia total del ecosistema Qwegn y de Apple Silicon; el formato QWP1 no es portable a CUDA, ROCm ni a otros motores de inferencia.
- Solo compatible con los packs objetivo listados (`Qwen4-35B-A3B-QAT-QWP_4`, `Qwen4-35B-A3B-QAT-QWP-Mixed`, `Qwen4-35B-A3B-QWP_4`); los `target_layer_ids` fijos impiden usarlo con otras arquitecturas.
- Idiomas limitados a ingles y chino segun la model card; el comportamiento en castellano depende del modelo objetivo.
- Las cifras de rendimiento provienen de un unico hardware (M5 Max, 128 GB) y de prompts de 384 tokens; en Macs con menos memoria o GPU el throughput y la tasa de aceptacion seran menores.
- Requiere macOS 26.2 o superior y Qwegn v0.48.0 o superior (v0.52.1 verificado); versiones anteriores pueden no cargar el paquete.
- Licencia Apache 2.0 en el paquete de cuantizacion, pero el uso comercial del modelo base `incoai/Qwen4-35B-A3B-DFlash2` debe verificarse por separado, ya que su licencia no consta en la informacion disponible.
- El modelo base tiene 0 likes y 280 descargas, sin validacion externa de la comunidad; conviene verificar el SHA-256 antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
- Modelo base: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Pack objetivo QAT: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Pack objetivo QAT Mixed: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Pack objetivo PTQ: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4
- Motor Qwegn (GitHub): https://github.com/qwegnai/qwegn
- Sitio web de Qwegn: https://qwegn.app
