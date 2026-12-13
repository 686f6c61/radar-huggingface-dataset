# Tomoali/h2o-lightning-4b-ryzen-ai-npu

## Resumen

H2O-Lightning-4B para la NPU AMD Ryzen AI es una conversión no oficial del modelo h2oai/h2o-lightning-4b de H2O.ai, un modelo de decisión de 4.000 millones de parámetros diseñado para responder preguntas cerradas (sí/no, elección múltiple, puntuación y cajas delimitadoras) sobre texto e imágenes. Esta versión, publicada por el usuario Tomoali, reempaqueta el modelo base para ejecutarse sobre la NPU XDNA 2 integrada en los procesadores AMD Ryzen AI, empleando ONNX Runtime GenAI y el stack Ryzen AI Software 1.9.0.

El interés de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo multimodal de 4B con cuantización int4 asimétrica directamente en la NPU de un portátil, sin GPU dedicada, con latencias competitivas frente a una referencia en CPU con pesos BF16. El repositorio ocupa 12,4 GB, aunque los artefactos NPU suman 5,42 GB en 42 ficheros (4,81 GB para el modelo de lenguaje y 0,61 GB para el codificador visual).

La relevancia actual es doble: por un lado, valida el ecosistema Ryzen AI para inferencia local de modelos de decisión; por otro, ofrece un caso práctico de cuantización int4 con k_quant en bloques de 128 sobre una arquitectura multimodal, con métricas de precisión y latencia medidas sobre hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador visual), exportado a ONNX y ejecutado con ONNX Runtime GenAI 0.14.1 |
| Parámetros totales | 4B (heredados del modelo base h2oai/h2o-lightning-4b) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens por lectura en la NPU (modo one-way) |
| Tipos de cuantización | int4 asimétrica k_quant en bloques de 128 (modelo de lenguaje); BF16 para la tabla de embeddings y el codificador visual |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai), con manifest.json y hashes SHA256 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 4B parámetros que combina un modelo de lenguaje con un codificador visual. Esta conversión mantiene la arquitectura pero sustituye el backend de inferencia: el modelo de lenguaje se exporta con el builder de ONNX Runtime GenAI 0.14.1 en int4 asimétrica k_quant con bloques de 128, incluyendo el prompt head, y las constantes de normalización y decaimiento se restauran a float32 antes de la exportación. El codificador visual deriva de amd/Qwen3.5_4B_rai_1.9.0_npu, cuyos 297 pesos visuales son idénticos bit a bit a los de h2o-lightning-4b.

