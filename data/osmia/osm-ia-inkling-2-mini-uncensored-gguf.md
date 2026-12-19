# OSMIA/OSM-IA-Inkling-2-Mini-Uncensored-GGUF

## Resumen

OSM-IA-Inkling-2-Mini-Uncensored-GGUF es una redistribución en formato GGUF del modelo Inkling-2-Mini (desarrollado por Thinking Machines) con un ajuste LoRA "uncensored". El repositorio pertenece al usuario OSMIA y es, según la propia model card, un re-upload de `AtomicChat/Inkling-2-Mini-Uncensored-GGUF`, que a su vez deriva del modelo base `thinkingmachines/Inkling-2-Mini`.

El modelo es un Mixture of Experts (MoE) de 26,4 mil millones de parámetros totales con 3,4 mil millones activos y una arquitectura de "looped core" (núcleo con bucle iterativo). Acepta entrada de texto e imagen (pipeline `image-text-to-text`) y se distribuye bajo licencia Apache 2.0.

Su relevancia práctica radica en que ofrece una versión local, cuantizada y sin los filtros de seguridad del modelo original, ejecutable con llama.cpp en GPUs de consumo. El repositorio incluye cuantizaciones desde 8,67 GB (AD-IQ2_M) hasta 16,53 GB (AD-Q4_K), un adaptador LoRA separado de 40 MB y un proyector de visión de 0,64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con "looped core" |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 32.768 tokens (configuración documentada); se reportan pruebas con 185.000 tokens |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS, LoRA (0,04 GB), mmproj F16/BF16, DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF, mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 26,4B parámetros totales y 3,4B activos por token, organizada en torno a un "looped core": un núcleo que se aplica iterativamente, lo que permite profundidad efectiva sin aumentar el número de parámetros. La model card no detalla el número de capas, la dimensión de los expertos ni la composición del dataset de entrenamiento del modelo original.

