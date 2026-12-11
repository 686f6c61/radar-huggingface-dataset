# saidthefox/systema-v6-qwen3-0.6b-q4f16_1-MLC

## Resumen

Systema v6 · Qwen3 0.6B · MLC q4f16_1 es una compilación para navegador del modelo `saidthefox/systema-v6-qwen3-0.6b-GGUF`, un ajuste fino de Qwen3 0.6B desarrollado por el usuario saidthefox. El modelo está especializado en jugar a Systema Constructum, un juego de ontología público en el que agentes deben nombrar, definir, enlazar y juzgar objetos creados por humanos. No se trata de un modelo conversacional general, sino de un componente de inferencia diseñado para un protocolo de prompt concreto (denominado "v6").

La relevancia de esta ficha es acotada: se publica como build MLC (`q4f16_1`) para ejecución in-browser mediante WebLLM y WebGPU, con un tamaño de pesos de aproximadamente 337 MB repartidos en 9 shards. La ventana de contexto declarada es de 2048 tokens. El modelo base es Qwen3 0.6B, un transformer denso de 0,6 mil millones de parámetros, y la licencia del artefacto es Apache 2.0.

Conviene subrayar que el autor no publica resultados de benchmarks de esta build en la model card: indica únicamente que superó una breve prueba de humo en CPU y que los resultados en navegador están sin medir. Las puntuaciones del modelo en precisión completa frente al "court" del juego y a una auditoría ciega se encuentran en la model card del repositorio GGUF, no en este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3 0.6B); build compilada para MLC-LLM |
| Parametros totales | 0,6 mil millones (modelo base Qwen3 0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (según model card) |
| Tipos de cuantizacion | `q4f16_1` (pesos de 4 bits con activaciones/componentes en float16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (9 shards, ~337 MB); no safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 0.6B, un transformer denso de 0,6 mil millones de parámetros. Sobre esa base, saidthefox aplicó un ajuste fino orientado a un dominio muy concreto: el juego Systema Constructum, en el que los agentes deben emitir movimientos ontológicos (nombrar, definir, enlazar y juzgar entidades). El modelo fue entrenado para responder con un único movimiento en formato JSON y sin bloque de razonamiento, de modo que la inferencia debe invocarse con `enable_thinking: false`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica de este artefacto no está en el entrenamiento sino en el empaquetado: es una build MLC-LLM que reutiliza la librería de modelo WebGPU estándar `Qwen3-0.6B-q4f16_1` de WebLLM, lo que permite ejecutarla en navegador siempre que el dispositivo exponga la extensión `shader-f16`. Los pesos se distribuyen en 9 shards con un total aproximado de 337 MB.

## Capacidades

- Generación de movimientos ontológicos en formato JSON único, conforme al protocolo "v6" del juego Systema Constructum.
- Nombrado, definición, enlazado y juicio de entidades dentro de la ontología del juego.
- Ejecución in-browser mediante WebLLM y WebGPU, sin backend de servidor.
- Inferencia sin bloque de razonamiento (modo thinking desactivado por diseño).
- No es un modelo de chat general: requiere las tarjetas de prompt propias del juego.
- Soporte de tool calling, agentes multi-paso, visión, audio o capacidades multilingües: no disponible / no declarado.

## Casos de uso

- Demostraciones interactivas del juego Systema Constructum en el navegador: el modelo se carga vía WebLLM y responde con un movimiento JSON por turno, lo que permite jugar sin infraestructura de servidor.
- Prototipado de agentes ontológicos en el cliente: investigadores pueden experimentar con el protocolo v6 directamente en una página web, sin coste de GPU en la nube.
- Evaluación de builds MLC para despliegue edge: sirve como caso de prueba de la librería WebGPU `Qwen3-0.6B-q4f16_1` con pesos ajustados.
- Pruebas de integración de modelos pequeños en aplicaciones web offline-first, dado el reducido tamaño de pesos (~337 MB).
- Investigación sobre ajuste fino de modelos de 0,6B para tareas estructuradas de salida JSON, comparando esta build con la versión GGUF del mismo autor.
- Verificación de compatibilidad de `shader-f16` en distintos navegadores y GPUs de consumo como parte de un pipeline de QA de despliegues WebLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones del modelo en precisión completa frente al court del juego y a una auditoría ciega están en la model card del repositorio GGUF, y que esta build solo superó una breve prueba de humo en CPU, con resultados en navegador sin medir.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de pesos es de ~337 MB en `q4f16_1`, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; el requisito declarado es que el dispositivo soporte WebGPU con la extensión `shader-f16`.
- GPU de consumo: por el tamaño del modelo, es plausible en GPUs integradas y dedicadas de gama baja con soporte WebGPU, aunque no se confirma en la información disponible.
- Opciones de despliegue: WebLLM (navegador) sobre MLC-LLM; la build está pensada para la librería WebGPU estándar `Qwen3-0.6B-q4f16_1`.
- Latencia y throughput: no disponibles (resultados en navegador sin medir según el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| saidthefox/systema-v6-qwen3-0.6b-q4f16_1-MLC | 0,6B | 2048 | MLC `q4f16_1` | Apache 2.0 | Build in-browser, dominio específico |
| saidthefox/systema-v6-qwen3-0.6b-GGUF | 0,6B | No disponible | GGUF | Apache 2.0 (según repo base) | Versión GGUF del mismo ajuste; contiene las puntuaciones del juego |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la información | Safetensors | Apache 2.0 | Modelo base generalista sin ajuste |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es un chat general: espera las tarjetas de prompt del protocolo "v6" del juego y puede fallar fuera de ese contexto.
- Requiere enviar `enable_thinking: false`; con thinking activado el comportamiento no está garantizado.
- Ventana de contexto limitada a 2048 tokens.
- Resultados en navegador sin medir; solo se reporta una prueba de humo en CPU.
- Idiomas soportados no declarados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un ajuste de dominio, la salida está restringida a movimientos JSON del juego.
- Licencia Apache 2.0 permite uso comercial, pero la utilidad comercial del artefacto es marginal al estar atado a un juego concreto.
- Dependencia de WebGPU y `shader-f16`, lo que excluye navegadores y dispositivos sin ese soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saidthefox/systema-v6-qwen3-0.6b-q4f16_1-MLC
- Repositorio GGUF del mismo ajuste: https://huggingface.co/saidthefox/systema-v6-qwen3-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Juego Systema Constructum: https://systema.quartermachines.website
