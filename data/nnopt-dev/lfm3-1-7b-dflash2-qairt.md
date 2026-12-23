# nnopt-dev/LFM3-1.7B-DFlash2-QAIRT

## Resumen

LFM3-1.7B-DFlash2-QAIRT es un paquete de despliegue de inferencia en dispositivo publicado por nnopt-dev que compila los modelos LiquidAI/LFM3-1.7B y su borrador especulativo LiquidAI/LFM3-1.7B-DFlash2 para la NPU Hexagon HTP v81 (Snapdragon 8 Elite Gen 5, SM8850) mediante Qualcomm QAIRT 2.50.0.260828. El problema que resuelve es llevar la decodificacion especulativa a la NPU de un telefono Android sin depender de llama.cpp, LiteRT ni ONNX Runtime, usando grafos QNN precompilados y un runner propio en C++.

El repositorio contiene los pesos ya compilados (embed.bin, chunk0-3.bin, head.bin, drafter.bin y dsel.bin, 4,89 GB en fp16) y el codigo fuente del runner. Segun las mediciones del autor en un Samsung Galaxy S26+, la decodificacion pasa de unos 12 tokens/s en modo directo a 81,1 tokens/s con el borrador DFlash2, con la misma salida token a token.

Su relevancia es practica: demuestra que la decodificacion especulativa con verificacion en una sola pasada del modelo principal es viable en NPU movil, con 731 MB de memoria pico y 692 ms hasta el primer token, dentro de una ventana de contexto limitada a 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3-1.7B de Liquid AI; el repositorio solo especifica el port: 24 capas, embedding, norm final, lm_head, top-k y argmax ejecutados en NPU) |
| Parametros totales | 1,7 mil millones (segun nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.024 tokens, prompt mas respuesta |
| Tipos de cuantizacion | fp16 (pesos y activaciones); no se ofrecen otras precisiones en este repo |
| Idiomas soportados | No disponible (la model card no lista idiomas) |
| Licencia | lfm1.0 (etiqueta `other`, license_name lfm1.0) |
| Formato de pesos | Grafos QNN context binary en fp16 (embed.bin, chunk0-3.bin, head.bin, drafter.bin, dsel.bin); no safetensors ni GGUF |

Datos adicionales del despliegue: runtime Qualcomm QAIRT 2.50.0.260828 con backend QNN HTP, runner propio en C++, decodificacion greedy, 15 tokens redactados por ciclo en la decodificacion especulativa y opcion `--no-draft` para decodificacion directa.

## Arquitectura y entrenamiento

La model card del repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que si documenta es la arquitectura de ejecucion: los dos modelos (LFM3-1.7B y el borrador DFlash2) se ejecutan integramente en la NPU Hexagon HTP v81, incluyendo embedding, las 24 capas, la normalizacion final, lm_head, top-k y argmax, el borrador y su selector de candidatos, con el fallback a CPU desactivado. La CPU solo tokeniza, ejecuta el bucle de decodificacion, copia filas de cache entre buffers de grafo y escribe ficheros.

La innovacion tecnica destacable es la combinacion de decodificacion especulativa con un borrador (DFlash2) que redacta 15 tokens por ciclo y se verifican en una unica pasada del modelo principal, todo dentro de grafos QNN. El autor indica que la salida con borrador coincide token a token con la decodificacion directa en todas las pruebas. La verificacion del port se hizo contra el codigo de referencia del modelo en entradas ocultas: 98,8% de coincidencia en el siguiente token (umbral minimo 98,0%), 97,3% de solapamiento en top-10 y los 17 casos de la comprobacion completa ejecutados. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en modo greedy, con decodificacion especulativa o directa seleccionable.
- Ejecucion completamente en NPU movil para un modelo de 1,7 mil millones de parametros, con hasta 1.024 tokens de contexto combinando prompt y respuesta.
- Razonamiento basico y respuestas a preguntas de conocimiento general: el ejemplo publicado resuelve una pregunta sobre C. elegans.
- Generacion de codigo: la tabla de rendimiento incluye un prompt de inicio de funcion Python (`def fibonacci(n):`) con 62,1 tokens/s.
- Decodificacion especulativa con borrador DFlash2: 15 tokens candidatos por ciclo verificados en una sola pasada.
- Salida calidad-identica respecto a la decodificacion directa, segun las mediciones del port.
- Tokenizador del modelo base (tokenizer.json descargado desde LiquidAI/LFM3-1.7B).
- No disponible: tool calling, function calling, uso como agente, razonamiento multi-paso, capacidades multilingues declaradas, vision, audio o modo de pensamiento. La model card no menciona ninguna de estas capacidades.

## Casos de uso

- Asistentes de texto sin conexion en telefono: el modelo se ejecuta integramente en la NPU Hexagon con 731 MB de memoria pico, por lo que un asistente local de generacion de texto funciona sin red y sin cargar la GPU del dispositivo.
- Autocompletado de codigo en el movil: con 62,1 tokens/s en prompts de tipo funcion Python y 96 tokens nuevos, el modelo es adecuado para completar funciones y fragmentos de codigo en editores moviles.
- Respuestas a preguntas cortas en aplicaciones de campo: con 692 ms hasta el primer token y 27-32 tokens/s en respuestas de 256 tokens, encaja en interfaces conversacionales de una pregunta y respuesta breve.
- Demostracion de decodificacion especulativa en hardware movil: el repositorio incluye los grafos del borrador DFlash2 y el runner con `--no-draft`, lo que permite comparar directamente decodificacion directa frente a especulativa en el mismo dispositivo.
- Integracion en pipelines de distribucion Android mediante adb: los scripts `fetch.sh`, `build.sh` y `deploy.sh` automatizan la copia del runner, las librerias QNN, el tokenizador y los grafos (4,9 GB) a `/data/local/tmp`, util para pruebas de aceptacion en dispositivo.
- Generacion de texto embebida con presupuesto de memoria ajustado: 731 MB de pico y sin fallback a CPU permiten integrar generacion de texto en dispositivos con 5 GB libres de almacenamiento.
- Evaluacion de portabilidad NPU: el informe `report.html` y la comparacion contra el codigo de referencia sirven como plantilla para validar otros puertos QAIRT de modelos Liquid.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Android 16, QAIRT 2.50.0.260828, NPU Hexagon HTP v81, fp16):

