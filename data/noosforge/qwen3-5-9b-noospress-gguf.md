# noosforge/Qwen3.5-9B-Noospress-GGUF

## Resumen

Qwen3.5-9B-Noospress-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo Qwen3.5-9B (desarrollado por Qwen), publicada por el usuario noosforge. El objetivo es reducir el espacio en disco y la memoria necesaria para ejecutar el modelo en equipos sin tarjeta grafica, manteniendo una calidad medida en ingles y vietnamita. El modelo es solo de texto: la parte de vision del modelo base queda fuera.

Los archivos se generaron con la herramienta abierta `noospress press`, sin ajustes manuales, y se evaluaron con `noospress check` usando limites fijados de antemano. Se ofrecen tres variantes de 3649 MB, 4316 MB y 4540 MB, comparadas contra las cuantizaciones de referencia de Unsloth (`Q4_K_M`, `Q3_K_S`, `UD-IQ2_M`) y contra el original en BF16.

El modelo base declara 8.953.803.264 parametros y una licencia Apache 2.0, lo que permite uso comercial. Es relevante para despliegues en CPU, entornos con poca RAM o nodos sin GPU donde se necesita un modelo de ~9.000 millones de parametros con soporte para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion generada por `noospress press`; variantes de 3649 MB, 4316 MB y 4540 MB (etiqueta `imatrix` en el Hub) |
| Idiomas soportados | en, vi (segun metadatos; la model card advierte de que solo se midieron esos dos idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El repositorio no contiene un entrenamiento propio: es una cuantizacion del modelo base Qwen/Qwen3.5-9B. La model card no detalla la arquitectura interna del modelo original (numero de capas, atencion, posible modo thinking, etc.), por lo que esa informacion figura como no disponible. El proceso de cuantizacion lo realiza la herramienta `noospress press`, descrita como un comando abierto y sin ajustes manuales, y la validacion se hace con `noospress check` bajo reglas publicadas en `CONTRACT-3-check.md`. La evaluacion compara la perdida de calidad frente al BF16 y frente a las cuantizaciones de Unsloth, con intervalos de confianza del 95 % y mediciones de velocidad y memoria maxima en una CPU Intel Xeon a 2,00 GHz con 4 hilos.

## Capacidades

- Generacion de texto en ingles y vietnamita.
- Evaluado en cuatro tareas: lectura, traduccion, llamada a funciones (function calling) y localizacion de un dato en un documento largo.
- Compatible con llama.cpp y Ollama (`llama-server -hf ...` y `ollama run hf.co/...`).
- Compatible con endpoints del Hub (etiqueta `endpoints_compatible`).
- No incluye la parte de vision del modelo base: es solo texto.
- No se documentan capacidades de agente, razonamiento multi-paso, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en CPU sin GPU: las variantes de 3649-4540 MB tienen un consumo pico medido de 4388-5061 MB de RAM y generan 3,3-3,6 tokens/s en un Xeon de 2,00 GHz con 4 hilos, lo que permite desplegar un modelo de 9.000 millones en portatiles o servidores sin acelerador.
- Traduccion ingles-vietnamita: la model card reporta puntuaciones medias de 85,5-86,3 en vietnamita y 86,8-88,1 en ingles en las cuatro tareas, por lo que es adecuado para traduccion y procesamiento de texto en esos dos idiomas.
- Llamada a funciones en integraciones ligeras: la evaluacion incluye function calling, por lo que puede usarse en asistentes que invocan herramientas mediante API en entornos con memoria limitada.
- Busqueda de informacion en documentos largos: la tarea de encontrar un hecho en un documento largo esta medida; util para resumenes y extraccion de datos en pipelines de documentos, siempre que el prompt quepa en memoria (la model card advierte de que contextos mas largos requieren mas RAM).
- Prototipado local con Ollama: el comando `ollama run hf.co/noosforge/Qwen3.5-9B-Noospress-GGUF:<archivo>` permite probar el modelo en una maquina de desarrollo sin configuracion adicional.
- Servidor de inferencia con llama.cpp: `llama-server -hf noosforge/Qwen3.5-9B-Noospress-GGUF --hf-file <archivo>` expone una API HTTP compatible con clientes de texto para entornos on-premise sin GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de perdida y de rendimiento frente a las cuantizaciones de Unsloth, util para decidir que archivo usar segun la RAM disponible.

## Benchmarks y rendimiento

La model card publica la media de cuatro tareas (lectura, traduccion, function calling y busqueda de un hecho en documento largo, escala 0-100) y el veredicto de `noospress check`. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

| Archivo | Tamano | Memoria pico en CPU | Escritura en CPU (tokens/s) | Cuatro tareas, vietnamita | Cuatro tareas, ingles | Veredicto |
|---|---|---|---|---|---|---|
| `Qwen3.5-9B-Noospress-4540MB-Fast.gguf` | 4540 MB | 5061 MB | 3,3 | 86,0 | 88,1 | good |
| `Qwen3.5-9B-Noospress-4316MB-Fast.gguf` | 4316 MB | 5028 MB | 3,4 | 86,3 | 88,1 | careful |
| `Qwen3.5-9B-Noospress-3649MB-Fast.gguf` | 3649 MB | 4388 MB | 3,6 | 85,5 | 86,8 | careful |
| Unsloth `Q4_K_M` (referencia) | 5681 MB | 8605 MB | 3,5 | 86,4 | 88,8 | good |
| Unsloth `Q3_K_S` (referencia) | 4317 MB | 4733 MB | 3,4 | 84,9 | 86,7 | careful |
| Unsloth `UD-IQ2_M` (referencia) | 3649 MB | 3844 MB | 1,9 | 82,3 | 87,7 | careful |
| Original, BF16 | no disponible | no disponible | no disponible | 87,5 | 88,8 | no disponible |

Perdida frente a `Q4_K_M` de Unsloth (intervalos del 95 %):

| Archivo | Vietnamita | Ingles |
|---|---|---|
| 4540 MB | -0,39 puntos [-2,16, +1,10] | -0,69 puntos [-2,11, +0,16] |
| 4316 MB | -0,08 puntos [-1,68, +1,28] | -0,69 puntos [-2,13, +0,20] |
| 3649 MB | -0,81 puntos [-2,84, +1,28] | -1,96 puntos [-3,88, -0,52] |

## Requisitos de hardware

- Memoria pico en CPU: 5061 MB (4540 MB), 5028 MB (4316 MB) y 4388 MB (3649 MB), medidos con la configuracion de prueba de la model card (Intel Xeon a 2,00 GHz, 4 hilos, texto corto); con contexto mas largo la memoria aumenta.
- Velocidad en CPU: 3,3-3,6 tokens/s de escritura; la lectura de prompts largos es un 25-28 % mas lenta que con la cuantizacion `Q4_K_M` de Unsloth.
- GPU recomendadas: no disponibles en la documentacion; el repositorio esta orientado explicitamente a equipos sin tarjeta grafica.
- Cabe en GPU de consumo: no se dispone de datos especificos; el tamano de 3,6-4,5 GB permitiria cargarlo en tarjetas con 6-8 GB de VRAM, pero no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --hf-file ...`) y Ollama (`ollama run hf.co/noosforge/Qwen3.5-9B-Noospress-GGUF:<archivo>`).
- Latencia y throughput: solo se publican las cifras de CPU indicadas; no hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Cuatro tareas (vi) | Cuatro tareas (en) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-Noospress 4540 MB | 8.953.803.264 | 86,0 | 88,1 | 4540 MB | apache-2.0 | GGUF en Hugging Face |
| Unsloth Qwen3.5-9B GGUF `Q4_K_M` | 8.953.803.264 | 86,4 | 88,8 | 5681 MB | apache-2.0 | GGUF en Hugging Face |
| Unsloth Qwen3.5-9B GGUF `UD-IQ2_M` | 8.953.803.264 | 82,3 | 87,7 | 3649 MB | apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B original (BF16) | 8.953.803.264 | 87,5 | 88,8 | no disponible | apache-2.0 | safetensors en Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: la model card advierte de que es un modelo pequeno y que puede afirmar hechos falsos con confianza.
- Idiomas: solo se midieron ingles y vietnamita; el autor indica que otros idiomas pueden haber perdido mas calidad. El espanol no figura entre los idiomas declarados.
- Modalidad: no incluye la parte de vision del modelo base; es solo texto.
- Calidad de las variantes: la de 3649 MB pierde 1,96 puntos en ingles frente a `Q4_K_M` con intervalos que excluyen el cero; la de 4316 MB puntua igual que la de 4540 MB pero esta mas lejos del original.
- Rendimiento: la lectura de prompts largos es un 25-28 % mas lenta en CPU que la cuantizacion `Q4_K_M` de Unsloth; el contexto mas largo aumenta la RAM necesaria.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas; el modelo base tambien declara apache-2.0.
- Advertencia de produccion: las metricas de calidad solo cubren cuatro tareas; no hay resultados de benchmarks estandar ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/noosforge/Qwen3.5-9B-Noospress-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizaciones de Unsloth usadas como comparacion: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Repositorio de la herramienta noospress: https://github.com/Noosforge-Laboratory/noospress
- Reglas de validacion (`CONTRACT-3-check.md`): https://github.com/Noosforge-Laboratory/noospress/blob/main/CONTRACT-3-check.md
- Informe de resultados de Qwen3.5-9B: https://github.com/Noosforge-Laboratory/noospress/blob/main/results/qwen9b/REPORT.md
- README en vietnamita de noospress: https://github.com/Noosforge-Laboratory/noospress/blob/main/README.vi.md
