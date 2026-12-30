# VixoStudio/WinVLM-Lumen-1.0-GGUF

## Resumen

WinVLM Lumen 1.0 es un modelo de visión-lenguaje (image-text-to-text) desarrollado por VixoStudio como capa de visión de su línea WinVLM, orientada a dispositivos de gama media con 6 GB de RAM. Deriva de `HuggingFaceTB/SmolVLM2-2.2B-Instruct` (familia SmolVLM2/Idefics3, Apache-2.0) mediante un ajuste fino con LoRA/QLoRA en 4 bits (NF4) sobre el decodificador de texto, con la torre de visión y el conector congelados.

El modelo tiene 2.264.872.816 parámetros (unos 0,4B corresponden a la torre de visión). El ajuste se realizó sobre un conjunto sintético muy pequeño (167 ejemplos, 44 imágenes) y se centró en tres objetivos: reescritura exacta de texto visible (OCR), descripción breve de imágenes y autoidentificación como "WinVLM Lumen de VixoStudio". En la línea WinVLM ocupa una posición intermedia entre Glint 1.0 (SmolVLM-500M, para teléfonos de ~2 GB) y Vela 1.0 (Gemma 3 4B, para 8 GB).

Su relevancia actual es limitada pero concreta: es un ejemplo de ajuste de un VLM de 2.3B para despliegue local en GGUF con `llama.cpp`/mtmd, pensado para escenarios de lectura de carteles, tickets, menús y avisos en ruso e inglés. La ventana de contexto es corta (2048 tokens, máximo 4096) y la cuantización publicada es solo Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Transformer (familia SmolVLM2 / Idefics3): torre de visión CLIP + conector `idefics3` + decodificador LLM `llama` |
| Parametros totales | 2.264.872.816 (~2.3B; ~0.4B en la torre de visión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens por defecto, máximo 4096 |
| Tipos de cuantizacion | Q4_K_M (modelo principal), Q8_0 (proyector de visión `mmproj`) |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 (Apache License 2.0) |
| Formato de pesos | GGUF (modelo principal); GGUF `mmproj` para el proyector de visión |
| Modelo base | HuggingFaceTB/SmolVLM2-2.2B-Instruct |
| Formato de prompt | `smolvlm` |
| Tamano del repo | 1.7 GB (~1.59 GiB en pesos: 1.04 GiB + 565.07 MiB) |
| SHA-256 principal | `e8a2d26041e25dd620ae605d7346c08b356e42a2c7e8adf427fa5d08526ea960` |
| SHA-256 mmproj | `ae07ea1facd07dd3230c4483b63e8cda96c6944ad2481f33d531f79e892dd024` |

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolVLM2 (Idefics3): una torre de visión tipo CLIP que alimenta a un conector (`clip.projector_type=idefics3`, 438 tensores) que proyecta las características visuales al espacio del decodificador `llama`. El ajuste publicado afectó únicamente a las proyecciones de atención y MLP del decodificador de texto: 18,09M parámetros de adaptador LoRA con r=16 y alpha=32, dropout 0,05 y learning rate 2e-4 con decaimiento coseno y warmup. La torre de visión, el conector, los embeddings y el `lm_head` permanecieron congelados, por lo que el `mmproj` resultante es exactamente el de la base (tomado de `ggml-org/SmolVLM2-2.2B-Instruct-GGUF`).

El proceso fue QLoRA en 4 bits (NF4) durante 86 pasos de optimización (172 micro-lotes, lote efectivo 2), con una parada por límite de 300 s. La pérdida pasó de 0,744 al inicio a 0,02-0,15 en la mayoría de los pasos, con picos aislados hasta 0,85. Tras el ajuste, el adaptador se fusionó con los pesos bf16 de la base, se convirtió a GGUF F16 con `convert_hf_to_gguf.py` y se cuantizó a Q4_K_M con `llama-quantize`. El conjunto de entrenamiento consta de 167 ejemplos sintéticos sobre 44 imágenes (68 imágenes sintéticas según la model card: carteles, recibos, anuncios, menús, billetes, logotipos de WinVLM Lumen y paisajes). No se aplicó RLHF ni DPO; el cambio de comportamiento (respuestas directas, sin rechazos plantilla) es comportamiento aprendido, no una ablación de pesos.

## Capacidades

- Generación de texto conversacional a partir de imágenes (`image-text-to-text`), en ruso e inglés.
- Lectura y reescritura de texto visible (OCR) sobre carteles, recibos, anuncios, menús y billetes, con calidad que la propia model card describe como "mejorada parcialmente".
- Descripción breve de imágenes y respuesta a preguntas sobre su contenido.
- Autoidentificación como "WinVLM Lumen de VixoStudio" (aprendida durante el ajuste).
- Respuestas directas sin rechazos plantilla en escenarios domésticos y neutros (mejora parcial, no garantizada).
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento extendido ni modo de audio.
- No dispone de soporte documentado para agentes o razonamiento multi-paso.

## Casos de uso

- Lectura de recibos y tickets en el móvil: el modelo puede recibir la foto de un ticket y devolver los nombres y precios de los artículos; la model card cita explícitamente "Хлеб Бородинский" y "Молоко 3,2% 1 л" como salida correcta sobre ejemplos del dominio de entrenamiento.
- Accesibilidad para personas con discapacidad visual: describir brevemente el escenario (carteles, menús) a partir de una foto; las ventanas de 2048 tokens limitan las descripciones extensas.
- Digitalización de carteles y avisos en ruso: transcripción de texto visible para su posterior procesado por un LLM de texto (rol explícito dentro de la línea WinVLM: la salida se pasa a WinLLM).
- Punto de entrada de un asistente local en dispositivos de 6 GB: al ocupar ~1,59 GiB en pesos Q4_K_M + mmproj Q8_0, entra en teléfonos o portátiles con 6 GB de RAM compartida, donde un VLM de mayor tamaño no cabe.
- Traducción asistida de imágenes ruso-inglés: al cubrir ambos idiomas, puede usarse para describir o transcribir contenido en cualquiera de los dos.
- Prototipado de pipelines `mtmd` en `llama.cpp`: sirve como base para probar integración de visión en aplicaciones locales antes de migrar a un modelo mayor de la misma línea (WinVLM Vela 1.0).
- Filtro previo de imágenes en flujos de moderación/gestión de contenidos: descripción rápida y barata de capturas y carteles antes de pasar el texto a un componente de análisis más pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente observaciones cualitativas de `llama-mtmd-cli 1.2.0-dev` en CPU: la identidad se aprendió correctamente, y en OCR sobre un recibo sintético dentro de la distribución de entrenamiento la mejora es parcial (estructura y nombres de productos más correctos).

## Requisitos de hardware

- RAM recomendada: 6 GB (umbral ~4.5 GB), según la model card.
- Tamaño total de los pesos: ~1.59 GiB (1.04 GiB el modelo Q4_K_M + 565 MiB el `mmproj` Q8_0).
- Cabida en GPU de consumo: sí; los ~1,6 GiB de pesos más el estado de contexto (2048-4096 tokens) permiten cargar el modelo en tarjetas de 4 GB o más (tiempo de ejecución de `llama.cpp` con offload parcial o total).
- GPUs de datacenter recomendadas: no son necesarias; el autor validó en CPU con `llama-mtmd-cli`.
- Opciones de despliegue: `llama.cpp` (vía `llama-mtmd-cli` o `llama-server` con el par modelo + `mmproj`), y cualquier runtime compatible con GGUF `mtmd`; no hay pesos en safetensors publicados en este repositorio.
- Latencia y rendimiento: no disponible en la información proporcionada; la validación fue en CPU y el entrenamiento se detuvo por un límite de 300 s, pero no se reportan tokens por segundo.
- Activación en la línea WinVLM: 6 GB de RAM (con 8 GB se elige Vela 1.0; con menos, Glint 1.0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato publicado | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| WinVLM Lumen 1.0 | ~2.3B (~0.4B visión) | 2048 (máx. 4096) | GGUF Q4_K_M + mmproj Q8_0 | ru, en | Apache-2.0 | Ajuste LoRA sobre SmolVLM2-2.2B-Instruct |
| SmolVLM2-2.2B-Instruct (base) | ~2.3B | no disponible en el material | safetensors (base) y GGUF (org. ggml) | múltiples (según modelo original) | Apache-2.0 | Sin autoidentificación ni comportamiento ajustado de OCR directo |
| WinVLM Glint 1.0 (SmolVLM-500M) | ~500M | no disponible | GGUF (según línea) | no disponible | no disponible | Versión ligera para dispositivos de ~2 GB |
| WinVLM Vela 1.0 (Gemma 3 4B abliterated) | ~4B | no disponible | GGUF (según línea) | no disponible | no disponible (derivada de Gemma) | Versión más grande, para 8 GB |

## Limitaciones y advertencias

- El ajuste se realizó con solo 167 ejemplos y 44 imágenes sintéticas; la generalización fuera de ese dominio es muy limitada.
- La model card reconoce que los rechazos plantilla pueden seguir apareciendo: la abolición de rechazos es por ajuste de comportamiento, no una ablación de pesos.
- Riesgo alto de alucinación en OCR y descripción: no se han reportado métricas de fidelidad.
- La ventana de contexto es de 2048 tokens por defecto (máximo 4096); documentos o imágenes con mucho texto no caben.
- Idiomas limitados a ruso e inglés; el comportamiento en castellano no está garantizado.
- Licencia Apache-2.0, que permite uso comercial sin restricciones adicionales conocidas, siempre que se conserve el aviso de licencia.
- Única cuantización publicada: Q4_K_M (modelo) y Q8_0 (`mmproj`); no hay FP16, Q8 ni Q2/Q3 disponibles.
- La model card advierte que la identidad del modelo está sesgada a presentarse como "WinVLM Lumen de VixoStudio", lo que puede ser indeseable en aplicaciones donde esto no deba aparecer.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- [Repositorio Hugging Face de WinVLM-Lumen-1.0-GGUF](https://huggingface.co/VixoStudio/WinVLM-Lumen-1.0-GGUF)
- [Modelo base HuggingFaceTB/SmolVLM2-2.2B-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct)
- [ggml-org/SmolVLM2-2.2B-Instruct-GGUF (origen del mmproj)](https://huggingface.co/ggml-org/SmolVLM2-2.2B-Instruct-GGUF)
