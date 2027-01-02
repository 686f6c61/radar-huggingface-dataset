# noosforge/Qwen3.5-4B-Noospress-GGUF

## Resumen

Qwen3.5-4B-Noospress-GGUF es una recopilacion de pesos cuantizados en formato GGUF del modelo base Qwen3.5-4B, publicada por el usuario noosforge y generada con la herramienta de codigo abierto `noospress`. Su objetivo es ofrecer versiones mas pequenas del modelo (1760 MB y 2190 MB) destinadas a equipos sin tarjeta grafica, manteniendo una calidad medida en ingles y vietnamita frente a las cuantizaciones de referencia de Unsloth.

El modelo es solo de texto: la parte de vision del Qwen3.5-4B original no esta incluida. La cuantizacion se genera de forma automatica mediante `noospress press`, sin ajustes manuales, y viene acompanada de un informe reproducible con los puntos de perdida medidos en cuatro tareas (lectura, traduccion, function calling y localizacion de un dato en un documento largo).

Su relevancia practica reside en la comparativa publicada: el archivo de 2190 MB iguala practicamente al Q4_K_M de Unsloth (2741 MB) en ingles y vietnamita mientras reduce el pico de memoria en CPU de 4291 MB a 2743 MB, a costa de un 26 % mas de latencia en la lectura de prompts largos. La licencia Apache 2.0 y la compatibilidad con llama.cpp y Ollama facilitan su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; no se detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; archivos publicados: 2190 MB y 1760 MB (generados con `noospress press`, con imatrix) |
| Idiomas soportados | en, vi (solo se han medido ingles y vietnamita) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna, el corpus de entrenamiento ni las etapas de alineacion (RLHF/DPO) del modelo base Qwen3.5-4B en la informacion proporcionada. Lo unico relevante a nivel de entrenamiento o ajuste es el proceso de cuantizacion: noosforge emplea la herramienta `noospress press`, que genera los GGUF de forma automatica a partir de los pesos originales (BF16) del modelo base, incluyendo el calculo de una imatrix, sin intervencion manual.

La model card reporta las perdidas medidas en dos idiomas y cuatro tareas. El archivo de 2190 MB obtiene 84,2 puntos en vietnamita y 86,4 en ingles, frente a 84,1 y 86,4 del BF16 original; comparado con el Q4_K_M de Unsloth, la diferencia es de +0,85 puntos en vietnamita (intervalo de confianza al 95 % [-0,61, +2,62]) y +0,07 en ingles ([-1,52, +1,39]). El archivo de 1760 MB registra 81,4 y 84,1, respectivamente. El archivo de 2106 MB no se publico porque empeoraba significativamente la lectura en ingles (-2,2 puntos) frente al Q3_K_S de Unsloth, incumpliendo el criterio fijado de antemano.

## Capacidades

- Generacion de texto en ingles y vietnamita.
- Traduccion entre ambos idiomas (medida dentro del conjunto de cuatro tareas).
- Function calling / llamamiento de funciones (evaluado como una de las cuatro tareas).
- Localizacion de informacion en documentos largos (recuperacion de datos dentro de un prompt extenso, tambien medido).
- Conversacion y generacion tipo chat (tag `conversational`).
- Solo texto: no incluye la parte de vision del Qwen3.5-4B original.
- Compatibilidad con el ecosistema de endpoints y con llama.cpp y Ollama.

## Casos de uso

- Atencion al cliente en vietnamita e ingles: el modelo puede mantener conversaciones multi-turno en un portatil sin GPU gracias a un pico de memoria de 2247-2743 MB; la puntuacion en traduccion (84,2 en vietnamita) lo hace adecuado para responder y traducir simultaneamente, aunque conviene supervisar los escasos caracteres chinos que ocasionalmente aparecen en las traducciones vietnamitas.
- Despliegue en CPU para sistemas embebidos o servidores modestos: los archivos de 1760 MB y 2190 MB caben en un Intel Xeon de 2 GHz con 4 hilos (medido: 6,0 y 5,6 tokens/s de generacion, respectivamente), lo que permite servir un assistant en entornos sin VPU ni GPU dedicada.
- RAG y busqueda documental: la tarea de "encontrar un dato en un documento largo" esta incluida en su evaluacion; el modelo es util para responder preguntas sobre un corpus cuando la latencia de lectura del prompt (un 26 % mayor que Q4_K_M en el archivo de 2190 MB) sea aceptable.
- Automatizacion de flujos con herramientas: el soporte de function calling medido permite integrar el modelo en pipelines de agentes sencillos donde el presupuesto de hardware es limitado, aunque la ventana de contexto debe configurarse segun la memoria disponible (no se publica la longitud maxima).
- Prototipado y pruebas de cuantizacion: al ser una cuantizacion reproducible con `noospress check`, es interesante para investigadores que quieran validar pipelines de compresion comparando sus metricas con las publicadas.
- Clasificacion y extraccion ligera de texto en produccion: con 1760-2190 MB de disco y memoria contenida, se puede instalar en contenedores o incluso en Raspberry Pi de gama alta para extraer datos estructurados de documentos.

## Benchmarks y rendimiento

Los datos publicados corresponden a la media de cuatro tareas (lectura, traduccion, function calling y localizacion de un dato en un documento largo), escala 0-100:

| Modelo / cuantizacion | Tamano | Memoria pico (CPU) | Velocidad de escritura (CPU) | 4 tareas, vietnamita | 4 tareas, ingles | Veredicto |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-Noospress-2190MB-Fast.gguf | 2190 MB | 2743 MB | 5,6 tokens/s | 84,2 | 86,4 | careful |
| Qwen3.5-4B-Noospress-1760MB-Fast.gguf | 1760 MB | 2247 MB | 6,0 tokens/s | 81,4 | 84,1 | careful |
| Unsloth Q4_K_M (comparacion) | 2741 MB | 4291 MB | 5,7 tokens/s | 83,4 | 86,3 | good |
| Unsloth Q3_K_S (comparacion) | 2106 MB | 2436 MB | 5,7 tokens/s | 84,0 | 87,5 | careful |
| Unsloth UD-IQ2_M (comparacion) | 1760 MB | 1949 MB | 3,2 tokens/s | 78,9 | 82,5 | do not use |
| Original BF16 | no disponible | no disponible | no disponible | 84,1 | 86,4 | no disponible |

Las mediciones se obtuvieron en un Intel(R) Xeon(R) CPU @ 2.00 GHz con 4 hilos y un texto corto; contextos mas largos requieren mas memoria. Los intervalos de confianza al 95 % de las diferencias frente a Q4_K_M son [-0,61, +2,62] en vietnamita y [-1,52, +1,39] en ingles para el archivo de 2190 MB, y [-4,31, +0,04] y [-4,76, -0,12] para el de 1760 MB. Solo se han medido ingles y vietnamita.

## Requisitos de hardware

- VRAM / memoria estimada: 2743 MB de pico en CPU para el archivo de 2190 MB; 2247 MB para el de 1760 MB (texto corto; contextos largos requieren mas memoria). No se publican cifras especificas de VRAM.
- GPU recomendadas: no disponible; el modelo esta disenado explicitamente para equipos sin tarjeta grafica.
- Cabe en GPU de consumo: si, cualquier GPU con al menos ~4 GB de VRAM puede ejecutar el archivo de 2190 MB en cuantizacion mixta tipo Q4, aunque el autor no da recomendaciones especificas.
- Despliegue: llama.cpp (`llama-server -hf noosforge/Qwen3.5-4B-Noospress-GGUF --hf-file Qwen3.5-4B-Noospress-2190MB-Fast.gguf`) y Ollama (`ollama run hf.co/noosforge/Qwen3.5-4B-Noospress-GGUF:Qwen3.5-4B-Noospress-2190MB-Fast.gguf`). Otros runners compatibles con GGUF no estan confirmados por el autor.
- Rendimiento medido en CPU (Xeon 2 GHz, 4 hilos): 5,6 tokens/s (2190 MB) y 6,0 tokens/s (1760 MB) en generacion; la lectura de un prompt largo en el archivo de 2190 MB es un 26 % mas lenta que con el Q4_K_M de Unsloth.

## Comparativa con modelos similares

| Modelo | Tamano | Memoria pico (CPU) | Puntuacion (vietnamita / ingles) | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Noospress-2190MB-Fast.gguf | 2190 MB | 2743 MB | 84,2 / 86,4 | apache-2.0 | Veredicto "careful" por caracteres chinos ocasionales en 8 de 325 traducciones vietnamitas |
| Qwen3.5-4B-Noospress-1760MB-Fast.gguf | 1760 MB | 2247 MB | 81,4 / 84,1 | apache-2.0 | Mas pequeno y rapido, pero con perdida significativa en ingles frente a Q4_K_M |
| Unsloth Q4_K_M | 2741 MB | 4291 MB | 83,4 / 86,3 | apache-2.0 (heredada del base) | Referencia de 4 bits habitual; mas calidad y memoria |
| Unsloth Q3_K_S | 2106 MB | 2436 MB | 84,0 / 87,5 | apache-2.0 (heredada del base) | Alternativa recomendada por el propio autor para este modelo |
| Unsloth UD-IQ2_M | 1760 MB | 1949 MB | 78,9 / 82,5 | apache-2.0 (heredada del base) | Veredicto "do not use" |

## Limitaciones y advertencias

- El veredicto del propio autor para ambos archivos es "careful": en 8 de 325 traducciones vietnamitas aparecieron caracteres chinos extraviados (el original lo hace en 3).
- El archivo de 1760 MB pierde -1,96 puntos en vietnamita y -2,23 en ingles frente a Q4_K_M, con un intervalo de confianza unilateral que cruza el cero en vietnamita; es un compromiso real de calidad.
- Solo se han medido ingles y vietnamita; otros idiomas pueden haber sufrido mas perdida.
- El archivo de 2106 MB se descarto por degradar significativamente la lectura en ingles (-2,2 puntos frente a Unsloth Q3_K_S).
- La lectura de prompts largos es un 26 % mas lenta que con Q4_K_M en CPU.
- Riesgo de alucinacion: el modelo es pequeno (4B) y, segun el autor, "puede afirmar hechos falsos con confianza".
- No incluye la parte de vision del Qwen3.5-4B original.
- La longitud de contexto no se publica; en uso real dependera de la memoria disponible.
- Licencia Apache 2.0 (la misma que el modelo base, presumiblemente), apta para uso comercial, aunque no se indican restricciones adicionales especificas de esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noosforge/Qwen3.5-4B-Noospress-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Herramienta noospress (repositorio): https://github.com/Noosforge-Laboratory/noospress
- Documento de criterios de evaluacion (CONTRACT-3-check.md): https://github.com/Noosforge-Laboratory/noospress/blob/main/CONTRACT-3-check.md
- Informe de resultados: https://github.com/Noosforge-Laboratory/noospress/blob/main/results/qwen4b/REPORT.md
- README en vietnamita de la herramienta: https://github.com/Noosforge-Laboratory/noospress/blob/main/README.vi.md
