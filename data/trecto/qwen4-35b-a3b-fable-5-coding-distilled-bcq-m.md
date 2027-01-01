# Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M es una cuantización nativa en formato BCQ-M (nivel medio) del modelo Qwen4-35B-A3B-Fable-5-Coding-Distilled, un fine-tune destilado para código sobre la arquitectura MoE Qwen4-35B-A3B, publicado por el usuario Trecto. El modelo base es un ajuste con LoRA (rango 32, alpha 32) destilado del profesor Fable en precisión BF16; esta variante se construyó recuantizando directamente desde BF16 y no desde los GGUF del repositorio original, lo que reduce la pérdida acumulada de cuantización.

La relevancia de esta ficha radica en que BCQ-M no es un formato genérico: solo se ejecuta en el runtime PreonStar (`p36`) con backend Vulkan, y está optimizada para la GPU AMD BC-250 de 16 GB. El modelo ocupa 12,43 GiB en RAM de GPU y alcanza 98,6–99,5 tok/s en decodificación sin decodificación especulativa (MTP) y 113,9–117,3 tok/s con MTP activado. Con cuantización KV SealKV K4V2 soporta aproximadamente 160K tokens de contexto seguro en una BC-250.

El pipeline declarado es image-text-to-text (soporta visión mediante un `mmproj` opcional) y cubre ocho idiomas principales más multilingüe. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), arquitectura Qwen4 (`qwen4_moe`) |
| Parametros totales | 20.480.458.752 (según metadatos del Hub; el nombre del modelo indica familia 35B-A3B) |
| Parametros activos | No disponible de forma explícita; el sufijo A3B del nombre sugiere ~3B activos |
| Longitud de contexto | Hasta ~214K tokens en BC-250 (16 GB) con SealKV K2V2; ~160K con K4V2; ~131K con KV Q4/Q4 sin MTP |
| Tipos de cuantizacion | BCQ-M (nativo), BCQ-S (referencia comparativa), Q8_0 para la tabla PLE, q6r y q8r para el proyector de visión |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ-M nativo (no GGUF): `trunk.safetensors`, `head.safetensors`, `mtp.safetensors`, `experts/*`, `ple/*`; visión en `mmproj-Qwen4-35B-A3B-{q6r,q8r}.safetensors` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con arquitectura `qwen4_moe`. Sobre él se aplicó un ajuste LoRA de rango 32 y alpha 32, destilado desde un profesor denominado Fable en BF16. El autor indica que la cuantización BCQ-M se generó a partir de BF16 (y no recuantizando los GGUF del repositorio fuente), lo que evita la doble cuantización. El repositorio original incluye el adaptador `adapter_bf16.safetensors`.

Componentes internos destacables: el `lm_head` es idéntico al de Trecto/Qwen4-35B-A3B-BCQ-M (el LoRA no lo modifica) y está organizado en "bucketed head": 72.700 filas calientes en `q8r` (que cubren el 99,5 % de la masa de eval6 y el 99,5 % de una masa de Wikipedia en 20 idiomas) y 175.620 filas frías en `nf4b`. El modelo incluye además una tabla PLE (probablemente asociada a memoria de contexto extendido) almacenada en host-mmap (`ple/ple_ngram_q8_0.gguf`, 20,27 GiB, opcional) y una cabeza MTP (Multi-Token Prediction) que es la de Qwen, no reentrenada para el LoRA; el repositorio incorpora la actualización MTP de Qwen del 2026-12-07, que reporta un +4 % frente a la cabeza original (media de 111,0 a 115,0 tok/s).

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta ~214K tokens efectivos en BC-250 según el esquema KV utilizado).
- Razonamiento y código: el modelo es un fine-tune de destilación orientada a programación, con dominios de evaluación explícitos para `agentic_code` y `math`.
- Uso de herramientas (tool calling / function calling): el dominio `tools` está en eval6 con KL 0,0164 y top-1 97,90 %.
- Razonamiento agéntico multi-paso: dominio `agentic_code` con KL 0,0288 y top-1 94,12 %.
- Capacidades de visión (opcionales) mediante el proyector `mmproj` BCQ-nativo (q6r de 338 MiB o q8r de 444 MiB), con etiqueta de pipeline `image-text-to-text`.
- Multilingüe en inglés, chino, portugués, español, japonés, coreano, ruso y árabe.
- Decodificación especulativa mediante la cabeza MTP incluida (`--mtp-draft 5 --mtp-margin 1.0`).
- Independencia de red: BCQ-M es un formato nativo optimizado para Vulkan y GPU AMD BC-250.

