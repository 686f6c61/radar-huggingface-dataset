# rththr/Qwen4-35B-A3B-UD-IQ3_XXS-AD107-Basalt

## Resumen

Este repositorio no contiene pesos de un modelo, sino un kit de despliegue precompilado para ejecutar Qwen4-35B-A3B (un modelo MoE de 35 mil millones de parámetros con 3 mil millones activos) en una GPU consumer de gama baja. Lo publica el usuario rththr bajo licencia MIT y está pensado específicamente para portátiles Windows 11 con RTX 4050 de 6 GB de VRAM y 16 GB de RAM DDR5. El paquete incluye el binario `Basalt-Ada v0.7.2-ada.7` compilado para `sm_89`, una interfaz web de chat, perfiles de enrutamiento de expertos calibrados y configuraciones listas para contextos de 64K y 16K.

El modelo base es Qwen4-35B-A3B, una arquitectura Mixture of Experts de la familia Qwen4, cuantizado en formato UD-IQ3_XXS (unos 27,95 GiB en disco) y combinado con un drafter especulativo DFlash2 de aproximadamente 790 MB. La innovación principal del kit es el formato `.basalt`, un contenedor propio de 13 secciones que integra pesos, drafter y perfil de enrutamiento en un único archivo verificado tensor a tensor mediante SHA-256.