La innovación técnica principal es el uso de token fusion de Ryzen AI 1.9.0, que ejecuta las lecturas de prompt y de tokens de caja directamente en la NPU, compartiendo buffers entre pasado y presente en memoria NPU. La CPU conserva la tabla de embeddings original en BF16 y convierte solo las filas permitidas por la gramática de cajas a float32 para el scoring. El modo de lectura es one-way (las lecturas bidireccionales requieren la etiqueta rai-1.8.0 con Ryzen AI 1.8.0). Para imágenes de más de 8.192 parches, el codificador oficial en PyTorch se ejecuta en CPU. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Respuesta a preguntas de decisión cerrada: sí/no, elección múltiple, puntuación y cajas delimitadoras sobre texto e imágenes.
- Procesamiento multimodal de imágenes con codificador visual en NPU para 1.024, 4.096 y 8.192 parches.
- Respuesta a preguntas de presencia y localización de elementos en capturas de pantalla e interfaces.
- Puntuación de confianza (probabilidades de presencia) para tareas de verificación.
- Ejecución local en NPU sin GPU dedicada, con API compatible con `/v1/systemone`.
- Soporte de gramática de cajas para restringir la generación de coordenadas.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de pruebas de interfaz de usuario: el modelo puede responder preguntas de presencia y localización de elementos sobre capturas de pantalla (por ejemplo, "¿está el botón de guardar visible?") con IoU medio de 0,843 y mediana de 22,0 s por petición en cajas, lo que permite validar regresiones visuales en pipelines de QA.
- Asistentes de accesibilidad para lectura de pantalla: dado que responde preguntas cerradas sobre texto e imágenes en 1.024-8.192 parches, puede describir si un elemento está presente o dónde se encuentra en la interfaz para usuarios con discapacidad visual.
- Moderación de contenido visual ligera: el modelo puede clasificar imágenes o capturas como aptas o no mediante preguntas de sí/no, ejecutándose en la NPU de un portátil sin enviar datos a la nube.
- Extracción de información de documentos escaneados: con preguntas de elección múltiple y puntuación sobre imágenes, puede identificar campos, casillas marcadas o valores en formularios digitalizados.
- Verificación de capturas en soporte técnico: el modelo puede responder si una pantalla de error muestra un mensaje concreto o si un elemento de menú está presente, con latencias de 7,9 s a 1280×800 y 15,5 s a 1920×1080.
- Clasificación de imágenes en flujos de trabajo locales: integrado en una herramienta de escritorio, puede etiquetar capturas de herramientas ofimáticas y de TI (mediana de 9,8 s por petición en el conjunto de prueba del autor).
- Filtrado previo en pipelines de visión: al responder preguntas de sí/no con probabilidades de presencia (Brier 0,033), puede actuar como primera etapa de descarte antes de invocar modelos mayores.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, medidos en un Ryzen AI 7 PRO 350 con 32 GB de RAM, Windows 11 Home build 26300, driver NPU 32.0.20102.4480 y Ryzen AI Software 1.9.0 en modo de energía Default.

| Métrica | Versión NPU (int4) | Referencia (BF16 en CPU PyTorch) |
|---|---:|---:|
| Precisión en 1.105 preguntas de pantalla (modo `aa`) | 1.081/1.105 | 1.086/1.105 |
| Grupo 1 (126 preguntas) | 121/126 | 124/126 |
| Grupo 2 (126 preguntas) | 121/126 | 123/126 |
| Grupo 3 (853 preguntas) | 839/853 | 839/853 |
| Coincidencia con referencia en 23 preguntas de texto | 21/23 | — |
| Coincidencia con referencia en 1.200 preguntas de pantalla | 1.180/1.200 | — |
| Mediana de tiempo, texto | 4,6 s | 15,9 s |
| Mediana de tiempo, 1280×800 | 7,9 s | 45,7 s |
| Mediana de tiempo, 1920×1080 | 15,5 s | 158,9 s |
| Mediana de tiempo, herramientas ofimáticas/TI | 9,8 s | 56,4 s |
| Cajas: IoU ≥ 0,5 en 54 elementos visibles | 50/54 | 50/54 |
| Cajas: IoU medio | 0,843 | 0,859 |
| Cajas: Brier de presencia | 0,033 | 0,020 |
| Cajas: mediana de tiempo por petición | 22,0 s | 132,1 s |

| Métrica de memoria (bytes privados) | Runtime anterior (`86690d7`) | Runtime actualizado (`734fb03`) |
|---|---:|---:|
| Mediana de tiempo por petición (cajas) | 20,90 s | 16,86 s |
| Bytes privados del motor al arrancar | 4,20–4,21 GB | 2,92 GB |
| Pico combinado durante peticiones de cajas | 13,20 GB | 12,13 GB |

En modo Turbo (`xrt-smi configure --pmode turbo`), tres peticiones a 1280×800 tardaron 7,7–8,0 s frente a 8,0–8,3 s en Default. La mediana de latencia en cajas mejoró un 19,4% con el runtime actualizado en 22 capturas de pantalla.

## Requisitos de hardware

