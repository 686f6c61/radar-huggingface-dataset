# Xylolabs/Muse-Glimmer-30B-tt-model

## Resumen

Muse-Glimmer-30B-tt-model es un paquete de despliegue publicado por Xylolabs Inc. (usuario de Hugging Face `Xylolabs`) que permite ejecutar el modelo `meta-models/Muse-Glimmer-30B` sobre un acelerador Tenstorrent Blackhole. No se trata de un modelo nuevo: es una integración de inferencia con scripts, manifiesto y servidor HTTP compatible con la API de OpenAI, construida sobre `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

El modelo base es de tipo transformer, con 30.000 millones de parámetros según la nomenclatura del identificador (el dato exacto de parámetros no está publicado en la información disponible) y un contexto efectivo limitado a 4.224 tokens en este bundle (`max_model_len = 4224`). Su relevancia reside en que demuestra inferencia de un modelo de 30B en hardware no NVIDIA mediante cuantización bfp4 empaquetada (23,41 GB de pesos), lo que abre una alternativa de despliegue on-premise con cuatro chips Blackhole p300c a 180 W de TDP.

El bundle estaba creado el 20 de diciembre de 2026 y actualizado el 27 de diciembre de 2026 con correcciones en el formato de resultados de herramientas. Las descargas y los "likes" registrados en Hugging Face son cero en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante en la información disponible) |
| Parámetros totales | 30B según el identificador del modelo; cifra exacta no disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens en el servidor incluido (`max_model_len = 4224`) |
| Tipos de cuantización | bfp4 empaquetado (`bfp4-packed/`), 23,41 GB de pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle; pesos según el modelo base, también Apache-2.0) |
| Formato de pesos | Pesos cuantizados bfp4 empaquetados en el repositorio `Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix` (revisión `f81d12ccea8a`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base `meta-models/Muse-Glimmer-30B`. La evidencia disponible son las etiquetas y el pipeline del modelo: `text-generation`, cuantización `bfp4` (formato de punto flotante en bloque propio del ecosistema Tenstorrent, correspondiente a Tensix) y empaquetado de pesos con el prefijo `tensix-bfp-gptq` en las URLs de los assets, lo que apunta a una cuantización post-entrenamiento del tipo GPTQ adaptada al formato bfp4. No hay información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF o DPO.

En el plano del despliegue, la integración usa `ttnn==0.83.0` como runtime, con `tensix-runner` y `tensix-kernels` como capa de ejecución de kernels. El servidor expone una API HTTP compatible con OpenAI. El rendimiento medido con una configuración de cuatro chips (perfil `p300x2`, es decir, 4 x Blackhole `p300c`) a 180 W de TDP alcanza 2.159,5 tokens/s de prompt processing y 51,01 tokens/s de generación por usuario con una sola petición concurrente (`max_num_seqs = 1`).

## Capacidades

- Generación de texto y razonamiento conversacional, con soporte multi-turno hasta 4.224 tokens de contexto.
- Tool calling / function calling: el bundle expone `tt-model check --tools` y, desde la actualización del 27 de diciembre de 2026, devuelve los resultados de herramientas en el formato nativo del modelo.
- Conservación de etiquetas think en las respuestas, lo que indica modo de razonamiento explícito en el modelo base.
- Uso como agente de código mediante flujo declarativo: el prompt de inicio rápido permite que un agente de programación lance el repositorio en el entorno `tt-model`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no se enrutan a través del endpoint HTTP en este bundle, aunque el modelo base parece tener entradas multimodales no habilitadas aquí.
- Procesamiento por lotes: no soportado (`max_num_seqs = 1`).

## Casos de uso

- Inferencia local en hardware Tenstorrent: despliegue on-premise de un modelo de 30B sobre cuatro Blackhole p300c sin GPU NVIDIA, usando `tt-model pull` y `tt-model serve`.
- Asistentes de código integrados en el IDE: el modelo soporta tool calling y etiquetas think, y el bundle ofrece un servidor HTTP OpenAI-compatible que los clientes habituales pueden consumir con `--port 20000`.
- Copilotos conversacionales de turno único o baja concurrencia: apropiado para aplicaciones de uso personal o de equipo pequeño donde un solo usuario concurrente es suficiente.
- Automatización de tareas de generación textual en entornos con requisitos de eficiencia energética: 4,985 J/token medidos en el perfil p300x2 hacen viable el cálculo de coste energético por respuesta frente a alternativas en GPU.
- Evaluación e investigación en cuantización bfp4: sirve como referencia reproducible para medir divergencia KL y precisión frente al modelo base (los informes están en `Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix`).
- Prototipado de agentes con tool calling sobre IA open source: con `tt-model check --tools` se puede validar la cadena de herramientas antes de poner un agente en producción.
- Benchmarking de hardware Tenstorrent: el perfil `p300x2` con TTFT 237,1 ms, pp 2.159,5 tokens/s y 51,01 tokens/s sirve de línea base para comparar nuevas versiones de `ttnn` y de kernels.

## Benchmarks y rendimiento

El bundle publica una única medida de rendimiento (hardware, no de capacidad) para el perfil `p300x2`:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Potencia (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p300x2 | 512 | 128 | 1 | 237,1 | 2.159,5 | 51,01 | 274,2 | 4,985 | 4 chips, bfp4-packed (d4096: 49,92 tok/s) |

Medido en un QuietBox 2 con 4 x Blackhole `p300c`, 180 W de TDP y `ttnn==0.83.0`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos de divergencia KL y exactitud en comprobación de respuestas se remiten al repositorio `Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix`, pero no se reproducen aquí.

## Requisitos de hardware

- Acelerador obligatorio: Blackhole `P150` (1 chip) para la ruta de inicio rápido; las medidas de rendimiento usan 4 x Blackhole `p300c` en un QuietBox 2.
- VRAM o memoria de acelerador: 23,41 GB de pesos en bfp4 empaquetado, más las reservas de runtime de `ttnn`.
- GPU consumer (NVIDIA, AMD): no soportado; este bundle es específico de Tenstorrent.
- Sistema operativo: Linux x86_64.
- Requisitos de software: TT-KMD >= 2.11, `ttnn==0.83.0`, SFPI 7.96.0 provisionado por `install.sh` en el entorno virtual del bundle, y el gestor `tt-model` (repositorio `tenstorrent/tt-model-manager`).
- Despliegue: `tt-model pull Xylolabs/Muse-Glimmer-30B-tt-model --with-weights`, `tt-model serve ... --port 20000`, comprobación con `tt-model check` y `tt-model check --tools`, parada con `tt-model stop`.
- Latencia y throughput: TTFT 237,1 ms con ISL 512; 51,01 tokens/s de generación con OSL 128 y 1 usuario; 49,92 tokens/s en el caso `d4096`.
- Arranque: la primera ejecución compila los kernels TT-NN; el segundo lanzamiento tardó 141 s en 4 núcleos de un Ryzen 9 9950X, por lo que hay que planificar calentamiento en producción.

## Comparativa con modelos similares

No hay información suficiente para comparar con alternativas de la misma categoría. El modelo base `meta-models/Muse-Glimmer-30B` es la referencia principal, pero no se dispone de sus métricas ni de otros modelos de 30B con cuantización bfp4 para Tenstorrent en los datos proporcionados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-tt-model (Xylolabs) | 30B (cifra exacta no disponible) | 4.224 tokens en este bundle | 51,01 tok/s tg, 2.159,5 tok/s pp en 4 x p300c | Apache-2.0 | Hugging Face + `tt-model` |
| meta-models/Muse-Glimmer-30B (base) | 30B (cifra exacta no disponible) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Alternativas de 30B en Tenstorrent | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Servidor de una sola petición: `max_num_seqs = 1` impide concurrencia y limiting el throughput total a lo que procesa un usuario.
- Contexto truncado: `max_model_len = 4224` reduce mucho el rango de aplicaciones de contexto largo frente al modelo base, que puede tener una ventana mayor.
- Solo texto: las entradas de imagen y audio no se enrutan por el endpoint HTTP, con lo que se pierden capacidades multimodales del modelo base.
- Sustratos restringidos: requiere Linux x86_64, Blackhole `P150` o p300c, TT-KMD >= 2.11 y `ttnn==0.83.0`; no hay ruta para CPU, GPU o NPU.
- Coste de arranque: la primera ejecución compila kernels TT-NN y el siguiente arranque necesitó 141 s, por lo que hay que prever calentamiento.
- Licencia y trazabilidad: la licencia Apache-2.0 ampara los scripts y el manifiesto; los pesos siguen la licencia del modelo base (Apache-2.0). Es un proyecto comunitario independiente y no está afiliado a Tenstorrent Inc.; las marcas citadas son propiedad de Tenstorrent.
- Trazabilidad de calidad: la ficha no publica benchmarks de calidad (MMLU, HumanEval, GSM8K) ni datos de sesgos o alucinación; el autor remite a otro repositorio para los informes de divergencia KL y verificación de respuestas.
- Madurez: el repositorio tiene cero descargas y cero "likes" en el momento de la consulta, y publicación y actualización están separadas por siete días. Cualquier uso en producción debe validarse por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-tt-model
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Pesos cuantizados: https://huggingface.co/Xylolabs/Muse-Glimmer-30B-Tenstorrent-Tensix
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner/tree/ec18c8771b07a777f6eed475416c699d7211c029
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels/tree/582b58443399f43a3aa73cb087e433bcfeaf4656
- Repositorio `tensix-bfp-gptq` (assets de la marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor `tt-model`: https://github.com/tenstorrent/tt-model-manager
