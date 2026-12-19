# OnyxAILabs/Qwen3.8-27B-Hermes-oQ4

## Resumen

Qwen3.8-27B-Hermes-oQ4 es un checkpoint fusionado, cuantizado y listo para servir publicado por OnyxAILabs. Combina tres trabajos previos: el modelo base Qwen/Qwen3.8-27B (modelo denso vision-lenguaje con arquitectura qwen3_5), la conversion mixta oQ4 de TensorFold en formato MLX y el adaptador LoRA Hermes de Nous Research, fusionado a nivel de pesos para que no sea necesario cargar LoRA en tiempo de inferencia.

El modelo resuelve un problema concreto: ejecutar localmente en Apple Silicon un asistente agentico de calidad cercana al modo de razonamiento extendido del modelo base, pero con un coste de generacion mucho menor. Segun la model card, con el modo thinking desactivado alcanza la precision del modelo base con thinking al maximo esfuerzo generando entre 3,5 y 4,4 veces menos tokens por tarea, y se sirve con el drafter DFlash2 para decodificacion especulativa sin perdida.

Es relevante ahora porque empaqueta en un unico artefacto de ~16,6 GB todo lo necesario para despliegue privado en estaciones de trabajo Mac, con soporte de tool calling y flujos agenticos, licencia Apache-2.0 en todos los componentes y un contexto configurado de hasta 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 / Qwen3_5ForConditionalGeneration; 64 capas (48 GatedDeltaNet de atencion lineal + 16 de atencion completa), hidden 5120, vocab 248.320 |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (maximo configurado) |
| Tipos de cuantizacion | oQ4 mixta afina de TensorFold, grupo 64: base 4-bit, 160 modulos a 5-bit y 1 modulo a 6-bit |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors, 4 shards, 2.180 tensores (torre de vision intacta: 333 tensores) |

Datos adicionales del artefacto: tamano del repo 16,7 GB, peso aproximado de los pesos 16,6 GB, libreria mlx, pipeline text-generation. Adaptador Hermes LoRA con r=32 y alpha=64, fusionado con escala 2.0 en 256 modulos objetivo. Drafter separado z-lab/Qwen3.8-27B-DFlash2 (Apache-2.0) con 7 tokens de borrador por pasada. Motor TensorFold 1.3.0 con backend Metal.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer hibrido denso de tipo vision-lenguaje: de sus 64 capas, 48 emplean GatedDeltaNet (atencion lineal) y 16 mantienen atencion completa, lo que reduce el coste de contexto largo frente a un transformer puramente cuadratico. La torre de vision se conserva intacta en la conversion cuantizada.

El entrenamiento de este artefacto no es desde cero: se parte de Qwen3.8-27B, se aplica la conversion oQ4 de TensorFold con precision mixta para proteger modulos sensibles, y sobre esos pesos se fusiona el adaptador Hermes de Nous Research, entrenado con RL sobre el arnes Hermes Agent. La model card indica que el adaptador se entreno para operar con thinking desactivado y con presupuesto de 100 pasos por tarea. La decodificacion acelerada se delega en DFlash2, un drafter de difusion por bloques que predice 7 tokens por pasada; segun el autor la decodificacion es sin perdida (la salida greedy coincide exactamente con el objetivo y el muestreo preserva la distribucion).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de tareas de ingenieria: la evaluacion del adaptador se realizo sobre SWE-bench Pro y Terminal-Bench 2.1.
- Tool calling / function calling: la model card verifica llamadas de herramienta correctas a traves del drafter (por ejemplo, get_weather con finish_reason=tool_calls).
- Flujos agenticos multi-paso: adaptador entrenado con RL sobre el arnes Hermes Agent, orientado a pocas acciones precisas en lugar de exploracion larga.
- Modo thinking: soportado por el modelo base, pero el autor recomienda mantenerlo desactivado, ya que en entrenamiento se uso apagado y activarlo no mejora significativamente la precision mientras multiplica los tokens generados.
- Capacidades de vision: la torre de vision del modelo base se conserva en el checkpoint, aunque la model card no detalla tareas de vision evaluadas.
- Integracion con clientes compatibles con la API de OpenAI mediante el servidor TensorFold.

