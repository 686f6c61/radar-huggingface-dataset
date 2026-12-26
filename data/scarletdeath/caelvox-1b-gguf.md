# scarletdeath/CaelVox-1B-GGUF

## Resumen

CaelVox-1B-GGUF es la cuantización Q8_0 del modelo `scarletdeath/CaelVox-1B`, un ajuste fino (finetune) de `meta-llama/Llama-3.2-1B-Instruct` desarrollado por el usuario scarletdeath. El modelo está especializado en la recuperación exacta del sistema de trabajo Angelical/Enochiano presente en el dataset `scarletdeath/caelvox`: las Llamadas (Calls), los nombres de las Watchtowers, los Aires y sus gobernantes, el protocolo de rutas, los menús y las explicaciones en inglés de la aplicación que los utiliza.

Se trata de un "oráculo" de recuperación de canon, es decir, un modelo memorizador pensado para ser consultado por un modelo mayor o por una aplicación que necesita salidas acotadas y exactas. No es un asistente generalista ni un traductor de las Llamadas. En la práctica, el modelo se apoya en un fichero sidecar `routing.json` extraído de forma determinista del dataset (426 entidades/rutas, 439 scripts, 40 menús) que actúa como fuente de verdad para identificadores y nombres, mientras que los pesos sintetizan los scripts en Angelical.

