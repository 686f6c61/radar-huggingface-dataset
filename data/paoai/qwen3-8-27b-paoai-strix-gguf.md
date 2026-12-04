# PaoAI/Qwen3.8-27B-PaoAI-STRIX-GGUF

## Resumen

Qwen3.8-27B-PaoAI-STRIX-GGUF es una cuantización de 4 bits del modelo denso Qwen3.8-27B, publicada por PaoAI, un autor de cuantizaciones comunitarias sin vinculación con el equipo de Qwen. El objetivo del artefacto no es ofrecer un modelo nuevo, sino un empaquetado GGUF optimizado específicamente para equipos AMD Strix Halo (Ryzen AI Max+ 395, arquitectura `gfx1151`), con un único fichero de 24,64 GB que cabe en configuraciones de memoria unificada de 32 GB o más y que se ejecuta mediante un motor en contenedor (`paoai-engine:1.1.0`) con decodificación especulativa y aceleración de prompt integradas.

El modelo base es un transformer denso de 27B (44.433.459.200 parámetros reales según safetensors, cifra que no coincide con la denominación comercial), orientado a generación de texto, razonamiento y código. La cuantización emplea imatrix y preserva un KLD medio de 0,0825 frente al F16 original, con un incremento de perplejidad de solo el 0,60 % en wikitext-2, lo que la sitúa entre las cuantizaciones de 4 bits más fieles publicadas para esta familia.

