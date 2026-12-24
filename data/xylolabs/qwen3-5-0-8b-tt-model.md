# Xylolabs/Qwen3.5-0.8B-tt-model

## Resumen

Qwen3.5-0.8B-tt-model es un paquete de despliegue publicado por Xylolabs que empaqueta el modelo base Qwen/Qwen3.5-0.8B en formato cuantizado BFP4 ("thin") para ejecutarse como servicio de chat con API compatible con OpenAI sobre un único chip Tenstorrent Blackhole. No se trata de un modelo entrenado desde cero por Xylolabs, sino de una adaptación de inferencia lista para usar: el launcher consume los pesos `bfp4-packed/` del repositorio Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix y expone el modelo como endpoint `text-generation`.

El interés del artefacto es de infraestructura más que de modelado: permite servir un modelo de 0,8B de parámetros en hardware de aceleración específico (Blackhole, con soporte P150 y QuietBox2 según las etiquetas) sin necesidad de GPU, usando el gestor `tt-model` de Tenstorrent sobre Linux x86-64. Está registrado en el catálogo `tt-model-catalog` y `tt-model-cache`, y su revision 458ad0746280 fija la versión exacta de los pesos y del tokenizador.

La licencia es Apache-2.0 tanto para el código del bundle como para los pesos heredados del modelo base, lo que facilita su uso comercial. El proyecto se declara independiente y sin afiliación con Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 0,8B (según el nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (block floating point de 4 bits, formato "thin" y "bfp4-packed") |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código del bundle y pesos) |
| Formato de pesos | paquete BFP4 empaquetado para Tensix/Blackhole; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B, sino el pipeline de ejecución: un launcher que carga los pesos BFP4 desde el checkpoint `bfp4-packed/` (revisión 458ad0746280 del repositorio Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix) y los ejecuta mediante `tensix-runner` y `tensix-kernels`, con los commits fijados en `install.sh`. El entorno se instala con TT-NN 0.83.0 y SFPI 7.96.0.

La cuantización BFP4 de bloque es la innovación técnica relevante: reduce los pesos a 4 bits con una escala compartida por bloque para adaptarse a los formatos nativos del motor Tensix, lo que permite que un modelo de 0,8B quepa y se sirva en un único chip Blackhole. No hay en la información disponible datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva mediante un servicio compatible con OpenAI (endpoint de chat).
- Peticiones de chat simples con mensaje de usuario; el servidor carga el tokenizador desde la misma revisión del checkpoint y realiza un warm-up antes de anunciar disponibilidad.
- Herramientas CLI: `tt-model pull`, `tt-model serve --port` y `tt-model check --no-tools`, esta última útil para validación rápida de inferencia.
- El modo `--no-tools` sugiere que la infraestructura contempla tool calling, aunque no se documenta su comportamiento en esta ficha.
- Capacidades de razonamiento, código, matemáticas o multilingüismo: no documentadas en la información disponible (dependen del modelo base Qwen/Qwen3.5-0.8B).
- Capacidades de visión o audio: no disponibles; el servicio se describe explícitamente como text-only.

## Casos de uso

- Servicio de chat local en un chip Blackhole: el paquete arranca con `tt-model serve` en el puerto 20000 y expone una API compatible con OpenAI, adecuado para prototipos de asistentes conversacionales sin GPU.
- Inferencia de borde en entornos con acelerador Tenstorrent: útil en despliegues donde el hardware disponible es P150 o QuietBox2 y no hay GPU NVIDIA/AMD, aprovechando la cuantización BFP4 para reducir huella.
- Validación rápida de integraciones: `tt-model check --no-tools "What is 17 * 24?"` permite comprobar end-to-end que el checkpoint, el tokenizador y los kernels están correctamente fijados antes de desplegar.
- Reproducibilidad de experimentos: al fijar los commits de `tensix-runner` y `tensix-kernels` y la revisión 458ad0746280 de los pesos, el bundle sirve como referencia reproducible para comparar resultados de cuantización BFP4 frente a los pesos originales.
- Pipeline de CI para validación de artefactos: se puede automatizar la descarga (`tt-model pull --with-weights`) y el arranque del servidor para tests de regresión de la capa de serving.
- Integración en aplicaciones internas de bajo coste: un modelo de 0,8B en 4 bits es suficiente para tareas acotadas como resúmenes cortos, clasificación o generación de plantillas, con la ventaja de no requerir infraestructura GPU.
- Evaluación de la pila TT-NN 0.83.0 / SFPI 7.96.0: el bundle permite a desarrolladores de kernels Tensix probar un modelo real como banco de pruebas de sus optimizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador obligatorio: un chip Tenstorrent Blackhole; las etiquetas mencionan P150 y QuietBox2 como plataformas compatibles.
- Sistema operativo y arquitectura: Linux x86-64.
- VRAM/DRAM: no disponible; el modelo pesa ~0,8B parámetros en BFP4, pero el requisito real es la memoria del chip Blackhole, que no se especifica.
- GPU convencionales: el paquete está orientado a Tensix, no a CUDA/ROCm; no se documenta soporte en A100, H100, RTX 4090 u otras.
- Software: TT-NN 0.83.0 y SFPI 7.96.0 instalados por `install.sh`; gestor `tt-model` (tenstorrent/tt-model-manager); inferencia vía `tensix-runner` y `tensix-kernels`.
- Despliegue: `tt-model pull Xylolabs/Qwen3.5-0.8B-tt-model --with-weights` y `tt-model serve ... --port 20000`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-tt-model | 0,8B | no disponible | BFP4 | Blackhole (Tensix) | Apache-2.0 | HF, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | pesos originales (no indicado) | GPU/CPU genéricas | no disponible en la ficha del bundle | HF público |
| Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix | 0,8B | no disponible | BFP4 (bfp4-packed) | Tensix | no disponible | HF, revisión 458ad0746280 |

No se dispone de datos de rendimiento para ninguna de las alternativas en la información proporcionada; la comparativa se limita a empaquetado y plataforma destino.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: cualquier limitación del modelo base Qwen/Qwen3.5-0.8B (sesgos, alucinaciones, idiomas, contexto) se hereda íntegramente. La model card no aporta información sobre ellas.
- Hardware exclusivo: solo funciona en Blackhole mediante TT-NN y SFPI; no es portable a GPU o CPU con las herramientas habituales.
- La cuantización BFP4 introduce pérdida de precisión frente a los pesos originales; no se publican evaluaciones que cuantifiquen el impacto.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 20 de diciembre de 2026, por lo que carece de validación comunitaria.
- El comportamiento de tool calling no está documentado; el CLI sugiere `--no-tools`, pero no hay especificación de formato ni pruebas.
- El servidor se describe como text-only: no hay visión ni audio.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones exactas del modelo base antes de uso comercial en producción.
- Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el proyecto es no oficial y no está respaldado por dicha empresa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-tt-model
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint BFP4 empaquetado: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-Tenstorrent-Tensix/tree/458ad0746280eca0183922c0b2a88dca1f3a39e1/bfp4-packed
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP4: https://github.com/XylolabsInc/tensix-bfp-gptq
