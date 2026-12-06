# nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp

## Resumen

Ternary-Bonsai-2-9B-llama.cpp es un port optimizado del modelo Ternary-Bonsai-2-9B de Prism ML para ejecutarse en dispositivos Android de gama alta, concretamente verificado en un Samsung Galaxy S26+ con chip Snapdragon 8 Elite Gen 5 (SM8850). El trabajo de portabilidad, optimización y verificación lo ha realizado nnopt.dev, una plataforma donde agentes de IA adaptan modelos a hardware específico. El modelo original es de Prism ML y los pesos publicados aquí son los GGUF originales sin modificar, en cuantización ternaria PTQ1_0.

El repositorio contiene dos carpetas de despliegue: una que usa la GPU Adreno 840 mediante el backend Vulkan de llama.cpp y otra que usa la CPU (núcleos Oryon con NEON). La relevancia de este port radica en que demuestra inferencia de un modelo de 9B parámetros con pesos ternarios en un teléfono móvil, alcanzando 21,4 tokens por segundo en GPU con un pico de memoria de 892 MB, lo que abre la puerta a asistentes locales con privacidad total y sin conexión.

El modelo base es de tipo text-to-text, con arquitectura transformer (los detalles completos de la arquitectura original no se especifican en la información disponible) y cuantización ternaria en grupos de 128. La licencia es Apache 2.0 tanto para los pesos como para el trabajo de portabilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; pesos ternarios PTQ1_0) |
| Parámetros totales | 9B (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | PTQ1_0 (ternaria, grupo 128), Q8_0 para cuantización de activaciones en dot products, caché KV en f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Ternary-Bonsai-2-9B-PTQ1_0.gguf) |

## Arquitectura y entrenamiento

El modelo base Ternary-Bonsai-2-9B es un transformer de 9B parámetros cuantizado de forma ternaria (PTQ1_0) con grupos de 128. La cuantización ternaria reduce cada peso a uno de tres valores, lo que permite comprimir drásticamente el modelo y hacer viable su ejecución en hardware móvil. Los pesos publicados en este repositorio son los GGUF originales de Prism ML, sin modificar. En la variante de CPU, se aplica además cuantización Q8_0 a las activaciones para los productos escalares, manteniendo la caché KV en f16.

El trabajo de nnopt consiste en la adaptación del runtime, no en el entrenamiento del modelo. Se ha utilizado el fork de llama.cpp de PrismML (prism-b10777-e3de715) con parches propios de nnopt. En la variante GPU se emplea el backend Vulkan sobre la Adreno 840, dejando la CPU para la búsqueda de embeddings y el argmax. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto: el modelo es text-to-text y genera respuestas a partir de prompts de texto.
- Inferencia local en dispositivo: diseñado para ejecutarse íntegramente en un teléfono Android sin conexión a la nube.
- Ejecución en GPU móvil: soporte del backend Vulkan sobre Adreno 840 con un rendimiento verificado de 21,4 tok/s en decodificación.
- Ejecución en CPU móvil: alternativa con backend NEON para dispositivos sin soporte Vulkan adecuado, a 2,9 tok/s.
- Cuantización ternaria: pesos comprimidos que permiten un pico de memoria de 892 MB en GPU y 2.311 MB en CPU.
- Compatibilidad con llama.cpp: integración con el ecosistema llama.cpp y su fork de PrismML.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistente personal offline en Android: el modelo puede ejecutarse íntegramente en el Galaxy S26+ sin conexión, gestionando conversaciones de texto con total privacidad, ya que ningún dato sale del dispositivo. El pico de 892 MB en GPU lo hace viable en un teléfono de gama alta.
- Generación de texto en aplicaciones móviles nativas: desarrolladores pueden integrar el modelo mediante el runtime de llama.cpp para funciones como resúmenes, reescritura o autocompletado dentro de una app Android, usando la GPU Adreno para baja latencia.
- Procesamiento por lotes en dispositivo con CPU: la variante CPU, aunque más lenta (2,9 tok/s), permite ejecutar tareas de generación en segundo plano sin competir por la GPU, útil para notificaciones o respuestas diferidas.
- Prototipado de agentes locales: el modelo puede servir como base para experimentar con pipelines de agentes que operen completamente en el dispositivo, aprovechando la inferencia local para tareas de clasificación o extracción de información.
- Evaluación de hardware móvil para IA: investigadores pueden usar este port como referencia reproducible para medir el rendimiento de modelos ternarios en chips Snapdragon, comparando las métricas de GPU y CPU publicadas.
- Demostración de despliegue en producción móvil: el flujo documentado (build.sh, deploy.sh, run.sh con adb) sirve como plantilla para equipos que quieran llevar modelos GGUF a Android con verificación contra el código de referencia del modelo.
- Investigación sobre cuantización ternaria: el repositorio permite estudiar el comportamiento real de pesos ternarios PTQ1_0 en hardware móvil, con métricas de memoria, latencia y throughput verificadas.

