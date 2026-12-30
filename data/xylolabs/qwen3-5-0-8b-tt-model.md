# Xylolabs/Qwen3.5-0.8B-tt-model

## Resumen

Qwen3.5-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs que empaqueta el modelo base Qwen/Qwen3.5-0.8B en un formato cuantizado bfp4 (block floating point de 4 bits) listo para ejecutarse sobre el acelerador Tenstorrent Blackhole. No es un modelo entrenado desde cero, sino un bundle de inferencia que expone el modelo como servicio de chat compatible con la API de OpenAI, en modo solo texto y sobre un único chip Blackhole.

El paquete resuelve el problema de llevar un LLM de 0,8 mil millones de parámetros a hardware de aceleración dedicado (Tenstorrent) sin que el usuario tenga que compilar kernels ni gestionar la conversión de pesos. La cadena de herramientas es `tt-model` (tt-model-manager), que descarga el bundle, carga los pesos bfp4 y levanta el servidor. Está pensado para entornos x86-64 Linux con Blackhole p150 o p300c (por ejemplo, TT-QuietBox 2).

Es relevante ahora porque demuestra una ruta de inferencia de bajo consumo (49 W medios, 0,16 J por token según el autor) con throughput de decodificación superior a 250 tok/s, lo que permite ejecutar un modelo de razonamiento pequeño y cuantizado en un acelerador de borde en lugar de una GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 0,8B (según el nombre del modelo base; cifras exactas no disponibles) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (en las mediciones del autor se decodifica tras 4.096 tokens de prompt) |
| Tipos de cuantizacion | bfp4 (block floating point de 4 bits, paquete `bfp4-packed/`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | Paquete específico para Tenstorrent denominado `bfp4-packed/`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8B de parámetros desarrollado por Qwen (Alibaba). De la información disponible no se desprende la composición del dataset de entrenamiento, el número de tokens procesados, ni si se aplicaron etapas de RLHF o DPO; esos datos corresponden a la ficha del modelo base y no aparecen en esta búsqueda.

La contribución técnica de este paquete es la cuantización a bfp4 ("block floating point" de 4 bits, compartida entre bloques) y su empaquetado para el acelerador Tenstorrent Blackhole mediante `tensix-runner` y `tensix-kernels` (v0.4.0 en las mediciones publicadas), sobre TT-NN 0.83.0 y SFPI 7.96.0. El autor indica que la decodificación está "traced" (grafo trazado) y que el tokenizador se carga desde la misma revisión del checkpoint. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en modo chat, expuesta como servicio compatible con la API de OpenAI (`/v1/chat/completions`).
- Razonamiento y matemáticas básicas a pequeña escala: el autor propone como prueba `tt-model check "What is 17 * 24?"`.
- Soporte de tool calling / function calling: el changelog del 2026-12-30 indica que las llamadas a herramientas conservan los tipos de argumento; existe la opción `--no-tools` para desactivarlo.
- Streaming de respuestas: el changelog menciona que los streams mantienen listas y ocultan cadenas de parada.
- Capacidad de manejar prompts largos: se mide decodificación tras 4.096 tokens de entrada, lo que sugiere un contexto gestionado al menos en ese orden de magnitud, aunque la longitud oficial no se publica.
- Solo texto: el propio autor lo define como servicio de chat "text-only"; no hay visión ni audio.
- No se documentan capacidades multilingües concretas ni idiomas oficiales.

## Casos de uso

- **Asistente local en TT-QuietBox 2 o dispositivo Blackhole**: usar `tt-model serve` para levantar el endpoint en el puerto 20000 y conectar clientes con API OpenAI; adecuado por su bajo consumo (49 W medios) y porque no requiere GPU.
- **Prototipado de agentes de código**: el soporte de tool calling con tipos de argumento preservados permite integrarlo como backend en flujos de agentes que ejecutan herramientas ligeras (cálculos, consultas, manipulación de ficheros).
- **Evaluación de hardware Tenstorrent**: benchmarking de kernels (`tensix-kernels`), experimentación con cuantización bfp4 y comparación de latencias en un entorno controlado.
- **Generación de texto con requisitos de privacidad**: al ejecutarse en un acelerador local sin salida a la nube, encaja en despliegues donde no se pueden enviar datos a APIs externas.
- **Pipelines de texto con prompt largo**: dado el rendimiento medido tras 4.096 tokens (256,1 tok/s de decodificación), sirve para tareas que cargan contexto extenso, como resumen de documentos o RAG con muchos fragmentos.
- **Pruebas de integración de servicios OpenAI-compatibles**: útil para validar clientes propios contra un endpoint local antes de pasar a modelos mayores, gracias a que imita la API de OpenAI.
- **Educación y demostración de inferencia en aceleradores dedicados**: el proceso de descarga (`tt-model pull --with-weights`) y arranque (`tt-model serve`) es reproducible con dos comandos, lo que simplifica talleres o pruebas internas.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (no de calidad de modelo) realizadas el 2026-12-28 en un chip Blackhole p300c de un TT-QuietBox 2 con límite de 180 W, `tensix-runner` y `tensix-kernels` v0.4.0, `ttnn 0.83.0`, un usuario, decode trazado y CPU boost desactivado; mediana de tres ejecuciones sobre tres textos en prosa, con rango entre paréntesis:

| Prueba | tok/s |
|---|---:|
| Prompt, 512 tokens | 9.291 (8.986 a 9.434) |
| Decode, 128 tokens desde el inicio | 271,7 (271,6 a 271,8) |
| Decode, 128 tokens tras 4.096 tokens | 256,1 (255,1 a 256,5) |

Consumo: 49 W de media durante una decodificación de 512 tokens, equivalente a 0,16 J por token.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **Acelerador**: un único chip Tenstorrent Blackhole (p150 o p300c; el autor cita p150 en las etiquetas y p300c en la medición).
- **VRAM/RAM del modelo**: no disponible como cifra explícita; al tratarse de un paquete bfp4 de 0,8B, ocupa una fracción muy pequeña en comparación con, por ejemplo, modelos de 7B en FP16.
- **GPU consumer**: no aplica; el paquete está diseñado para Tenstorrent, no para NVIDIA/AMD.
- **Sistema operativo y requisitos**: x86-64 Linux; `install.sh` instala TT-NN 0.83.0 y SFPI 7.96.0.
- **Despliegue**: `tt-model` (tt-model-manager) para descarga y servicio (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 9.291 tok/s de prefill (512 tokens) y 271,7 tok/s de decode; 256,1 tok/s con contexto de 4.096 tokens; 0,16 J por token.
- **Consumo**: 49 W medios durante la decodificación de 512 tokens, con límite de placa de 180 W en TT-QuietBox 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-tt-model | ~0,8B | no disponible | Apache-2.0 | Tenstorrent Blackhole (bfp4) | Paquete específico con medición de 271,7 tok/s de decode |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | GPU/CPU convencionales | Modelo original en precisión estándar; arquitectura y entrenamiento no detallados aquí |
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | ~0,8B | no disponible | Apache-2.0 | Tenstorrent Blackhole | Contiene los pesos `bfp4-packed/` que usa este bundle; revista 458ad0746280 |

No disponible información de benchmarks comparativos frente a Qwen3-0.6B, Llama 3.2 1B u otros modelos de tamaño similar en esta búsqueda.

## Limitaciones y advertencias

- Modelo de 0,8B parámetros: capacidad de razonamiento, conocimiento factual y código significativamente menores que modelos de 7B o más; riesgo alto de alucinación en preguntas abiertas o factuelles.
- Cuantización bfp4: degradación esperada frente al modelo base en precisión; no se han publicado evaluaciones de calidad que cuantifiquen esa pérdida.
- Soporte de idiomas no declarado; no se puede asumir buen rendimiento en castellano.
- La arquitectura de Qwen3.5-0.8B, su dataset de entrenamiento y sus etapas de alineación no se documentan en la información disponible; cualquier evaluación de seguridad del modelo base sería extrapolada.
- Sesgos conocidos del modelo base: no disponibles en esta ficha; conviene revisar la model card de Qwen/Qwen3.5-0.8B antes de usar en producción.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole son propiedad de Tenstorrent Inc.
- Dependencia estricta del ecosistema Tenstorrent (TT-NN 0.83.0, SFPI 7.96.0, `tensix-runner`, `tensix-kernels`): no es portable a GPU sin conversión desde el modelo base.
- El número de descargas y "likes" es 0 en el momento de la consulta; el proyecto es muy reciente (creado en diciembre de 2026), por lo que la estabilidad de la cadena de herramientas no está contrastada.
- El aviso del changelog recomienda volver a descargar el bundle tras el cambio del 2026-12-30, lo que indica cambios recientes en el formato de las respuestas de tool calling.
- Solo funciona en x86-64 Linux con chip Blackhole; no hay soporte documentado para ARM, macOS u otros aceleradores.

## Enlaces

- https://huggingface.co/Xylolabs/Qwen3.5-0.8B-tt-model
- https://huggingface.co/Qwen/Qwen3.5-0.8B
- https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix/tree/458ad0746280eca0183922c0b2a88dca1f3a39e1/bfp4-packed
- https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-tt-model/
- https://github.com/tenstorrent/tt-model-manager
- https://github.com/XylolabsInc/tensix-runner
- https://github.com/XylolabsInc/tensix-kernels
- https://github.com/XylolabsInc/tensix-bfp-gptq
