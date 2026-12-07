# WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer

## Resumen

Qwen3.8-27B-MXFP8-CRACK-NInfer es un artefacto de inferencia empaquetado por WaveCut para el motor NInfer, derivado del fine-tune comunitario dealignai/Qwen3.8-27B-MXFP8-CRACK, a su vez basado en el modelo multimodal Qwen3.8-27B. No se trata de un modelo entrenado desde cero, sino de una conversión de formato: el checkpoint original (pesos en MXFP8 y affine int8) se dequantiza a BF16 y se reempaqueta en el perfil groupwise-int propio de NInfer, con el objetivo de ejecutarlo en GPUs de consumo y workstation Blackwell/Ada/Ampere.

El artefacto incluye los componentes de texto, visión y MTP (multi-token prediction) del modelo base, además de una cabeza de propuesta de 131.072 filas para decodificación especulativa con `--lm-head-draft`. El contenedor v3 pesa 18.210.749.936 bytes (unos 18,2 GB) y contiene 1124 objetos (1118 tensores y 6 recursos de frontend) con 1422 bindings. Está verificado en NInfer-all sobre RTX 5090 tanto en modo greedy sin especulación como con MTP de 3 borradores y con visión activada.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de reempaquetado de pesos entre esquemas de cuantización (MXFP8, affine int8 y groupwise-int Q4/Q5/Q6/W8); por otro, permite ejecutar un modelo de 27B con capacidades multimodales en tarjetas de 24 GB mediante caché KV de tipo `rk4v4` o `rk8v4`. La licencia declarada es Apache 2.0, aunque conviene revisar la cadena de modelos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capa MTP para decodificación especulativa; arquitectura oficial Qwen3.8-27B |
| Parámetros totales | 27B (según denominación del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens en los ejemplos del autor (`--max-context 32768`); el modelo base podría soportar más, no confirmado |
| Tipos de cuantización | Perfil groupwise-int de NInfer (Q4/Q5/Q6/W8 groupwise + BF16); origen MXFP8 (FP8-E4M3 con escala UE8M0 por grupo de 32) y affine int8 (MLX) en la capa MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (v3); no safetensors ni GGUF |
| Tamaño del artefacto | 18.210.749.936 bytes (~18,2 GB) |
| SHA-256 | `3d1f5c434946696a004634a12276a0b48bebc92ba637408fdb4b372d255b4659` |
| Pipeline | image-text-to-text |
| Librería | ninfer |
| Modelo base | dealignai/Qwen3.8-27B-MXFP8-CRACK (relación: quantized) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer multimodal de Qwen con torre de visión, capa de predicción multi-token (MTP) y cabeza de lenguaje. El artefacto no entrena nada: parte del checkpoint `dealignai/Qwen3.8-27B-MXFP8-CRACK`, que almacena los pesos en dos esquemas empaquetados de 8 bits. Los 582 tensores de texto y visión usan MXFP8 (cuatro valores FP8-E4M3 empaquetados por palabra U32, con una escala U8 UE8M0 de tipo `2^(b-127)` por cada grupo de 32 elementos). Los 8 tensores de la capa MTP usan affine int8 de MLX (`uint8` con escala F16 y bias por grupo de 128, `w = q*scale + bias`); la fórmula se validó contra los pesos MTP oficiales de Qwen/Qwen3.8-27B con similitud coseno ≈ 1,0.

El proceso de conversión consistió en dequantizar a BF16, renombrar tensores al layout oficial (`language_model.model.* → model.language_model.*`, `vision_tower.* → model.visual.*`, y permutar el patch embedding de visión de `[O,T,H,W,I]` a `[O,I,T,H,W]`) y aplicar el conversor stock de NInfer. La v3 solo reescribe el contenedor e instala la plantilla de chat mantenida de Qwen3.8, sin modificar ningún byte de los pesos. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes: el autor verificó la descripción correcta de un gráfico con `--vision`.
- Decodificación especulativa mediante MTP con 3 borradores y cabeza de propuesta (`--lm-head-draft`).
- Servido con API compatible con OpenAI y Anthropic a través de `ninfer-serve`.
- Capacidades de código y matemáticas: presumibles por herencia del modelo base Qwen, no verificadas en la información disponible.
- Tool calling / function calling: no disponible en la documentación del artefacto.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está poblado).

## Casos de uso

