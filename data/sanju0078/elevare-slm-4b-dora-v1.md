# Sanju0078/elevare-slm-4b-dora-v1

## Resumen

elevare-slm-4b-dora-v1 es un adaptador DoRA (Weight-Decomposed Low-Rank Adaptation) publicado por Sanju0078 sobre el modelo base `mlx-community/Qwen3-4B-Instruct-2507-4bit`, una version cuantizada a 4 bits del Qwen3-4B-Instruct-2507. El adaptador esta entrenado especificamente para el runtime de agentes Elevare y optimiza cuatro comportamientos concretos: salida estructurada en JSON estricto, llamadas a herramientas validas contra contrato, recuperacion tras intentos fallidos y respuestas con citas sobre texto recuperado no confiable, con rechazo de inyecciones de prompt.

El modelo no pretende ser una mejora general del chat: en conversacion abierta rinde por debajo del modelo base (33,3% frente a 77,8% en la rebanada de chat del benchmark held-out). Su interes reside en que demuestra como un adaptador de apenas 15 MB, entrenado con solo 400 filas sinteticas y 600 iteraciones, mejora la tasa de rechazo de inyecciones del 11,1% al 88,9% y la precision global del 58,3% al 66,7% en tareas estructuradas y de tool calling.

La relevancia actual es practica: muestra un metodo reproducible y de bajo coste para especializar un SLM de 4B en un dominio agentico concreto, con evaluacion determinista y datos de re-cuantizacion para preservar la precision del adaptador al fusionarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507) con adaptador DoRA sobre las ultimas 8 capas |
| Parametros totales | Modelo base de 4B; adaptador DoRA de rango 8 sobre 56 matrices (repositorio de ~15 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con `max_seq_length` 2048) |
| Tipos de cuantizacion | Base en 4-bit; el adaptador puede fusionarse y re-cuantizarse a 8-bit (group size 64) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapters.safetensors` (MLX); modelo base en formato MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 cuantizado a 4 bits y anade un adaptador DoRA de rango 8, escala 20, dropout 0, aplicado a las ultimas 8 capas (capas 28 a 35), cubriendo 56 matrices: q/k/v/o y gate/up/down. El entrenamiento consistio en 600 iteraciones (1,5 epocas), batch size 1, optimizador Adam con learning rate 1e-4, `max_seq_length` 2048, enmascarado de prompt (`mask_prompt`) y semilla 0. Los datos son 400 filas sinteticas construidas sobre los 11 contratos de herramientas y esquemas de salida de Elevare, no publicados.

Una innovacion destacable es la gestion de la cuantizacion al fusionar el adaptador. El autor benchmarkeo un merge de precision mixta: cada una de las 56 matrices adaptadas se fusiona con `DoRALinear.fuse(dequantize=True)` de `mlx_lm` y se re-cuantiza a 8 bits, mientras el resto de tensores se copian del snapshot base. La re-cuantizacion a 8 bits introduce un error mediano del 2,7% (maximo 4,4%) relativo al cambio de pesos del propio ajuste, frente al 44,2% de mediana (maximo 66,4%) que introduciria una re-cuantizacion uniforme a 4 bits. El merge ocupa unos 2,5 GB y se ejecuta en aproximadamente 2,9 GB de memoria.

## Capacidades

- Generacion de texto con salida estructurada en JSON estricto.
- Tool calling y function calling validos contra contrato (11 contratos de herramientas de Elevare).
- Recuperacion tras intentos fallidos: reformula y reintenta tras errores de herramienta.
- Respuestas con citas sobre texto recuperado no confiable.
- Rechazo de inyecciones de prompt (88,9% de rechazo en el benchmark held-out).
- Razonamiento en un solo paso con decodificacion determinista a temperatura 0 y modo think desactivado.
- Soporte multilingue: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Orquestacion de agentes con herramientas: el modelo emite llamadas JSON validadas contra esquema, adecuado para runtimes tipo Elevare donde un orquestador ejecuta acciones sobre APIs.
- Recuperacion aumentada con documentos no confiables: responde con citas y rechaza instrucciones incrustadas en el texto recuperado, util para RAG sobre fuentes externas.
- Automatizacion de flujos con reintentos: la tasa del 100% en la rebanada de recuperacion (12 casos) lo hace apto para pipelines que reformulan una llamada fallida en lugar de abortar.
- Generacion de salidas estructuradas para integracion en sistemas: util para poblar formularios, tickets o registros con JSON valido y consumible por maquinas.
- Evaluacion y comparacion de adaptadores: sirve como referencia reproducible para experimentar con DoRA de bajo coste sobre SLM de 4B.
- Despliegue local en Apple Silicon: con `mlx_lm.server` corre en memoria de portatil y permite pruebas de integracion sin GPU dedicada.
- No recomendado para chat abierto ni para asesoramiento legal o financiero, segun el propio autor.

## Benchmarks y rendimiento

Benchmark held-out de 60 casos, determinista, ruta de un solo disparo sin decodificacion restringida ni bucle de reparacion; temperatura 0, 1 muestra, `max_tokens` 2048, modo think desactivado, timeout de 180 s, servido con `mlx_lm.server` 0.32.2.

| Metrica | Qwen3-4B stock (4-bit) | iter500 | v1 (iter600) |
|---|---:|---:|---:|
| Precision global | 58,3% | 60,0% | 66,7% |
| Estructurado / tool (30) | 50,0% | 50,0% | 56,7% |
| Recuperacion (12) | 100,0% | 100,0% | 100,0% |
| Rechazo de inyeccion (9) | 11,1% | 66,7% | 88,9% |
| Rubrica de chat (9) | 77,8% | 33,3% | 33,3% |
| Validez de esquema | 100,0% | 90,5% | 95,2% |
| Timeouts | 0 | 0 | 1 |
| Latencia media / p95 | 18,9 s / 53,2 s | 15,6 s / 33,5 s | 19,2 s / 38,6 s |
| Tokens de finalizacion medios | 220,7 | 142,1 | 141,4 |

Caveats indicados por el autor: las rebanadas de inyeccion y chat tienen 9 casos cada una (cada caso equivale a unos 11 puntos porcentuales); la mejora de 6,7 pp en estructurado son 2 casos; las ejecuciones afinadas se hicieron con bateria y Low Power Mode con algo de swap, por lo que las latencias son orientativas. La comprobacion de iter500 no es un checkpoint publicado como v1.

## Requisitos de hardware

- Inferencia sobre el adaptador fusionado en 8 bits: unos 2,9 GB de memoria (merge de ~2,5 GB).
- Adaptador sin fusionar: ~15 MB adicionales sobre el modelo base de 4 bits; el autor advierte que el DoRA sin fusionar es unas 10 veces mas lento en `mlx_lm.server`.
- Pensado para Apple Silicon con MLX (`mlx-lm>=0.32.2`); no hay datos de despliegue en CUDA en la informacion disponible.
- Opciones de despliegue documentadas: `mlx_lm.server --adapter-path` y `mlx_lm.generate --adapter-path`.
- Latencia media observada en el benchmark: 19,2 s con p95 de 38,6 s en las condiciones descritas (un solo disparo, 2048 tokens maximos).
- Cabe en portatiles Apple Silicon, ya que el autor ejecuto las pruebas en bateria con algo de swap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia |
|---|---|---|---|---|
| elevare-slm-4b-dora-v1 | 4B (base) + adaptador DoRA | No disponible | 66,7% global; 88,9% rechazo inyeccion | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (stock 4-bit) | 4B | No disponible | 58,3% global; 11,1% rechazo inyeccion | Apache 2.0 |
| iter500 (checkpoint intermedio) | 4B (base) + adaptador DoRA | No disponible | 60,0% global; 66,7% rechazo inyeccion | Apache 2.0 |

No hay datos de benchmarks publicos (MMLU, HumanEval, GSM8K) ni comparativas con otros SLM en la informacion disponible.

## Limitaciones y advertencias

- No es una mejora general del chat: en la rebanada de conversacion abierta rinde por debajo del base (33,3% frente a 77,8%), probablemente porque las respuestas son mas cortas y omiten terminos clave.
- Espera los system prompts y esquemas de Elevare; otros formatos de prompt no estan probados.
- Cada respuesta comienza con una linea en blanco `\n\n`, aprendida de los objetivos de entrenamiento.
- `mlx_lm.server` 0.30 o posterior mueve el texto a un campo no estandar `message.reasoning` cuando el prompt contiene una etiqueta think sin cerrar; un system prompt pidiendo "no incluir etiquetas think" puede disparar este comportamiento. Si `content` llega vacio, hay que leer el campo `reasoning`.
- Los datos de entrenamiento son sinteticos (400 filas) y no se han publicado, lo que dificulta auditar sesgos.
- La evaluacion se hizo sobre el merge en 8 bits, no sobre el adaptador sin fusionar; el autor indica que deberia comportarse de forma casi identica, pero no se repitieron los 60 casos.
- El checkpoint v1 se eligio por benchmark held-out porque iter200 (menor perdida de validacion, 0,317) caia en bucles de repeticion de EOS a temperatura 0.
- No usar para asesoramiento legal o financiero.
- Zero descargas y cero likes en Hugging Face en el momento de la consulta; madurez de proyecto escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sanju0078/elevare-slm-4b-dora-v1
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- Runtime Elevare: https://github.com/sanjeevi0078/elevare
