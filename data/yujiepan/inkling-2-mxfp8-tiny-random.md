# yujiepan/inkling-2-mxfp8-tiny-random

## Resumen

`yujiepan/inkling-2-mxfp8-tiny-random` es un modelo de prueba de inicialización aleatoria derivado de `thinkingmachines/Inkling-2-Small-MXFP8`. No es un modelo entrenado ni funcional: su propósito es servir como fixture de depuración para la pila de inferencia SGLang, permitiendo validar la carga de checkpoints, el enrutado de expertos, la atención híbrida y el pipeline multimodal sin necesidad de descargar los 622,80 GB del modelo original.

El repositorio conserva la topología del modelo base a escala reducida: 12 capas de decodificador (frente a 48), 48 expertos enrutados (frente a 384), 8 cabezas de atención Q y 4 de KV, con un ancho oculto de 128. Mantiene intactos varios elementos estructurales críticos para las pruebas: vocabulario de 201.024 tokens sin embeddings atados, ciclo de atención de 5 ventanas deslizantes más 1 global, precisión MXFP8 por experto con bloques [32, 32] y escala UE8M0, y capas MTP (multi-token prediction) con block size 8.

Con 87.651.136 parámetros totales y un tamaño de repo de 0,2 GB, el modelo es relevante exclusivamente para desarrolladores que trabajan en el soporte de Inkling-2 dentro de SGLang, o que necesitan reproducir problemas de carga y serving de arquitecturas MoE multimodales con cuantización FP8 de bloque. No debe confundirse con un modelo utilizable en producción: sus pesos son ruido aleatorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención híbrida SWA/global y capas MTP |
| Parametros totales | 87.651.136 |
| Parametros activos | no disponible (el modelo base enruta 8 expertos por token sobre 384; este tiny mantiene 8 sobre 48) |
| Longitud de contexto | no disponible en la model card (el ejemplo de serving usa `--context-length 2048`) |
| Tipos de cuantizacion | MXFP8 (F8_E4M3 con escala UE8M0, bloques [32, 32]) en capas de expertos; BF16 y F32 en otros tensores |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` 146,2 MB; `mtp.safetensors` 9,0 MB) |

## Arquitectura y entrenamiento

El modelo replica la estructura del Inkling-2-Small-MXFP8 original a escala tiny. Emplea un decodificador de 12 capas con un patrón de atención cíclico de 5 capas de ventana deslizante (SWA) seguidas de 1 capa de atención global, completando dos ciclos. La anchura oculta es de 128 y la anchura de experto también de 128, con 48 expertos enrutados y 8 activos por token. La atención usa 8 cabezas Q, 4 cabezas KV y dimensión de cabeza 128.

La cuantización MXFP8 se aplica a las 12 capas de expertos con forma de bloque [32, 32] y escala en formato UE8M0, igual que en el modelo base (que tiene 48 capas MXFP8). El vocabulario es de 201.024 tokens con embeddings no atados. Incluye un módulo de visión con anchura 32 y 4 capas (frente a 1.024 y 23 en el original), y capas MTP (5 capas, block size 8, rango de Markov 8) con taps de features en las posiciones 5 y 12.

No ha habido entrenamiento: los pesos son inicialización aleatoria. La model card indica explícitamente que el repo se genera con GPT-6.1-Sol y que sirve para testing y debugging. El checkpoint conserva los tensores empaquetados de pesos y escalas, lo que permite validar el código de dequantización y el enrutado de expertos de SGLang.

## Capacidades

- No dispone de capacidades funcionales reales: los pesos son aleatorios y la salida es ruido.
- Sirve como fixture para validar el pipeline `image-text-to-text` de SGLang (entrada de texto e imagen vía `image_url` con data URL).
- Permite probar el parser de razonamiento (`--reasoning-parser inkling`) y el parser de tool calling (`--tool-call-parser inkling2`) a nivel de integración.
- Valida la carga de checkpoints MXFP8 con escalas UE8M0 y bloques [32, 32].
- Valida el enrutado MoE con 48 expertos y 8 activos por token.
- Valida el ciclo de atención híbrida SWA/global y las capas MTP con block size 8.
- Valida el modo multimodal con proyector de visión de 4 capas.
- No soporta generación de texto útil, razonamiento, código ni matemáticas.

## Casos de uso

- Pruebas de integración de SGLang: el modelo permite arrancar `sglang serve` con `--tp 2 --ep 2` y verificar que el grafo de prefill y decode se resuelve correctamente sin descargar 622,80 GB.
- Depuración de cuantización MXFP8: al conservar la forma de bloque [32, 32] y la escala UE8M0, sirve para comprobar que el código de dequantización produce tensores con las dimensiones esperadas.
- Validación de enrutado MoE: con 48 expertos y 8 activos por token se puede instrumentar el router y verificar que la distribución de expertos y el balanceo funcionan antes de escalar al modelo real.
- Pruebas de atención híbrida: los dos ciclos completos de 5 SWA + 1 global permiten verificar máscaras de atención y ventanas deslizantes en un contexto corto (2048 tokens en el ejemplo).
- Test de capas MTP: las 5 capas MTP con block size 8 y taps en posiciones 5 y 12 permiten validar la decodificación especulativa multi-token sin coste de memoria.
- Integración continua: al ocupar 0,2 GB, el repo se puede incluir en pipelines de CI que levanten SGLang y ejecuten peticiones al endpoint compatible con OpenAI en segundos.
- Pruebas de multimodalidad: el proyector de visión de 4 capas y anchura 32 permite verificar el flujo de imágenes base64 sin necesidad de GPUs de gran memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicialización aleatoria, cualquier métrica de calidad sería meaningless.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 87,65 M de parámetros; el repo completo pesa 0,2 GB.
- El ejemplo de serving de la model card usa `--tp 2 --ep 2`, es decir, 2 GPUs con paralelismo de tensor y de expertos, aunque por tamaño cabría en una sola GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son válidas.
- Cabe holgadamente en GPU consumer.
- Despliegue: SGLang es la única opción verificada, con una revisión concreta del PR #51926 (`87d973030a5903c52b656e43bad37de15a4c9132`). Se instala con `SGLANG_BUILD_RUST_EXTS=none`.
- Flags del ejemplo: `--dtype bfloat16 --attention-backend fa4 --enable-multimodal --context-length 2048 --mem-fraction-static 0.2 --watchdog-timeout 1800`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser un modelo tiny, la latencia estará dominada por el arranque del servidor y la compilación de CUDA graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| yujiepan/inkling-2-mxfp8-tiny-random | 87,65 M | no disponible | no disponible | Fixture de test para SGLang |
| thinkingmachines/Inkling-2-Small-MXFP8 | no disponible (repo de 622,80 GB) | no disponible | no disponible | Modelo base real |
| Otros tiny-random de Hugging Face | variable | variable | variable | Fixtures de test |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada. La comparación relevante es con el modelo base del que deriva, que conserva la misma topología a mayor escala.

## Limitaciones y advertencias

- Los pesos son de inicialización aleatoria: el modelo no genera texto coherente ni responde a instrucciones.
- No debe usarse en producción, evaluación de calidad ni investigación de capacidades.
- La licencia no está declarada, lo que impide asumir derechos de uso comercial o redistribución.
- Los idiomas soportados no están declarados.
- La longitud de contexto real del modelo base no se especifica; el ejemplo usa 2048 tokens.
- Requiere una revisión específica de SGLang (PR #51926) y flags concretos; otras versiones pueden fallar al cargar MXFP8 o las capas MTP.
- El ejemplo de serving indica no usar flags de CUDA graph, ya que esa revisión resuelve prefill y decode a grafos completos.
- El repo se generó automáticamente con GPT-6.1-Sol, según la model card.
- El uso de `--tp 2 --ep 2` en el ejemplo puede requerir 2 GPUs aunque el modelo quepa en una; es una decisión de la configuración de prueba, no del tamaño.
- Riesgo de confundir este repo con el modelo base real al buscar por nombre; verificar siempre el ID completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/inkling-2-mxfp8-tiny-random
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Script de creación: `.meta/create_model.py` (dentro del repo)
- Log de estructura: `.meta/model.log` (dentro del repo)
- Entorno: `.meta/env.json` (dentro del repo)
- PR de SGLang referenciado: https://github.com/sgl-project/sglang/pull/51926
- Repositorio SGLang: https://github.com/sgl-project/sglang