## Casos de uso

- Agente de programacion local en Mac: el modelo resuelve tareas de edicion de codigo en repositorios con contexto de hasta 262.144 tokens y genera alrededor de 234 tok/s en codigo con decodificacion greedy, lo que lo hace viable para bucles agenticos interactivos sin salir del equipo.
- Automatizacion de terminal y operaciones: con un 58,8% en Terminal-Bench 2.1 segun la evaluacion del adaptador, es adecuado para agentes que ejecutan comandos, diagnostican fallos y aplican correcciones en entornos controlados.
- Asistente privado con tool calling: al servirse en local con TensorFold y exponer una API compatible con OpenAI, se puede conectar a un cliente Hermes Agent para consultas con llamadas a herramientas sin enviar datos a terceros.
- Atencion al cliente o soporte tecnico bilingue (ingles/chino): conversaciones multi-turno con ventana de 262.144 tokens permiten mantener historiales largos y documentacion de referencia en el mismo contexto.
- Generacion de codigo en pipelines de CI/CD: la cuantizacion oQ4 reduce el peso a ~16,6 GB y permite ejecutar comprobaciones o generacion de parches en runners con Mac equipados con Apple Silicon.
- Prototipado de agentes con presupuesto de tokens ajustado: el adaptador Hermes reduce el trabajo por tarea resuelta (22 frente a 59 turnos en SWE-bench Pro y 8 frente a 21 en Terminal-Bench segun la model card), lo que abarata experimentos con muchos episodios.
- Evaluacion e investigacion de decodificacion especulativa: el bundle sirve como caso practico de DFlash2 con motor Metal, util para medir aceptacion de borradores en cargas de codigo frente a prosa.

## Benchmarks y rendimiento

Resultados publicados por el adaptador (harness-hub / Nous Research) sobre los pesos BF16 del modelo base bajo el arnes Hermes Agent, con thinking desactivado, T=0,8, un intento por tarea, presupuesto de 100 pasos y contexto de 131.072 tokens. No se han re-medido sobre esta build oQ4:

| Benchmark | Qwen3.8-27B base | + adaptador Hermes (thinking off) | Delta |
|---|---:|---:|---:|
| SWE-bench Pro (hard 51) | 29,4% | 43,1% | +13,7 (10 resueltas nuevas / 3 perdidas) |
| Terminal-Bench 2.1 (85 graduadas) | 44,7% | 58,8% | +14,1 (19 / 7, p=0,029) |

Referencia adicional de la model card: el modelo base con thinking en esfuerzo xhigh obtiene 45,1% y 58,8%, cifras que el adaptador iguala con thinking desactivado generando entre 3,5 y 4,4 veces menos tokens.

Rendimiento medido por el autor en un Mac Studio con Apple M5 Ultra (256 GB de memoria unificada), TensorFold 1.3.0, contexto 262.144 y paralelismo 1:

| Carga | Tokens/s en decodificacion | Metodo |
|---|---:|---|
| Codigo, greedy (900 tokens sostenidos) | ~234 | T=0, reloj de pared |
| Codigo, muestreado (T=0,7) | ~181 | reloj de pared |
| Prosa, greedy | ~90 (88-105) | T=0, en caliente, n=3 |
| Prosa, muestreada (T=0,7) | ~82 | reloj de pared |
| oMLX oQ6 sin drafter (referencia) | ~40 | misma maquina |

La mejora declarada es de ~5,8x en codigo y ~2,2x en prosa frente a decodificacion simple. Memoria residente: ~30 GB con paralelismo 1 y ~69 GB con paralelismo automatico y KV completo de 262k.

## Requisitos de hardware

