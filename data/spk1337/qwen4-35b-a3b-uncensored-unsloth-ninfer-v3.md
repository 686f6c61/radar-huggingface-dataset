# SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 es una conversión comunitaria del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. El autor, SPK1337, parte de tres modelos base —una versión "abliterated" (Heretic) de synthetic0x, las cuantizaciones GGUF de unsloth y el drafter DFlash2 de RadixArk— y produce un artefacto en formato propietario `.ninfer` optimizado para el runtime NInfer-all RTX 4090, un proyecto C++/CUDA derivado de WaveCut's NInfer-all y centrado en kernels nativos para Ada Lovelace (SM89).

El modelo resuelve un problema muy concreto: ejecutar un LLM MoE de 35B con contexto largo (hasta 200.000 tokens) y visión en una única GPU de consumo de 24 GB (RTX 4090), mediante offloading de expertos a RAM del host, caché KV cuantizada a INT8 y decodificación especulativa nativa (MTP y DFlash2). Se distribuye en dos perfiles de cuantización, UD-IQ3_S (19,73 GB) y UD-IQ4_XS (21,96 GB), ambos con una tabla Engram compartida de 11,52 GB en IQ4_NL.

Es relevante ahora porque demuestra que un MoE grande con capacidades de codificación agéntica, visión y contexto de 200K puede servirse localmente a velocidades superiores a 300 tok/s en hardware de consumo, aunque a costa de un runtime no estándar y de una licencia mixta que exige revisión jurídica antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con MTP nativo y drafter DFlash2 integrado |
| Parámetros totales | 35B (aproximado, según denominación del modelo) |
| Parámetros activos | 3B (aproximado, según denominación A3B) |
| Longitud de contexto | Hasta 204.800 tokens configurados en NInfer (`--max-context 204800`) |
| Tipos de cuantización | UD-IQ3_S, UD-IQ4_XS, IQ4_NL (tabla Engram), Q8_0 (drafter DFlash2), Q5_K/Q4_K en matrices MTP, KV cache INT8 |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-component-licensing` (licencia mixta por componentes) |
| Formato de pesos | `.ninfer` (propietario de NInfer); no es GGUF ni checkpoint de Transformers directamente cargable |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Qwen4 con 35B de parámetros totales y 3B activos, sobre el que se han aplicado varias transformaciones comunitarias. En primer lugar, una "abliteración" (Heretic) que elimina las direcciones de rechazo en el espacio de activaciones, dando lugar a la variante sin censura. En segundo lugar, una cuantización UD (Unsloth Dynamic) a IQ3_S o IQ4_XS según el perfil elegido. En tercer lugar, se integra un drafter DFlash2 en Q8_0 y se conservan las matrices MTP nativas (en Q5_K para IQ4_XS, Q4_K para IQ3_S), lo que habilita decodificación especulativa seleccionable en tiempo de ejecución.

El artefacto final incluye una torre de visión y una tabla Engram externa de 11,52 GB en IQ4_NL que reside en RAM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo base original. La innovación técnica destacable es el empaquetado para NInfer v3: kernels CUDA nativos SM89, offloading de expertos al host con caché configurable (9.500 MiB en el perfil recomendado), caché KV cuantizada a INT8 y decodificación especulativa con MTP o DFlash2 conmutables.

## Capacidades

- Generación de texto y razonamiento general, con modo "thinking" activable (etiquetas think).
- Codificación y codificación agéntica: el modelo está etiquetado explícitamente para `coding`, `agentic-coding` y `qwen-code`.
- Visión: torre de visión integrada con residencia en GPU (`--vision-residency resident`) y fusión de hasta 1.024 tokens de imagen.
- Contexto largo: hasta 200.000 tokens de entrada reales medidos con rendimiento sostenido.
- Decodificación especulativa: soporte nativo de MTP y DFlash2, seleccionable en el arranque del servidor.
- Salida estructurada (`--structured-output`) para generación con esquemas.
- Servidor compatible con OpenAI API, lo que permite integrarlo con clientes de codificación como Qwen Code.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no se detalla explícitamente en la model card; la etiqueta `openai-compatible` sugiere soporte a través del servidor, pero no se confirma.

## Casos de uso

- Codificación agéntica local: el modelo puede integrarse con Qwen Code u otros clientes compatibles con OpenAI API para tareas de refactorización multi-archivo, aprovechando el contexto de 200K y el modo thinking para planificación de varios pasos.
- Asistencia en IDE con privacidad total: al ejecutarse íntegramente en una RTX 4090 local, permite autocompletado y generación de código sin enviar código propietario a servicios externos.
- Análisis de repositorios grandes: con 200.000 tokens de contexto reales y 238 tok/s a esa longitud, es viable cargar módulos completos o documentación extensa y hacer preguntas sobre ellos.
- Procesamiento de documentos con visión: la torre de visión permite extraer información de capturas, diagramas o PDFs rasterizados junto con el texto, en un único flujo.
- Investigación sobre alineación y censura: la variante abliterated permite estudiar el comportamiento del modelo sin rechazos, útil para auditorías de sesgo y robustez.
- Generación de contenido sin restricciones en entornos controlados: para prototipado creativo o simulación de personajes donde los filtros estándar resultan limitantes.
- Servicio de inferencia local para equipos pequeños: el servidor OpenAI-compatible con dashboard de telemetría permite desplegar un endpoint interno en una sola máquina con Windows o Linux.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad del runtime, no de calidad. Se midieron en una única RTX 4090 de 24 GB con Ryzen 9 9950X3D, 64 GB de RAM, Windows, NInfer upstream e98053a con CUDA 13.4, KV INT8, caché de expertos de 9.500 MiB, expertos en host, Engram en RAM, visión residente y decodificación greedy.

| Métrica | Valor medido |
|---|---|
| Decodificación pico | 319,2 tok/s |
| Decodificación con 200.000 tokens de entrada reales | 238,4 tok/s |
| Prompt corto de codificación con thinking activado | 314,2 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB es el mínimo práctico para el perfil UD-IQ3_S con contexto largo; el perfil IQ4_XS requiere más margen y depende del offloading de expertos al host.
- GPU recomendadas: NVIDIA RTX 4090 (SM89, Ada Lovelace) es el objetivo declarado y el único perfil con kernels nativos verificados. No se confirma soporte para A100, H100 u otras arquitecturas.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB, con expertos descargados a RAM del host (64 GB recomendados) y tabla Engram residente en RAM.
- RAM del sistema: 64 GB en la configuración medida; la tabla Engram sola ocupa 11,52 GB.
- Opciones de despliegue: exclusivamente el runtime NInfer-all RTX 4090 (binarios Windows/Linux, instalación vía npm `ninfer-rtx4090` o pip `ninfer-rtx4090`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` no es GGUF ni safetensors.
- Latencia y throughput: 319,2 tok/s pico, 238,4 tok/s a 200K de contexto, 314,2 tok/s en prompt corto con thinking, según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3 | 35B totales / 3B activos | 204.800 | `.ninfer` / NInfer-all RTX 4090 | Mixta (`other`) | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base, vía unsloth GGUF) | 35B totales / 3B activos | No disponible | GGUF / llama.cpp, Ollama, etc. | Según Qwen4 original | Amplia |
| Qwen4-35B-A3B-Heretic (synthetic0x) | 35B totales / 3B activos | No disponible | BF16 (Transformers) | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |

La comparativa de rendimiento de calidad no está disponible. La diferencia clave frente a las alternativas es el empaquetado propietario y el runtime especializado, que sacrifica portabilidad por velocidad en SM89.

## Limitaciones y advertencias

- La licencia `mixed-component-licensing` combina componentes con términos posiblemente distintos; es imprescindible revisar cada modelo base antes de cualquier uso comercial.
- El modelo está abliterated: se han eliminado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin filtro.
- Riesgo de alucinación no cuantificado; no hay benchmarks de calidad publicados que permitan estimarlo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe uniforme.
- El formato `.ninfer` solo se carga con NInfer-all RTX 4090; no hay interoperabilidad con el ecosistema estándar (Transformers, vLLM, llama.cpp).
- Los kernels están optimizados para SM89 (Ada Lovelace); el rendimiento en otras GPU no está verificado y podría degradarse severamente o no funcionar.
- Las cifras de throughput son mediciones del autor en una única configuración y una sola ejecución por celda; no constituyen una garantía de productividad agéntica ni de calidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que implica ausencia de validación independiente.
- El contexto de 200K requiere offloading de expertos y gestión cuidadosa de RAM; configuraciones con menos de 64 GB de RAM del sistema pueden no ser viables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Repositorio NInfer-all RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Sitio web del proyecto: https://spk-c.github.io/ninfer-all-rtx4090/
- Guía de configuración de Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Release v0.1.12 estable: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.12
- Guía de gestores de paquetes: https://github.com/spk-c/ninfer-all-rtx4090/blob/master/docs/package-managers.md
- Issues del proyecto: https://github.com/spk-c/ninfer-all-rtx4090/issues
- Paquete npm: https://www.npmjs.com/package/ninfer-rtx4090
- Paquete PyPI: https://pypi.org/project/ninfer-rtx4090/
- NInfer-all original de WaveCut: https://github.com/iamwavecut/ninfer-all
- Modelo base Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Cuantizaciones GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