| Prompt | Decodificacion directa | Con borrador DFlash2 |
|---|---|---|
| Inicio de funcion Python (`def fibonacci(n):`), 96 tokens nuevos | 11,4 tokens/s | 62,1 tokens/s |
| "Explain how a heat pump works.", 96 tokens nuevos | 11,6 tokens/s | 31,5 tokens/s |
| "What is C. elegans?", 96 tokens nuevos | 12,5 tokens/s | 32,4 tokens/s |
| "What is C. elegans?", 256 tokens nuevos | 12,3 tokens/s | 27,1 tokens/s |

Metricas agregadas verificadas:

| Metrica | Valor |
|---|---|
| Decodificacion con borrador (prompt de 128 tokens, 128 tokens nuevos, 3 ejecuciones) | 81,1 tokens/s (80,9 / 81,4 / 81,1) |
| Decodificacion directa | aproximadamente 12 tokens/s |
| Prefill | 153 tokens/s |
| Tiempo hasta el primer token | 692 ms |
| Tiempo de carga | 2,76 s |
| Memoria pico | 731 MB |
| Coincidencia de siguiente token frente a referencia | 98,8% (umbral 98,0%) |
| Solapamiento top-10 | 97,3% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- Dispositivo: telefono con Snapdragon SM8850 (Galaxy S26, S26+ o S26 Ultra con Snapdragon); probado en un Galaxy S26+, Android 16. Se requiere adb y aproximadamente 5 GB libres en `/data` (los grafos ocupan 4,9 GB).
- Host de compilacion: Linux x86-64 o macOS arm64; hacen falta NDK r27d y QAIRT 2.50.0.260828 (2,6 GB descargados en `.deps/` por `build.sh`).
- Memoria en dispositivo: 731 MB de pico durante la inferencia, con fp16 en pesos y activaciones.
- VRAM: no aplica; el port es exclusivo de NPU Qualcomm, no de GPU. Para GPU existe el paquete hermano LFM3-1.7B-DFlash2-OpenCL.
- Cabe en GPU de consumo: no disponible para este repositorio, al no estar orientado a GPU.
- Opciones de despliegue: exclusivamente el runner C++ propio de nnopt con backend QNN HTP y context binaries; la model card indica explicitamente que no usa llama.cpp, LiteRT ni ONNX Runtime.
- Latencia y throughput: 692 ms hasta el primer token, 153 tokens/s en prefill, 2,76 s de carga, 81,1 tokens/s en decodificacion con borrador y unos 12 tokens/s en directo.

## Comparativa con modelos similares

No disponible: la model card no incluye comparativas con otros modelos. El unico termino de comparacion documentado es la variante GPU del mismo port (nnopt-dev/LFM3-1.7B-DFlash2-OpenCL), y la comparacion interna entre decodificacion directa y decodificacion especulativa (aproximadamente 12 frente a 81,1 tokens/s en una prueba de 128 tokens).

## Limitaciones y advertencias

- Ventana de contexto muy reducida: 1.024 tokens sumando prompt y respuesta, lo que descarta conversaciones largas, documentos extensos y la mayoria de tareas de resumen o recuperacion.
- Decodificacion solo en modo greedy: no se documenta muestreo, temperatura ni top-p, por lo que la diversidad de respuestas es nula.
- Exclusivo de hardware: requiere NPU Hexagon HTP v81 en Snapdragon SM8850; no funciona en otros SoC, en GPU ni en CPU de escritorio con este repositorio.
- Requiere compilacion local con NDK r27d y QAIRT 2.50.0.260828 (2,6 GB) antes de desplegar; no es un paquete listo para usar sin pasos de build.
- Dependencia de adb y de 5 GB libres en `/data` en el dispositivo.
- Riesgo de alucinacion: en el ejemplo publicado sobre C. elegans el modelo produce afirmaciones imprecisas (menciona "238 cells" frente a las 959 celulas somaticas del organismo). El ejemplo muestra tambien razonamiento interno con etiquetas think antes de la respuesta.
- Sin datos declarados de sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Restricciones de licencia: el modelo base se distribuye bajo lfm1.0 (etiqueta `other`), con condiciones de uso comercial que deben consultarse en `LICENSE` antes de cualquier despliegue productivo.
- La verificacion publicada del port es frente al codigo de referencia del modelo, no contra benchmarks estandar de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-QAIRT
- Carpeta de despliegue (grafos y runner): https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Borrador especulativo: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Variante para GPU (OpenCL): https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-OpenCL
- Sitio del autor del port: https://nnopt.dev