## Casos de uso

- Generación de código en producción con asistencia agéntica: el modelo puede gestionar ciclos de edición multi-paso sobre repositorios grandes gracias a su ventana de contexto de ~131K–214K tokens y a su desempeño medido en el dominio `agentic_code` (KL 0,0288, top-1 94,12 %).
- Integración en pipelines de CI/CD: el soporte de tool calling y su formatos de pesos permiten servir el modelo con `p36-server` en una BC-250 y consumirlo vía API local en `127.0.0.1:8080` para revisar parches o generar tests.
- Servidor de atención al cliente de bajo coste: con 12,43 GiB de GPU RAM y 98–117 tok/s en una GPU de 16 GB, es viable desplegar conversaciones multi-turno con contexto amplio en hardware consumer.
- Asistente multimodal con imágenes: cargando el proyector `mmproj-Qwen4-35B-A3B-q6r.safetensors` (338 MiB) se habilita entrada `image-text-to-text` para tareas como análisis de capturas o documentación técnica escaneada.
- Evaluación de contexto largo: con SealKV K2V2/K4V2 y la tabla PLE en host-mmap (20,27 GiB), el modelo está pensado para tareas de resumen o Q&A sobre documentos extensos de hasta ~200K tokens en una BC-250.
- Investigación sobre cuantización MoE: el paquete BCQ-M es un caso de estudio replicable sobre cuantización de expertos por capas, con métricas eval6 frente al profesor BF16 (KL medio 0,0381).
- Uso multilingüe en soporte técnico: cubre inglés, chino, portugués, español, japonés, coreano, ruso y árabe, útil para bases de conocimiento con mezcla de idiomas.
- Prototipado con decodificación especulativa: la cabeza MTP incluida (actualización 2026-12-07) permite experimentar con predicción multi-token en un hardware de gama consumer AMD.

## Benchmarks y rendimiento

Evaluación eval6 (tokens de turno de asistente, profesor Fable BF16, top-4096), realizada en el evaluador Torch sin cuantización KV en tiempo de ejecución:

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,362 | 1,358 | 0,0164 | 97,90 % | 99,98 % | 0,0200 |
| agentic_code | 10.013 | 2,221 | 2,221 | 0,0288 | 94,12 % | 99,84 % | 0,0345 |
| math | 14.916 | 1,699 | 1,689 | 0,0400 | 95,82 % | 99,92 % | 0,0442 |
| chat | 17.080 | 2,848 | 2,868 | 0,0488 | 92,04 % | 99,88 % | 0,0631 |
| Todos los tokens de asistente | 47.398 | 2,112 | 2,113 | 0,0381 | 94,33 % | 99,89 % | 0,0462 |

El chequeo con GPTQ reporta 0,0971 KLD y 89,7 % top-1 (BCQ-S: 0,1062 y 88,8 %). No se midió eval6 en el runtime `p36` (en el modelo base dio 0,0539 frente a 0,0531 en Torch) ni el head check multilingüe.

Velocidad en AMD BC-250 con `p36-bench` (128 tokens, PreonStar `b329f43`, PLE Q8_0, 2026-12-17):

