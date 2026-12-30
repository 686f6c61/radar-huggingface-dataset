# VixoStudio/WinVLM-Glint-1.0-GGUF

## Resumen

WinVLM Glint 1.0 es una publicacion en formato GGUF de la familia WinVLM de VixoStudio, pensada como capa de vision (VLM) para dispositivos de gama baja con unos 2 GB de RAM. No se ha entrenado ningun peso nuevo: el modelo es una cuantizacion de la instruct model HuggingFaceTB/SmolVLM-500M-Instruct (familia SmolVLM/Idefics3, Apache-2.0) junto con su proyector visual `mmproj`, renombrada y distribuida bajo la nomenclatura de la linea WinVLM.

La propuesta practica es un pipeline multimodal en dos etapas: Glint 1.0 observa una imagen (foto, captura de pantalla o documento), genera una descripcion breve o extrae texto OCR, y ese resultado se pasa a la modela de texto principal de la linea (WinLLM). Con unos 0,5 mil millones de parametros, contexto de 2048 tokens ampliable a 4096 y un total de unos 393 MiB en disco, es adecuado para entornos muy restringidos en memoria donde no cabe un VLM de varios miles de millones de parametros.

Su relevancia es de infraestructura y empaquetado mas que de investigacion: el autor demuestra el uso de la integracion `PROJECTOR_TYPE_IDEFICS3` de `libmtmd` en llama.cpp y ofrece artefactos listos para `llama-server` con API compatible con OpenAI. No hay fine-tuning, RLHF ni ajuste censura alguno respecto a la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo SmolVLM/Idefics3 (base GGUF con `general.architecture=llama`; proyector `general.architecture=clip`, `clip.projector_type=idefics3`) |
| Parametros totales | 507.482.304 segun la model card (409.252.800 segun los metadatos del Hub para los pesos completos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens por defecto, maximo 4096 |
| Tipos de cuantizacion | Q4_K_M para el modelo principal; Q8_0 para el proyector visual (`mmproj`) |
| Idiomas soportados | Ruso (ru) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / libmtmd) |
| Tamano del repo | 0,4 GB (principal 303.252.160 bytes; mmproj 108.783.360 bytes; total 412.035.520 bytes) |
| Formato de prompt | `smolvlm` |
| Modelo base | HuggingFaceTB/SmolVLM-500M-Instruct |

## Arquitectura y entrenamiento

La arquitectura corresponde a SmolVLM (familia Idefics3): un codificador de texto de ~0,5B parametros acoplado a un proyector de vision `clip` con `projector_type=idefics3` (198 tensores en el `mmproj`). Las imagenes se procesan mediante el esquema de teselado de Idefics3, con marcadores de fila y columna (`<row_%d_col_%d>`) y `<fake_token_around_image>`, y el prompt se construye con la plantilla `smolvlm`. En llama.cpp la compatibilidad se garantiza a traves de `libmtmd` (v1.2.0) y `PROJECTOR_TYPE_IDEFICS3`.

No hay entrenamiento adicional por parte de VixoStudio. Los dos ficheros provienen de artefactos ya existentes: el GGUF principal de `mradermacher/SmolVLM-500M-Instruct-GGUF` (`SmolVLM-500M-Instruct.Q4_K_M.gguf`) y el proyector de `ggml-org/SmolVLM-500M-Instruct-GGUF` (`mmproj-SmolVLM-500M-Instruct-Q8_0.gguf`). Solo se renombraron de `WinLLM-Glint-1.0-*` a `WinVLM-Glint-1.0-*` sin alterar un solo byte (los SHA-256 de LFS se mantienen: `68486553817fd6fae1b560cf2c42b24dbdef5ee99b2de14a2d9d65ca2d81bea7` para el modelo y `d1eb8b6b23979205fdf63703ed10f788131a3f812c7b1f72e0119d5d81295150` para el `mmproj`). No consta informacion sobre corpus, numero de tokens de entrenamiento ni si la base uso RLHF o DPO; no disponible.

## Capacidades

- Entrada multimodal imagen-texto: descripcion de fotografias, capturas de pantalla y documentos escaneados.
- Extraccion de texto (OCR) basica en imagenes, pensada para alimentar una modela de texto posterior.
- Generacion de texto conversacional en formato instruct (la base es una instruct model).
- Idiomas: ruso e ingles unicamente.
- Compatible con la API HTTP de `llama-server` (endpoint OpenAI-compatible) mediante `--jinja`.
- Ejecucion en CPU y GPU con llama.cpp y soporte de offload por capas (`-ngl auto`).
- No se documenta soporte de tool calling, function calling, modo agente, razonamiento multi-paso, audio ni modo thinking; no disponible.
- No es un modelo uncensored ni abliterated: comportamientos y rechazos coinciden con los de SmolVLM-500M-Instruct.

## Casos de uso

