# tamperproofai/vit-base-patch16-224-safeguarded-seal

## Resumen

`tamperproofai/vit-base-patch16-224-safeguarded-seal` es un paquete de Vision Transformer (ViT-Base, patch 16, resolución 224) publicado por Tamper Proof AI sobre el checkpoint `google/vit-base-patch16-224`. Su particularidad no es el modelo en sí, sino el formato de distribución: los 74 tensores de pesos se empaquetan en un contenedor `SEALPKG1` protegido con cifrado ChaCha8 de reparto dividido y verificación de integridad autenticada (AEAD), de modo que los pesos no se materializan en claro en disco ni en memoria masiva durante la inferencia.

El objetivo declarado es la protección de modelos propietarios frente a extracción y manipulación: cualquier modificación de un solo bit en `model.sealpkg` provoca un aborto de carga (código de error `SEAL-E203`, `exit_code = 3`). La inferencia se ejecuta dentro de `libseal_plugin`, con kernels nativos C++17/Metal/SIMD, y el entorno público 0.4.0 está distribuido únicamente como wheel para macOS Apple Silicon (`cp310-abi3-macosx_15_0_arm64`).

Es relevante ahora como demostración pública (licencia `tamperproof-public-demo`) de un mecanismo de empaquetado y verificación criptográfica de checkpoints, orientado a despliegues locales en Mac con chip de Apple. El paquete ocupa 346 MB (el repo de Hugging Face, 0,2 GB) y mantiene la tarea de clasificación de imágenes del ViT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16, resolución 224), heredada de `google/vit-base-patch16-224` |
| Parametros totales | ViT-Base-16-224 estándar (aproximadamente 86 M); no se indica cifra explícita en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de 224x224 píxeles en 196 tokens de parche + token CLS) |
| Tipos de cuantizacion | no disponible; empaquetado `SEALPKG1` con cifrado ChaCha8 split-share (>= 7,99 b/B de entropía) |
| Idiomas soportados | no disponibles (clasificación de imágenes) |
| Licencia | `tamperproof-public-demo` (campo `license: other` con `license_name: tamperproof-public-demo`) |
| Formato de pesos | `SEALPKG1` (`model.sealpkg`, 74 tensores cifrados), librería `mlx`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un ViT-Base estándar: división de la imagen 224x224 en parches de 16x16 (196 parches), proyección lineal, 12 capas de encoder transformer y cabeza de clasificación sobre el token CLS. Se hereda del checkpoint preentrenado `google/vit-base-patch16-224`; la model card no documenta reentrenamiento ni ajuste fino adicional, sino únicamente el proceso de sellado del paquete.

Los 74 tensores de pesos se almacenan como recurso cifrado con ChaCha8 en formato de reparto dividido, con una entropía declarada de al menos 7,99 bits por byte. La evaluación de esos pesos se realiza sin descifrado completo a disco ni a RAM en bloque: las operaciones se ejecutan en kernels nativos C++17 con aceleración Metal/SIMD dentro de `libseal_plugin`. La integridad se verifica de forma fail-closed mediante AEAD: una alteración de 1 bit en `model.sealpkg` detiene la carga antes de la ejecución. Para empaquetar checkpoints propios con este formato se requiere el Tamper Proof Publisher SDK, no público. No hay datos sobre dataset de entrenamiento, tokens ni métodos de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Clasificación de imágenes (pipeline `image-classification`) sobre entradas de 224x224 píxeles, con las clases del checkpoint base `google/vit-base-patch16-224` (etiquetas no detalladas en la model card).
- Extracción de características visuales mediante el token CLS y las representaciones de los 196 parches.
- Verificación criptográfica de integridad del artefacto mediante CLI (`seal verify vit-safeguarded`) y API Python (`seal.verify` / `seal.load`).
- Ejecución de pesos cifrados en memoria con kernels nativos C++17/Metal/SIMD (`libseal_plugin`), sin escribir pesos en claro.
- No dispone de tool calling, function calling, agentes, modo de razonamiento, generación de texto ni capacidades de audio, ya que es un clasificador de visión.

## Casos de uso

