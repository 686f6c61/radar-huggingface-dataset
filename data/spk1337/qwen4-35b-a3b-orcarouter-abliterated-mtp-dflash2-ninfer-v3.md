# SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3

## Resumen

Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3 es una conversión comunitaria del modelo Qwen4-35B-A3B, desarrollada por el usuario SPK1337, orientada a la inferencia local en una única GPU RTX 4090 de 24 GB. No se trata de un lanzamiento oficial de Qwen, sino de un artefacto optimizado para el runtime propietario NInfer v3, que combina cuantización mixta, decodificación especulativa nativa (MTP y DFlash2) y descarga de expertos a memoria del sistema.

El modelo parte de una arquitectura MoE de 35 000 millones de parámetros totales con aproximadamente 3 000 millones activos por token (de ahí el sufijo A3B), lo que permite un throughput elevado en hardware de consumo. La conversión incluye además un proceso de "abliteration" (eliminación de mecanismos de rechazo) y un enrutador de expertos modificado ("OrcaRouter"), lo que da lugar a una variante sin censura. El artefacto es solo de texto: no incluye torre de visión.

Su relevancia radica en que demuestra la viabilidad de ejecutar un MoE de 35B en una GPU de consumo con velocidades de decodificación cercanas a 200 tokens por segundo, gracias a la combinación de decodificación especulativa y offload de expertos a RAM. Los pesos se distribuyen en dos variantes listas para ejecutar (MTP y DFlash2 Q8_0), no en formato GGUF ni Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parámetros totales | 35 000 millones (35B) |
| Parámetros activos | ~3 000 millones (3B) |
| Longitud de contexto | Hasta 131 072 tokens configurable (8K, 32K, 64K, 128K) |
| Tipos de cuantización | Bloques GGUF mixtos de origen (IQ4_XS, Q4_K, Q5_K, Q8_0 y otros); tabla n-gram nativa IQ4_NL; KV cache en int8 o rk4v4 |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componentes (mixed-component-licensing), marcada como "other" |
| Formato de pesos | Artefactos propietarios NInfer v3 (`.ninfer`), no GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La conversión de SPK1337 preserva los pesos del modelo objetivo y añade un bloque MTP (multi-token prediction) nativo para decodificación especulativa, además de soporte para DFlash2 con cuantización Q8_0 en el borrador especulativo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card no los detalla. La innovación técnica principal de esta conversión es el pipeline de inferencia: decodificación especulativa con MTP o DFlash2, offload de expertos a memoria del host (con caché configurable), residencia de la tabla n-gram en disco o RAM, y caché KV en int8 o rk4v4. El proceso de "abliteration" elimina los mecanismos de rechazo del modelo base, y el "OrcaRouter" modifica el enrutamiento de expertos.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código, con ejemplos en la model card orientados a funciones Python y análisis de complejidad.
- Decodificación especulativa nativa mediante MTP (multi-token prediction) y DFlash2 con borrador Q8_0.
- Servidor compatible con la API de OpenAI (`/v1`) para integración local.
- Configuración flexible de contexto (hasta 131 072 tokens) con distintos tipos de caché KV.
- Modo sin censura ("uncensored") gracias al proceso de abliteration.
- Solo texto: no incluye torre de visión en el artefacto de origen.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede generar y explicar funciones (por ejemplo, fusionar listas ordenadas y analizar su complejidad) ejecutándose íntegramente en una RTX 4090, sin depender de servicios en la nube.
- Servidor de inferencia personal con API OpenAI: mediante `ninfer-serve.exe` se expone un endpoint compatible en `http://127.0.0.1:8080/v1`, útil para conectar herramientas y clientes existentes.
- Procesamiento de documentos largos: con contexto configurable hasta 131 072 tokens y caché KV en rk4v4, permite resumir o analizar corpus extensos en una sola pasada.
- Generación de alto throughput para prototipado: con hasta ~200 tokens/s en decodificación, es adecuado para iterar rápidamente sobre prompts y flujos de generación.
- Experimentación con decodificación especulativa: permite comparar MTP frente a DFlash2 y ajustar drafts, caché de expertos y residencia n-gram para medir impacto en latencia.
- Investigación sobre alineación y censura: la variante abliterated sirve para estudiar el comportamiento del modelo sin mecanismos de rechazo en entornos controlados.
- Despliegue en estaciones de trabajo con una sola GPU: el offload de expertos a RAM permite ejecutar un MoE de 35B en 24 GB de VRAM con 64 GB de RAM de sistema.

## Benchmarks y rendimiento

