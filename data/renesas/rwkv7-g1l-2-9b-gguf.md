# Renesas/RWKV7-G1l-2.9B-GGUF

## Resumen

RWKV7-G1l-2.9B-GGUF es la distribucion en formato GGUF de la familia RWKV-7, un modelo de lenguaje de 2,9 mil millones de parametros publicado por Renesas para su ejecucion en la NPU NPX6 del SoC automotriz R-Car X5H mediante el SDK NPX_Toolkit, que integra llama.cpp con un backend de NPU. El modelo deriva del checkpoint upstream `shoumenchougou/RWKV7-G1l-2.9B-20261031-FLA` y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que RWKV-7 no es un transformer clasico de atencion cuadratica, sino una arquitectura lineal de tipo RNN con estado (state-space), lo que permite decodificacion de coste constante por token y un uso de memoria predecible en contextos largos, una propiedad critica para entornos empotrados y sistemas de automocion con presupuesto de memoria fijo. Renesas publica dos artefactos: un GGUF en FP16 sin modificar respecto al upstream y una variante W8A8 (Q8_0 con escala por fila y `ffn_down` en FP16) producida con el propio SDK.

Este repositorio es, por tanto, la referencia practica para quien necesite desplegar un LLM conversacional de 2,9B al borde, en silicon especializado, con una API compatible con OpenAI a traves de `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recursiva lineal con estado; no transformer de atencion cuadratica) |
| Parametros totales | 2.948.229.120 (2,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma oficial; en los ejemplos de ejecucion del SDK se usa `-c 4096` y se mide con 2048 tokens en cache |
| Tipos de cuantizacion | FP16 y W8A8 (Q8_0 con escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`RWKV7-G1l-2.9B-F16.gguf` y `RWKV7-G1l-2.9B-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

La arquitectura es RWKV-7, miembro de la familia RWKV (Receptance Weighted Key Value), que sustituye la atencion de los transformers por un mecanismo recurrente lineal con una matriz de estado que se actualiza token a token. Esto implica coste de decodificacion constante y memoria de estado de tamano fijo o lineal en la longitud de contexto, en lugar de la cache KV de crecimiento lineal propia de los transformers de atencion completa. La variante publicada se identifica en el nombre como `G1l-2.9B`, derivada del checkpoint `shoumenchougou/RWKV7-G1l-2.9B-20261031-FLA`; los sufijos `G1` y `FLA` sugieren una generacion concreta y el uso de kernels de Fast Linear Attention, respectivamente, aunque la model card de este repositorio no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplico RLHF o DPO.