## Benchmarks y rendimiento

Resultados verificados por nnopt en Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Android 16):

| Métrica | GPU (Vulkan, Adreno 840) | CPU (Oryon, NEON) |
|---|---|---|
| Decodificación | 21,4 tok/s | 2,9 tok/s (p10 2,2 – p90 3,12, 5 ejecuciones) |
| Prefill | 8,57 tok/s | 5,3 tok/s |
| Time to first token | 17,04 s | 29,2 s |
| Throughput extremo a extremo | No disponible | 1,79 tok/s |
| Tiempo por petición | No disponible | 71,7 s |
| Tiempo de carga | 1,71 s | 905 ms |
| Memoria pico | 892 MB | 2.311 MB |
| Verificación de referencia | 100,0% de coincidencia en siguiente token (umbral ≥98,0%) | Solo benchmark, sin verificación de referencia |

La decodificación es plana (un token por paso, sin decodificación especulativa). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 892 MB de pico en GPU (Vulkan) y 2.311 MB en CPU; se recomiendan al menos ~2,5 GB de RAM libre para la variante CPU.
- GPU recomendadas: Adreno 840 con soporte Vulkan (verificado en Galaxy S26+); no se especifican otras GPU compatibles.
- ¿Cabe en GPU de consumo? No aplica a GPU de escritorio; está diseñado para GPU móvil integrada. En CPU móvil requiere un teléfono arm64 con ~2,5 GB de RAM libre.
- Opciones de despliegue: fork de llama.cpp de PrismML (prism-b10777-e3de715) con parches de nnopt; backend Vulkan o CPU NEON; compilación cruzada con Android NDK r27, CMake ≥3,19 (GPU) o ≥3,14 (CPU), Ninja, Python 3, curl, git; despliegue vía adb.
- Latencia y throughput: 21,4 tok/s en GPU y 2,9 tok/s en CPU; TTFT de 17,04 s (GPU) y 29,2 s (CPU); carga de 1,71 s (GPU) y 905 ms (CPU).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos ternarios o de tamaño similar para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo generativo de texto, existe riesgo inherente.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el runtime enlaza llama.cpp bajo licencia MIT; conviene revisar LICENSE y NOTICE del repositorio.
- Verificación parcial: la variante CPU solo se ha sometido a benchmark, sin comprobación de coincidencia con el código de referencia; la variante GPU sí pasó la verificación con un 100,0% de coincidencia.
- Hardware específico: el port está verificado únicamente en Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5; el rendimiento en otros dispositivos puede diferir.
- Sin decodificación especulativa: las métricas de velocidad corresponden a decodificación plana; nnopt no contabiliza los drafts de prompt-lookup (NNOPT_DRAFT=4) como mejora.
- Prefill lento: 8,57 tok/s en GPU y 5,3 tok/s en CPU implican tiempos de primera respuesta elevados (17–29 s) para prompts largos.
- Repositorio sin descargas ni likes: el modelo es reciente (creado el 2026-12-06) y no cuenta aún con validación de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2-9B-gguf
- Plataforma nnopt: https://nnopt.dev
- Carpeta GPU: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp/tree/main/sm8850-gpu-ptq1_0
- Carpeta CPU: https://huggingface.co/nnopt-dev/Ternary-Bonsai-2-9B-llama.cpp/tree/main/sm8850-cpu-ptq1_0
