# tiny-random/lumine2

## Resumen

`tiny-random/lumine2` es un checkpoint de juguete generado automáticamente a partir de `LumineResearch/Lumine2`, un modelo multimodal de imagen a texto con arquitectura Qwen3.5 de atención híbrida. No es un modelo funcional para producción: se trata de una versión con pesos inicializados aleatoriamente y dimensiones drásticamente reducidas (4,13 millones de parámetros frente a los 9,65 mil millones del original), diseñada exclusivamente para pruebas de infraestructura, depuración de pipelines de servicio y validación de integraciones con SGLang.

El interés técnico del repositorio radica en que preserva fielmente la estructura del modelo fuente: mantiene el patrón de atención híbrida Gated DeltaNet más atención completa (3 capas lineales por cada capa full), las secciones 3D de mRoPE, la torre de visión, el vocabulario de 248.320 tokens con identificadores especiales de imagen, vídeo e inicio de visión, y el bloque MTP (multi-token prediction). Esto lo convierte en una pieza útil para verificar que un servidor SGLang carga correctamente arquitecturas Qwen3.5 híbridas multimodales sin necesidad de descargar 19,31 GB de pesos reales.

El modelo se sirve con SGLang y se ha verificado con tensor parallelism de 4. Su relevancia es por tanto operativa, no de rendimiento: permite probar configuraciones de despliegue, backends de atención y flujos de peticiones multimodales en minutos y con recursos mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida Qwen3.5 (Gated DeltaNet lineal + atención completa), torre de visión y bloque MTP |
| Parametros totales | 4.127.976 (BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--context-length 2048` |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 8,27 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura del modelo base `LumineResearch/Lumine2` con dimensiones reducidas. La torre de texto consta de 4 capas con anchura oculta de 8, frente a las 32 capas y 4.096 de anchura del original. La atención completa usa 8 cabezas de consulta, 4 cabezas de clave/valor y dimensión de cabeza de 32 (el original tiene 16/4/256). La atención lineal emplea 4 cabezas de clave y 8 de valor con dimensión 32. La MLP densa tiene anchura 32. La cadencia de atención se mantiene en un ciclo completo (una capa lineal antes de una capa de atención completa), y se conserva un bloque MTP, que SGLang omite durante el servicio ordinario.

La torre de visión se reduce a profundidad 4, anchura 32, 4 cabezas y salida de 8 dimensiones, frente a 27/1.152/16/4.096 del modelo fuente. Se mantienen los identificadores especiales de token para imagen (248.056), vídeo (248.057) e inicio de visión (248.053), así como el vocabulario de 248.320 entradas sin embeddings atados. Todos los tensores se serializan en BF16, incluidas las normas de atención lineal y el parámetro A_log.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque los pesos son aleatorios. El repositorio se generó automáticamente mediante un script (`create_model.py`) y un entorno registrado en `.meta/env.json`.

## Capacidades

- Ninguna capacidad funcional real: los pesos son aleatorios y las salidas no tienen significado.
- Carga y servicio de arquitectura Qwen3.5 híbrida multimodal en SGLang con `--enable-multimodal`.
- Validación de peticiones de imagen a texto mediante la API compatible con OpenAI (`/v1/chat/completions`).
- Prueba de tensor parallelism (`--tp 4`) y del backend de atención Triton.
- Verificación de la ruta de procesamiento de tokens especiales de imagen, vídeo e inicio de visión.
- Comprobación de la carga de tensores `mtp.*` y de su omisión en el servicio estándar.
- No soporta tool calling, agentes ni razonamiento de forma verificable.

## Casos de uso

- Pruebas de integración de SGLang en CI: permite arrancar un servidor con arquitectura Qwen3.5 híbrida multimodal en segundos para validar que una nueva versión de SGLang no rompe la carga de este tipo de checkpoints.
- Validación de pipelines multimodales: útil para comprobar que el preprocesado de imágenes, la codificación base64 y el enrutado de peticiones al endpoint de chat funcionan antes de pasar al modelo real.
- Desarrollo de clientes y SDK: sirve para probar el parseo de respuestas, el manejo de errores y los formatos de mensajes con contenido mixto imagen/texto sin coste de GPU.
- Pruebas de configuración de despliegue: permite ensayar parámetros como `--mem-fraction-static`, `--tp` o `--attention-backend` en un entorno de bajo consumo antes de aplicarlos al modelo de 9,65B.
- Depuración de plantillas de chat y tokenizadores: al conservar el vocabulario y los tokens especiales, se puede verificar el comportamiento del tokenizador y de la plantilla de conversación.
- Docencia y demostraciones de arquitectura: útil para explicar visualmente cómo se estructura un modelo híbrido lineal/full con torre de visión y MTP sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (8,27 MB en BF16); el consumo real lo determina el servidor SGLang y el backend de atención.
- GPU recomendadas: cualquier GPU con soporte BF16 y suficiente memoria para el runtime de SGLang; el ejemplo oficial usa TP=4, por lo que requiere 4 GPUs.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos unos pocos GB libres, aunque la configuración de ejemplo con TP=4 está pensada para entornos multi-GPU.
- Opciones de despliegue: SGLang (verificado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo de juguete, las métricas no son representativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| tiny-random/lumine2 | 4,13 M | no disponible | no disponible | Pruebas de infraestructura |
| LumineResearch/Lumine2 (base) | 9,65 B | no disponible | no disponible | Modelo multimodal real |
| Otros checkpoints `tiny-random` de HF | variable | variable | variable | Pruebas de carga y CI |

No se dispone de datos de rendimiento para comparar cualitativamente con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos son aleatorios: las salidas carecen de coherencia y no deben interpretarse como respuestas válidas.
- No apto para producción, investigación empírica ni evaluación de calidad.
- La licencia no está especificada, lo que impide determinar condiciones de uso comercial.
- No se declaran idiomas soportados; el vocabulario heredado no implica competencia lingüística.
- El contexto máximo real no está documentado; el valor 2048 del ejemplo es solo una configuración de servicio.
- Requiere `--trust-remote-code` en SGLang, lo que implica ejecutar código del repositorio.
- El repositorio está generado automáticamente por un modelo (GPT-6.1-Sol) y puede cambiar sin aviso.
- Riesgo de confusión: no debe confundirse con el modelo base `LumineResearch/Lumine2`, cuyas capacidades son completamente distintas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tiny-random/lumine2
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Registro de estructura: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
