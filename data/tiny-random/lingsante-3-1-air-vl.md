# tiny-random/lingsante-3.1-air-vl

## Resumen

LingSante-3.1-air-VL (en su variante tiny-random) es un checkpoint de pruebas derivado de inclusionAI/LingSante-3.1-air-VL, un modelo multimodal de tipo image-text-to-text construido sobre la arquitectura bailing_moe_v3_vl. El autor original es inclusionAI; esta versión concreta la publica el usuario tiny-random con inicialización aleatoria de pesos, pensada exclusivamente para test y depuración de infraestructura de despliegue, no para uso productivo.

El modelo fuente es un transformer híbrido que combina atención KDA-MLA con capas MoE (mezcla de expertos) y un tower de visión. El checkpoint tiny conserva la topología del original pero reduce drásticamente las dimensiones: 12 capas de decoder frente a 42, 16 expertos enrutados frente a 512, hidden width de 8 frente a 2560 y un tower de visión de 4 capas con anchura 32 frente a 27 capas con anchura 1152. El total de parámetros del tiny es de 5.906.664 (5,9 M), con pesos en BF16 de 11,9 MB en un único archivo safetensors.

Su relevancia es práctica: permite validar pipelines de serving con SGLang, comprobar la integración del processor multimodal (que requiere OpenCV y trust-remote-code) y verificar configuraciones de tensor parallelism (TP=4) sin necesidad de reservar GPUs de 141 GB. No debe confundirse con el modelo real de 124,85 B de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (transformer híbrido KDA-MLA + MoE con vision tower) |
| Parametros totales | 5.906.664 (tiny); modelo fuente: 124,85 B en BF16 |
| Parametros activos | no disponible (top-k = 8 de 16 expertos enrutados en el tiny; 8 de 512 en el fuente) |
| Longitud de contexto | 2048 tokens en el ejemplo de serving (contexto del modelo fuente: no disponible) |
| Tipos de cuantizacion | BF16 (único formato publicado); no se distribuyen GGUF ni FP8 block |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 11,9 MB); código custom (trust-remote-code) |
| Capas de decoder | 12 (6 grupos KDA-MLA, dos ciclos); fuente: 42 / 6 |
| Capas densas antes de MoE | 2 |
| Expertos enrutados / top-k | 16 / 8 (fuente: 512 / 8) |
| Hidden / dense / expert width | 8 / 128 / 128 (fuente: 2560 / 6144 / 768) |
| Cabezas de atencion / rango KV LoRA / rango Q LoRA | 8 / 512 / ninguno (fuente: 32 / 512 / ninguno) |
| QK nope+RoPE / anchura de cabeza V | 128+64 / 128 (idéntico al fuente) |
| Vocabulario / embeddings atados | 157184 / False |
| Capa MTP | ausente en el checkpoint |
| Profundidad vision / anchura oculta | 4 / 32 (fuente: 27 / 1152) |
| Precision del checkpoint | BF16 con router bias F32 y parámetros KDA decay en F32 |

## Arquitectura y entrenamiento

El modelo fuente emplea la arquitectura bailing_moe_v3_vl, un diseño híbrido que intercala atención KDA-MLA (atención lineal con compresión de KV mediante LoRA de rango 512) con capas de mezcla de expertos. La configuración del fuente incluye 42 capas de decoder organizadas en 6 grupos KDA-MLA, 2 capas densas iniciales antes del bloque MoE, 512 expertos enrutados con top-k 8 y anchuras de 2560 (hidden), 6144 (dense) y 768 (experto). Incorpora un tower de visión de 27 capas con anchura 1152 para el procesamiento de imágenes.

El checkpoint tiny reproduce esa topología a escala reducida: 12 capas, 16 expertos, hidden width 8 y tower de visión de 4 capas con anchura 32. Conserva detalles estructurales como las dimensiones de cabeza QK (128+64 con RoPE) y V (128), el vocabulario de 157184 tokens sin embeddings atados y la precisión BF16 con router bias y parámetros de decay KDA en F32. La capa MTP (multi-token prediction) está ausente en el checkpoint, igual que en el fuente.

No hay información sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO. El checkpoint tiny no ha sido entrenado: sus pesos son aleatorios, generados mediante el script .meta/create_model.py y documentados en .meta/model.log.

## Capacidades

- El checkpoint tiny no tiene capacidades funcionales reales: sus pesos son aleatorios y su salida es ruido, no texto coherente.
- Sirve para validar el pipeline image-text-to-text completo: carga del processor remoto, tokenización de imágenes y texto, y paso por el tower de visión y el decoder MoE.
- Permite probar el endpoint compatible con OpenAI de SGLang (/v1/chat/completions) con mensajes de texto e imagen en base64.
- Verifica la configuración de tensor parallelism (TP=4) y los backends de atención (triton) sin requerir hardware de gran memoria.
- El modelo fuente (inclusionAI/LingSante-3.1-air-VL) soporta, según su arquitectura, entrada multimodal imagen-texto; las capacidades concretas de razonamiento, código, tool calling o agentes del fuente no están documentadas en la información disponible.
- No se dispone de información sobre capacidades multilingües, modo thinking, audio u otras modalidades.