- Pipeline OCR en Android o moviles de gama baja: Glint 1.0 recibe una captura o fotografia de documento y devuelve el texto o una descripcion corta que se envia a WinLLM, todo dentro de un presupuesto de ~2 GB de RAM.
- Asistente de accesibilidad en 2 GB de RAM: describe en voz alta la escena de una foto antes de que el modulo de texto la reformule; la latencia baja del modelo Q4_K_M de 289 MiB permite respuestas interactivas en CPU.
- Preprocesado local en un servidor HTTP de llama.cpp: `llama-server` con `--mmproj` expone un endpoint OpenAI-compatible que se puede integrar en pipelines donde no se quiera enviar imagenes a la nube por politica de datos.
- Clasificacion y etiquetado rapido de imagenes: generar descripciones breves de miles de capturas en un portatil o una Raspberry Pi para preetiquetar conjuntos de datos antes de una revision humana.
- Extraccion de texto de facturas y recibos fotografados en un bot de mensajeria ruso o ingles, seguida de una extraccion estructurada por una modela de texto mayor.
- Prototipado de experimentos multimodales: validar el flujo de teselado Idefics3 y la integracion `mtmd` en llama.cpp con un artefacto de ~393 MiB antes de escalar a un VLM de 2B o 4B (como WinVLM Lumen 1.0 o Vela 1.0 de la misma linea).
- Deteccion de contenido visible en capturas de pantalla (dialogos de error, botones, mensajes) para automatizacion de QA de aplicaciones de escritorio o moviles, donde no es necesario razonamiento visual complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de vision como VQAv2, TextVQA o DocVQA, y la disponibilidad actual del repo (0 descargas, 0 likes) no aporta evaluaciones externas.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2 GB de RAM recomendados por el autor; en inferencia real, el modelo Q4_K_M (289,20 MiB) mas el `mmproj` Q8_0 (103,74 MiB) suman unos 393 MiB en disco, por lo que en CPU y con un contexto de 2048 tokens el consumo suele quedar en torno a 1-1,5 GB incluyendo la cache KV y el runtime.
- GPU recomendadas: no aplica de forma especifica; al ser un modelo de 0,5B, cualquier GPU con 1-2 GB de VRAM libre funciona. Se puede ejecutar con offload completo (`-ngl auto`).
- Cabida en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050/1650, RTX 3050, RTX 4090, incluso iGPU recientes); tambien en CPU pura y en telefonos de gama baja.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` y `llama-server` con `--mmproj`), `libmtmd` v1.2.0; no se documenta el uso en vLLM, Ollama, TGI ni otras herramientas en la informacion disponible. La presencia de `endpoints_compatible` en las etiquetas del Hub indica compatibilidad con API HTTP tipo OpenAI.
- Ejemplo de arranque documentado:
  ```bash
  llama-server -m WinVLM-Glint-1.0-Q4_K_M.gguf \
    --mmproj WinVLM-Glint-1.0-mmproj-Q8_0.gguf \
    --jinja -c 2048 -ngl auto --port 8080
  ```
- Latencia y throughput: no disponibles en la documentacion. Cualitativamente, al tratarse de 0,5B en Q4_K_M con contexto de 2048 tokens, el cuello de botella sera la codificacion visual (tokens por tesela Idefics3) mas que la decodificacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| WinVLM Glint 1.0 (GGUF) | ~0,5B | 2048 (max 4096) | Si (mmproj Q8_0) | Apache-2.0 | Hugging Face, 0,4 GB | Publicacion GGUF de SmolVLM-500M-Instruct sin reentrenamiento |
| HuggingFaceTB/SmolVLM-500M-Instruct | ~0,5B | Hasta 4096 | Si | Apache-2.0 | Hub oficial | Base original en safetensors |
| WinVLM Lumen 1.0 | SmolVLM2-2.2B | No disponible en la informacion proporcionada | Si | No disponible en la informacion proporcionada | Linea WinVLM de VixoStudio | Orientado a dispositivos medios (segun la model card) |
| WinVLM Vela 1.0 | Gemma 3 4B abliterated | No disponible en la informacion proporcionada | Si | No disponible en la informacion proporcionada | Linea WinVLM de VixoStudio | Pensado para telefonos de 8 GB de RAM; modelo uncensored segun el autor |

## Limitaciones y advertencias

- Tamano muy reducido (0,5B parametros): la propia model card advierte que describe correctamente escenas simples pero tiene un rendimiento pobre en tareas complejas; cualquier uso de precision (OCR, deteccion de objetos, lectura de texto pequeno) requiere validacion humana.
- Riesgo de alucinacion: el autor indica explicitamente que el modelo puede equivocarse e inventar hechos y citas.
- Idiomas solo ruso e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- La ventana de contexto efectiva es de 2048 tokens por defecto, lo que limita la longitud de las descripciones y el numero de imagenes o textos intercalados.
- No es una modela uncensored ni abliterated: hereda los filtros y rechazos de SmolVLM-500M-Instruct. Para respuestas sin filtros, el autor remite a Vela 1.0 o Lumen 1.0.
- Licencia Apache-2.0: uso comercial permitido con obligacion de conservar avisos de copyright y texto de licencia; el autor advierte de que para licencias distintas debe consultarse el origen primero.
- Discrepancia de metadatos: los parametros figuran como 409.252.800 en los metadatos del Hub y como 507.482.304 en la model card; conviene verificar antes de dimensionar el despliegue.
- Repositorio recien creado (2026-12-29) con 0 descargas y 0 likes: no hay evidencia comunitaria de calidad, y no se publican benchmarks ni evaluaciones independientes.
- El nombre del modelo cambio de `WinLLM-Glint-1.0` a `WinVLM-Glint-1.0` y el repositorio se renombro; scripts o configuraciones antiguas que apunten al nombre previo pueden fallar.
- Dependencia de la flag `--jinja` si el GGUF no incluye plantilla de chat embebida; sin ella el formato de prompt `smolvlm` puede construirse de forma incorrecta y degradar las respuestas.
- Soporte de tool calling, agentes y razonamiento multi-paso no documentado: no debe asumirse para automatizaciones complejas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VixoStudio/WinVLM-Glint-1.0-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct
- Origen del GGUF principal: https://huggingface.co/mradermacher/SmolVLM-500M-Instruct-GGUF
- Origen del proyector mmproj: https://huggingface.co/ggml-org/SmolVLM-500M-Instruct-GGUF
- Repositorio anterior (renombrado): https://huggingface.co/VixoStudio/WinLLM-Glint-1.0-GGUF
