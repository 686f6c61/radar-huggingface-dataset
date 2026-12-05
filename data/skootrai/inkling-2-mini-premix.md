# SkootrAI/Inkling-2-Mini-premix

## Resumen

Inkling-2-Mini-premix es una cuantizacion mixta no oficial del modelo thinkingmachines/Inkling-2-Mini, empaquetada por Skootr en su formato propietario de pesos `.2sw` para el motor de inferencia 2stroke. Se trata de un modelo multimodal (image-text-to-text) con arquitectura Mixture-of-Experts (MoE), ya que la model card distingue explicitamente entre "MoE Experts" y "Dense Layers". El paquete combina expertos en NVFP4 de 4 bits, matrices densas en 8 bits group-128 y una torre de vision en BF16.

El objetivo de esta build es reducir el peso del modelo hasta los 19,11 GB (1.475 tensores) manteniendo la torre de vision y un drafter MTP de 3 capas para decodificacion especulativa, de modo que pueda servirse en GPUs de consumo profesional y en iGPUs unificadas como Strix Halo. Incluye tokenizer y configuracion embebidos dentro del propio archivo `.2sw`, lo que elimina dependencias externas de descarga.

Es relevante porque demuestra una via de despliegue de modelos MoE multimodales en hardware AMD (Radeon AI PRO R9700 y Strix Halo) con throughput medido, algo poco habitual en el ecosistema, aunque queda atado al motor 2stroke y no es compatible con GGUF, Safetensors ni MLX. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision y drafter MTP de 3 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos MoE en NVFP4 (4 bits), capas densas en 8 bits group-128 (min-MSE, 177 matrices), torre de vision en BF16, drafter en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.2sw` (formato propietario del motor 2stroke; no es GGUF, Safetensors ni MLX) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, descrito en la informacion disponible como un transformer MoE con capacidad multimodal (pipeline image-text-to-text). La model card de esta cuantizacion confirma la presencia de expertos MoE, capas densas (177 matrices cuantizadas a 8 bits), una torre de vision en BF16 y un drafter MTP (Multi-Token Prediction) de 3 capas en BF16 para decodificacion especulativa. No se detalla el numero de parametros totales ni activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta build es el esquema de cuantizacion mixta: los expertos MoE se comprimen a NVFP4 (4 bits de punto flotante, formato nativo de las GPU Blackwell de NVIDIA) mientras que las capas densas se mantienen en 8 bits group-128 con minimizacion de error cuadratico medio (min-MSE), preservando mas precision donde la sensibilidad es mayor. El drafter MTP va embebido en el mismo archivo y se activa opcionalmente, sin descarga adicional ni flag `--drafter`.

## Capacidades

- Generacion de texto y razonamiento: la model card menciona "default reasoning enabled", lo que sugiere un modo de razonamiento activado por defecto (posiblemente con etiquetas think, aunque no se detalla).
- Procesamiento de imagen y texto: pipeline image-text-to-text con torre de vision BF16 incluida.
- Generacion de codigo y salida estructurada: la decodificacion especulativa se describe como especialmente beneficiosa para "code and structured generation".
- Decodificacion especulativa con drafter MTP embebido: activable con `--spec` (3 tokens de borrador por defecto) o `--spec-tokens=K` (rango 1 a 8).
- Servido compatible con OpenAI: endpoint `/v1` en `http://127.0.0.1:8080/v1` con `"model": "inkling-2-mini"`.
- Interfaz de chat web integrada en el propio servidor 2stroke.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en GPU AMD profesionales: la build esta medida en una Radeon AI PRO R9700 (32 GB, gfx1201) con 3.319 tok/s de prefill en pp512 y 108,7 tok/s de decodificacion plana, lo que la hace adecuada para servir un modelo vision-lenguaje en estaciones de trabajo AMD sin depender de CUDA.
- Inferencia en iGPU unificada (Strix Halo): con 1.349 tok/s de prefill en pp512 y 44 tok/s de decode, permite ejecutar el modelo en un mini-PC o portatil con memoria unificada, util para prototipado y demos locales.
- Generacion de codigo asistida: la decodificacion especulativa con el drafter MTP eleva el throughput a 145,4 tok/s en R9700 (rango 117,8-145,4) y 54,8 tok/s en Strix Halo, lo que mejora la experiencia en autocompletado y generacion de codigo estructurado.
- Servicio de API compatible con OpenAI: al exponer `/v1`, se puede integrar como backend en aplicaciones existentes que ya consumen la API de OpenAI, cambiando solo la URL base y el nombre del modelo.
- Analisis de documentos con imagen y texto: la torre de vision en BF16 permite procesar capturas, diagramas o formularios junto con instrucciones textuales en un mismo prompt.
- Razonamiento con modo por defecto: el modo de razonamiento activado por defecto es adecuado para tareas que requieren cadenas de pensamiento, como resolucion de problemas matematicos o analisis de casos.
- Verificacion de integridad en pipelines de produccion: el comando `2stroke models verify` y el SHA-256 publicado permiten validar el artefacto antes de desplegarlo en entornos automatizados.

