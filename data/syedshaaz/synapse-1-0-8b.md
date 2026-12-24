# SYEDSHAAZ/Synapse-1-0.8B

## Resumen
Synapse-1-0.8B es un modelo de generacion de texto de 0,81B de parametros publicado por el usuario SYEDSHAAZ en Hugging Face. Se presenta como una variante de Qwen/Qwen3.5-0.8B que sustituye la memoria de trabajo tradicional dependiente de la longitud del contexto por un estado de memoria constante de 13,50 MB, descrito como O(1) desde 4K hasta mas de 262K tokens y sin KV-cache creciente. Su propuesta de valor es la inferencia en dispositivos locales con un consumo de memoria fijo independiente de la longitud de la secuencia, lo que resulta relevante para aplicaciones de agente y contexto largo en hardware limitado.

El modelo esta etiquetado con los descriptores zero-kv, constant-memory, edge-ai, on-device y long-context, y se distribuye bajo licencia Apache-2.0 en formato safetensors. El autor adjunta una runtime precompilada para Apple Silicon y cartuchos de memoria serializada de 1,50 MB. Cabe señalar que la model card tambien indica una patente pendiente sobre la arquitectura y la tecnologia de compilacion, manteniendose en reserva los pesos bajo Apache-2.0 mientras la arquitectura y la tecnologia subyacentes declaradas serian propietarias. Cabe Caution igualmente con las cifras de rendimiento declaradas, que proceden unicamente de la model card y no han sido verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-0.8B con memoria de trabajo constante O(1) y sin KV-cache creciente (etiqueta zero-kv) |
| Parametros totales | 0,81B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | declarada hasta 262K+ tokens; entrenamiento reportado en torno a 2K tokens |
| Tipos de cuantizacion | pesos de referencia en bfloat16; ejecucion declarada con pesos 4-bit de ~0,43 GiB; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los pesos; arquitectura y tecnologia de compilacion declaradas como propietarias y en patente pendiente |
| Formato de pesos | safetensors (bfloat16); se mencionan artefactos `.synapse` para cartuchos de memoria y una runtime binaria arm64 |

## Arquitectura y entrenamiento
El modelo se describe como una adaptacion de Qwen/Qwen3.5-0.8B en la que se reemplaza el mecanismo habitual de atencion con cache de pares clave-valor creciente por un estado constante denominado zero-kv. Con esa mecanica, la memoria de trabajo se mantiene en 13,50 MB de forma invariante de 4K a 262K+ tokens, segun las cifras de la model card. El autor tambien menciona etapas de procesamiento silenciosas en lugar de prosa de razonamiento explicita, y un mecanismo de cartuchos serializados `.synapse` de 1,50 MB que permiten persistir y trasladar el estado entre ejecuciones.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada. La card incluye una solicitud de patente india (No. 202611153289) presentada el 19 de diciembre de 2026, con prioridad del Convenio de Paris, sobre la arquitectura de memoria constante y la tecnologia de compilacion. Esta circunstancia, junto con la ausencia de detalle sobre el procedimiento de entrenamiento, limita la reproducibilidad y la evaluacion tecnica del modelo.

## Capacidades
- Generacion de texto autoregresiva en modelos derivados de Qwen3.5-0.8B, con soporte multilingue no detallado en la informacion disponible.
- Razonamiento de multiples pasos en cadena mediante ondas internas silenciosas, sin generar prosa de razonamiento explicita.
- Resolucion de problemas aritmeticos y de matematicas escolares de complejidad media (GSM8K declarado al 23,50%).
- Generacion de codigo Python en funciones cortas (HumanEval declarado al 46,67% pass@1 en el subconjunto de funciones cortas).
- Manejo de secuencias largas con memoria de trabajo constante, incluyendo escenarios de sobrescritura de estado con multiples cadenas en competencia.
- Persistencia y transferencia de estado mediante cartuchos `.synapse` de 1,50 MB.
- Razonamiento sobre repositorios de codigo en tareas de refactorizacion (RepoRefactor reportado entre el 56,00% y el 64,00% en contextos de 16K y 32K).
- No se documenta soporte explicito de function calling, agentes con herramientas externas, vision ni audio.

## Casos de uso
- Asistente conversacional de contexto largo en portatiles: el modelo mantiene una memoria de trabajo constante de 13,50 MB mientras procesa secuencias de decenas o cientos de miles de tokens, lo que permite conversaciones extensas sin crecimiento del consumo de RAM.
- Analisis de repositorios de codigo: orientado a tareas de refactorizacion y localizacion de fragmentos (RepoRefactor), con capacidad de procesar repositorios extensos en un unico estado de memoria que no crece con el tamano del codigo.
- Resumen y extraccion de informacion de documentos extensos en local: util para procesar informes, normativa o transcripciones largas en equipos sin GPU dedicada, donde una cache KV estandar resultaria inviable por memoria.
- Aplicaciones de notas y memoria persistente con cartuchos `.synapse`: el almacenamiento serializado de estado de 1,50 MB permite guardar y restaurar el contexto de una tarea entre sesiones o trasladarlo entre dispositivos.
- Generacion de talleres de codigo en entornos educativos: con 0,81B de parametros y pesos 4-bit de ~0,43 GiB, puede ejecutarse en portatiles Apple Silicon o equipos de gama media para asistencia puntual en ejercicios cortos de Python.
- Evaluacion de arquitecturas de memoria constante en investigacion: util como referencia para medir el impacto de eliminar la cache KV creciente sobre tareas de recuperacion de informacion con estados sobrescritos.
- Procesamiento en el borde (edge) en entornos con memoria fija: adecuado para sistemas embebidos o appliances donde la prediccion de recursos es mas importante que la calidad absoluta del texto generado.

