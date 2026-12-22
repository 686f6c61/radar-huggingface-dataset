# nidfieee/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental

## Resumen

Paquete experimental publicado por el usuario `nidfieee` que empaqueta el modelo Qwen4-35B-A3B-FP8 (base de Qwen, arquitectura MoE con 35B parámetros totales y 3B activos, cuantizado en FP8) para su ejecución sobre dos chips NPU FuriosaAI RNGD en un mismo host mediante el servidor HTTP estilo OpenAI `fbxk`. La release `dyn-b4-exp-0.2` implementa un único motor con asignación dinámica de KV-cache: un pool compartido de 131.072 tokens que admite hasta 4 peticiones concurrentes, cada una de hasta 98.304 tokens (prompt + max_tokens).

El paquete es explícitamente **experimental y no certificado**: no hay certificación de precisión por clases de longitud de contexto, ni validación de muestreo, ni benchmark formal de rendimiento. El autor recomienda usar los paquetes certificados de 32K (4 slots) y 98K (1 slot) para producción. Su relevancia radica en que unifica en un solo paquete de 45,3 GB lo que antes requería dos paquetes separados (110,91 GB combinados), con asignación dinámica de KV en lugar de conmutación de modo entre motores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B-FP8, cuantizado en FP8) |
| Parámetros totales | 35B (según nombre del modelo base) |
| Parámetros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | Pool KV compartido de 131.072 tokens; límite por petición de 98.304 tokens (prompt + max_tokens), límite físico no certificado |
| Tipos de cuantización | FP8 (modelo base); paquete compilado propietario `.fbxk` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (solo código `fbxk` y del motor); el SDK de FuriosaAI y la caché de programas compilados (`cache/`) no son Apache-2.0 y se rigen por licencia propietaria de FuriosaAI |
| Formato de pesos | Paquete `.fbxk` (45.317.927.964 bytes, 842 ficheros miembro + `manifest.json`); descarga adicional de 22,8 GB de 20 ficheros originales de `Qwen/Qwen4-35B-A3B-FP8` en revisión `4d35041fcd017a5608bd83bb65388757919d029c` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B-FP8, un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token, cuantizado en FP8. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF o DPO.

La innovación principal de este paquete no está en el modelo sino en el runtime: `fbxk` es un servidor HTTP estilo OpenAI con streaming que ejecuta un único motor sobre dos chips RNGD en paralelo tensorial (un solo chip no está soportado). El motor mantiene un pool KV compartido de 131.072 tokens en dispositivo; cada petición reserva un rango contiguo de `prompt + max_tokens` al ser admitida y lo libera al terminar o cancelarse. Todas las peticiones pasan por un flujo de staging de 98K con prefill por chunks antes de migrarse al pool; mientras una petición se está prefijando, otra no puede iniciar su prefill y espera en cola, aunque el decode de filas ya admitidas continúa. La versión 0.2 introduce limpieza de buffers de staging en dispositivo (en lugar de desde host) tras el prefill, con una mejora medida de 321 ms y 381 ms de media hasta el token 16 en un test A/B preregistrado (48 pares por job, prompt de 1.024 tokens, 16 tokens de salida, una petición a la vez).

## Capacidades

- Generación de texto con streaming vía API HTTP estilo OpenAI.
- Servicio concurrente de hasta 4 peticiones simultáneas sobre un mismo motor, con asignación dinámica de KV-cache.
- Soporte de peticiones largas de hasta 98.304 tokens (prompt + max_tokens) dentro de un pool compartido de 131.072 tokens.
- Prefill por chunks con migración al pool KV.
- Compatibilidad con el modelo base Qwen4-35B-A3B-FP8 (capacidades de razonamiento, código y multilingüismo heredadas del modelo base, no detalladas en la model card).
- Tool calling, function calling, modo agente y capacidades multimodales: no disponibles en la información proporcionada.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso

- Servicio de inferencia concurrente de baja latencia: el motor admite hasta 4 peticiones simultáneas con un pool KV compartido, adecuado para endpoints de chat donde varias sesiones cortas conviven con peticiones largas ocasionales.
- Procesamiento de documentos largos: una petición de hasta 98.304 tokens (por ejemplo, análisis de contratos o informes extensos) puede convivir con tres peticiones cortas que consumen el resto del pool de 131.072 tokens.
- Evaluación de modelos Qwen4 en hardware NPU FuriosaAI: útil para investigadores que quieran medir el comportamiento del modelo base sobre RNGD sin desplegar dos paquetes separados.
- Prototipado de pipelines con API OpenAI-compatible: el servidor `fbxk` expone un endpoint HTTP con streaming, lo que permite integrarlo en clientes existentes que hablen el protocolo OpenAI.
- Pruebas de asignación dinámica de KV: escenario de investigación para validar el comportamiento del pool compartido bajo cargas mixtas (peticiones cortas y largas compitiendo por rangos contiguos).
- Despliegue en entornos con restricciones de disco: al unificar los paquetes de 32K y 98K en 45,3 GB (frente a 110,91 GB combinados), encaja en hosts con espacio limitado que antes no podían alojar ambos.
- Benchmarking interno de latencia y throughput en NPU: el paquete incluye métricas de referencia (321-381 ms de mejora hasta el token 16 en el test A/B) que sirven como línea base para comparar configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una medición interna del test A/B de la versión 0.2: en 48 pares de peticiones por job (prompt de 1.024 tokens, 16 tokens de salida, una petición a la vez), el tiempo desde el inicio de la petición hasta el token 16 fue 321 ms y 381 ms menor de media (el segundo job, independiente, es el valor reportado). No hay datos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- Dos chips FuriosaAI RNGD en el mismo host, con paralelismo tensorial. Un solo chip no está soportado.
- SDK de FuriosaAI y paquetes Python en versiones exactas del manifiesto: `furiosa-torch 2026.6.0b0`, `furiosa-kernels 2026.6.0b0`, `furiosa-tcl 2026.6.0b0`, `torch 2.14.1+cpu`, `transformers 5.26.0`. Un desajuste de versión es un error de configuración, ya que la caché de compilación pertenece a ese SDK.
- Disco: aproximadamente 45 GB para el paquete extraído, más 22,8 GB de ficheros originales de `Qwen/Qwen4-35B-A3B-FP8`, más margen. Si se conserva el `.fbxk` descargado en el mismo disco, hay que añadir su espacio.
- Descarga: el fichero `.fbxk` ocupa 45,3 GB; el servidor descarga y verifica además 22,8 GB (20 ficheros) del checkpoint original.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta sobre NPU RNGD, no sobre GPU. No se proporcionan cifras de memoria de dispositivo consumida.
- Opciones de despliegue: únicamente el servidor `fbxk` incluido en el propio paquete (extraíble con `python -m fbxk`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo la medición del test A/B descrita arriba; no hay cifras formales de throughput ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (`nidfieee/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental`) | 35B totales / 3B activos (MoE, FP8) | Pool KV 131.072 tokens; 98.304 por petición (no certificado) | Apache-2.0 solo para código `fbxk`; SDK y caché propietarios de FuriosaAI | 0 descargas, 0 likes; experimental y no certificado |
| `puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k` | Mismo modelo base | 32K, 4 slots | Apache-2.0 para código; SDK propietario | Certificado para producción |
| `puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot` | Mismo modelo base | 98K, 1 slot | Apache-2.0 para código; SDK propietario | Certificado para producción |
| `Qwen/Qwen4-35B-A3B-FP8` (modelo base) | 35B / 3B activos (MoE, FP8) | No disponible en la información proporcionada | Apache-2.0 (según el paquete) | Modelo base oficial de Qwen |

## Limitaciones y advertencias

- **Experimental y no certificado**: no hay certificación de precisión por clases de longitud de contexto, ni validación de muestreo, ni benchmark formal de rendimiento. Las certificaciones de los paquetes de 32K y 98K no aplican.
- **Límite de contexto no certificado**: los 98.304 tokens por petición son un límite físico del pool KV, no una longitud certificada.
- **Dependencia de hardware específico**: requiere exactamente dos chips RNGD en el mismo host; un solo chip no está soportado.
- **Dependencia de versiones exactas del SDK**: cualquier desajuste en `furiosa-torch`, `furiosa-kernels`, `furiosa-tcl`, `torch` o `transformers` respecto al manifiesto provoca un error de configuración.
- **Licencia mixta**: Apache-2.0 cubre solo el código `fbxk` y del motor; la caché de programas compilados (`cache/`) es salida del SDK de FuriosaAI y no es Apache-2.0. El SDK no se incluye en el paquete y está bajo licencia propietaria de FuriosaAI. Verificar antes de uso comercial.
- **Idiomas no especificados**: la model card no declara idiomas soportados.
- **Riesgo de alucinación y sesgos**: no se documentan en la información disponible; son heredados del modelo base Qwen4-35B-A3B-FP8 y no se han evaluado en este paquete.
- **Concurrencia limitada**: máximo 4 peticiones concurrentes; una petición de 98.304 tokens deja solo 32.768 tokens para las otras tres filas, y las peticiones esperan si no hay rango contiguo libre.
- **Prefill bloqueante**: mientras una petición se prefija, otra no puede iniciar su prefill y espera en cola (el decode de filas ya admitidas continúa).
- **Sin datos de entorno verificado**: versiones de driver, firmware y sistema operativo no registradas en la model card.
- **Cero tracción**: 0 descargas y 0 likes en el momento de la consulta; autor `nidfieee` distinto de los paquetes certificados de `puggykk`.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/nidfieee/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental
- Paquete certificado 32K, 4 slots: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k
- Paquete certificado 98K, 1 slot: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revisión `4d35041fcd017a5608bd83bb65388757919d029c`)
