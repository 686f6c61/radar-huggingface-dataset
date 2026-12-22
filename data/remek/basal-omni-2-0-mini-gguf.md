# Remek/basal-omni-2.0-mini-GGUF

## Resumen

basal-omni-2.0-mini-GGUF es la distribucion en formato GGUF de basal-omni-2.0-mini, un modelo de toma de decisiones tipadas (typed decisions) construido sobre Gemma 4 E4B y desarrollado por el autor Remek dentro del proyecto basal (rkinas/basal). A diferencia de un modelo generativo conversacional al uso, el modelo produce decisiones estructuradas con puntuaciones calibradas entre opciones, orientado a clasificacion, enrutamiento y eleccion entre alternativas en entornos de produccion y edge.

El repositorio ofrece dos familias de ficheros: ficheros "edge" de lectura bidireccional pensados para el runtime nativo de basal (basal-serve --mode edge, desde basal 3.0.7), que funcionan en CPU, Apple Silicon (Metal), GPU Vulkan y GPU NVIDIA de 6-8 GB; y ports unidireccionales (Q8_0, Q5_K_M) para llama.cpp y Ollama, marcados por el autor como experimentales y no recomendados. Los ficheros GGUF contienen solo texto: los codificadores de imagen y audio no estan incluidos.

Con 7.463.013.674 parametros de pesos completos y un tamano de repo de 44,3 GB, el modelo esta orientado a despliegues con requisitos de memoria reducidos (hasta 6 GB de VRAM en GPU NVIDIA) y a inferencia de baja latencia por decision, con soporte de polaco e ingles y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma 4 E4B (transformer); arquitectura exacta no disponible |
| Parametros totales | 7.463.013.674 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K, F16 (ficheros edge: Q8, Q5, F16; ports: Q8_0, Q5_K_M) |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo deriva de Gemma 4 E4B y se distribuye en GGUF con cuantizaciones mixtas por capa. Los ficheros edge combinan Q8_0 en los pesos generales, Q6_K en la tabla de embeddings por capa, F16 en las proyecciones de atencion (q, k, v, o) y, en la variante Q5, Q5_K en la FFN de las capas 24-41. La variante edge-F16 es exacta en F16.

El rasgo tecnico distintivo es la lectura bidireccional: el runtime nativo de basal (basal-serve --mode edge) lee los ficheros "dos veces, tal como se lee el modelo publicado", con un forward pass por decision. Del GGUF solo proceden los pesos; el formato de prompt, la lectura bidireccional y la calibracion se cargan del repositorio principal (Remek/basal-omni-2.0-mini). Los embeddings de token, la tabla de embeddings por capa y la cabeza de salida permanecen en memoria de host mapeada desde el fichero, de modo que solo las filas necesarias para un prompt llegan a la GPU; esto permite que un fichero mayor que la tarjeta quepa en ella.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo esta etiquetado como decision-model con capacidades de calibracion y typed-decisions.

## Capacidades

- Generacion de decisiones tipadas: produce una eleccion estructurada entre opciones con probabilidades calibradas, no solo texto libre.
- Clasificacion y enrutamiento: adecuado para tareas de seleccion entre alternativas (categorias, rutas, acciones).
- Calibracion de probabilidades: el gate de calidad evalua la estabilidad de las probabilidades frente al modelo fp32.
- Razonamiento de un solo paso por decision: un forward pass por decision en el runtime edge.
- Soporte multilingue limitado a polaco e ingles.
- Modo texto unicamente en los ficheros GGUF: los codificadores de imagen y audio del modelo base no estan incluidos.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp/Ollama mediante ports experimentales.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en produccion: el modelo puede elegir entre rutas o acciones candidatas con puntuaciones calibradas, integrándose en un servidor basal-serve en el puerto 8000 para decidir que handler atiende cada solicitud.
- Clasificacion de tickets o mensajes: seleccion entre categorias predefinidas con probabilidades calibradas, util para triaje automatico en atencion al cliente en polaco o ingles.
- Despliegue en edge con 6 GB de VRAM: la variante edge-Q5 cabe en tarjetas NVIDIA de 6 GB y permite servir decisiones en local sin depender de la nube.
- Servicio en Apple Silicon o GPU Vulkan: la variante edge-Q8 o edge-F16 funciona en Metal (macOS 14+) y Vulkan, adecuada para estaciones de trabajo sin GPU NVIDIA.
- Servidores Intel con AMX: la variante edge-F16 ofrece lectura exacta en CPU con AMX, pensada para entornos de servidor x86_64 sin acelerador grafico.
- Evaluacion de politicas de decision: el modelo puede comparar opciones en prompts largos o con muchas alternativas (el gate incluye 8 prompts largos o con muchas opciones) para validar reglas de negocio antes de desplegarlas.
- Prototipado con llama.cpp u Ollama: los ports Q8_0 y Q5_K_M permiten pruebas rapidas en herramientas estandar, aunque el autor los marca como experimentales y no recomendados para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica un gate de calidad frente al modelo fp32 sobre 2.052 decisiones publicas (44 ejemplos incluidos, 2.000 decisiones de test de LocalLLaMA/typed-decisions y 8 prompts largos o con muchas opciones):