| Decodificación | Qwen4-35B-A3B-BCQ-M | Fable BCQ-M |
|---|---:|---:|
| MTP off, 2K | 100,1 tok/s | 98,6–99,5 tok/s |
| MTP on, 2K | 124,4–125,3 tok/s | 113,9–117,3 tok/s |
| MTP on, media 2K/4K/6K/8K | 130,1–130,2 tok/s | 113,6–116,4 tok/s |
| Tokens draft aceptados por verify | 2,81 | 1,97 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,43 GiB residentes en formato BCQ-M completo. La tabla PLE Q8_0 opcional ocupa 20,27 GiB adicionales en host-mmap (no en VRAM).
- GPU recomendadas: AMD BC-250 (16 GB, RDNA2/BC250 «amdgpu» con Vulkan) es el destino principal del formato. Otras GPU AMD Vulkan-capaces no tienen datos publicados.
- Cabe en GPU consumer: sí, en una BC-250 de 16 GB; el formato BCQ-M no está pensado para NVIDIA ni CUDA según la documentación disponible.
- Opciones de despliegue: exclusivamente PreonStar (`p36`), `p36-server` en modo `--vulkan`. No es compatible con vLLM, TGI ni llama.cpp en este formato; los GGUF de la familia son otra distribución del modelo base (banyohavlusu23).
- Requisitos de software: PreonStar con commit `4882b3d` o posterior (bucketed head) y `9c7d94e` o posterior (PLE Q8_0).
- Latencia y throughput: 98,6–99,5 tok/s sin MTP y 113,9–117,3 tok/s con MTP a 2K tokens; media de 113,6–116,4 tok/s en contextos 2K–8K con MTP.
- Visión: añade 338 MiB (q6r, ~2× más rápido de codificar) o 444 MiB (q8r) al total; la caché de imagen se mantiene con `P36_VISION_KEEP_CACHE=1`.
- Contexto según presupuesto: ~160K con SealKV K4V2, ~214K con K2V2, ~131K con KV Q4/Q4 (sin MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M (esta ficha) | 20.480.458.752 (metadatos Hub) | hasta ~214K (BC-250, K2V2) | KL 0,0381 / top-1 94,33 % en eval6; 98–117 tok/s | Apache 2.0 | BCQ-M nativo |
| Trecto/Qwen4-35B-A3B-BCQ-M (base sin destilación Fable) | no disponible | hasta ~214K (BC-250, K2V2) | eval6 no disponible; 100,1–125,3 tok/s MTP off/on | Apache 2.0 | BCQ-M nativo |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- **Lock-in de runtime:** BCQ-M solo se ejecuta en PreonStar (`p36`) con backend Vulkan; no es carga directa en llama.cpp, vLLM, TGI ni en CUDA. Requiere compilación propia y una versión mínima del repositorio.
- **Hardware objetivo específico:** los números publicados son para AMD BC-250 de 16 GB; no hay datos de rendimiento para otras GPU.
- **Riesgo de alucinación:** no se publican tasas de alucinación; el dominio `chat` tiene el KL más alto del eval6 (0,0488), así que el desajuste frente al profesor BF16 es mayor en conversación que en `tools`.
- **Cabeza MTP no reentrenada:** la cabeza MTP es la de Qwen, no se reentrenó para el LoRA, y la aceptación de draft cae de 2,81 a 1,97 tokens por verify; el propio autor advierte que el speedup con MTP depende del texto generado.
- **PLE Q8_0 no probada en contexto largo multilingüe:** el autor indica que no se midió el head check multilingüe ni eval6 en el runtime `p36` de este build.
- **Descargas y comunidad bajas:** 1.015 descargas y 1 like en el momento de fecha de la ficha; poco uso público que permita validar comportamiento en producción.
- **Idiomas:** aunque se listan 20 idiomas en la masa de Wikipedia usada para el bucketed head, solo 8 aparecen en `language` (en, zh, pt, es, ja, ko, ru, ar); el rendimiento fuera de esos idiomas no está verificado.
- **Licencia:** Apache 2.0 permite uso comercial, pero el modelo base heredado de banyohavlusu23 no tiene licencia explícita en la información disponible; conviene revisar los términos del repositorio original antes de producción.
- **Tamaño declarado ambiguo:** el nombre del modelo indica familia «35B-A3B» mientras que los metadatos del Hub reportan 20.480.458.752 parámetros; no hay desglose público de parámetros activos.
- **Visión opcional:** el proyector `mmproj` es compartido entre todos los repos BCQ/BCQ-M de la familia Qwen4, así que los resultados de visión no son específicos de este fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Fable-5-Coding-Distilled-BCQ-M
- Modelo base (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Repositorio del runtime PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Pack de referencia Qwen4-35B-A3B-BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