Lo que si documenta Renesas es el procedimiento de conversion y cuantizacion, no el entrenamiento. El GGUF FP16 se obtuvo con `convert_hf_to_gguf.py` de llama.cpp sin modificar los pesos upstream. La variante W8A8 se genero con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`, es decir, pesos cuantizados a enteros de 8 bits con una escala por fila y la matriz `ffn_down` preservada en FP16; el SDK tambien puede aplicar esa cuantizacion en tiempo de carga con la variable de entorno `NPX_W8A8=1`. Los ficheros llevan fecha de revision fijada y sumas SHA-256 verificables (`c0f4d975...` para FP16 y `7d80b80e...` para W8A8).

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio apunta a un ajuste orientado a dialogo multi-turno.
- Ejecucion con llama.cpp y el backend de NPU: `llama-cli`, `llama-server` (API compatible con OpenAI), `llama-bench` y utilidades de perplexidad y divergencia KL.
- Razonamiento y codigo: se desprende indirectamente de la familia RWKV-7 y del uso de `-fa on` en los ejemplos con `llama-cli` (fast linear attention activada); no hay benchmarks publicados que lo cuantifiquen.
- Soporte multilingue: no disponible; la model card no declara idiomas.
- Tool calling / function calling: no disponible; no se documenta soporte de esquemas de herramientas.
- Uso como agente y razonamiento multi-paso: no disponible; no se documenta un modo de pensamiento ni plantillas de agente.
- Capacidades especiales: decodificacion con coste constante por token y memoria de estado compacta, consecuencia directa de la arquitectura RWKV-7, ademas de un regimen de cuantizacion W8A8 con degradacion medida (`KL` = 0,057, top-token coincidente del 91,9% frente a F32 en CPU) y una variante FP16 casi sin perdida (`KL` = 0,00098, 99,3% de coincidencia).

## Casos de uso

- Asistente de voz a bordo en automocion: el modelo cabe en la NPU NPX6 del R-Car X5H con 18 GB de memoria asignada y su decodificacion constante encaja en ventanas de respuesta con presupuesto fijo, sin la explosion de cache KV de los transformers en dialogos largos.
- Generacion de texto y resumen en la unidad central del vehiculo: la API compatible con OpenAI de `llama-server` permite integrar prompts de manuales, notificaciones o informes de diagnostico sin cambiar el cliente del backend.
- RAG local con contexto moderado: los ejemplos usan 4096 tokens de contexto y el modelo mantiene 7,4 tok/s de decodificacion en FP16 y 10,7 tok/s en W8A8 con la cache ya cargada, suficiente para respuestas en lenguajes naturales con documentos de pocas paginas.
- Evaluacion y prototipado de cuantizacion en entornos empotrados: el repositorio publica ambas variantes y el script de `llama-quantize`, lo que permite comparar perplejidad y divergencia KL en placa con `llama-bench` y `llama-perplexity`.
- Demo o prueba de concepto en hardware no convencional: permite validar el flujo NPX_Toolkit (`--list-devices`, `-fa on -t 4 -nkvo`) sobre un modelo real de 2,9B antes de comprometerse con modelos mayores.
- Chat conversacional sin GPU dedicada: al estar en GGUF y ocupar ~9,2 GB el repo completo (dos copias del modelo), un operador puede desplegar el FP16 en entornos con memoria unificada y compararlo contra ejecuciones en CPU F32 como referencia.
- Inferencia de baja latencia inicial: el prefill de 512 tokens es de 76,5 tok/s (FP16) y 79,9 tok/s (W8A8) en la NPU, util para prompts de arranque cortos en tareas de clasificacion o extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Lo unico publicado son mediciones de rendimiento y calidad de cuantizacion sobre la NPU de un R-Car X5H.

| SDK | Precision | Decode (tok/s) | Prefill 512 tok (tok/s) | KL vs CPU F32 | Top token coincidente |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,42 | 76,5 | 0,00098 | 99,3% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 10,7 | 79,9 | 0,057 | 91,9% |

Condiciones: una instancia de NPU NPX6 (12 cores, 1066 MHz), batch 1, 512 tokens de prefill y 64 de decode (`llama-bench pp512` y `tg64`). Con 2048 tokens ya en cache, los valores son: FP16 prefill 77,4 tok/s y decode 7,47 tok/s; W8A8 prefill 81,0 tok/s y decode 10,6 tok/s. La divergencia KL se midio contra CPU en F32 sobre 6 x 256 tokens. El fichero W8A8 se valido en placa frente a la cuantizacion en carga, con perplejidad dentro de un 2% o inferior y respuestas de chat correctas.

## Requisitos de hardware

- VRAM o memoria de NPU: el repositorio pide `NPX_MEMORY_MB=18432` para ambos ficheros en la configuracion de ejemplo; con 2,95B parametros, el FP16 ocupa ~5,9 GB en pesos y la variante Q8_0 ~3,0 GB, pero el runtime reserva el total indicado.
- GPU recomendadas: no disponibles; la model card no documenta GPU de NVIDIA, AMD o Intel. El caso de referencia es la NPU NPX6 integrada en el R-Car X5H, con xOS v4.32 y el driver de NPU cargado.
- Cabe en GPU de consumo: no hay datos publicados para RTX 4090 u otras GPU de consumo; la unica ruta verificada es la NPU de Renesas.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, SHA-256 `f098788c...`), que expone `llama-cli`, `llama-server` con API compatible con OpenAI y `llama-bench`. El formato GGUF, ademas, permite carga con llama.cpp estandar fuera de la NPU, aunque no se documentan mediciones de ese caso.
- Latencia y throughput: 7,42 tok/s (FP16) y 10,7 tok/s (W8A8) en decodificacion, con prefill de 76,5 y 79,9 tok/s respectivamente, en una sola instancia NPU de 12 cores.

## Comparativa con modelos similares

No hay comparativa publicada en la informacion disponible contra modelos de la misma categoria. Como referencia de dimension, cualquier modelo transformer de 2,9B en Q8_0 tendria un tamano de pesos similar (~3,0 GB), pero no se han aportado datos de contexto, rendimiento ni licencia de esos competidores que permitan una comparacion justa. Renesas remite a su R-Car AI Dashboard para comparar con otros modelos.

## Limitaciones y advertencias

- El modelo base es un checkpoint upstream de terceros; la card de Renesas no describe el dataset, los filtros de seguridad ni el alineamiento del modelo, por lo que los sesgos son desconocidos.
- Riesgo de alucinacion presente en cualquier LLM de 2,9B; no se aportan tasas de error ni evaluaciones de veracidad.
- Idiomas soportados: no disponible. No se puede asumir cobertura multilingue mas alla de lo que el checkpoint upstream haya entrenado.
- Longitud de contexto: no declarada formalmente. Los ejemplos del SDK usan 4096 tokens y el benchmark prueba solo con 2048 tokens en cache; no hay curva de degradacion para contextos mayores.
- La decodificacion es lenta (7-11 tok/s) para un asistente interactivo en tiempo real; el caso de uso realista es tarea acotada o resumen, no generacion larga.
- Requisitos de licencia y acceso: la licencia Apache 2.0 cubre los pesos, pero el SDK NPX_Toolkit se descarga desde el portal seguro de Renesas con login de myRenesas, no es un paquete publico abierto.
- El driver de NPU debe estar cargado y el SDK solo se ha validado en R-Car X5H con xOS v4.32; comportamiento en otras versiones o platamformas no esta documentado.
- Las cifras de rendimiento dependen de la revision fijada del fichero; el repositorio indica revisiones concretas (`7933c445...` y `20d2e78f...`) y hashes que conviene verificar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Renesas/RWKV7-G1l-2.9B-GGUF
- Modelo base: https://huggingface.co/shoumenchougou/RWKV7-G1l-2.9B-20261031-FLA
- Espacio del SDK NPX_Toolkit: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Dashboard de comparativa AI: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Guia de inicio del SDK: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Portal seguro con el SDK: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
