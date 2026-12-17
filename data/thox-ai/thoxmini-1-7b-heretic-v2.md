# Thox-ai/ThoxMini-1.7B-Heretic-v2

## Resumen

ThoxMini-1.7B-Heretic-v2 (publicado tambien como ThoxHeretic-1.7B-v2) es un modelo de lenguaje de 1.700 millones de parametros desarrollado por THOX.ai LLC, obtenido mediante destilacion de conocimiento (knowledge distillation) a partir del profesor ThoxOpen-8B-Heretic, en su version cuantizada Q8_0. El estudiante parte de la arquitectura de Qwen/Qwen3-1.7B y conserva su estructura base, por lo que hereda el diseno transformer de Qwen3 con modo de razonamiento opcional (etiquetas think).

El modelo esta orientado a inferencia local y en dispositivo (on-device): chat de texto, resumenes breves y borradores. La release distribuye tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) para Ollama, ademas de una build MLX en 4 bits para Apple Silicon y aplicaciones compatibles de iPhone. El entrenamiento consistio en una LoRA fusionada de rango 64, 1 epoca y 250 pasos de optimizador, sobre el dataset HuggingFaceH4/ultrachat_200k.

Su relevancia actual reside en el nicho de modelos pequenos destilados para hardware muy limitado: la model card documenta ejecuciones verificadas en placas Allwinner A733 con 4 y 12 GB de RAM, con un consumo estimado de 1.764 MiB para Q4_K_M a contexto de 4.096 tokens. La licencia es Apache-2.0 y el idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3-1.7B, con modo de razonamiento opcional mediante etiquetas think) |
| Parametros totales | 1,7B (base Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto configurado en las builds publicadas) |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q8_0; MLX 4 bits; safetensors en el repo |
| Idiomas soportados | Ingles (declarado en la model card; no se listan otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

Datos adicionales de la release:

| Dato | Valor |
|---|---|
| Desarrollador | THOX.ai LLC |
| Modelo base (estudiante) | Qwen/Qwen3-1.7B |
| Profesor | ThoxOpen-8B-Heretic, Q8_0 |
| Entrenamiento | LoRA fusionada r64, 1 epoca, 250 pasos de optimizador |
| Dataset | HuggingFaceH4/ultrachat_200k |
| Tamano del repo | 5,0 GB |
| Descargas | 2.485 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,7B parametros que toma como punto de partida Qwen/Qwen3-1.7B. La destilacion se realiza desde un profesor de 8B (ThoxOpen-8B-Heretic en cuantizacion Q8_0): el estudiante aprende de las respuestas y de las preferencias de tokens del profesor, manteniendo su propia arquitectura base. El procedimiento de entrenamiento es una LoRA de rango 64 fusionada en los pesos, con 1 epoca y 250 pasos de optimizador sobre HuggingFaceH4/ultrachat_200k. La model card cita el articulo arXiv:1503.02531 (Hinton et al., destilacion de conocimiento) como referencia metodologica.

No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo conserva el modo de razonamiento de la familia Qwen3, pero la configuracion recomendada por el autor es desactivarlo (think=false) para coincidir con los ajustes de generacion reportados.

## Capacidades

- Generacion de texto para chat local, resumenes cortos y borradores.
- Modo de razonamiento opcional heredado de Qwen3 (etiquetas think), desactivado por defecto en los comandos de ejemplo del autor.
- Llamada a herramientas (tool calling): la model card incluye una metrica de "Tool calls (native / exact)" en su tabla de benchmarks, aunque los valores por cuantizacion no estan publicados.
- Conversacion multiturno mediante el endpoint de chat de Ollama.
- Inferencia en dispositivo: builds GGUF para Ollama y MLX 4 bits para Apple Silicon e iPhone.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Chat local en dispositivos de gama baja: con Q4_K_M y 1.764 MiB de memoria estimada a 4.096 tokens de contexto, el modelo cabe en placas Allwinner A733 con 4 GB de RAM, lo que permite asistentes conversacionales sin conexion en hardware embebido.
- Borradores y resumenes de notas de proyecto: los ejemplos de la model card (checklist de notas, resumen de una nota) reflejan el caso de uso previsto, con latencia baja al ejecutarse en local.
- Integracion en aplicaciones iOS: la build MLX 4 bits esta pensada para apps de iPhone compatibles, habilitando funciones de generacion de texto en el dispositivo sin enviar datos a la nube.
- Automatizacion de flujos con tool calling: el modelo expone capacidad de llamada a herramientas, adecuada para agentes sencillos de un solo paso en entornos locales donde no se requiere razonamiento profundo.
- Prototipado rapido de pipelines de generacion de texto: al ser un modelo de 1,7B con licencia Apache-2.0, sirve para validar prompts y flujos antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local via Ollama o MLX, los datos del usuario no salen del dispositivo, lo que encaja en escenarios con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card indica que los resultados base frente a estudiante se midieron en NVIDIA A10G con el razonamiento desactivado, pero el texto proporcionado se interrumpe antes de mostrar la tabla de resultados ("Teacher agr..."). Las puntuaciones por cuantizacion (GSM8K, MATH L1-4, ARC-C, tool calls) aparecen como no disponibles en la tabla publicada.

| Size | File | GSM8K | MATH L1-4 | ARC-C | Tool calls (native / exact) |
|---|---|---|---|---|---|
| Q4_0 | 1,05 GB | – | – | – | – |
| Q4_K_M | 1,11 GB | – | – | – | – |
| Q8_0 | 1,83 GB | – | – | – | – |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria estimada por el autor (modelo de texto mas cache de 4K, con margen de runtime, excluyendo sistema operativo y proyector de vision): 1.764 MiB con Q4_K_M y 2.451 MiB con Q8_0.
- Tamano de fichero de los pesos: 1,05 GB (Q4_0), 1,11 GB (Q4_K_M), 1,83 GB (Q8_0).
- Hardware verificado en la model card: Allwinner A733 con 4 GB de RAM (ThoxAir, ThoxClip con XIAO ESP32-S3 Sense) y Allwinner A733 con 12 GB (ThoxMini).
- GPU de escritorio: no se especifican requisitos minimos; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM puede alojar las cuantizaciones GGUF.
- Opciones de despliegue: Ollama (aliases `latest` para Q4_K_M y `v2-q8_0` para Q8_0, ambos con contexto configurado de 4.096), MLX 4 bits en Apple Silicon, y transformers con safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Evaluacion de referencia ejecutada en NVIDIA A10G con el razonamiento desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMini-1.7B-Heretic-v2 | 1,7B | 4.096 | Apache-2.0 | Hugging Face, Ollama, MLX | Destilado de ThoxOpen-8B-Heretic; solo ingles |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face | Modelo base del que parte el estudiante; multilingue |
| ThoxOpen-8B-Heretic | 8B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Profesor usado en la destilacion (Q8_0) |

La comparativa con otras alternativas de 1-2B (por ejemplo, familias Llama o Gemma de tamano similar) no esta respaldada por datos en la informacion proporcionada; no se dispone de puntuaciones de benchmarks del estudiante para establecer comparaciones numericas.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue documentado, lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion reconocido por el autor: la model card advierte de que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con seguridad.
- Contexto limitado a 4.096 tokens en las builds publicadas, insuficiente para documentos largos o conversaciones extensas.
- Evaluacion de rechazos (refusal) basada en contar marcadores de texto en dos conjuntos de prompts; no mide correccion factual ni seguridad real de las respuestas.
- Sin puntuaciones de benchmarks publicadas por cuantizacion; la tabla base frente a estudiante no esta completa en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor recomienda revisar el contenido generado antes de aplicarlo a tareas consecuentes.
- La model card incluye notas del fundador y de la Chief Agentic Officer sobre politica editorial; no afectan a la licencia, pero conviene tenerlas en cuenta al citar la ficha.
- El recuento de parametros en Hugging Face figura como no verificado; el tamano de 1,7B proviene del modelo base declarado.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-1.7B-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Articulo de referencia (destilacion de conocimiento): https://arxiv.org/abs/1503.02531
- Model card del profesor (ThoxOpen-8B-Heretic): no disponible en la informacion proporcionada
