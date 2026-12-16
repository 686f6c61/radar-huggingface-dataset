# raahemnabeel/hy4-flash-qb2

## Resumen

hy4-flash-qb2 es un paquete de despliegue publicado por el usuario raahemnabeel que empaqueta el modelo tencent/Hy4-flash de Tencent para ejecutarse sobre hardware Tenstorrent p300x2 (malla P300x2). Hy4-flash es un modelo de mezcla de expertos (MoE) de 220.000 millones de parametros totales con aproximadamente 11.300 millones activos por token, orientado a razonamiento, codigo, uso de herramientas y entrada multimodal (texto, imagen y video). El paquete convierte el checkpoint oficial en BF16 a expertos en bfp4 y tablas Engram en FP8 durante el primer arranque, y se sirve mediante vLLM con una API compatible con OpenAI.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra como servir un MoE de 220B con memoria n-gram Engram de 63.500 millones de parametros sobre aceleradores Tenstorrent, con una ventana de contexto de 202.752 tokens compartida entre hasta 8 secuencias concurrentes. Incluye un drafter especulativo y un encoder de vision integrados en el mismo perfil de servicio.

El modelo base es de Tencent y la licencia aplicada es tencent-hy-license, por lo que las condiciones de uso comercial se heredan del modelo original. El repositorio ocupa 10,4 GB, pero el checkpoint completo que descarga en tiempo de ejecucion ronda los 440 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA dispersa y de ventana deslizante, 42 capas |
| Parametros totales | 220.000 millones (modelo base) |
| Parametros activos | Aproximadamente 11.300 millones por token |
| Longitud de contexto | 202.752 tokens (pool compartido entre hasta 8 secuencias) |
| Tipos de cuantizacion | Expertos en bfp4, tablas Engram en FP8 (convertidas desde BF16 en el primer arranque) |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (etiqueta "other") |
| Formato de pesos | Checkpoint BF16 original de tencent/Hy4-flash; caches bfp4 y FP8 generadas en el primer arranque |

Datos adicionales relevantes: 512 expertos enrutados con top-16 mas un experto compartido; memoria Engram n-gram de 63.500 millones de parametros; encoder de vision y drafter especulativo incluidos.

## Arquitectura y entrenamiento

El modelo base Hy4-flash emplea una arquitectura MoE de 42 capas con atencion MLA (multi-head latent attention) en variantes dispersa y de ventana deslizante. El enrutamiento selecciona los 16 mejores de 512 expertos por token, ademas de un experto compartido, lo que reduce el coste computacional por token a unos 11.300 millones de parametros activos frente a los 220.000 millones totales. Una innovacion destacable es la memoria Engram n-gram de 63.500 millones de parametros, una tabla de memoria asociativa que complementa a los expertos y que en este paquete se almacena en FP8.

El paquete qb2 no modifica el entrenamiento: convierte los pesos del checkpoint oficial BF16 a bfp4 para los expertos y FP8 para las tablas Engram, y anade un drafter especulativo para decodificacion especulativa. Los detalles de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada; la model card remite a la del modelo original de Tencent.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, activado por defecto con `reasoning_effort` en `high`; el texto de razonamiento se devuelve en el campo `reasoning`, separado de `content`.
- Modo de respuesta directa sin razonamiento mediante `chat_template_kwargs` con `reasoning_effort` en `no_think`.
- Entrada multimodal: hasta 4 imagenes por peticion (redimensionadas a 2048 x 2048 como maximo) y 1 video por peticion (muestreo a 2 fps, maximo 64 fotogramas).
- Tool calling y function calling con parser `hy_v4`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo thinking.
- Logprobs, salidas estructuradas, `logit_bias` y penalizaciones.
- Reutilizacion de cache de prefijo: prompts que comparten los primeros 2048 tokens o mas con una peticion finalizada reutilizan su cache con salida identica.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 202.752 tokens de contexto compartido, reutilizando la cache de prefijo entre turnos, lo que permite mantener historiales largos sin recomputar.
- Analisis de documentos largos: una sola peticion puede consumir todo el pool de 202.752 tokens, adecuado para contratos, informes tecnicos o expedientes completos con preguntas posteriores sobre el mismo documento.
- Generacion de codigo en produccion: con HumanEval pass@1 del 97,0% y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision, generacion de tests o correccion automatizada.
- Razonamiento matematico y cientifico: GSM8K del 95,6% en modo directo y GPQA-Diamond del 87,4% en modo thinking, util para tutoria, resolucion de problemas y verificacion de calculos.
- Asistentes con vision: hasta 4 imagenes por peticion permiten tareas de extraccion de informacion de capturas, diagramas o documentos escaneados.
- Analisis de video corto: un video por peticion a 2 fps y hasta 64 fotogramas sirve para resumen de clips, deteccion de eventos o descripcion de escenas.
- Agentes autonomos con herramientas: el parser de tool calling y el modo thinking habilitan flujos multi-paso donde el modelo decide que herramienta invocar y razona sobre el resultado.
- Evaluacion comparativa de cuantizacion: el paquete reporta acuerdo con la referencia BF16 (93,8% top-1 en respuestas greedy), lo que lo hace util para medir el impacto de bfp4 y FP8 en calidad.