El ajuste "uncensored" se aplica como un adaptador LoRA (40 MB, `Inkling-2-Mini-Uncensored-LoRA.gguf`) que puede fusionarse con cualquier GGUF del repositorio base `AtomicChat/Inkling-2-Mini-GGUF`, desde BF16 hasta 1-bit. Las cuantizaciones publicadas (AD-Q4_K, AD-IQ3_S, AD-IQ2_M) llevan el LoRA ya integrado. La model card reporta métricas de fidelidad frente al BF16 original: AD-Q4_K con KLD 0,0115 y top-1 del 95,6%; AD-IQ3_S con KLD 0,0235 y top-1 del 93,8%; AD-IQ2_M con KLD 0,132 y top-1 del 85,7%. El proyector de visión (`mmproj`) es el original, sin modificar.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Comprensión de imágenes (entrada `image-text-to-text`) mediante el proyector `mmproj` F16/BF16.
- Modo de razonamiento con etiquetas think (heredado del modelo base).
- Ejecución local con llama.cpp (build b12600 o superior, con soporte de la arquitectura "Inkling 2 loop").
- Compatibilidad con decodificación especulativa mediante el drafter DSpark Q8_0 (481 MiB), que requiere una build específica de llama.cpp (PR #32218).
- Capacidad de procesar ventanas de contexto muy largas (se documentan pruebas con 185.000 tokens en una A10).
- Comportamiento "uncensored": el ajuste LoRA elimina parte de los filtros de seguridad del modelo original.

## Casos de uso

- **Asistente conversacional local con privacidad total**: el modelo puede desplegarse íntegramente en una GPU de consumo (16,53 GB en AD-Q4_K) mediante `llama-server`, gestionando conversaciones multi-turno con contexto de hasta 32.768 tokens sin enviar datos a la nube. Adecuado para entornos con requisitos de confidencialidad.
- **Análisis de documentos con imágenes**: gracias al proyector de visión, puede procesar capturas de pantalla, diagramas o fotografías junto con texto, por ejemplo para extraer información de facturas o resúmenes de informes escaneados.
- **Generación de texto creativo sin restricciones**: el ajuste uncensored permite generar contenido que el modelo base rechazaría, útil en investigación sobre sesgos, red teaming o escritura creativa sin filtros.
- **Procesamiento de contexto largo en hardware modesto**: con la configuración de expertos en CPU documentada (AD-IQ4_XS, ventana de 185.000 tokens, VRAM pico de 15,40 GiB en una A10), es viable analizar libros completos o repositorios de código extensos en GPUs de gama media.
- **Prototipado de agentes multimodales**: la combinación de visión, contexto largo y ejecución local permite construir pipelines de agentes que razonan sobre imágenes y texto sin depender de APIs externas.
- **Evaluación comparativa de cuantizaciones**: el repositorio publica métricas KLD y top-1 para cada cuantización frente al BF16, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en un MoE de 26,4B.
- **Inferencia acelerada con decodificación especulativa**: el drafter DSpark Q8_0 permite reducir la latencia de generación en despliegues con llama.cpp compilado con el PR #32218.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización frente al BF16 original:

| Cuantizacion | Tamano (GB) | KLD vs BF16 | Top-1 vs BF16 |
|---|---:|---:|---:|
| AD-Q4_K | 16,53 | 0,0115 | 95,6% |
| AD-IQ3_S | 13,34 | 0,0235 | 93,8% |
| AD-IQ2_M | 8,67 | 0,132 | 85,7% |
| AD-IQ4_XS (referencia base) | no disponible | no disponible | no disponible |

Rendimiento medido en una NVIDIA A10 con llama.cpp b12600, AD-IQ4_XS, 2.048 tokens de entrada y 64 generados:

| Configuracion | VRAM pico (todo GPU → split) | Decodificacion (tok/s) |
|---|---:|---:|
| `-c 32000 -ub 336` | 16,70 → 13,62 GiB | 44,1 → 39,3 |
| `-c 185000 -ub 128` | 21,58 → 15,40 GiB | 43,6 → 35,3 |

Con 180.000 tokens de entrada reales en la configuración de 185K, el modelo procesó el prompt a 104,4 tok/s y generó a 19,2 tok/s en la A10.

## Requisitos de hardware

- **VRAM estimada**: 16,53 GB para AD-Q4_K (sin contar overhead del KV cache); 13,34 GB para AD-IQ3_S; 8,67 GB para AD-IQ2_M. Con KV cache Q8_0 y ventana de 32K, se documenta un pico de 16,70 GiB en A10 con AD-IQ4_XS.
- **GPU recomendadas**: NVIDIA A10 (mediciones publicadas), RTX 3060 (configuración compartida por un usuario), RTX 4090, A100 y H100 para despliegues de mayor escala.
- **Cabe en GPU de consumo**: sí, en GPUs con 16 GB o más de VRAM usando AD-IQ4_XS o AD-IQ3_S, o en 8 GB con AD-IQ2_M (con pérdida notable de calidad: top-1 del 85,7%).
- **Opciones de despliegue**: llama.cpp (b12600+), `llama-server`; no se mencionan vLLM, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: 44,1 tok/s de decodificación en A10 con todo en GPU (ventana 32K); 19,2 tok/s con 180.000 tokens de contexto.
- **Requisito de software**: llama.cpp b12600 o superior con soporte de la arquitectura "Inkling 2 loop" (PR #32694). El drafter DSpark requiere el PR #32218.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Inkling-2-Mini-Uncensored-GGUF | 26,4B (3,4B activos) | 32.768 (hasta 185K probado) | Apache 2.0 | GGUF | Re-upload de AtomicChat; uncensored; multimodal |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,4B (3,4B activos) | igual | Apache 2.0 | GGUF | Repositorio original del ajuste uncensored |
| AtomicChat/Inkling-2-Mini-GGUF | 26,4B (3,4B activos) | igual | Apache 2.0 | GGUF | Versión con filtros de seguridad del modelo |
| thinkingmachines/Inkling-2-Mini | 26,4B (3,4B activos) | igual | Apache 2.0 | safetensors (presumible) | Modelo base original |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos**: el ajuste "uncensored" elimina filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino, sesgado o inapropiado sin advertencia. No es apto para aplicaciones orientadas al público general sin moderación adicional.
- **Alucinación**: no se han publicado evaluaciones de tasa de alucinación; como todo LLM, puede inventar hechos, especialmente en contextos largos.
- **Idiomas**: no se especifican los idiomas soportados; la model card está en inglés y no hay datos sobre rendimiento en castellano.
- **Licencia**: Apache 2.0 permite uso comercial, pero el ajuste uncensored puede entrar en conflicto con políticas de uso aceptable en productos comerciales.
- **Requisito de software específico**: las cuantizaciones actuales exigen llama.cpp b12600+ con soporte de la arquitectura "Inkling 2 loop"; builds anteriores no funcionarán. El drafter DSpark requiere un PR no fusionado (PR #32218).
- **Calidad de cuantizaciones agresivas**: AD-IQ2_M pierde un 14,3% de coincidencia top-1 frente al BF16; no recomendable para tareas sensibles a la precisión.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; es un re-upload de terceros, no el repositorio canónico.
- **Tamaño del repo**: 222,2 GB, lo que implica descargas muy pesadas si se quiere el conjunto completo de cuantizaciones.
- **Sin datos de benchmarks**: no hay evaluaciones estándar publicadas que permitan comparar su calidad frente a otros modelos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio original del ajuste: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Versión con filtros: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Versión base (raw completion): https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- API: https://aimlapi.com/inkling-2-mini-uncensored
- Discord: https://discord.gg/hKrYsatX9X
- llama.cpp PR #32694 (arquitectura Inkling 2 loop): https://github.com/ggml-org/llama.cpp/pull/32694
- llama.cpp PR #32695 (implementación antigua): https://github.com/ggml-org/llama.cpp/pull/32695
- llama.cpp PR #32218 (drafter DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
- Commit de referencia para DSpark: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Discusión con configuraciones de VRAM: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