Los datos publicados son mediciones de velocidad de inferencia en una RTX 4090 (24 GB), Ryzen 9 9950X3D, 64 GB DDR5, Windows y CUDA 13.4.92, con un prompt corto de 36 tokens y hasta 128 tokens generados, una sola ejecución por configuración. No se aportan evaluaciones de calidad, seguridad ni contexto largo sostenido.

| Spec | Drafts | Contexto | KV | Caché expertos (MiB) | N-gram RAM (MiB) | Decode t/s | Prefill t/s | VRAM libre (GiB) |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| mtp | 3 | 8 192 | int8 | 12000 | 0 | 148,6 | 294,6 | 4,85 |
| mtp | 3 | 32 768 | int8 | 12000 | 0 | 147,4 | 339,6 | 2,99 |
| mtp | 3 | 65 536 | int8 | 12000 | 0 | 149,6 | 331,9 | 2,88 |
| mtp | 3 | 131 072 | int8 | 12000 | 0 | 145,8 | 310,0 | 2,76 |
| dflash2 | 4 | 8 192 | int8 | 12000 | 0 | 175,6 | 314,4 | 4,54 |
| dflash2 | 6 | 8 192 | int8 | 12000 | 0 | 184,2 | 303,3 | 4,51 |
| dflash2 | 6 | 8 192 | int8 | 14000 | 0 | 197,6 | 329,9 | 2,60 |
| dflash2 | 6 | 8 192 | int8 | 12000 | 4096 | 199,9 | 305,6 | 4,50 |
| dflash2 | 6 | 8 192 | int8 | 12000 | 8192 | 196,7 | 317,5 | 4,49 |
| dflash2 | 6 | 8 192 | int8 | 14000 | 4096 | 190,3 | 331,3 | 2,54 |
| dflash2 | 6 | 131 072 | rk4v4 | 12000 | 4096 | 180,1 | 317,7 | 2,70 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: 24 GB en una RTX 4090 con offload de expertos al host; la VRAM libre tras el arranque oscila entre 2,5 y 4,9 GiB según configuración.
- RAM del sistema: 64 GB DDR5 en el equipo de pruebas; la caché de expertos en host se configura a 12 000 o 14 000 MiB.
- GPU recomendadas: RTX 4090 (24 GB) es el objetivo declarado; no se documentan otras GPU.
- GPU de consumo: sí, cabe en una RTX 4090 mediante offload de expertos.
- Almacenamiento: los artefactos pesan 33,29 GB (MTP) y 33,83 GB (DFlash2 Q8_0); el repo completo ocupa 67,1 GB. Se recomienda residencia n-gram en disco con 4096 MiB de RAM.
- Despliegue: runtime NInfer v3 (requiere compilación compatible con Qwen4; la v0.1.10 de RTX4090 no es compatible). Incluye CLI (`ninfer.exe`) y servidor OpenAI-compatible (`ninfer-serve.exe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación entre 145,8 y 199,9 t/s y prefill entre 294,6 y 339,6 t/s según configuración (mediciones de una sola ejecución).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (NInfer v3) | 35B totales / 3B activos | Hasta 131 072 | Mixta por componentes | `.ninfer` | Optimizado para RTX 4090, sin censura, decodificación especulativa |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | No disponible | Modelo base oficial; sin abliteration ni optimizaciones NInfer |
| Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3 (SPK1337) | 35B totales / 3B activos | No disponible | Mixta por componentes | `.ninfer` | Variante del mismo autor con torre de visión |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Artefacto propietario: requiere el runtime NInfer v3; no es cargable en Transformers, llama.cpp, vLLM ni Ollama.
- Solo texto: no incluye torre de visión, pese a que exista una variante separada con visión del mismo autor.
- Proceso de abliteration: elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido inapropiado o dañino; no apto para producción sin filtros adicionales.
- Licencia mixta por componentes ("other"): es necesario revisar los términos de cada componente antes de un uso comercial.
- Benchmarks limitados: una sola ejecución por configuración, prompt corto y sin evaluación de calidad, seguridad ni contexto largo sostenido; los resultados pueden variar con el muestreo y la caché.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de sesgos.
- Idiomas soportados no documentados: no se garantiza cobertura multilingüe.
- Contexto: los valores de 131 072 tokens son techos configurados, no longitudes de prompt realmente ocupadas en las pruebas.
- Conversión comunitaria no oficial: sin soporte de Qwen ni garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-OrcaRouter-Abliterated-MTP-DFlash2-NInfer-v3
- Proyecto NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con visión (Heretic): https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Benchmarks estructurados: benchmarks.json (en el repositorio del modelo)