## Benchmarks y rendimiento

Rendimiento medido en el motor 2stroke con `temperature = 0`, cache KV `turbo4` de 4 bits y razonamiento por defecto:

| Hardware | pp512 (tok/s) | pp2048 (tok/s) | Decode plano (tok/s) | Decode especulativo (tok/s) |
|---|---:|---:|---:|---:|
| AMD Radeon AI PRO R9700 (gfx1201, 32 GB) | 3.319 | 4.046 | 108,7 | 145,4 (rango 117,8-145,4) |
| AMD Strix Halo iGPU (gfx1151, unificada) | 1.349 | 1.624 | 44,0 | 54,8 (rango 45,7-54,8) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo `.2sw` ocupa 19,11 GB; se necesita al menos esa cantidad mas overhead de cache KV. Con cache KV `turbo4` de 4 bits el consumo adicional es reducido.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB) con resultados medidos; AMD Strix Halo iGPU (memoria unificada) con resultados medidos.
- GPU NVIDIA: no hay datos medidos en la informacion proporcionada, aunque el formato NVFP4 es nativo de Blackwell; no se confirma compatibilidad.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas de VRAM (el archivo pesa 19,11 GB); en consumer NVIDIA no hay validacion publicada.
- Opciones de despliegue: exclusivamente el motor 2stroke (`2stroke serve`, `2stroke chat`, `2stroke pull`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: ver tabla de benchmarks. El drafter MTP esta desactivado por defecto (0 VRAM extra) y se activa con `--spec`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Inkling-2-Mini-premix (esta build) | no disponible | no disponible | `.2sw` (mixto NVFP4/q8) | Apache 2.0 | 2stroke |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |
| Alternativas GGUF de modelos MoE multimodales | no disponible | no disponible | GGUF | variable | llama.cpp, Ollama |
| Alternativas Safetensors de modelos MoE multimodales | no disponible | no disponible | Safetensors | variable | vLLM, TGI |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos concretos de la misma categoria.

## Limitaciones y advertencias

- Dependencia total del motor 2stroke: el archivo `.2sw` no funciona en GGUF, Safetensors, MLX, vLLM, llama.cpp, Ollama ni TGI. Migrar a otro stack requiere reconvertir desde el modelo base.
- Cuantizacion no oficial: es una build de Skootr, no afiliada ni respaldada por Thinking Machines; la calidad puede diferir del modelo original y no hay benchmarks de calidad publicados.
- NVFP4 en expertos: la cuantizacion a 4 bits de los expertos MoE puede degradar tareas sensibles; no se han publicado evaluaciones comparativas frente al BF16 original.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el modo de razonamiento por defecto no elimina el riesgo.
- Limitaciones de contexto e idioma: no disponible; la model card no especifica ventana de contexto ni lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion a Thinking Machines y a Skootr.
- Hardware validado limitado: solo hay mediciones en AMD (R9700 y Strix Halo); el rendimiento en NVIDIA, aunque el formato NVFP4 sea nativo de Blackwell, no esta documentado.
- Verificacion obligatoria: conviene ejecutar `2stroke models verify` o comparar el SHA-256 (`acf297ae5569a0483352b3cf6c8de21eaac36073892cb73b0bbd7a99d9b4c98b`) antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkootrAI/Inkling-2-Mini-premix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor 2stroke (GitHub): https://github.com/SkootrAI/2stroke
- Skootr: https://skootr.ai
- Script de instalacion: https://skootr.ai/2stroke.sh