La relevancia actual del artefacto es de nicho pero clara: es una de las pocas distribuciones que documenta de forma explícita el rendimiento y la fidelidad en hardware Strix Halo, incluyendo curvas de decaimiento de contexto de 4K a 128K y verificaciones de aguja en 64K y 128K. La licencia Apache 2.0 y el soporte de tool calling del modelo base lo hacen apto para uso comercial, aunque el autor solo declara inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B) |
| Parametros totales | 44.433.459.200 (según safetensors); denominación comercial 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 128K verificado en pruebas (configuración del motor con `PAOAI_CTX=139264`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF 4 bits con imatrix (build Q4 Strix Halo); otras variantes no disponibles |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero único de 24,64 GB (22,95 GiB) |
| Tamaño del repositorio | 24,6 GB |
| Motor recomendado | `ghcr.io/guevae2/paoai-engine:1.1.0` (contenedor Podman) |
| Hardware objetivo | AMD Strix Halo, Ryzen AI Max+ 395, `gfx1151` |
| Fidelidad vs F16 | KLD medio 0,0825 (±0,0018); perplejidad +0,60 %; coincidencia top-1 89,0 % |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una cuantización del checkpoint Qwen3.8-27B, un transformer denso de la familia Qwen3. La model card no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si el modelo base pasó por RLHF o DPO; esos datos corresponden a la documentación del modelo original y no se reproducen aquí. Lo que sí se documenta es el proceso de cuantización: post-entrenamiento a 4 bits con matrices de importancia (imatrix) y evaluación de fidelidad mediante divergencia KL sobre 32 fragmentos frente al F16, con perplejidad medida en wikitext-2.

La innovación técnica destacable está en el runtime, no en los pesos. El motor PaoAI 1.1.0 incorpora decodificación especulativa sin pérdida (verificada con una deriva máxima de 0,000000 en las probabilidades de muestreo sobre 1.461 tokens), aceleración de prompt mediante NPU y GPU simultáneas, y un modo de compatibilidad con el modelo anterior Flash-Next 1.0 que reutiliza la misma cabeza de borrador sin cambiar argumentos de ejecución. El sistema requiere tres parámetros de kernel (`iommu=pt`, `amdgpu.gttsize=126976`, `ttm.pages_limit=32505856`) y límites de memlock sin restricción para desbloquear la NPU; si no se aplican, el motor cae a modo solo GPU de forma limpia.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo Thinking activable y desactivable.
- Razonamiento multi-paso y resolución de problemas estructurados, heredado del modelo base Qwen3.
- Generación y edición de código: la model card reporta aceleración automática en tareas de coding y ediciones/reescrituras estructuradas.
- Tool calling y function calling, según las capacidades del modelo base Qwen3 (no verificadas de forma independiente en esta cuantización).
- Procesamiento de contextos largos: aguja verificada correctamente en 64K (63.841 tokens de prompt) y 128K (128.019 tokens), con temperatura 0.
- Decodificación especulativa integrada en el motor, con preservación exacta de las probabilidades de muestreo.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para integración en servicios HTTP.
- Capacidades multilingües limitadas: solo inglés declarado explícitamente.
- No se declaran capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente de código en local para desarrolladores con equipo Strix Halo: el modelo mantiene 28,1 t/s en generación de código a 64K de contexto, suficiente para autocompletado y revisión de parches sin salir del portátil o mini-PC.
- Análisis de repositorios completos: con 128K de contexto verificado y 524 t/s de lectura de prompt a esa profundidad, se puede cargar un árbol de código mediano y hacer preguntas transversales sobre arquitectura o dependencias.
- Edición y reescritura de documentos estructurados: la curva de rendimiento muestra 51,8 t/s en tareas de edición a 64K, lo que permite iterar sobre ficheros de configuración, contratos o documentación técnica en ciclos rápidos.
- Atención al cliente automatizada en inglés: conversaciones multi-turno con contexto largo, desplegadas mediante el motor en contenedor y expuestas como endpoint compatible.
- Asistente de razonamiento con modo Thinking: para tareas que requieren cadena de pensamiento (análisis de requisitos, depuración de lógica), el modo Thinking-ON rinde 27,4 t/s con parada limpia.
- Prototipado de agentes con tool calling: integración en pipelines que requieran llamadas a funciones, aprovechando la compatibilidad con endpoints y la licencia Apache 2.0 para uso comercial.
- Inferencia privada y sin conexión: al ejecutarse en un único equipo con memoria unificada, es adecuado para entornos con requisitos de soberanía de datos o sin acceso a la nube.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un equipo Strix Halo de 128 GB, `iommu=pt`, `temp=1.0`, Thinking desactivado, motor 1.1.0:

| Profundidad de contexto | Lectura pp (t/s) | Escritura prosa (t/s) | Escritura código (t/s) | Escritura ediciones (t/s) |
|---|---:|---:|---:|---:|
| 4K | 1.003 | 23,1 | 36,2 | 69,0 |
| 8K | 993 | 23,3 | 38,4 | 53,5 |
| 32K | 854 | 21,3 | 29,2 | 57,6 |
| 64K | 683 | 17,3 | 28,1 | 51,8 |
| 128K | 524 | 16,5 | 23,5 | 39,5 |

| Métrica de fidelidad | F16 original | Cuantización Q4 PaoAI |
|---|---:|---:|
| KLD medio (32 fragmentos) | 0 | 0,0825 (±0,0018) |
| Perplejidad wikitext-2 | 6,407 | 6,445 (+0,60 %) |
| Coincidencia top-1 | 100 % | 89,0 % |
| Deriva del muestreador especulativo | — | 0,000000 (1.461 tokens) |
| Tamaño en disco | 52,1 GiB | 22,95 GiB |

Pruebas adicionales: aguja exacta en 64K superada (685,5 t/s lectura, 28,2 t/s escritura) y en 128K superada (512,0 t/s lectura, 32,6 t/s escritura). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 24,64 GB para los pesos; se recomienda 32 GB mínimo y 64 GB o 128 GB para contextos de 32K a 256K.
- GPU: exclusivamente AMD Strix Halo (Ryzen AI Max+ 395, `gfx1151`). No hay soporte documentado para A100, H100 ni RTX 4090 con este motor.
- Cabe en configuración consumer de 32 GB de memoria unificada a contextos cotidianos; en 64 GB o 128 GB convive con el escritorio Linux.
- Sistema operativo: Linux, probado en Fedora 44 y Ubuntu 24.04+; no hay build para Windows.
- Despliegue: contenedor `ghcr.io/guevae2/paoai-engine:1.1.0` vía Podman; los pesos son GGUF y por tanto compatibles con llama.cpp, aunque las métricas publicadas corresponden al motor PaoAI.
- Espacio en disco: unos 27 GB (24,64 GB de modelo más ~1,5 GB de imagen de contenedor).
- Ajustes de kernel necesarios: `iommu=pt`, `amdgpu.gttsize=126976`, `ttm.pages_limit=32505856` y memlock sin límite para habilitar la NPU.
- Throughput: 16,5-23,3 t/s en prosa y 23,5-69,0 t/s en código/ediciones según profundidad de contexto; lectura de prompt de 524 a 1.003 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3.8-27B PaoAI STRIX (este) | 44,4B reales (27B comercial) | 128K verificado | GGUF Q4 imatrix | Apache 2.0 | AMD Strix Halo |
| Qwen3.8-27B F16 (base) | 44,4B reales | No disponible | Safetensors | Apache 2.0 | GPU con 52,1 GiB |
| Flash-Next 1.0 (PaoAI, anterior) | No disponible | No disponible | GGUF | No disponible | AMD Strix Halo |

La comparación con otras cuantizaciones comunitarias de Qwen3.8-27B (por ejemplo, builds GGUF genéricos para llama.cpp) no está disponible en la información proporcionada, ya que no se aportan métricas de fidelidad ni de rendimiento de esas alternativas.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está verificado y probablemente sea inferior.
- La cuantización introduce una deriva medible: 11 % de los siguientes tokens greedy no coinciden con el F16 y la perplejidad sube un 0,60 %; en tareas de alta precisión (código crítico, matemáticas formales) conviene validar las salidas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de factualidad en esta cuantización.
- El motor recomendado está atado a hardware AMD Strix Halo y a Linux; no hay soporte para Windows ni para GPU NVIDIA en la documentación.
- Requiere modificaciones de kernel y límites de memlock; sin ellas se pierde la aceleración por NPU y el rendimiento cae respecto a las cifras publicadas.
- El autor es un cuantizador comunitario sin afiliación con el equipo de Qwen; no hay garantía de mantenimiento ni de soporte a largo plazo.
- La ficha del repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de las métricas reportadas.
- Aunque la licencia Apache 2.0 permite uso comercial, las obligaciones de atribución y las condiciones del modelo base deben verificarse en la licencia de Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PaoAI/Qwen3.8-27B-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor PaoAI (imagen de contenedor): ghcr.io/guevae2/paoai-engine:1.1.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
