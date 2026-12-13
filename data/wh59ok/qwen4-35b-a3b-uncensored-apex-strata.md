# wh59ok/Qwen4-35B-A3B-Uncensored-APEX-Strata

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-Strata es un empaquetado de cuantizaciones GGUF del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de lenguaje y vision de arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4. Lo publica el usuario wh59ok en Hugging Face, mientras que las cuantizaciones originales APEX-I son obra de alphaZimuth y el checkpoint base BF16 procede de OpenUncensored. El objetivo del paquete no es un nuevo modelo, sino una distribucion lista para ejecutar en Windows con CUDA a traves del motor Strata Terminal, con tres niveles de cuantizacion preempaquetados y dos complementos compartidos: un runtime MTP (multi-token prediction) en Q8_0 para decodificacion asistida por borrador y un codificador de imagen BF16 para entrada multimodal.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware de consumo: el checkpoint safetensors declara 20.480.458.752 parametros reales (pese al "35B-A3B" del nombre, que corresponde a la nomenclatura del modelo base), y las cuantizaciones permiten bajarlo a entre 24,71 GB y 48,80 GB de descarga segun el nivel. La ventana de contexto por defecto es de 32K tokens con KV cache en INT8, y el pipeline declarado es image-text-to-text.

La relevancia actual es doble: por un lado, demuestra un flujo de cuantizacion MoE con tabla PLE y decodificacion especulativa MTP integrada en un motor local; por otro, la variante "uncensored" elimina los filtros de rechazo del modelo base, lo que tiene implicaciones directas para su uso en produccion. El modelo se publica bajo licencia Apache 2.0 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con decodificacion especulativa MTP opcional |
| Parametros totales | 20.480.458.752 (segun safetensors del repo) |
| Parametros activos | no disponible (la nomenclatura del nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 32K tokens por defecto en Strata (INT8 KV) |
| Tipos de cuantizacion | GGUF en tres niveles: Nano (Q4_0 en PLE), Balanced (Q8_0 en PLE), Quality (Q6_K en expertos enrutados); MTP en Q8_0; codificador de imagen en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco cuantizado, tabla PLE, runtime MTP y mmproj de vision) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del checkpoint base mas alla de su naturaleza MoE y multimodal (image-text-to-text). El paquete Strata anade dos componentes tecnicos sobre el tronco cuantizado: una tabla PLE (probablemente "per-layer experts" o tabla de expertos por capa) que se descarga aparte en Q4_0, Q8_0 o Q5_0 segun el nivel, y un perfil de expertos (`expert-profile-40x256.bin`) que sugiere una configuracion de 40 expertos por capa con dimension 256. El runtime MTP en Q8_0 implementa decodificacion asistida por borrador, con incrementos de velocidad de decodificacion medidos del +12,3% (Nano), +19,0% (Balanced) y +25,5% (Quality) frente a la linea base con `--spec 2`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el checkpoint base. El autor indica que las cuantizaciones APEX-I derivan del checkpoint BF16 de OpenUncensored en la revision `e347b9c6954e6a2277e6805247cc8497488b2c2a`. La innovacion destacable del empaquetado es la integracion de MTP y vision como complementos opcionales e independientes (`-Mtp Auto|On|Off`, `-Vision Auto|On|Off`), con vision codificada en CPU.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de gran tamano.
- Entrada de imagen (image-text-to-text): el codificador BF16 permite identificar y describir imagenes; el autor verifico la identificacion de imagenes rojas y azules en los tres niveles.
- Decodificacion especulativa MTP opcional para acelerar la generacion.
- API compatible con OpenAI en `http://127.0.0.1:8080/v1` con identificadores `apex-nano`, `apex-balanced` y `apex-quality`.
- Modo "uncensored": el checkpoint base elimina los filtros de rechazo, por lo que responde a peticiones que el modelo original declinaria.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; la model card solo ofrece version en ingles y chino simplificado del documento, no del modelo.
- Capacidad especial: vision integrada y MTP, ambas desactivables por separado.

## Casos de uso

- Despliegue local en Windows con GPU NVIDIA: el paquete esta pensado para ejecutarse con Strata Terminal y el componente CUDA `q4_lite`, de modo que un equipo con RTX 5090 (24 GB) puede servir el nivel Nano o Balanced sin infraestructura en la nube.
- Procesamiento de imagenes en local: con el codificador BF16 activado, el modelo puede describir, clasificar o extraer informacion de imagenes sin enviar datos a terceros, util para flujos con requisitos de privacidad.
- Generacion de texto a gran velocidad en un solo equipo: el nivel Balanced alcanza 227 tok/s en decodificacion con MTP y 6.060 tok/s en prefill, adecuado para prototipado interactivo y tareas de redaccion por lotes.
- Evaluacion de modelos sin censura: investigadores que estudian el comportamiento de modelos sin alineacion pueden usar este checkpoint como referencia, comparando sus respuestas con las del Qwen4 base.
- Integracion via API compatible con OpenAI: al exponer `/v1`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI, como herramientas de chat o pipelines de evaluacion existentes.
- Experimentacion con decodificacion especulativa: el runtime MTP permite medir el impacto de la decodificacion asistida por borrador en un MoE real, comparando los modos `-Mtp On` y `-Mtp Off` con las cifras de referencia publicadas.
- Benchmarking de cuantizaciones: los tres niveles y la comparacion con UD-Q5_K_XL de Unsloth permiten estudiar el compromiso entre tamano, velocidad y calidad en un mismo modelo.

## Benchmarks y rendimiento

El autor publica una comparacion de 100 tareas puntuadas automaticamente, ejecutadas tres veces a temperatura 0 en Windows 11, Strata `q4_lite` 0.1.74, RTX 5090 D v2 (24 GB), 61,6 GB de RAM, contexto de 32K e INT8 KV:

| Modelo | Puntuaciones por ejecucion | Media / 100 | Decodificacion |
|---|---|---|---|
| APEX-I-Balanced | 84 / 85 / 82 | 83,7 | 253 tok/s |
| APEX-I-Quality | 81 / 81 / 83 | 81,7 | 239 tok/s |
| Unsloth UD-Q5_K_XL (base Qwen oficial) | 84 / 85 / 82 | 83,7 | 262 tok/s |

El autor senala que la prueba de McNemar pareada para la diferencia de 2,0 puntos frente a Quality dio p = 0,453, por lo que la evidencia de una diferencia de capacidad es limitada, y que 57 de las 100 tareas son de aritmetica y cadenas. Ademas, publica rendimiento de prefill y decodificacion por nivel en la misma GPU:

| Nivel | Descarga base | PLE | Prefill (sufijo) | Prefill (MTP) | Decode (sufijo) | Decode (MTP) | Ganancia decode |
|---|---|---|---|---|---|---|---|
| Nano | 24,71 GB | Q4_0 | 3.233,0 tok/s | 3.192,7 tok/s | 249,4 tok/s | 280,0 tok/s | +12,3% |
| Balanced | 48,80 GB | Q8_0 | 6.060,3 tok/s | 5.595,1 tok/s | 190,7 tok/s | 227,0 tok/s | +19,0% |
| Quality | 44,76 GB | Q5_0 | 5.870,0 tok/s | 5.577,4 tok/s | 172,3 tok/s | 216,3 tok/s | +25,5% |

MTP redujo el prefill entre un 1% y un 8% en las mismas ejecuciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el nivel Nano (24,71 GB de descarga) requiere aproximadamente 24 GB de VRAM mas el runtime MTP (2,00 GB) y el codificador de imagen (0,90 GB) si se activan; Balanced (48,80 GB) y Quality (44,76 GB) no caben en una GPU de 24 GB y necesitan descarga a RAM o GPU de mayor capacidad.
- GPU recomendadas: RTX 5090 D v2 (24 GB) es la referencia medida por el autor; para Balanced y Quality se necesitan GPU de 48 GB o mas (A6000, A100 80 GB, H100) o descarga parcial a RAM del sistema.
- Cabe en GPU de consumo: si, el nivel Nano en RTX 5090 (24 GB) y previsiblemente en RTX 4090 (24 GB); Balanced y Quality no caben en 24 GB.
- Opciones de despliegue: Strata Terminal con el componente Qwen4 `q4_lite` (probado con Terminal 0.1.74.4 y engine 0.1.74); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 3.233 a 6.060 tok/s y decodificacion de 172 a 280 tok/s en RTX 5090 D v2, segun nivel y uso de MTP (ver tabla de benchmarks).
- Espacio en disco: el repo completo ocupa 119,5 GB; cada nivel se descarga por separado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APEX-I-Balanced (este paquete) | 20,48 B (MoE) | 32K | 83,7/100 en suite propia, 253 tok/s | Apache 2.0 | GGUF en Strata |
| APEX-I-Quality (este paquete) | 20,48 B (MoE) | 32K | 81,7/100, 239 tok/s | Apache 2.0 | GGUF en Strata |
| Unsloth UD-Q5_K_XL (base Qwen oficial) | no disponible | no disponible | 83,7/100, 262 tok/s | no disponible | GGUF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base BF16) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors |

La unica comparativa con datos publicados es la de la suite de 100 tareas frente a UD-Q5_K_XL de Unsloth, que empata en media con Balanced. No hay datos para comparar con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- El modelo es "uncensored": el checkpoint base elimina los filtros de rechazo, por lo que puede generar contenido que el Qwen4 original bloquearia; requiere moderacion externa en cualquier despliegue publico.
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion; la suite de 100 tareas del autor esta dominada por aritmetica y cadenas (57 de 100) y no mide estos riesgos.
- El nombre "35B-A3B" no coincide con los 20,48 B declarados en safetensors; conviene verificar el conteo real antes de dimensionar infraestructura.
- La ventana de contexto por defecto es de 32K tokens; no se documenta soporte para contextos mayores ni su calidad.
- Idiomas soportados no disponibles; el rendimiento fuera de ingles y chino no esta verificado.
- La licencia del paquete es Apache 2.0, pero el checkpoint base y las cuantizaciones APEX-I tienen sus propias condiciones; conviene revisar la licencia del modelo base antes de uso comercial.
- El despliegue esta ligado al motor Strata Terminal en Windows con CUDA; no hay soporte documentado para otros runtimes, lo que limita la portabilidad a Linux o a servidores convencionales.
- El nivel Balanced (48,80 GB) y Quality (44,76 GB) no caben en GPU de 24 GB; el rendimiento medido corresponde exclusivamente a una RTX 5090 D v2.
- El modelo no registra descargas ni likes, y el autor del empaquetado (wh59ok) no coincide con el autor de las cuantizaciones (alphaZimuth) ni con el del checkpoint base (OpenUncensored), lo que anade un salto de confianza en la cadena de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wh59ok/Qwen4-35B-A3B-Uncensored-APEX-Strata
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release original APEX-I GGUF: https://huggingface.co/alphaZimuth/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Repositorio de Strata: https://github.com/Niko1221/Strata/releases
- Interfaz local de Strata: http://127.0.0.1:8080/
- Guia de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Resultados MTP y vision: mtp-results.json (en el repo)
- Resultados de linea base: results.json (en el repo)
- Sumas de verificacion SHA-256: SHA256SUMS.txt (en el repo)
- Licencia: LICENSE (en el repo)