## Casos de uso

- Validación de pipelines de serving con SGLang: desplegar el tiny con `sglang serve --tp 4 --enable-multimodal --trust-remote-code` para comprobar que la versión de SGLang, el backend triton y el processor remoto funcionan antes de escalar al modelo de 124,85 B.
- Test de integración continua (CI): incluir el checkpoint de 11,9 MB en tests automatizados que verifiquen la carga de safetensors, la inicialización de la arquitectura bailing_moe_v3_vl y la respuesta del endpoint HTTP sin coste de GPU.
- Depuración de la ruta de imagen: enviar una imagen PNG de 1x1 en base64 y verificar que OpenCV (opencv-python-headless) y el processor remoto procesan correctamente la entrada multimodal.
- Pruebas de configuración de tensor parallelism: ejecutar con TP=4 y mem-fraction-static 0.2 para validar el reparto de pesos entre GPUs y detectar problemas de sharding en las capas KDA-MLA y MoE.
- Benchmarking de latencia de infraestructura: medir el overhead del servidor SGLang (arranque, carga de processor, serialización de respuestas) con un modelo de 5,9 M de parámetros que elimina el coste de cómputo como variable.
- Desarrollo de clientes y SDKs: usar el tiny como servidor de pruebas para integrar clientes que consuman la API compatible con OpenAI con soporte de imágenes, sin depender del modelo real.
- Verificación de compatibilidad de versiones: comprobar que actualizaciones de SGLang, transformers o el código custom del modelo no rompen la carga de la arquitectura antes de desplegar el modelo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint tiny, al tener pesos aleatorios, no produce resultados evaluables en MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint tiny en BF16 (11,9 MB de pesos más overhead de activaciones y processor); el ejemplo oficial usa mem-fraction-static 0.2.
- GPUs recomendadas para el tiny: cualquier GPU con suficiente memoria para TP=4 según la configuración de ejemplo; el modelo fuente requiere 4x141 GB (TP=4) o 8x80 GB H100/H800 (TP=8).
- Cabe en GPU consumer: sí, el tiny cabe en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para pruebas básicas, aunque el ejemplo verificado usa TP=4.
- Opciones de despliegue: SGLang (verificado, con `--trust-remote-code`, `--attention-backend triton`, `--enable-multimodal` y `--context-length 2048`); requiere `opencv-python-headless` para la ruta de imagen. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para esta arquitectura.
- Latencia y throughput: no disponibles. Al ser un modelo de 5,9 M de parámetros, la latencia estará dominada por el overhead del servidor y del processor, no por el cómputo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tiny-random/lingsante-3.1-air-vl | 5,9 M | 2048 (ejemplo) | no disponible | Hugging Face | Checkpoint aleatorio para test; arquitectura bailing_moe_v3_vl |
| inclusionAI/LingSante-3.1-air-VL | 124,85 B (BF16) | no disponible | no disponible | Hugging Face | Modelo fuente real; requiere 4x141 GB o 8x80 GB |
| Otros checkpoints tiny-random de HF | variable | variable | variable | Hugging Face | Misma función de test; no comparables en rendimiento |

No se dispone de información sobre benchmarks ni de modelos comparables de la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto ni descripciones coherentes; cualquier salida es ruido y no debe interpretarse como capacidad real.
- No es apto para producción, investigación de calidad ni evaluación de capacidades; su único propósito es test y depuración.
- La licencia no está disponible, lo que impide determinar si el uso comercial está permitido; dado que deriva de inclusionAI/LingSante-3.1-air-VL, habría que consultar la licencia del modelo fuente.
- Requiere `--trust-remote-code` por el processor remoto, lo que implica ejecutar código de terceros; conviene auditar el código antes de desplegar.
- Requiere OpenCV (`opencv-python-headless`) para la ruta de imagen; sin él, el procesamiento multimodal falla.
- El contexto del ejemplo está limitado a 2048 tokens; el contexto real del modelo fuente no está documentado.
- No hay información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas del modelo fuente en la documentación disponible.
- El checkpoint se generó con una herramienta automatizada (GPT-6.1-Sol) y no ha pasado por validación humana de calidad.

## Enlaces

- [Hugging Face: tiny-random/lingsante-3.1-air-vl](https://huggingface.co/tiny-random/lingsante-3.1-air-vl)
- [Modelo base: inclusionAI/LingSante-3.1-air-VL](https://huggingface.co/inclusionAI/LingSante-3.1-air-VL)
- [Script de creación: .meta/create_model.py](https://huggingface.co/tiny-random/lingsante-3.1-air-vl/blob/main/.meta/create_model.py)
- [Estructura del modelo: .meta/model.log](https://huggingface.co/tiny-random/lingsante-3.1-air-vl/blob/main/.meta/model.log)
- [Entorno: .meta/env.json](https://huggingface.co/tiny-random/lingsante-3.1-air-vl/blob/main/.meta/env.json)