| Fichero | Backends verificados | Respuestas con ventaja >= 0,20 mantenidas | Cambio medio de probabilidades (x modelo bf16) |
|---|---|---|---|
| -edge-Q8 | CUDA (H100, RTX 5080, RTX 3090), Vulkan (H100, Radeon 8060S), Metal (M4 Pro), CPU (Intel AMX, AMD Zen 5 AVX-512, AVX2) | 1.883 de 1.883 | 1,55-1,66 |
| -edge-Q5 | CUDA (H100, RTX 5080, RTX 3090), Vulkan (H100, Radeon 8060S), Metal (M4 Pro) | 1.883 de 1.883 | 1,71-1,90 |
| -edge-F16 | CPU (AVX2: 2.052 de 2.052; Intel AMX: 2.049; AMD Zen 5 AVX-512: 2.051), Metal (2.052), CUDA (2.050), Vulkan | Exacto (misma respuesta top que fp32) | No aplica |

La precision sobre las 2.045 decisiones con respuesta gold no cambia de forma significativa (el intervalo de confianza pareado al 95 % incluye 0). En una H100 limitada a 6 GiB con 16 clientes, los ficheros edge alcanzan 63 decisiones/s frente a 32 del repositorio principal en PyTorch con pesos de 8 bits.

## Requisitos de hardware

- VRAM estimada: edge-Q5 6,9 GB (para tarjetas de 6 GB), edge-Q8 7,8 GB (tarjetas de 8 GB), edge-F16 14,9 GB (GPU de 11 GB o mas). Los embeddings y la cabeza de salida quedan en memoria de host, por lo que el fichero puede superar la VRAM de la tarjeta.
- GPU recomendadas: NVIDIA RTX 3090, RTX 5080, H100 (verificadas en CUDA); Radeon 8060S (Vulkan); Apple Silicon M4 Pro (Metal).
- Cabe en GPU consumer: si, en tarjetas NVIDIA de 6-8 GB con edge-Q5 o edge-Q8, y en Apple Silicon y GPU Vulkan.
- Opciones de despliegue: basal-serve --mode edge (runtime nativo, basal 3.0.7, con basal-edge-cuda en Linux x86_64); llama.cpp y Ollama solo mediante ports experimentales no recomendados; alternativa sin GGUF: basal --mode int8 --table-offload auto en PyTorch.
- Plataformas: Linux x86_64 y aarch64 (glibc 2.28+), macOS 14+ en Apple Silicon, Windows x64.
- Latencia y throughput: 63 decisiones/s en H100 limitada a 6 GiB con 16 clientes (edge) frente a 32 con el modelo en PyTorch int8. En CPU AVX2, un prompt de 256 tokens tarda aproximadamente 2 s; para portatiles se recomienda basal-omni-2.0-nano-GGUF.
- Nota: edge-Q5 no es apto para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-omni-2.0-mini-GGUF | 7.463.013.674 | No disponible | Decisiones tipadas calibradas (Gemma 4 E4B) | Apache 2.0 | Hugging Face (GGUF) |
| basal-omni-2.0-mini | No disponible | No disponible | Modelo base multimodal (texto, imagen, audio) | Apache 2.0 | Hugging Face |
| basal-omni-2.0-nano-GGUF | No disponible | No disponible | Version reducida para portatiles/CPU AVX2 | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para comparar con modelos de proposito general de tamano similar; la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Solo texto: los codificadores de imagen y audio del modelo base no estan incluidos en los ficheros GGUF.
- Los ports para llama.cpp y Ollama (Q8_0, Q5_K_M) son experimentales y el autor no los recomienda.
- Los ficheros edge requieren el runtime nativo basal 3.0.7 o superior; no funcionan como GGUF generico en llama.cpp.
- edge-Q5 no es apto para CPU; en CPU hay que usar edge-Q8 o edge-F16.
- No pasar la carpeta del GGUF como --model a basal-serve: su basal.json describe el port unidireccional; hay que pasar el repositorio principal Remek/basal-omni-2.0-mini.
- Idiomas limitados a polaco e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- La calibracion y el formato de prompt dependen del repositorio principal; usar los pesos GGUF de forma aislada invalida el comportamiento calibrado.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base Gemma 4 E4B si aplican restricciones adicionales no reflejadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-omni-2.0-mini-GGUF
- Modelo base: https://huggingface.co/Remek/basal-omni-2.0-mini
- Variante nano: https://huggingface.co/Remek/basal-omni-2.0-nano-GGUF
- Repositorio GitHub: https://github.com/rkinas/basal
- Guia edge: https://github.com/rkinas/basal/blob/main/docs/EDGE.md
- Web del proyecto: https://basal.si5.pl/
- Dataset de evaluacion: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Release basal 3.0.7: https://github.com/rkinas/basal/releases/download/v3.0.7/basal_edge_cuda-0.1.0-py3-none-manylinux_2_28_x86_64.whl
