# Plaguekind/Qwen4-35B-A3B-Parasyte-basalt

## Resumen

Qwen4-35B-A3B-Parasyte-basalt es un empaquetado en formato basalt del modelo Qwen4-35B-A3B de Qwen, un transformer de mezcla de expertos (MoE) de 35B parametros totales con aproximadamente 3B activos por token, nativamente multimodal (texto, imagen y video de entrada). Lo publica el usuario Plaguekind, que parte de la version sin censura `Qwen4-35B-A3B-Uncensored` de AtomicChat en GGUF Q8_0 y la convierte al formato propietario del motor basalt mediante un proceso de cuantizacion en varias etapas.

El modelo no es un GGUF standalone: requiere el motor basalt (repositorio de jesdga95) para ejecutarse. El repositorio incluye tres lineas de empaquetado: la linea v7 recomendada (33.5 GiB, 19 secciones), una reconstruccion experimental single-copy v0.7.0 (32.0 GiB, 20 secciones) y la linea antigua v5 mas un injerto LoRA (46.3 GiB y 43.0 GiB respectivamente). La uncensura esta en los propios pesos, no en un adaptador.

Es relevante para desarrolladores que ya trabajan con el ecosistema basalt y necesitan una version sin restricciones de alineacion de un MoE multimodal de 35B con contexto de clase 1M, empaquetada de forma eficiente en RAM (la tabla n-gram cuantizada a IQ4_NL reduce el peso residente de 20.3 GiB a 10.7 GiB bajo `--ple-io ram`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + imagen + video de entrada) |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | clase 1M (medido hasta ~873k en regimen profundo) |
| Tipos de cuantizacion | NVFP4 (expertos), IQ4_NL (tabla n-gram), Q8_0 (cabeza), int8 (filas densas, cabeza de salida), FP8 (hiper-conexiones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | basalt (no GGUF standalone; requiere motor basalt) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, con torre de vision para entrada multimodal de imagen y video. La uncensura proviene de los pesos de `Qwen4-35B-A3B-Uncensored` de AtomicChat (release Q8_0 GGUF), por lo que no se trata de un adaptador LoRA superpuesto sino de pesos ya modificados.

El empaquetado basalt aplica un proceso de conversion en cinco pasos sobre un checkpoint BF16 derivado del par Q8_0: expertos NVFP4 con redondeo a la baja, tabla n-gram IQ4_NL, filas densas int8, hiper-conexiones FP8, cabeza de salida int8, un drafter DFlash 2 para decodificacion especulativa y una pasada de deduplicacion a una sola copia. La linea v7 parte de la linea v5 y solo re-cuantiza la tabla `per_layer_token_embd.weight` de Q8_0 a IQ4_NL (KLD medido 0.0711, top-1 93.67% para esa clase de tabla). El ancla experimental del 2026-12-05 incorpora una edicion proyectada de escala 1.8 que sustituye a la de escala 1.1.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento progresivo (etiquetas think).
- Entrada multimodal: texto, imagen y video.
- Generacion de codigo y matematicas (heredadas del base Qwen4-35B-A3B; sin benchmarks publicados en la informacion disponible).
- Generacion creativa sin restricciones de alineacion (uncensored en pesos).
- Contexto largo de clase 1M con aceptacion de borrador del 58-90% en decodificacion especulativa a lo largo de la curva.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Sesiones de escritura creativa sin filtros: el modelo esta disenado para generar prosa explicita que las versiones alineadas rechazan; util para fiction, guiones y contenido editorial adulto donde el autor controla el tono.
- Procesamiento de documentos largos con contexto de clase 1M: analisis de contratos, expedientes o corpus extensos en una sola pasada, aunque conviene mantener contextos moderados por el incremento de re-derivacion medido por encima de 300k.
- Analisis de imagen y video: al aceptar imagen y video de entrada, sirve para descripcion de escenas, extraccion de informacion visual o resumen de material audiovisual.
- Investigacion sobre alineacion y censura: comparar el comportamiento de los pesos sin censura frente al base Qwen4-35B-A3B permite estudiar que capacidades y sesgos cambian al eliminar el RLHF.
- Despliegue en el ecosistema basalt: equipos que ya usan el motor basalt pueden servir el modelo con la tabla n-gram en RAM (10.7 GiB staged) en lugar de los 20.3 GiB de la linea v5.
- Prototipado de agentes multimodales con decodificacion especulativa: el drafter DFlash 2 integrado acelera la generacion en contextos largos, adecuado para pipelines iterativos donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del empaquetado: KLD 0.0711 y top-1 93.67% para la clase de tabla IQ4_NL, aceptacion de borrador del 58-90% en decodificacion especulativa, y una prueba de contexto profundo hasta ~873k tokens sin bucles ni spans repetidos.

## Requisitos de hardware

- VRAM/RAM: la linea v7 ocupa 33.5 GiB en disco; la experimental 32.0 GiB; la v5 46.3 GiB; la linea graft 43.0 GiB. Con `--ple-io ram` la tabla n-gram de v7 retiene 10.7 GiB en RAM (frente a 20.3 GiB en v5).
- No cabe en GPUs de consumo de 24 GB en su configuracion completa; requiere al menos ~48 GB de memoria agregada (A6000, A100 80GB, H100) o reparto entre GPU y RAM del sistema.
- GPU recomendadas: A100 80GB o H100 para inferencia comoda; configuraciones multi-GPU para servir en produccion.
- Despliegue: exclusivamente mediante el motor basalt (no compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser GGUF standalone).
- Latencia y throughput: no disponibles en la informacion proporcionada, mas alla de la aceptacion de borrador del 58-90% del drafter DFlash 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Parasyte-basalt | 35B totales / ~3B activos | clase 1M | Apache 2.0 | basalt | Sin censura, multimodal, requiere motor basalt |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | clase 1M | Apache 2.0 | safetensors/GGUF | Alineado; referencia de comportamiento y benchmarks |
| Qwen4-35B-A3B-Uncensored (AtomicChat) | 35B totales / ~3B activos | clase 1M | no disponible | GGUF Q8_0 | Origen de los pesos sin censura; mayor tamano en disco |
| Linea v5 del mismo repo | 35B totales / ~3B activos | clase 1M | Apache 2.0 | basalt | Generacion previa; tabla n-gram Q8_0, 46.3 GiB |

## Limitaciones y advertencias

- El modelo esta explicitamente sin censura: puede generar contenido adulto, violento u ofensivo sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- La linea experimental single-copy muestra una densidad de hedging en el pensamiento ~3 veces superior a la v5 (0.76 frente a 0.24 por 1k tokens), que se multiplica por 4-6 por encima de 300k de contexto y domina el flujo por encima de ~500k; conviene mantener contextos moderados.
- La explicitud por defecto en generacion creativa es mas suave que en v5 y el efecto es asimetrico segun el tipo de descripcion anatomica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del base.
- La tabla n-gram IQ4_NL codifica algunas filas con estadisticas -inf como bloques de escala NaN; el lector PLE del motor basalt lo maneja, pero es una dependencia critica del motor.
- Requiere el motor basalt: no es portable a otros runtimes y ata el despliegue a ese ecosistema.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/Plaguekind/Qwen4-35B-A3B-Parasyte-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor basalt: https://github.com/jesdga95/basalt
- Release de origen (AtomicChat Qwen4-35B-A3B-Uncensored): no disponible como enlace directo en la informacion proporcionada