El modelo tiene aproximadamente 1.235.814.432 parámetros y una ventana de contexto de 1024 tokens, correspondiente al entrenamiento (no se especifica una longitud de contexto distinta para inferencia). Su relevancia radica en demostrar que un ajuste LoRA de rango 16 sobre un modelo de 1B puede conseguir una fidelidad de recuperación casi perfecta (PPL de 1.005 sobre el conjunto de evaluación) cuando la tarea es cerrada y el dataset está estructurado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.2, base `meta-llama/Llama-3.2-1B-Instruct`) |
| Parámetros totales | 1.235.814.432 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento; no se publica otra) |
| Tipos de cuantización | Q8_0 (fichero `Llama-CaelVox-1B-Q8_0.gguf`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `llama3.2` (Llama 3.2 Community License) |
| Formato de pesos | GGUF (repo); safetensors (modelo base fusionado en `scarletdeath/CaelVox-1B`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct` y aplica un ajuste LoRA con r=16, alpha=32, rsLoRA, dropout 0.05 y aplicado a todas las capas lineales (q/k/v/o/gate/up/down), con 11.272.192 parámetros entrenables que posteriormente se fusionan en el modelo base. El entrenamiento se realizó durante 1 época, 2.843 pasos, batch efectivo 4, learning rate 1e-4 con decaimiento lineal, longitud de secuencia 1024, pérdida de solo completitud (completion-only loss), precisión bf16 y sobre CPU. La pérdida final de entrenamiento fue de 0.0925.

Los datos provienen del dataset `scarletdeath/caelvox` (revisión `6afa0cef9bf794c7a7bc2c33cdb26592d8249143`), con un split por grupos y duplicados exactos limitados a 4 copias: 11.378 filas de entrenamiento y 214 filas de evaluación retenida. El modelo fusionado se convirtió a GGUF y se cuantizó a Q8_0 con `llama.cpp`; el autor indica que eligió Q8_0 para maximizar la fidelidad de recuperación exacta a escala 1B. El formato de prompt es la plantilla de chat de Llama 3.2, con un solo mensaje de usuario, sin prompt de sistema, y se recomienda decodificación greedy (temperatura 0) para la recuperación de canon.

## Capacidades

- Recuperación exacta de rutas de llamada en formato JSON de protocolo (`routing.json` como referencia).
- Generación de scripts en Angelical/Enochiano en orden, a partir de un identificador de llamada o script.
- Enumeración de menús indexados del sistema CaelVox.
- Explicaciones en inglés del funcionamiento de la aplicación que utiliza el sistema.
- Memorización fiable de entidades como Watchtowers (EHNB, EXARP, etc.), Aires y gobernantes.
- No es un asistente generalista: no se ha entrenado en conversación abierta, traducción de las Llamadas ni tareas genéricas.
- No dispone de tool calling nativo, agentes multi-paso ni modos de razonamiento extendido.
- Soporte multilingüe limitado al inglés (el contenido Angelical es una convención simbólica dentro del dataset).

## Casos de uso

- Oráculo de recuperación para aplicaciones CaelVox: un backend consulta primero el sidecar `routing.json` para resolver nombres e identificadores y, después, invoca al modelo con la instrucción exacta de entrenamiento para obtener el script en Angelical. Es adecuado porque el modelo fue entrenado con esos formatos cerrados y decodifica con fidelidad casi perfecta.
- Validación de rutas de llamadas: tras generar un JSON de ruta, la aplicación contrasta la salida contra `routing.json` para detectar errores de nombre o de identificador. El modelo sirve como generador de contenido y la tabla como verificador.
- Test de consistencia de scripts en pipelines de datos: para cada script del canon, el modelo puede regenerar la secuencia y comparar con la referencia almacenada, detectando corrupciones en el dataset o en la base de datos.
- Educación y documentación sobre el sistema Angelical/Enochiano: el modelo puede producir explicaciones acotadas en inglés sobre el funcionamiento de la aplicación, siempre a partir de las plantillas de evaluación entrenadas.
- Componente de un sistema mayor con enrutado determinista: un LLM grande interpreta una petición ambigua del usuario, resuelve la entidad y llama a CaelVox con la instrucción exacta; CaelVox devuelve la salida canónica que el LLM grande integra en la respuesta final.
- Evaluación rápida de la calidad de cuantizaciones: con pocas filas de evaluación, un equipo puede comparar Q8_0 frente al modelo fusionado en bf16 para validar si la cuantización conserva la fidelidad de recuperación.
- Pruebas de regresión de prompts: las cinco instrucciones de entrenamiento (Route, Speak, Script, Explain, Menu) sirven como suite mínima para introducir cambios en el runtime de inferencia (llama.cpp, Ollama) sin alterar las salidas esperadas.

## Benchmarks y rendimiento

Los datos de evaluación provienen del informe `EVAL-REPORT.md` del propio autor, medidos como pérdida teacher-forced sobre las 214 filas de evaluación retenida, con el formato exacto de entrenamiento. La comparativa es entre el modelo ajustado y el modelo base sin ajuste.

| Categoría | Filas | Pérdida adaptador / PPL | Pérdida base / PPL |
|---|---:|---:|---:|
| Global | 214 | 0.0054 / 1.005 | 5.505 / 245.8 |
| Speak a calling | 84 | 0.0016 / 1.002 | 5.833 / 341.5 |
| Route protocol JSON | 107 | 0.0124 / 1.013 | 3.521 / 33.8 |
| Speak this script | 12 | 0.0463 / 1.047 | 4.945 / 140.5 |
| Explain English | 7 | 0.0693 / 1.072 | 5.183 / 178.2 |
| List submenu | 4 | 0.0624 / 1.064 | 1.682 / 5.38 |

Generación greedy sobre una muestra estratificada retenida: JSON de ruta parseable 10/10, exacto 9/10; similitud media de scripts 0.979; listados de submenú 0/4 exactos. En prompts nuevos con restricciones o formato fuera del dataset: aproximadamente 4 pasan, 1 parcial y 7 fallan de 12. El GGUF Q8_0 se sometió a una prueba de humo frente al modelo fusionado en rutas, scripts y explicaciones a temperatura 0.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q8_0 ocupa 1.321.083.392 bytes (aproximadamente 1,32 GB), por lo que la inferencia cabe íntegramente en GPU con poco más de 1,5 GB de VRAM efectiva si se carga en memoria.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo con holgura; en entornos de servidor, A100, H100, L40S o incluso GPUs de gama de entrada son suficientes. También puede ejecutarse en CPU, como demuestra el propio entrenamiento, que se realizó en CPU.
- Cabe en GPU consumer: sí; con ventanas de contexto de hasta 1024 tokens, la huella de KV cache es mínima.
- Opciones de despliegue: `llama.cpp` (probado con `llama-cli`), Ollama (con `Modelfile` y `PARAMETER temperature 0`), y transformadores con el modelo base fusionado `scarletdeath/CaelVox-1B` (safetensors, bf16). No hay informe de soporte con vLLM o TGI, aunque el formato GGUF es compatible con runtimes que lo integren.
- Latencia y throughput: no disponible; el autor no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| CaelVox-1B-GGUF (este) | 1.235.814.432 | 1024 tokens | Oráculo de recuperación del sistema Angelical/Enochiano | `llama3.2` | Hugging Face (GGUF y safetensors) |
| `meta-llama/Llama-3.2-1B-Instruct` | ~1,23B | 131.072 tokens (en la familia Llama 3.2) | Asistente generalista ajustado con RLHF/DPO | `llama3.2` | Hugging Face |
| CaelVox-1B (fusionado, bf16) | 1.235.814.432 | 1024 tokens de entrenamiento | Mismo modelo sin cuantizar | `llama3.2` | Hugging Face |
| CaelVox-1B-LoRa | 11.272.192 entrenables | no disponible | Adaptador LoRA sobre Llama 3.2 1B Instruct | `llama3.2` | Hugging Face |

El modelo base Llama 3.2 1B Instruct es la referencia directa: mantiene la capacidad de contexto mucho mayor y la orientación de asistente general, mientras que CaelVox-1B sacrifica ese rendimiento general por una fidelidad de recuperación casi perfecta sobre un subconjunto muy estrecho (PPL de 1.005 frente a 245.8 en el global de la evaluación). No se dispone de comparativas con otros modelos de la misma categoría (oráculos de recuperación canon) porque no se ha encontrado ninguno equivalente en la información proporcionada.

## Limitaciones y advertencias

- La búsqueda de nombre de entidad a partir de un cage-id es frágil en los pesos: solo `routing.json` es la fuente autoritativa de identificador a nombre, y no se debe confiar en un nombre generado frente a la tabla.
- La enumeración de submenús desde los pesos es débil (0/4 exactos); los menús deben servirse desde `routing.json`.
- Los prompts abiertos en inglés pueden recuperar fragmentos memorizados equivocados.
- El lenguaje coloquial y el comportamiento ante restricciones o limitadores nuevos no fueron entrenados: de 12 prompts nuevos con restricciones, aproximadamente 7 fallaban.
- Los nombres repetidos son ambigüedades reales del sistema fuente (existen nombres que se repiten entre tablillas o rangos), no errores del modelo; la aplicación debe pedir el identificador completo de la entidad.
- El modelo no es un asistente generalista ni traductor de las Llamadas; usarlo como chatbot abierto produce respuestas fuera de dominio.
- Riesgo de alucinación: aunque la pérdida de entrenamiento es baja (0.0925), el modelo memorizó el dataset y puede generalizar de forma incorrecta fuera de las cinco instrucciones de entrenamiento.
- La licencia `llama3.2` impone los términos de la Llama 3.2 Community License (incluye restricciones de uso y obligaciones de atribución); es necesario revisar las condiciones para uso comercial.
- La ventana de contexto de 1024 tokens limita las conversaciones multi-turno o las instrucciones largas.
- El modelo solo está entrenado en inglés para las explicaciones; no hay capacidades multilingües evaluadas.
- El repositorio no incluye información de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de latencia/throughput, por lo que estas métricas no están disponibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/scarletdeath/CaelVox-1B-GGUF
- Modelo base fusionado (safetensors): https://huggingface.co/scarletdeath/CaelVox-1B
- Adaptador LoRA: https://huggingface.co/scarletdeath/CaelVox-1B-LoRa
- Dataset: https://huggingface.co/datasets/scarletdeath/caelvox
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Informe de evaluación (en el repo): `EVAL-REPORT.md`
- Sidecar de rutas (en el repo): `routing.json`
- `llama.cpp` (runtime): https://github.com/ggerganov/llama.cpp
- Ollama (runtime): https://ollama.com
