# senda-of-kora/kora-senda-0.5b-lora

## Resumen

Kora Senda 0.5B LoRA es un adaptador LoRA publicado por senda-of-kora sobre el modelo base Qwen2.5-0.5B-Instruct, afinado para narrativa interactiva en español. El modelo recibe un PLAN estructurado (Apertura, Lugar, Conflicto, Giro y Rumbo) y genera una escena de 110 a 145 palabras acompañada de dos o tres opciones numeradas que el lector puede elegir para continuar la historia. Forma parte de una familia de tres adaptadores (0.5B, 1.5B y 3B) pensada para ejecutarse offline en dispositivos Android mediante llama.cpp con cuantización Q4_K_M.

El repositorio tiene un enfoque poco habitual: además del adaptador LoRA en safetensors, incluye los artefactos GGUF cuantizados de las versiones v4, v5 y v6-format, los datasets de entrenamiento en JSONL y las bases Qwen2.5 completas en formato Hugging Face, de modo que el repositorio es autocontenido para reentrenamientos futuros. La licencia es Apache-2.0 tanto para los pesos como para los datos.

El modelo resuelve un problema acotado y bien definido: generar ficción interactiva breve, coherente y estructurada en español con un presupuesto de memoria muy bajo (unos 0,55 GB de RAM pico en el perfil de 0,5B), lo que permite desplegarlo en móviles de gama baja sin conexión. Su relevancia actual radica en ese nicho de inferencia local extrema más que en capacidades generales de razonamiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rank 16) |
| Parametros totales | 494.032.768 (adaptador sobre base de 0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max_seq_length = 512) |
| Tipos de cuantizacion | Q4_K_M en GGUF; safetensors en precision completa para el adaptador |
| Idiomas soportados | Español (es) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento LoRA emplea rank 16, 1200 iteraciones y una longitud máxima de secuencia de 512 tokens. El dataset de la versión vigente (v5-corregido) contiene 1215 escenas sintéticas con validación estricta: recuento de palabras, presencia de dos o tres opciones, control anti-bucle y chequeo de idioma monolingüe. Se aplicó una corrección dirigida de 96 filas con prosa en español etiquetadas como inglés (Spanglish). La política de entrenamiento exige un único escritor por dataset para preservar la voz narrativa.

El proyecto documenta un historial de versiones con decisiones técnicas explícitas. La v4 usaba unas 2200 escenas pero solo 24 ganchos únicos, con repeticiones de hasta 157 veces dentro de un mismo tema. La v5 corrige esa falta de diversidad. La v6-format reentrena las tres bandas sobre el mismo corpus con etiquetas de escenario y personaje, y supera el gate de formato (30 de 30 opciones y etiquetas frente a 9, 8 y 0 en v5), pero no se ha promovido porque la calidad de prosa sigue siendo el cuello de botella. El autor documenta también un experimento con expansión híbrida MoE que mejora la estructura (j2 8,7 frente a 6,2) pero degrada la prosa (j1 3,43 frente a 4,57), por lo que se descartó.

## Capacidades

- Generación de narrativa interactiva en español: produce escenas de 110 a 145 palabras en una sola línea a partir de un PLAN estructurado.
- Generación de opciones de continuación: emite dos o tres opciones numeradas para que el lector elija el rumbo de la historia.
- Formato de salida controlado: prosa seguida de una lista numerada, con etiquetas de escenario y personaje en la variante v6-format.
- Soporte bilingüe parcial: entrenado en español e inglés, aunque el objetivo principal es la prosa en español.
- Ejecución local offline: compatible con llama.cpp y cuantización Q4_K_M para dispositivos Android.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Ficción interactiva en aplicaciones móviles: el modelo encaja en apps Android que necesitan generar escenas ramificadas sin conexión, con un consumo de RAM pico de unos 0,55 GB en el perfil de 0,5B.
- Videojuegos narrativos de bajo presupuesto: permite generar diálogos y opciones de ramificación en tiempo real en hardware modesto, usando el PLAN como contrato de entrada para mantener la coherencia estructural.
- Prototipado de motores de historia: sirve para validar pipelines de generación con planificación previa (apertura, conflicto, giro) antes de invertir en modelos mayores.
- Educación y escritura creativa: puede usarse como generador de borradores de escenas breves con opciones guiadas para talleres de escritura.
- Investigación sobre LoRA de bajo rango: el repositorio incluye datasets, bases y adaptadores, lo que facilita reproducir el entrenamiento y estudiar el efecto del tamaño del modelo frente al número de iteraciones.
- Demostración de inferencia en el borde: útil para benchmarks de despliegue en dispositivos con 2 a 3 GB de RAM libre, comparando perfiles de cuantización y latencia.
- Generación de contenido serializado: la estructura de escena más opciones permite encadenar turnos en una narrativa por capítulos con un formato de salida predecible.