- Descripción y análisis de imágenes en local: desplegar el artefacto con `--vision` en una RTX 5090 para generar descripciones de gráficos, capturas o diagramas sin enviar datos a la nube, aprovechando la torre de visión incluida en el contenedor.
- Servicio compatible con OpenAI en estación de trabajo: usar `ninfer-serve` con `--max-context 32768` para exponer un endpoint `/v1` que clientes existentes (SDKs de OpenAI o Anthropic) puedan consumir sin cambios de código.
- Inferencia de baja latencia con decodificación especulativa: activar `--spec mtp --draft-tokens 3 --lm-head-draft` para reducir el coste por token en cargas interactivas, ya que la capa MTP y la cabeza de propuesta viajan dentro del artefacto.
- Despliegue en GPUs de 24 GB: emplear caché KV `rk4v4` o `rk8v4` en RTX 3090 o RTX 4090 para servir un modelo de 27B multimodal con contexto largo, según indica el autor.
- Prototipado de asistentes documentales: combinar contexto de 32K tokens con entrada de imagen para resumir informes con figuras o extraer información de tablas escaneadas.
- Investigación sobre cuantización: usar el artefacto como referencia reproducible (SHA-256 fijado) para estudiar la pérdida de fidelidad de la doble cuantización frente a un checkpoint BF16 nativo del mismo fine-tune.
- Evaluación de motores alternativos: comparar NInfer frente a vLLM o llama.cpp en tareas multimodales, dado que este contenedor está atado a un runtime concreto y permite medir diferencias de throughput en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una verificación cualitativa: respuestas coherentes en modo greedy sin especulación y con MTP de 3 borradores, y descripción correcta de una imagen de gráfico con visión activada, todo sobre RTX 5090 con NInfer-all en la rama `master`.

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa unos 18,2 GB en disco; en inferencia se suma la caché KV. En tarjetas de 24 GB el autor confirma que cabe usando caché `rk4v4` o `rk8v4` con contexto largo.
- GPUs soportadas por NInfer-all: RTX 3090 (sm_86), RTX 4090 (sm_89), RTX 5090 y RTX PRO 6000 Blackwell (sm_120a).
- El NInfer stock solo compila para RTX 5090; para el resto de tarjetas hace falta la rama `master` de iamwavecut/ninfer-all.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y RTX 5090 con la caché KV adecuada.
- Controlador: rama CUDA 13 (driver 580 o superior) y NVIDIA Container Toolkit para la imagen Docker.
- Opciones de despliegue: imagen Docker `ghcr.io/iamwavecut/ninfer-all`, binario `ninfer` (CLI) o `ninfer-serve` (servidor compatible OpenAI/Anthropic). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: no disponibles; no se publican métricas numéricas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer | 27B | 32.768 (configurado) | `.ninfer` v3 | Apache 2.0 | NInfer / NInfer-all |
| dealignai/Qwen3.8-27B-MXFP8-CRACK (base) | 27B | no disponible | MXFP8 + affine int8 | no disponible | según framework de origen |
| Qwen/Qwen3.8-27B (oficial) | 27B | no disponible | safetensors (BF16) | no disponible | vLLM, TGI, transformers |

La comparación se limita a la cadena de derivación porque la información proporcionada no incluye datos de rendimiento ni especificaciones completas de los modelos oficiales. La diferencia clave del artefacto de WaveCut es el formato propietario y la doble cuantización, que lo hacen ejecutable en GPUs de 24 GB a costa de una fidelidad marginalmente inferior a un artefacto construido desde BF16 nativo.

## Limitaciones y advertencias

- Doble cuantización: el origen ya era de 8 bits (MXFP8 y affine int8) y el artefacto lo recuantiza a groupwise-int; el propio autor advierte de una fidelidad marginalmente inferior frente a un artefacto construido desde un checkpoint BF16 nativo del mismo fine-tune.
- Formato propietario: el `.ninfer` solo lo carga NInfer; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en stacks estándar.
- Dependencia de hardware: el NInfer stock solo compila para RTX 5090; el resto de GPUs requieren la rama `master` de NInfer-all y driver CUDA 13 (580+).
- Sin adaptador DFlash2: el artefacto no lo incluye, por lo que ciertas optimizaciones del ecosistema NInfer no están disponibles.
- Idiomas no declarados: no se puede confirmar el soporte multilingüe ni la calidad por idioma.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse empíricamente antes de usar en producción.
- Cadena de licencias: el artefacto declara Apache 2.0, pero conviene verificar la licencia del fine-tune intermedio y del modelo Qwen3.8-27B original antes de un uso comercial.
- Muestreo: la model card original (truncada en la información disponible) indica que hay que fijar el sampler explícitamente; no se detallan los valores recomendados.
- Proyecto mantenido por un único autor con financiación propia: el soporte y la continuidad del runtime no están garantizados a largo plazo.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer
- Modelo base (fine-tune): https://huggingface.co/dealignai/Qwen3.8-27B-MXFP8-CRACK
- Modelo oficial de referencia: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor NInfer (original): https://github.com/Neroued/ninfer
- NInfer-all (fork mantenido): https://github.com/iamwavecut/ninfer-all
- Instrucciones Docker de NInfer-all: https://github.com/iamwavecut/ninfer-all#docker
- Instrucciones de compilación de NInfer-all: https://github.com/iamwavecut/ninfer-all#building
- Contacto del autor (patrocinio): https://selit.ski/#contact