- VRAM/memoria unificada: pesos de ~16,6 GB en oQ4; la model card reporta ~30 GB residentes con paralelismo 1 y ~69 GB con paralelismo automatico y KV de 262k tokens.
- Plataforma: el checkpoint es MLX safetensors y el motor TensorFold usa backend Metal, por lo que requiere Apple Silicon. No se distribuye en GGUF ni safetensors estandar para GPU CUDA.
- GPU recomendadas: Apple M5 Ultra (hardware de referencia del autor). El autor indica que M5 Max/Pro y las series M1-M4 son mas lentas por estar limitadas por ancho de banda.
- Cabe en GPU de consumo: si, en equipos Mac con Apple Silicon y memoria unificada suficiente; el requisito practico es al menos ~30 GB de memoria unificada para el modo de servicio probado.
- Opciones de despliegue: TensorFold 1.3.0 (servidor con API compatible con OpenAI) junto con el drafter DFlash2. La model card no menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~234 tok/s en codigo greedy, ~181 tok/s en codigo muestreado, ~90 tok/s en prosa greedy y ~82 tok/s en prosa muestreada, en M5 Ultra.
- Drafter adicional: z-lab/Qwen3.8-27B-DFlash2 es un componente separado que debe descargarse aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| OnyxAILabs/Qwen3.8-27B-Hermes-oQ4 | 27B (denso) | 262.144 | MLX safetensors, Apple Silicon | Apache-2.0 | Adaptador Hermes fusionado; ~16,6 GB |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | 262.144 (configurado) | No disponible en la informacion | Apache-2.0 | Pesos BF16; sin adaptador agentico; la model card no detalla su despliegue |
| TensorFold/Qwen3.8-27B-oQ4 | 27B (denso) | 262.144 (configurado) | MLX safetensors, Apple Silicon | Apache-2.0 | Cuantizacion oQ4 sin adaptador Hermes |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27B (denso) | No disponible | LoRA r=32, alpha=64 | No disponible | Requiere fusionar el LoRA en tiempo de carga; evaluado sobre BF16 |

No se dispone de datos en la informacion proporcionada para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- La cuantizacion oQ4 es con perdida: el autor advierte de una divergencia de pocos puntos porcentuales frente a los pesos BF16 y aclara que esta build no se ha re-evaluado en SWE-bench ni Terminal-Bench; solo se valido por coherencia y comprobaciones puntuales de tool calling.
- Los benchmarks de calidad corresponden al adaptador sobre el modelo base en BF16, no a este artefacto cuantizado.
- El autor recomienda mantener thinking desactivado: activarlo no es significativamente mas preciso, genera ~3x mas tokens y bajo Hermes Agent agota el contexto.
- El rendimiento en prosa es notablemente inferior al de codigo (~82-90 tok/s frente a ~181-234 tok/s) porque la aceptacion del drafter DFlash2 depende de la previsibilidad del texto.
- Las cifras de velocidad proceden de una unica maquina M5 Ultra; no son un benchmark multiplataforma y empeoran en chips con menos ancho de banda.
- El modelo solo declara soporte de ingles y chino; no hay datos de calidad en otros idiomas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; se recomienda validacion en la carga de trabajo propia antes de produccion.
- Restricciones de licencia: Apache-2.0 en todos los componentes segun la model card, que indica que no relicencia nada aguas arriba; aun asi, conviene revisar las licencias de los artefactos base y del drafter por separado.
- Dependencia de plataforma: al ser MLX con motor Metal, no es desplegable directamente en GPUs CUDA sin conversion adicional.
- El drafter DFlash2 es un artefacto separado que hay que descargar y servir junto al modelo.

## Enlaces

- Hugging Face: https://huggingface.co/OnyxAILabs/Qwen3.8-27B-Hermes-oQ4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Conversion oQ4: https://huggingface.co/TensorFold/Qwen3.8-27B-oQ4
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Blogpost del adaptador (mencionado en la model card, sin URL): no disponible