## Benchmarks y rendimiento

| Eval | Este paquete | Error estandar | Prompts | Ajuste |
|---|---:|---:|---:|---|
| GSM8K (8-shot CoT, coincidencia estricta) | 95,6% | 0,6 | 1.319 | no_think, greedy |
| IFEval (estricto a nivel de prompt) | 83,9% | 1,6 | 541 | no_think, greedy |
| HumanEval pass@1 | 97,0% | 1,3 | 164 | no_think, greedy |
| MBPP (3-shot) | 83,4% | 1,7 | 500 | no_think, greedy |
| GPQA-Diamond | 77,8% | 3,0 | 198 | no_think, greedy |
| MATH-500 | 95,6% | 0,9 | 500 | no_think, greedy |
| MMLU-Pro (subconjunto fijo de 1.000 preguntas) | 73,3% | 1,4 | 1.000 | no_think, greedy |
| GPQA-Diamond, thinking | 87,4% | 2,4 | 198 | high, temperatura 0,9, max_tokens 18.944 |
| Recuperacion needle (2K-11K, solo y con 7 usuarios) | 6/6 | — | 6 | no_think, greedy |

Metricas de fidelidad frente a la referencia BF16:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 / top-5 / top-100 con BF16 en respuestas greedy propias (8 prompts, 8 usuarios) | 93,8% / 100% / 100% |
| Acuerdo top-1 / KL (top 32) con BF16 en texto held-out (8 textos, 8 usuarios) | 86,5% / 0,223 |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 (malla P300x2). No se indica soporte para GPU convencionales en la informacion proporcionada.
- RAM de host: aproximadamente 116 GB libres para velocidad de decodificacion completa; 17 GB como minimo. Por debajo de 116 GB el servidor arranca pero lee las tablas Engram de disco y decodifica mas lento; por debajo de 17 GB se niega a arrancar salvo con `HY4_RAM_CHECK=warn`.
- Disco: aproximadamente 610 GB (checkpoint de 440 GB mas unos 165 GB de caches generadas en el primer arranque).
- Despliegue: servido con vLLM mediante `tt serve raahemnabeel/hy4-flash` o `tt-model serve raahemnabeel/hy4-flash`, con API compatible con OpenAI en el puerto 20000. Requiere Docker y la CLI de Tenstorrent (`uv tool install tenstorrent`).
- Tiempos de arranque: el primer arranque compila kernels y construye las caches (varios minutos); los arranques posteriores estan listos en unos 4 minutos.
- Latencia y throughput: no disponibles. Se indica que greedy (temperatura 0) es lo mas rapido.
- Opcion de memoria: ejecutar el comando de `tt-model serve --print` anadiendo `--ulimit memlock=-1:-1` tras `docker run` para evitar que las tablas Engram se paginen bajo presion de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hy4-flash-qb2 (este paquete) | 220B totales, ~11,3B activos | 202.752 tokens | tencent-hy-license | Tenstorrent p300x2, via tt-cli y vLLM |
| tencent/Hy4-flash (base) | 220B totales, ~11,3B activos | No disponible en la informacion proporcionada | tencent-hy-license | Pesos BF16 en Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa frente a otros MoE de tamano similar.

## Limitaciones y advertencias

- El paquete esta atado a hardware Tenstorrent p300x2; no hay indicacion de que funcione en GPU NVIDIA o AMD.
- Requiere aproximadamente 610 GB de disco y 116 GB de RAM de host para rendimiento completo, lo que limita su despliegue a infraestructura dedicada.
- La cuantizacion bfp4 de expertos y FP8 de Engram introduce desviacion frente a BF16: 86,5% de acuerdo top-1 y KL de 0,223 en texto held-out, y 93,8% de acuerdo top-1 en respuestas greedy. Puede afectar a tareas sensibles a la precision.
- El razonamiento esta activado por defecto; si el presupuesto de `max_tokens` se agota dentro del razonamiento, el campo `content` queda vacio.
- Solo se aceptan los valores `high` y `no_think` para `reasoning_effort`; otros valores se rechazan.
- El pool de contexto es compartido: una peticion puede usar los 202.752 tokens, pero las concurrentes se reparten el pool y vLLM pausa y recomputa peticiones cuando se agota.
- Limites multimodales: maximo 4 imagenes por peticion (2048 x 2048) y 1 video por peticion (2 fps, 64 fotogramas).
- La licencia tencent-hy-license es de tipo "other"; deben revisarse sus terminos antes de uso comercial.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tiene 0 descargas y 2 likes, por lo que es un paquete reciente y poco validado por la comunidad.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/hy4-flash-qb2
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