## Benchmarks y rendimiento

| Evaluacion | v5-corregido | v6-format | Notas |
|---|---:|---:|---|
| Juez literario j1 (sobre 10) | 4,57 | Aproximadamente igual a v5 | Juez externo qwen4-35b-a3b, muestra de 30 escenas |
| Juez estructural j2 (sobre 10) | 6,2 | Aproximadamente igual a v5 | Misma muestra y juez |
| Gate de formato (opciones y etiquetas) | 9 / 8 / 0 por banda | 30 / 30 en las tres bandas | v6-format supera el gate pero no se ha promovido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son evaluaciones internas del proyecto con un juez externo, no comparables con benchmarks académicos.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 0,55 GB de RAM pico para el GGUF de 0,5B en Q4_K_M (379 MB de fichero); unos 1,1 GB para el de 1,5B (940 MB); el de 3B ocupa 1,9 GB y su medición en dispositivo está pendiente.
- GPU recomendadas: no requiere GPU; está diseñado para CPU en Android mediante llama.cpp. En escritorio puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM libre para el perfil de 0,5B; también en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (llama-cli), compatible con endpoints; los GGUF están preparados para el ecosistema llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Kora Senda 0.5B LoRA | 0,49B | No disponible | Narrativa interactiva en español | Apache-2.0 | Hugging Face, GGUF y safetensors |
| Qwen2.5-0.5B-Instruct (base) | 0,49B | 32.768 tokens (según la familia Qwen2.5) | Asistente general | Apache-2.0 | Hugging Face |
| Kora Senda 1.5B LoRA | 1,5B (base) | No disponible | Narrativa interactiva en español | Apache-2.0 | Hugging Face, GGUF |
| Kora Senda 3B LoRA | 3B (base) | No disponible | Narrativa interactiva en español | Apache-2.0 | Hugging Face, GGUF (promoción pendiente) |

La comparación más directa es con su propia base Qwen2.5-0.5B-Instruct: el adaptador sacrifica generalidad a cambio de un formato de salida muy específico y de una voz narrativa en español. Frente a las variantes 1,5B y 3B de la misma familia, el 0,5B es la opción de menor calidad literaria pero la única viable en móviles de gama baja con 2 a 3 GB de RAM libre.

## Limitaciones y advertencias

- El modelo de 0,5B alucina léxico ocasionalmente (por ejemplo, "latejan" o "instantly"); el autor lo atribuye al techo de tamaño, no al entrenamiento.
- Puede introducir palabras en inglés en la prosa; el 1,5B reduce mucho este problema.
- La calidad literaria es baja según la propia evaluación del proyecto (j1 aproximadamente 4,6 sobre 10); el cuello de botella reconocido es la calidad de la prosa del productor de datos.
- Riesgo de repetición y de bucles narrativos, mitigado con validación anti-bucle en el dataset pero no garantizado en inferencia.
- El contexto de entrenamiento es de 512 tokens; no se documenta la longitud de contexto efectiva en inferencia.
- El ámbito de uso es muy estrecho: no es un modelo de propósito general y carece de soporte documentado para código, matemáticas, tool calling o agentes.
- La variante v6-format no está promovida al catálogo de la app; el autor mantiene pendiente un programa de continuidad multi-turno, seguridad y tono infantil y revisión humana.
- Licencia Apache-2.0: permite uso comercial, pero el contenido generado debe revisarse por posible mezcla de idiomas y alucinaciones léxicas.
- El repositorio incluye bases Qwen2.5 redistribuidas bajo Apache-2.0; conviene verificar las condiciones de la licencia original de Qwen2.5 para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/senda-of-kora/kora-senda-0.5b-lora
- GGUF de referencia citado en la model card: https://huggingface.co/senda-of-kora/kora-senda-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Base 1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Base 3B: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