- NPU AMD XDNA 2 integrada en procesadores Ryzen AI con driver instalado; el autor midió sobre un Ryzen AI 7 PRO 350 con 32 GB de RAM.
- Sistema operativo: Windows 11 (build 26300 en las pruebas).
- Software: Ryzen AI Software 1.9.0, que crea un entorno virtual de Python, y los scripts del repositorio de GitHub.
- Memoria: 7,4 GB de bytes privados del worker NPU y 4,3 GB del motor tras el arranque; pico combinado de 12,13 GB durante peticiones de cajas.
- Almacenamiento: 5,42 GB para los artefactos NPU (42 ficheros); el repositorio completo ocupa 12,4 GB.
- No requiere GPU dedicada; no se documenta compatibilidad con CUDA, ROCm ni otras NPU.
- Despliegue mediante el servidor incluido en el repositorio (`serve.ps1`), que expone la API `/v1/systemone` en `http://127.0.0.1:8741`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: medianas de 4,6 s (texto), 7,9 s (1280×800), 15,5 s (1920×1080) y 22,0 s (cajas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Despliegue |
|---|---|---|---|---|---|
| h2o-lightning-4b-ryzen-ai-npu (esta ficha) | 4B | 4.096 tokens por lectura | Texto + imagen | Apache 2.0 | NPU Ryzen AI, ONNX Runtime GenAI |
| h2oai/h2o-lightning-4b (modelo base) | 4B | no disponible | Texto + imagen | Apache 2.0 | PyTorch, CPU/GPU |
| amd/Qwen3.5_4B_rai_1.9.0_npu | 4B | no disponible | Texto + imagen | no disponible | NPU Ryzen AI |

La comparación con el modelo base es la más directa: comparten arquitectura y pesos, pero esta versión cuantiza a int4 y ejecuta en NPU, con una precisión ligeramente inferior (1.081 frente a 1.086 aciertos sobre 1.105) y latencias entre 3 y 10 veces menores según el caso. El modelo de AMD sirve como referencia del ecosistema NPU, aunque no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Conversión no oficial: el autor la etiqueta explícitamente como "unofficial"; no está respaldada por H2O.ai ni por AMD.
- Solo ejecuta en Windows 11 sobre NPU XDNA 2 con Ryzen AI Software 1.9.0; no hay soporte para otras plataformas.
- El modo de lectura es one-way; las lecturas bidireccionales requieren la etiqueta rai-1.8.0 y Ryzen AI 1.8.0.
- Las coordenadas y puntuaciones de confianza pueden variar respecto a la referencia, especialmente para objetivos ausentes.
- La aceleración es inconsistente para una sola caja por imagen; el autor recomienda desactivar `BOX_PREFIX_CACHE` para leer el prompt completo.
- Precisión ligeramente inferior al modelo base en el conjunto de prueba (1.081 frente a 1.086 aciertos).
- Riesgo de alucinación en preguntas abiertas: el modelo está diseñado para preguntas cerradas, no para generación libre.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza no oficial de la conversión traslada al usuario la responsabilidad de validación.
- El conjunto de prueba incluye 78 capturas de herramientas ofimáticas y de TI no publicadas, lo que limita la reproducibilidad externa de las métricas.

## Enlaces

- [Hugging Face: Tomoali/h2o-lightning-4b-ryzen-ai-npu](https://huggingface.co/Tomoali/h2o-lightning-4b-ryzen-ai-npu)
- [Modelo base: h2oai/h2o-lightning-4b](https://huggingface.co/h2oai/h2o-lightning-4b)
- [Repositorio GitHub: h2o-lightning-4b-ryzen-ai-npu](https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu)
- [Documentación: how-it-works.md](https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu/blob/main/docs/how-it-works.md)
- [Documentación en japonés: how-it-works.md](https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu/blob/main/docs/ja/how-it-works.md)
- [Commit del runtime actualizado](https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu/commit/734fb0387b487ddd7ae6fa9c9abe7c8e9a25afbc)
- [Codificador visual: amd/Qwen3.5_4B_rai_1.9.0_npu](https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu)
- [Ryzen AI Software 1.9.0: guía de instalación](https://ryzenai.docs.amd.com/en/latest/inst.html)
