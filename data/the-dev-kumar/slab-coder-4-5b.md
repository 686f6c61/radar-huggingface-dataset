# the-dev-kumar/slab-coder-4.5b

## Resumen

slab-coder-4.5b es un modelo de lenguaje preentrenado para generacion y completado de codigo, desarrollado por the-dev-kumar (bajo el nombre de proyecto TheOrionic). No es un modelo conversacional: completa texto y esta pensado como base para tareas de autocompletado y generacion de codigo.

Su rasgo diferencial es la arquitectura: combina un backbone transformer compacto de 0,93B de parametros con una memoria entrenada de 3,62B de parametros distribuida en dos capas, donde un router selecciona 4 slabs (tablas de 4.096 filas de claves y valores entrenadas) por token y el token atiende sobre sus filas. El modelo tiene 24 capas, anchura 1.792, 14 cabezas y una ventana de contexto de 4.096 tokens, con 419B de tokens de entrenamiento.

Es relevante por su enfoque de investigacion sobre memoria parametrizada en lugar de texto almacenado, y porque sus pesos estan en formato Flax/msgpack y se ejecutan con el motor propio `mpengine` (Rust), no con la libreria Transformers. El autor reporta que funciona en una maquina con 8 GB de RAM sin GPU tras conversion a int8 (8,3 GB), a aproximadamente 1 token/s en una prueba sin optimizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y memoria entrenada por slabs (router que selecciona 4 slabs por token, atencion sobre filas de clave/valor) |
| Parametros totales | 4,55B (0,93B backbone + 3,62B memoria) |
| Parametros activos | No disponible (no es MoE clasico; el router selecciona 4 slabs de 16 por token) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (q8) soportado por mpengine; no se mencionan otros |
| Idiomas soportados | Ingles (dataset: 2% hindi; el modelo se declara en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Flax parameters en `model.msgpack` (11 GB), config en JSON, tokenizer JSON (BPE byte-level de 65.536 tokens) |

## Arquitectura y entrenamiento

El modelo tiene 24 capas y anchura 1.792 con 14 cabezas de atencion. En dos de las capas, el bloque feed-forward se sustituye por una memoria entrenada: un router elige 4 slabs por token y el token atiende sobre las filas de esos slabs. En total hay 8 capas de memoria y 16 slabs, con 3.072 slabs en total; cada slab contiene 4.096 filas entrenadas de clave y valor. La memoria no almacena texto: sus filas son parametros aprendidos.

El entrenamiento uso 419B de tokens con una composicion aproximada de 68% codigo, 20% ingles, 10% matematicas y 2% hindi, procedentes de datasets publicos. Se eliminaron documentos que declaraban identidad de modelo o que solapaban con benchmarks conocidos de codigo y matematicas. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo preentrenado. El autor indica que se hizo una unica ejecucion de entrenamiento con una sola semilla. El soporte de TPU provino de Google TPU Research Cloud.

## Capacidades

- Generacion y completado de texto y codigo (modelo base, no chat).
- Razonamiento y matematicas basicas derivadas del preentrenamiento (10% de datos de matematicas).
- Capacidad multilingue limitada: ingles principal y algo de hindi en el dataset; no se declara soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Ejecucion via `mpengine` con lectura completa de slabs o lectura parcial (`--slab-rows 32`); esta ultima no fue entrenada y su perdida no se ha medido.

## Casos de uso

- Autocompletado de codigo en editores: el modelo completa a partir de un prompt como `def fibonacci(n):`; su contexto de 4.096 tokens permite completar funciones y ficheros pequenos, y su tamano (4,55B) lo hace viable en equipos sin GPU con 8 GB de RAM.
- Generacion de fragmentos de codigo en pipelines offline: al ejecutarse con `mpengine` en CPU, encaja en entornos con restricciones de hardware donde no hay acelerador disponible.
- Prototipado de investigacion sobre memoria parametrizada: sirve como referencia reproducible para estudiar arquitecturas con slabs entrenados frente a transformers clasicos.
- Relleno de plantillas y snippets en herramientas internas: para tareas de completado determinista (temperatura 0) con prompts cortos.
- Experimentos academicos de evaluacion en HumanEval y MBPP: el autor publica resultados propios (30,5 y 36,8) que permiten comparar con modelos base de tamano similar.
- Generacion de codigo en entornos educativos o de bajo coste: al ser Apache 2.0 y ejecutarse en CPU, puede desplegarse en aulas o laboratorios sin GPU.
- Base para fine-tuning posterior: al ser un modelo preentrenado con licencia permisiva, puede servir de punto de partida para ajustes especificos de dominio.

## Benchmarks y rendimiento

Resultados publicados por el autor con su propio harness, decodificacion greedy y primer intento:

| Modelo | HumanEval | MBPP |
|---|---|---|
| slab-coder-4.5b | 30,5 | 36,8 |
| Qwen2.5-Coder-1.5B base (aprox. 13x mas tokens de entrenamiento) | 39,6 | 53,0 |

Perdida en held-out: 1,333 (entropia cruzada, nats por token).

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos en Flax ocupan 11 GB; tras conversion a int8 con `mpengine`, 8,3 GB. El autor lo ejecuto en una maquina con 8 GB de RAM y sin GPU.
- GPU recomendadas: no disponible; el flujo documentado es CPU con `mpengine`.
- Cabe en GPU consumer: no se documenta; por tamano (4,55B) cabria en GPUs con 8-12 GB en cuantizacion int8, pero no hay datos de ejecucion en GPU.
- Opciones de despliegue: `mpengine` (Rust, repositorio github.com/theorionic/mpengine). No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Latencia y throughput: aproximadamente 1 token/s en la prueba sin optimizar del autor, en CPU y con lectura de slabs completos o `--slab-rows 32`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| slab-coder-4.5b | 4,55B (0,93B backbone + 3,62B memoria) | 4.096 | 30,5 | 36,8 | Apache 2.0 | Hugging Face + mpengine |
| Qwen2.5-Coder-1.5B base | 1,5B | No disponible en la informacion | 39,6 | 53,0 | No disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-3B base | No disponible en la informacion | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face |

La unica comparacion con datos en la informacion proporcionada es con Qwen2.5-Coder-1.5B base, que obtiene mejores resultados en HumanEval y MBPP pese a tener aproximadamente 13 veces mas tokens de entrenamiento segun el autor.

## Limitaciones y advertencias

- Es un modelo base de completado, no un asistente conversacional; no responde a instrucciones ni mantiene dialogos.
- Un solo entrenamiento y una sola semilla; los conjuntos de test son pequenos, por lo que la varianza de los resultados puede ser alta.
- Sin entrenamiento ni evaluacion de seguridad: las salidas pueden ser incorrectas, inseguras u ofensivas.
- Riesgo de alucinacion en codigo: al ser un modelo preentrenado sin ajuste, puede generar APIs o funciones inexistentes.
- Contexto limitado a 4.096 tokens, insuficiente para ficheros grandes o conversaciones largas.
- Soporte de idiomas limitado: principalmente ingles, con algo de hindi en el dataset; el castellano no esta declarado.
- Los datos de entrenamiento provienen de datasets publicos, por lo que deben revisarse sus terminos de uso.
- La lectura parcial de slabs (`--slab-rows 32`) no fue entrenada y su perdida no se ha medido.
- No es compatible con el ecosistema Transformers; requiere el motor `mpengine`.
- El repositorio en Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/the-dev-kumar/slab-coder-4.5b
- Repositorio del motor mpengine: https://github.com/theorionic/mpengine
- Referencia al modelo en el comando de descarga de la model card: `theorionic/slab-coder-4.5b` (identificador distinto al de la pagina de Hugging Face consultada)