## Benchmarks y rendimiento

| Prueba | Resultado Synapse-1-0.8B | Referencia Qwen3.5-0.8B full-KV | Notas |
|---|---|---|---|
| Sobrescritura de estado con 3 cadenas en competencia, 2.048 tokens | 100,00% exacto (ciudad y clave) | 26,7% ciudad / 6,7% exacto | Datos de la model card; sin verificacion independiente |
| Mismo escenario, 4.096 tokens (2x longitud de entrenamiento) | 83,33% ciudad / 80,00% exacto, 695 ms | no disponible | — |
| Mismo escenario, 16.384 tokens (8x) | 63,33% ciudad / 63,33% exacto, 1,07 s | no disponible | — |
| Mismo escenario, 32.768 tokens (16x) | 63,33% ciudad / 56,67% exacto, 1,41 s | no disponible | — |
| RepoRefactor Python (3 cadenas) | 56,00% (16K) y 64,00% (32K) | no disponible | — |
| HumanEval pass@1 (funciones cortas) | 46,67% | no disponible | 21,34% en los 164 problemas completos con tope estricto de 192 tokens |
| GSM8K (200 pruebas, sin prosa think) | 23,50% | no disponible | Promedio de 3,25 ondas silenciosas |
| Velocidad en Apple M3 | 83,5 tokens/s | no disponible | Con pesos 4-bit estáticos de ~0,43 GiB |

## Requisitos de hardware
- VRAM estimada: pesos 4-bit de aproximadamente 0,43 GiB, mas un estado de memoria constante de 13,50 MB, lo que permite inferencia con un perfil de memoria muy bajo y estable independientemente de la longitud de la secuencia.
- Pesos de referencia en bfloat16: el tamano del repositorio que aloja el modelo es de 0,1 GB, coherente con un modelo de 0,81B parametros; se recomienda consultar el peso exacto antes de planificar el despliegue.
- GPU recomendadas: la model card solo documenta ejecucion verificada en Apple M3 con 83,5 tokens/s. No se ofrecen resultados en GPUs NVIDIA como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: cabe razonablemente en cualquier GPU con al menos 1 GB de VRAM utilizable, aunque no hay datos de rendimiento publicados para GPU de consumo en la informacion disponible.
- Opciones de despliegue: se incluye una runtime precompilada `zerokv_runtime/` para Apple Silicon (arm64) junto con `quickstart.py`. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 83,5 tokens/s en Apple M3 con pesos 4-bit; las tareas de sobrescritura de estado reportan tiempos de 695 ms (4K), 1,07 s (16K) y 1,41 s (32K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| Synapse-1-0.8B | 0,81B | Hasta 262K+ con memoria constante de 13,50 MB | Apache-2.0 en pesos; arquitectura propietaria declarada con patente pendiente | Hugging Face, runtime arm64 precompilada | Datos de rendimiento solo de modelo card |
| Qwen3.5-0.8B | 0,8B | Contexto estandar segun version; no especificado aqui | Licencia de Qwen para modelos pequenos (no detallada en esta informacion) | Hugging Face | Modelo base del que deriva Synapse-1; con KV-cache creciente |
| SYEDSHAAZ/Synapse-1-28B | no disponible | no disponible (misma familia) | no disponible | Hugging Face | Version mayor de la misma familia, referenciada en la card |
| Otras alternativas de 1B en local (p. ej. variantes edge) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Todas las metricas de rendimiento proceden de la model card del autor y no cuentan con evaluacion independiente; el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- La arquitectura de memoria constante y la tecnologia de compilacion estan declaradas como propietarias y sujetas a patente pendiente (India, No. 202611153289, con prioridad en 157 paises). Los pesos son Apache-2.0, pero el uso industrial de la arquitectura y del tiempo de ejecucion puede verse afectado por reclamaciones de propiedad intelectual.
- El rendimiento en GSM8K (23,50%) y en HumanEval completo (21,34% con tope de 192 tokens) es claramente inferior al de modelos de tamano comparable entrenados con pipelines estandar, lo que sugiere que el modelo prioriza el coste de memoria sobre la calidad de razonamiento.
- Los resultados de recuperacion de informacion con estados sobrescritos descienden con la longitud del contexto (de 100% a 63,33% al pasar de 2.048 a 32.768 tokens), aunque se mantienen por encima de la referencia con KV-cache en el punto medido.
- No se documenta el idioma ni la composicion del corpus de entrenamiento, por lo que la calidad en castellano o en idiomas distintos del ingles y el chino no puede evaluarse.
- La ausencia de informacion sobre el procedimiento de entrenamiento y la falta de cuantizaciones publicadas (GGUF, GPTQ, AWQ) limitan las opciones de despliegue fuera de Apple Silicon.
- El modelo puede alucinar en tareas de conocimiento de mundo, dado que la evaluacion disponible se centra en recuperacion de estado y en tareas de codigo y matematicas de baja complejidad.
- Riesgo de sesgos no evaluado: la model card no incluye analisis de sesgos, toxicos ni de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SYEDSHAAZ/Synapse-1-0.8B
- Modelo de la familia mayor: https://huggingface.co/SYEDSHAAZ/Synapse-1-28B
- Playground en navegador (verificador de memoria constante): https://syed6991--synapse1-playground-synapse1playground-web.us-east.modal.run/
- Modelo base: Qwen/Qwen3.5-0.8B (referencia citada en la model card; no se adjunta URL especifica en la informacion disponible)