Su relevancia práctica radica en que demuestra que un modelo MoE de 35B puede servirse a velocidad utilizable (26,7 tok/s en decodificación) en hardware de 6 GB de VRAM, gracias a la combinación de cuantización agresiva, offload de expertos a RAM y decodificación especulativa. Es un caso de ingeniería de despliegue más que un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, base Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | 64.000 tokens (config 64K) o 16.384 tokens (config 16K) |
| Tipos de cuantizacion | UD-IQ3_XXS (GGUF de origen, convertido a `.basalt`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (contenedor propietario, 13 secciones); origen GGUF |
| Tamano del pack | 30.005.876.160 bytes (27,95 GiB) |
| Drafter especulativo | DFlash2 (~790 MB) |
| Runtime | Basalt-Ada v0.7.2-ada.7, Windows x64, `sm_89` |
| KV cache | k8v4, residente 20.480, techo elástico 65.536 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de 3B mientras se mantiene la capacidad representacional de un modelo mucho mayor. La model card de este repositorio no documenta los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base original, no incluida aquí.

La contribución técnica de este repositorio es el pipeline de conversión y despliegue. El conversor `convert.py` transforma los GGUF de `unsloth/Qwen4-35B-A3B-GGUF` en un pack `.basalt` de 12 secciones, elimina el proyector de visión (`--no-vision`), gestiona los tensores del drafter en `blk.40` y embebe DFlash2 como sección 13. La verificación es bit a bit: 1.022 tensores comprobados por SHA-256 con 0 discrepancias. El perfil de enrutamiento de expertos es una matriz calibrada de 40×256 (81.940 bytes) que guía qué expertos residen en VRAM y cuáles en RAM fijada. La decodificación especulativa usa DFlash2 con ventana de 8 tokens, logrando 3,0 tokens por ventana y una tasa de aceptación de 13/19 borradores.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con 3B parámetros activos, lo que reduce el coste por token frente a un denso de 35B.
- Decodificación especulativa integrada mediante DFlash2, con aceleración medida en el propio kit.
- Servidor compatible con API OpenAI y Anthropic en `http://127.0.0.1:8080/v1`, con ID de modelo `Qwen4-35B-A3B-UD-IQ3_XXS`.
- Interfaz web de chat (`/chat`), consola de hardware y expertos (`/`), y monitor de peticiones (`/api-monitor`).
- Cliente de chat de terminal con streaming (`chat_qwen4.py`).
- Soporte de contexto largo de hasta 64K tokens con KV cache elástica.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de visión: el conversor las elimina explícitamente (`--no-vision`), por lo que no están disponibles en este pack.

## Casos de uso

- Despliegue local en portátil de gama media: el kit está calibrado para una RTX 4050 de 6 GB y 16 GB de RAM, permitiendo ejecutar un MoE de 35B en un equipo que de otro modo no podría cargarlo. Se lanzaría con `start-qwen4-64k.ps1` y se accedería por la interfaz web.
- Asistente de código en local sin conexión: al exponer una API compatible con OpenAI en `127.0.0.1:8080/v1`, se puede conectar a extensiones de editor o scripts que esperen ese formato, manteniendo el código en la máquina.
- Procesamiento de documentos largos: los 64K tokens de contexto permiten resumir o consultar contratos, informes o bases de código de tamaño medio en una sola pasada, con la KV cache configurada para 20.480 tokens residentes y techo de 65.536.
- Prototipado de agentes y pipelines: la API local permite integrar el modelo en flujos multi-paso o herramientas de orquestación que hablen el protocolo OpenAI, sin coste de API externa.
- Evaluación de cuantizaciones agresivas: investigadores pueden comparar el comportamiento de IQ3_XXS frente a cuantizaciones mayores usando el mismo runtime y el mismo perfil de enrutamiento, aislando el efecto de la cuantización.
- Demostración de decodificación especulativa: el kit incluye scripts de benchmark y watchdog que permiten medir la tasa de aceptación de DFlash2 y el throughput en hardware concreto, útil para estudiar el impacto de la especulación en MoE con offload.
- Servicio de chat interno en una oficina pequeña: al ejecutarse en un portátil y exponer una interfaz web, puede servir como asistente de consulta para un equipo reducido sin infraestructura de servidor.

## Benchmarks y rendimiento

Los únicos datos medidos que publica el repositorio son de despliegue, no de calidad del modelo:

| Metrica | Valor | Hardware |
|---|---|---|
| Throughput de decodificación (predicho) | 26,7 tok/s | RTX 4050 6 GB Laptop, i5-13420H, 16 GB DDR5-5200 |
| Throughput servido | 24,7 tok/s | mismo equipo |
| Borradores DFlash2 aceptados | 13/19 | mismo equipo |
| Tokens por ventana especulativa | 3,0 | mismo equipo |
| VRAM asignada (64K) | 4,2 GiB (5.509 MiB usados de 6.141 MiB) | mismo equipo |
| RAM fijada para expertos | 2,1 GiB | mismo equipo |
| Tensores verificados | 1.022/1.022, 0 discrepancias | conversión |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: 4,2 GiB asignados en la configuración de 64K con `--vram-reserve-mib 512`, sobre una GPU de 6.141 MiB totales.
- RAM del sistema: 2,1 GiB fijados para expertos con `--resident-budget-gib 1.8`; se recomiendan 16 GB DDR5.
- GPU verificada: NVIDIA RTX 4050 Laptop (6 GB, `sm_89`). El binario está compilado para `sm_89`, por lo que cubre la familia RTX 40 (4050, 4060, 4070, 4080, 4090).
- GPU no verificadas: A100, H100 y otras arquitecturas no están cubiertas por este prebuild `sm_89`; requerirían recompilación.
- Requisitos de software: CUDA 13 Runtime (`cublas64_13.dll`, `cublasLt64_13.dll`), CUDA Toolkit 13.4 o superior, Python 3.12+, Visual C++ 2022 Redistributable x64, Windows 11.
- Despliegue: runtime propietario Basalt-Ada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`. El GGUF de origen sí podría usarse con llama.cpp, pero el kit no lo documenta.
- Latencia y throughput: 26,7 tok/s predichos y 24,7 tok/s servidos en el equipo de referencia, en prueba de humo con temperatura 0 y primer turno en frío.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este kit) | 35B totales, 3B activos | 64K | `.basalt` (origen GGUF IQ3_XXS) | MIT | Calibrado para 6 GB VRAM con offload a RAM |
| Qwen4-35B-A3B (GGUF sin kit) | 35B totales, 3B activos | según runtime | GGUF | MIT | Requiere runtime estándar; sin perfil de enrutamiento ni drafter embebido |
| Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | no disponible | safetensors/GGUF | MIT | Modelo base del drafter; sin cuantización IQ3_XXS |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento real frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo incluye binarios, configuraciones, parches y scripts. Es necesario descargar los GGUF de `unsloth/Qwen4-35B-A3B-GGUF` y el drafter de `RadixArk/Qwen4-35B-A3B-Dflash2` y convertirlos localmente.
- La cuantización IQ3_XXS es muy agresiva (27,95 GiB para un modelo de 35B) y puede degradar la calidad frente a cuantizaciones mayores; no se publican evaluaciones de calidad que lo cuantifiquen.
- El binario está compilado exclusivamente para `sm_89` (RTX 40); no funcionará en GPUs anteriores ni en A100/H100 sin recompilar.
- Dependencia de DLLs de CUDA 13 no incluidas por restricciones de la EULA de NVIDIA; hay que instalarlas aparte.
- El prebuild no compila `--compact-ram-floor` y añade 2 GiB cuando `--ram-reserve-mib > 0`, lo que obliga a usar `--ram-reserve-mib 0`; es una limitación conocida del binario.
- El conversor elimina el proyector de visión, por lo que no hay capacidades multimodales en este pack.
- No se documentan sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en esta model card.
- La licencia MIT del repositorio cubre el kit, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.
- El rendimiento medido (24,7 tok/s servidos) corresponde a un único equipo y una prueba de humo en frío; no es representativo de cargas concurrentes.
- El formato `.basalt` es propietario y no estándar; la portabilidad a otros runtimes no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rththr/Qwen4-35B-A3B-UD-IQ3_XXS-AD107-Basalt
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto base qwen4-ad107-forge: https://github.com/nethangabrielb/qwen4-ad107-forge
- Runtime Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
