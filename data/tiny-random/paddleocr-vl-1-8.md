# tiny-random/paddleocr-vl-1.8

## Resumen

`tiny-random/paddleocr-vl-1.8` es un checkpoint diminuto de inicialización aleatoria construido a partir de la arquitectura de `PaddlePaddle/PaddleOCR-VL-1.8`. No es un modelo funcional de OCR: es un artefacto de test y depuración pensado para validar pipelines de inferencia (serving, tokenización, procesado de imagen) sin necesidad de cargar los 958,59M de parámetros en BF16 del modelo original. El autor es la cuenta `tiny-random`, típica de repositorios generados automáticamente para pruebas de integración.

El modelo conserva la estructura del PaddleOCR-VL original: una torre de visión SigLIP seguida de un proyector con patch-merge y un decodificador de texto con 3D-mRoPE. Sin embargo, todas las dimensiones están drásticamente reducidas (4 capas de decodificador, hidden de 8, MLP de 32; torre de visión con profundidad 4 y anchura 32) para que el checkpoint ocupe 5,68 MB y pueda servirse en entornos con recursos mínimos.

Es relevante únicamente como herramienta de ingeniería: permite verificar que SGLang, vLLM o cualquier runtime compatible con la arquitectura PaddleOCR-VL cargan correctamente pesos, configuraciones remotas, procesadores de imagen y tokenizadores. No debe usarse para ninguna tarea real de extracción de texto, ya que sus pesos son aleatorios y su salida carece de significado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision SigLIP + proyector patch-merge + decodificador de texto con 3D-mRoPE) |
| Parametros totales | 2.833.616 (2,83M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de serving usa `--context-length 2048` |
| Tipos de cuantizacion | BF16 (serializado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, 5,7 MB) |

## Arquitectura y entrenamiento

La arquitectura replica la de PaddleOCR-VL-1.8 en miniatura. El decodificador de texto tiene 4 capas, hidden size de 8, anchura de MLP de 32, 8 cabezas de query y 4 de KV con dimensión de cabeza 32. La torre de visión SigLIP emplea profundidad 4, anchura 32, 4 cabezas y MLP de 64. Se mantienen los parámetros de patch (14), merge (2) y tamaño de imagen (384), así como la tabla de packing de visión de 32.768 × 32 y la cabeza de pooling. Las secciones de 3D-mRoPE son [4, 6, 6] frente a [16, 24, 24] del modelo original. El vocabulario es de 103.424 tokens con embeddings no atados, y se conservan los identificadores de token de imagen (100.295), vídeo (101.307) y vision-start (101.305).

No ha habido entrenamiento: los pesos son de inicialización aleatoria, según declara explícitamente la model card. El repositorio incluye el código de configuración remota, el procesador y el tokenizador del modelo fuente, necesarios porque `--trust-remote-code` resuelve el esquema de configuración en texto plano y el procesador de imagen personalizado desde la propia carpeta. Los nombres de checkpoint siguen el layout de SGLang/vLLM (`model.layers.*`, `visual.vision_model.*`, `mlp_AR.*`, `lm_head.weight`).

## Capacidades

- Carga y ejecución de la arquitectura PaddleOCR-VL completa en runtimes compatibles (SGLang verificado, vLLM por diseño del layout).
- Procesamiento de imagen de entrada con torre SigLIP y proyector patch-merge, incluyendo tabla de packing y pooling.
- Decodificador de texto con 3D-mRoPE y vocabulario completo de 103.424 tokens.
- Soporte de tokens especiales de imagen, vídeo y vision-start.
- Interfaz conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- No dispone de capacidades reales de OCR, razonamiento, código, matemáticas ni tool calling: los pesos son aleatorios y la salida es ruido estadístico.

## Casos de uso

- Test de integración de SGLang: verificar que el servidor arranca con `--enable-multimodal`, `--trust-remote-code` y TP=4 sin cargar el checkpoint completo de 1,92 GB.
- Validación de pipelines CI/CD: comprobar que los cambios en el procesador de imagen o en el tokenizador no rompen la carga del modelo antes de desplegar el checkpoint real.
- Depuración de layout de pesos: confirmar que los nombres `model.layers.*`, `visual.vision_model.*`, `mlp_AR.*` y `lm_head.weight` se mapean correctamente en el runtime.
- Pruebas de contrato de API: ejercitar el endpoint `/v1/chat/completions` con mensajes multimodales (imagen base64 + texto) en entornos de staging.
- Benchmark de arranque y latencia de infraestructura: medir tiempos de carga, asignación de memoria y throughput del servidor con un modelo de 5,68 MB antes de escalar al modelo real.
- Validación de configuraciones de despliegue: probar flags como `--context-length`, `--mem-fraction-static` o `--attention-backend triton` en un entorno de bajo coste.
- Formación y demos de arquitectura: ilustrar la estructura interna de un modelo OCR-VL con dimensiones reducidas para explicar el flujo imagen → proyector → decodificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 (5,68 MB de pesos más overhead de activaciones y KV cache con contexto 2048).
- GPU recomendadas: cualquier GPU con soporte BF16 y suficiente memoria para el runtime; el ejemplo de la model card usa TP=4, aunque por tamaño cabría en una sola GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para pruebas de carga.
- Opciones de despliegue: SGLang (verificado en la model card), vLLM (layout compatible), y cualquier runtime que soporte `trust_remote_code` y la arquitectura PaddleOCR-VL.
- Latencia y throughput: no disponibles; al ser un modelo de prueba, las cifras no son representativas del modelo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| tiny-random/paddleocr-vl-1.8 | 2,83M | no disponible (ejemplo con 2048) | no disponible | Test y depuracion |
| PaddlePaddle/PaddleOCR-VL-1.8 | 958,59M (BF16) | no disponible | no disponible | OCR y extraccion de texto real |
| Otros checkpoints `tiny-random/*` | variable (tipicamente <10M) | variable | variable | Test de integracion de arquitecturas |

La comparativa con alternativas de la misma categoría (modelos OCR-VL funcionales) no procede: este checkpoint no compite en rendimiento porque sus pesos son aleatorios. Su única comparación válida es con el modelo base del que deriva, del cual replica estructura pero no comportamiento.

## Limitaciones y advertencias

- Pesos de inicialización aleatoria: no produce salidas significativas en ninguna tarea, incluido OCR.
- No apto para producción ni para uso comercial real; es un artefacto de test.
- Licencia no disponible: no se puede asumir ningún permiso de uso, modificación o redistribución.
- Idiomas no documentados; el vocabulario de 103.424 tokens proviene del modelo base, pero sin entrenamiento no hay competencia lingüística.
- Requiere `--trust-remote-code` para resolver la configuración en texto plano y el procesador de imagen personalizado, lo que implica ejecutar código del repositorio.
- El ejemplo de serving usa TP=4 pese al tamaño mínimo; conviene ajustar `--tp` a 1 en la mayoría de entornos.
- No se han publicado métricas de sesgo, alucinación ni robustez; al no estar entrenado, estas categorías no aplican, pero tampoco deben inferirse del modelo base.
- El repositorio indica que fue generado por "GPT-6.1-Sol", sin más trazabilidad sobre el proceso de creación.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/paddleocr-vl-1.8
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Script de creación: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura: `.meta/model.log` (dentro del repositorio)
- Entorno de generación: `.meta/env.json` (dentro del repositorio)