- Distribución de checkpoints propietarios: un equipo interno puede publicar o transferir pesos en formato `.sealpkg` verificable, de modo que el receptor compruebe su autenticidad antes de ejecutar el modelo y detecte cualquier manipulación de un solo bit.
- Clasificación de imágenes en local en Mac Apple Silicon: el wheel 0.4.0 está compilado para `macosx_15_0_arm64` y usa Metal/SIMD, lo que permite inferencia de ViT-Base sin GPU dedicada en equipos con chip de Apple.
- Filtrado y moderación de contenido visual en pipelines locales, aprovechando que la inferencia no escribe pesos en claro en disco y reduce la superficie de fuga del artefacto.
- Preprocesado visual para sistemas de recuperación de imágenes: usar las representaciones de parches y el token CLS de ViT-Base como encoder para búsqueda por similitud dentro de un entorno verificado.
- Auditoría de cadena de suministro de modelos: el artefacto publica un SHA-256 (`1048392c8a4f94fa065e2a411139a5be266981dc6463b3015fe251b86cc4b883`), que permite registrar y comparar la procedencia del modelo en inventarios internos.
- Demostración técnica de cifrado y verificación de modelos: ejemplo reproducible de empaquetado `SEALPKG1`, verificación fail-closed y carga segura en memoria para formación de equipos de seguridad.
- Evaluación comparativa de clasificadores de visión: al partir del checkpoint base de Google, puede servir como referencia con integridad verificable frente a versiones sin sellar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 346 MB de paquete (`model.sealpkg`) y 0,2 GB de tamaño de repositorio en Hugging Face.
- Memoria: los pesos cifrados permanecen en memoria como reparto dividido; no se indica cifra exacta de RAM o VRAM en la información proporcionada.
- Plataforma soportada: el wheel público 0.4.0 está publicado para macOS Apple Silicon (`tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl`), con kernels Metal/SIMD.
- GPU: no se documentan GPU NVIDIA soportadas (A100, H100, RTX 4090) ni ejecución CUDA en la información disponible.
- Opciones de despliegue: runtime `seal` 0.4.0 (`seal verify`, `seal.load`) sobre `libseal_plugin`; no hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI, y no existe formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato de pesos | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tamperproofai/vit-base-patch16-224-safeguarded-seal` | ViT-Base-16-224 (aprox. 86 M) | `SEALPKG1` cifrado (74 tensores) | Imagen 224x224 (196 parches + CLS) | `tamperproof-public-demo` | Hugging Face, runtime `seal` 0.4.0 (macOS ARM64) |
| `google/vit-base-patch16-224` | ViT-Base-16-224 (aprox. 86 M) | safetensors / PyTorch | Imagen 224x224 | Apache 2.0 | Hugging Face, transformers, timm |
| `timm/vit_base_patch16_224` (referencia de implementación) | ViT-Base-16-224 | safetensors / PyTorch | Imagen 224x224 | Apache 2.0 (según repositorio) | Hugging Face, timm |

La diferencia principal frente a los checkpoints base es el formato cifrado y la verificación de integridad; la arquitectura y las capacidades de imagen son las del modelo de Google. No hay datos de rendimiento comparado en la información disponible.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes, no un modelo de lenguaje: no genera texto, no soporta razonamiento textual, tool calling ni agentes.
- Solo está documentado el uso en macOS Apple Silicon con Python 3.10+ (`cp310-abi3-macosx_15_0_arm64`); no se conocen builds para Linux, Windows, CUDA o ROCm.
- El acceso al runtime depende de un wheel descargado desde `tamperproof.io`, no de PyPI, lo que introduce una dependencia de esa fuente para la verificación e inferencia.
- El cifrado de pesos es un mecanismo de distribución y verificación: no se documenta el modelo de amenaza ni la solidez frente a ataques en tiempo de ejecución (por ejemplo, extracción de pesos en memoria durante inferencia).
- Requiere instalar `libseal_plugin`; el empaquetado de checkpoints propios necesita el Publisher SDK, cuyo acceso no es público y pasa por contacto comercial con Tamper Proof AI.
- La licencia `tamperproof-public-demo` (categoría `other`) no especifica términos de uso comercial en la información disponible; conviene revisarlos antes de producción.
- No hay datos de sesgos del checkpoint base, idiomas, robustez a distribuciones fuera de dominio ni evaluación cuantitativa de exactitud para esta variante sellada.
- Riesgo de alucinación no aplicable en el sentido de LLM, pero sí existe el riesgo habitual de clasificaciones erróneas del ViT base, que no se ha reevaluado en esta publicación.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamperproofai/vit-base-patch16-224-safeguarded-seal
- Checkpoint base: https://huggingface.co/google/vit-base-patch16-224
- Sitio del autor: https://tamperproof.io
- Contacto del SDK de publicación: https://tamperproof.io/contact/
- Wheel del runtime 0.4.0 (macOS Apple Silicon): https://tamperproof.io/downloads/tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl
