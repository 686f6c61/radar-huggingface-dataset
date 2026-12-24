# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo Nemotron-Labs Cascade-3-30B-A3B de NVIDIA, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con etiqueta de arquitectura `nemotron_h`, 30.000 millones de parametros totales y 3.000 millones activos por token. El modelo original esta disenado para tareas de codigo agentico y fue entrenado con Cascade RL y destilacion on-policy multidominio (MOPD) sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16.

Esta variante concreta ha sido generada por Xylolabs para ejecutar el modelo en hardware Apple Silicon mediante la libreria `mlx` y `mlx-lm`. El repositorio ocupa 33,4 GB con pesos safetensors cuantizados a 8 bits y un `group_size=64`. Segun la propia model card, la cuantizacion alcanza un acuerdo Top-1 del 95,23 % y una divergencia KL media de 0,0119 frente a la referencia PyTorch BF16, y supera las pruebas de la suite ans7 (7/7).

La relevancia de esta ficha es practica: permite a desarrolladores en macOS con chips Apple ejecutar un MoE de 30B con activacion de 3B en local, con una perdida de calidad reducida respecto al BF16 y bajo la licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts, etiqueta `nemotron_h`, implementacion `custom_code` |
| Parametros totales | 30B (30B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante), `group_size=64`; en la misma familia existen builds MLX de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | `openmdw-1.1` (OpenMDW License Agreement version 1.1) |
| Formato de pesos | safetensors (formato MLX) |

Datos adicionales del repositorio: tamano de 33,4 GB, libreria `mlx`, pipeline `text-generation`, revision base `69f8b672dd15` de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, y fecha de creacion 2026-12-20.

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 30.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un denso de 30B. La etiqueta de arquitectura es `nemotron_h` y requiere `custom_code`, por lo que es necesario confiar en el codigo remoto del repositorio al cargarlo. Esta variante 8-bit conserva la estructura del modelo base y sustituye los pesos BF16 por una cuantizacion a 8 bits con `group_size=64`, realizada por Xylolabs a partir de la revision `69f8b672dd15`.

El entrenamiento del modelo original se apoya en Cascade RL y en destilacion on-policy multidominio (MOPD), partiendo de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 (el mismo checkpoint base que Nemotron-Cascade 2). NVIDIA escalo los datos y entornos de entrenamiento hasta cerca de 1 millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, codigo de front-end, ciberseguridad y creacion 3D. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset, y tampoco indica si se aplico RLHF o DPO de forma explicita mas alla de las etapas de RL y destilacion citadas.

La cuantizacion 8-bit declara un acuerdo Top-1 del 95,23 % y una KL media de 0,0119 frente a la referencia BF16, evaluada sobre los splits Wiki, Chat y Held-out, y un resultado 7/7 en la suite ans7. En la misma familia, las variantes 3, 4 y 6 bits obtienen 85,76 %, 89,83 % y 93,90 % de Top-1 respectivamente.

## Capacidades

- Generacion de texto y conversacion multi-turno (`text-generation`, `conversational` en las etiquetas).
- Codigo agentico: SWE, uso de terminal, front-end, ciberseguridad y creacion 3D, segun los entornos de entrenamiento del modelo base.
- Razonamiento en tareas de codigo de varios pasos, apoyado en el entrenamiento con Cascade RL.
- Capacidad multilingue en codigo: el benchmark SWE Multilingual obtiene 73,1 en el modelo base.
- Cuantizacion MLX nativa para Apple Silicon, ejecutable con `mlx-lm`.
- Compatibilidad con el ecosistema OpenAI-like de `mlx_lm.generate` para generacion por lotes y scripting.
- No hay informacion disponible sobre soporte explicito de tool calling, function calling, modo thinking, vision o audio en la informacion proporcionada.

## Casos de uso

- Asistencia a programadores en macOS: ejecutar un MoE de 30B (3B activos) en un Mac con Apple Silicon mediante `mlx-lm generate`, fuera de la nube, para autocompletado, refactorizacion y explicacion de codigo. El modelo es adecuado por su tamano activo reducido y porque la cuantizacion 8-bit preserva el 95,23 % del Top-1.
- Resolucion de tareas SWE en un equipo de desarrollo: utilizar el modelo como agente local para arreglar issues con pasos de edicion y validacion, ya que fue entrenado especificamente sobre entornos de ingenieria de software y obtiene 75,7 en SWE Verified.
- Automatizacion de terminal: gestionar scripts de shell y operaciones repetitivas con instrucciones en lenguaje natural, aprovechando el entrenamiento en terminal use y el soporte de conversaciones multi-turno.
- Generacion de codigo front-end: crear componentes, estilos y maquetacion desde descripciones, con la parte de front-end coding del dataset de entrenamiento.
- Revisiones de seguridad de codigo: analizar vulnerabilidades y proponer parches en entornos locales sin enviar el codigo a servicios externos, gracias a la ejecucion en Apple Silicon con cuantizacion 8-bit.
- Prototipado de contenido 3D asistido por codigo: generar scripts de modelado o escenas 3D, caso incluido en los entornos de entrenamiento del modelo base.
- Pruebas de integracion y CI local: invocar `mlx_lm.generate` desde scripts de build para validar prompts y completions de ejemplo, usando el modelo como referencia de calidad en la maquina del desarrollador.

## Benchmarks y rendimiento

Los resultados de la familia del modelo base son los siguientes (guion = puntuacion no disponible en el informe oficial). Se incluyen solo las filas presentes en la informacion disponible.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3 30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | — | — | — | — | no disponible |

La model card menciona ocho benchmarks de codigo agentico y GPQA-Diamond, pero la informacion suministrada se corta en SWE Pro V1, por lo que no se pueden recoger los valores restantes.

Resultados propios de la cuantizacion 8-bit frente a la referencia BF16 (splits Wiki, Chat y Held-out):

| Metrica | Valor |
|---|---|
| Mean KL | 0,0119 |
| Top-1 agreement | 95,23 % |
| Suite ans7 | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 33,4 GB en pesos safetensors a 8 bits; en Apple Silicon conviene reservar esa cifra mas margen para el cache KV y el estado de la aplicacion, es decir, un equipo con al menos 48 GB de memoria unificada es la opcion comoda.
- GPU recomendadas: en el ecosistema MLX el destino son chips Apple M-series (M2/M3 Ultra, M3/M4 Max); el formato safetensors MLX no esta pensado para GPU NVIDIA o AMD.
- ¿Cabe en consumer GPU? En Apple Silicon con memoria unificada de 48 GB o superior, si; en MacBook con 32 GB o menos, probablemente no en 8 bits (la familia ofrece builds de 4 y 6 bits de 17,76 GB y 26,18 GB para ese caso).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`), y por la etiqueta `mlx` no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI. La carga requiere `trust_remote_code` por `custom_code`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | SWE Verified | SWE Multilingual | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (esta cuantizacion MLX 8-bit) | 30B / 3B | no disponible | 75,7 | 73,1 | OpenMDW 1.1 | Hugging Face, formatos MLX 3/4/6/8 bits |
| Qwen3.6 35B-A3B | 35B / 3B | no disponible | 73,4 | 67,2 | no disponible | no disponible |
| Qwen3.8 27B | 27B / no disponible | no disponible | — | — | no disponible | no disponible |
| Muse Glimmer-30B | 30B / no disponible | no disponible | 76,0 | 66,9 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B / 5B | no disponible | 79,2 | 73,7 | no disponible | no disponible |
| Qwen4 35B-A3B | 35B / 3B | no disponible | — | — | no disponible | no disponible |

Frente al modelo original de NVIDIA en BF16, esta variante sacrifica un 4,77 % de Top-1 agreement a cambio de reducir el peso a 33,4 GB y habilitar la ejecucion local en Apple Silicon; las variantes de 4 y 6 bits permiten bajar a 17,76 GB y 26,18 GB con 89,83 % y 93,90 % de Top-1.

## Limitaciones y advertencias

- La cuantizacion 8-bit introduce divergencia respecto al BF16: 4,77 % de desacuerdo Top-1 y KL media de 0,0119. Para tareas criticas conviene validar contra el modelo base.
- Es una cuantizacion no oficial de la comunidad (autor Xylolabs), no de NVIDIA; conviene revisar `custom_code` antes de usarla en produccion.
- Licencia `openmdw-1.1`: es una licencia abierta con condiciones particulares, no es Apache 2.0 ni MIT. Revisar los terminos de uso comercial antes de desplegar.
- No hay informacion disponible sobre sesgos, idiomas soportados, longitud de contexto ni sobre posibles alucinaciones del modelo; no se puede garantizar calidad fuera de los dominios de codigo evaluados.
- Entrenado con foco en codigo agentico, SWE, terminal, front-end, ciberseguridad y 3D; el rendimiento fuera de esos dominios no esta documentado.
- Requiere hardware Apple Silicon y la libreria `mlx-lm`; no es portable a despliegues vLLM, TGI o llama.cpp sin reconvertir a otro formato.
- Las etiquetas del repositorio indican `region:us` y 116 descargas; el soporte de la comunidad es muy limitado.
- El modelo base tiene 30B totales y 3B activos, por lo que el coste de memoria sigue siendo alto para un portatil.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-8bit
- Modelo base en BF16: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base estructural: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Variantes MLX de 3 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-3bit
- Variantes MLX de 4 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-4bit
- Variantes MLX de 6 bits: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-MLX-6bit
- Blog de NVIDIA sobre Nemotron Cascade-3: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
