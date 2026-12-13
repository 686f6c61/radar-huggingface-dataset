# softandsweet/convaiinnovations-laya-typed-decisions-rngd-fxbx

## Resumen

Laya-Typed-Decisions es un modelo de decisión de dominio muy restringido, desarrollado por convaiinnovations y empaquetado para hardware NPU por el usuario softandsweet. No es un modelo generativo de propósito general: recibe una secuencia fija de 42 tokens, tres opciones candidatas (`keep` de forma `[1,3]`) y un identificador de tipo de pregunta (`qtype`), y devuelve logits sobre las tres opciones y sobre dos clases de tipo de pregunta. El repositorio aqui descrito no contiene pesos en formato convencional, sino un paquete de ejecución `.fxb` (formato de FuriosaAI) con un plan de ejecución precompilado para NPU RNGD.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo entrenado desde cero. El autor del paquete documenta la correspondencia tensor a tensor entre el plan de ejecución y el checkpoint original `convaiinnovations/laya-typed-decisions@e929ae5c`, verifica el SHA-256 del checkpoint al cargarlo y publica una comparación numérica contra una referencia FP32 en CPU. El tamaño del repositorio es de 3,7 GB.

La licencia declarada es Apache-2.0, heredada del modelo base. No hay información publicada sobre arquitectura interna, número de parámetros, composición del dataset de entrenamiento ni idiomas soportados más allá de la documentación en coreano de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: convaiinnovations/laya-typed-decisions) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se documenta como MoE) |
| Longitud de contexto | 42 tokens (entrada fija, batch 1) |
| Tipos de cuantizacion | no disponible; el paquete convierte tensores al dtype del plan de ejecución al cargar en NPU |
| Idiomas soportados | no disponible (documentación de la model card en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | paquete `.fxb` (FuriosaAI) con plan de ejecución; checkpoint original en `model.safetensors` descargado en tiempo de carga |
| Entradas | `ids`, `attention` `[1,42]`, `positions`, `keep` `[1,3]`, `qtype` `[1]`, todas int32 |
| Salidas | logits de opciones `[1,3]` y logits de tipo de pregunta `[1,2]` |
| Tamano del repo | 3,7 GB |
| Requisitos de runtime | fxbx >= 0.9.4, Furiosa Torch/TCC 2026.4.0, PyTorch 2.10.0+cpu |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base. La model card únicamente describe la interfaz de inferencia: una ventana fija de 42 tokens, tres opciones candidatas y una etiqueta de tipo de pregunta, con salidas de logits para ambas cabezas. La mención a "frecuencias de embeddings posicionales rotatorios" entre los tensores derivados del paquete sugiere el uso de RoPE, pero no se confirma el tipo de transformer ni su profundidad.

Tampoco hay datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Lo que sí documenta el autor del paquete es el proceso de empaquetado: FuryNo5 mapeó cada peso del plan de ejecución al nombre de tensor del checkpoint original, incluyendo rangos de filas para pesos parciales como q/k/v fusionados; el paquete descarga el `model.safetensors` original desde Hugging Face, verifica su SHA-256 y convierte los tensores al dtype del plan en memoria, sin escribir una conversión intermedia en disco. Solo cuatro buffers constantes pequeños (frecuencias RoPE) se incluyen en `checkpoint/derived-tensors.safetensors`.

La innovación técnica destacable es la compilación de 2.328 pasos de ejecución en 119 runnables del SDK, seleccionando los tramos más largos compilables de forma secuencial. Según el autor, esta estrategia es aproximadamente un 16 % más rápida en NPU que el empaquetado anterior de 151 bloques elegidos por bloque.

## Capacidades

- Clasificación de decisión sobre tres opciones candidatas fijas, devolviendo logits `[1,3]`.
- Clasificación del tipo de pregunta en dos clases, devolviendo logits `[1,2]`.
- Ejecución en NPU FuriosaAI RNGD mediante el runtime fxbx, con fallback a ejecución paso a paso si no se cumplen las condiciones del paquete compilado (hash del plan, versiones de Furiosa Torch/TCC, flujos de datos y shapes).
- Verificación de integridad del checkpoint original mediante SHA-256 en el momento de la carga.
- Comparación automática contra referencia FP32 en CPU mediante `run.py`, con umbral de error L2 relativo de 2e-2.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Selección entre alternativas en un diálogo conversacional: dado un contexto fijo de 42 tokens y tres respuestas candidatas, el modelo puntúa cada opción para que un sistema externo elija la mejor; encaja en pipelines de re-ranking de respuestas.
- Clasificación de intención acotada: la cabeza de tipo de pregunta permite etiquetar la consulta del usuario en dos categorías dentro de un flujo de atención al cliente con opciones predefinidas.
- Despliegue en hardware NPU de bajo consumo: al estar empaquetado como `.fxb` para FuriosaAI RNGD, es adecuado para entornos donde no hay GPU disponible o se prioriza eficiencia energética.
- Evaluación de portabilidad de modelos a aceleradores: sirve como caso de referencia para validar que un checkpoint de Hugging Face se ejecuta en NPU con error numérico controlado (0,0083 en opciones y 0,0015 en tipo de pregunta).
- Componente en un sistema de decisión multi-etapa: la salida de logits puede alimentar una capa de política o un umbral calibrado en un pipeline mayor de agentes conversacionales.
- Verificación de integridad en producción: el chequeo SHA-256 del checkpoint en cada carga permite auditar que los pesos desplegados coinciden con una revisión concreta del modelo base, útil en entornos regulados.
- Pruebas de regresión de runtime: `run.py` compara la salida contra una referencia FP32, lo que facilita detectar degradaciones al actualizar versiones de fxbx o del SDK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de ejecución y fidelidad numérica:

| Metrica | Valor |
|---|---|
| Error L2 relativo, logits de opciones | 0,0083 |
| Error L2 relativo, logits de tipo de pregunta | 0,0015 |
| Coincidencia de decisión con FP32 | sí (misma elección) |
| Fallbacks a CPU del SDK | 0 |
| Tiempo de ejecución por petición (paquete de 119 runnables) | 6,9 ms |
| Tiempo de ejecución por petición (paquete anterior de 151 bloques) | 8,3 ms |
| Mejora del paquete nuevo frente al anterior | ~16 % |
| Entorno de validación | 5.º servidor RNGD, fxbx 0.9.4, caché de Hugging Face vacía, 2026-11-20 |

## Requisitos de hardware

- Acelerador: NPU FuriosaAI RNGD; el paquete está compilado específicamente para esta plataforma.
- VRAM: no aplica; el modelo se ejecuta en memoria de la NPU. El tamaño del repo (3,7 GB) da una cota superior del espacio en disco necesario para el paquete y el checkpoint.
- GPU: no se documenta soporte para GPU NVIDIA o AMD; el runtime es específico de FuriosaAI.
- Consumer GPU: no disponible; no hay ruta de despliegue documentada en GPUs de consumo.
- Software: fxbx >= 0.9.4 (`pip install --upgrade "fxbx[weights]"`), Furiosa Torch/TCC 2026.4.0, PyTorch 2.10.0+cpu, Python del SDK.
- Despliegue: comando `fxbx run convaiinnovations/laya-typed-decisions --sample -o result.safetensors`, o descarga manual del repo y ejecución de `run.py`.
- Latencia: 6,9 ms por petición en RNGD con entradas ya residentes en el dispositivo.
- Throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de decisión con ventana fija de 42 tokens y empaquetado para NPU FuriosaAI. El propio modelo base `convaiinnovations/laya-typed-decisions` sería la referencia natural, pero no se dispone de sus especificaciones ni de sus resultados.

## Limitaciones y advertencias

- Ventana de contexto extremadamente corta (42 tokens) y batch fijo de 1: no admite entradas variables ni conversaciones multi-turno largas.
- Salida limitada a tres opciones y dos clases de tipo de pregunta; no es un modelo generativo.
- No se documentan idiomas soportados; la model card está en coreano y no hay garantía de comportamiento en castellano.
- El paquete `.fxb` está atado a una versión concreta del plan de ejecución y a Furiosa Torch/TCC 2026.4.0; cualquier cambio de versión hace que el runtime vuelva a ejecución paso a paso, con la penalización de rendimiento correspondiente.
- Dependencia de la disponibilidad del checkpoint original en Hugging Face: el paquete no incluye los pesos y los descarga en la primera carga, verificando el SHA-256.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los logits pueden estar mal calibrados fuera de la distribución de entrenamiento, que no se documenta.
- Sesgos: no disponible; no hay información sobre el dataset ni sobre evaluaciones de equidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor del paquete no ofrece garantías sobre el modelo base ni sobre el runtime propietario de FuriosaAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio del paquete: https://huggingface.co/softandsweet/convaiinnovations-laya-typed-decisions-rngd-fxbx
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Revisión concreta del modelo base referenciada: https://huggingface.co/convaiinnovations/laya-typed-decisions/tree/e929ae5cf69bc34259cd2f95c9e91145b818b1f0
- Runtime fxbx: `pip install --upgrade "fxbx[weights]"` (no se proporciona URL de repositorio en la información disponible)
- Documentación de FuriosaAI: no disponible en la información proporcionada
