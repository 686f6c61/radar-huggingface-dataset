# WeReCooking2/Qwen4-35B-A3B-Uncensored-GSQ-RCO-CPU-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GSQ-RCO-CPU-GGUF es una cuantizacion GGUF de un modelo Qwen4 de 35B de parametros totales con arquitectura MoE (3B activos por token), publicada por el usuario WeReCooking2. El modelo parte del checkpoint cuantizado GSQ-RCO de ISTA-DASLab y le aplica la edicion "diode" de heterodoxin, una modificacion de tipo abliteration que anade una neurona con compuerta en el experto compartido de 11 capas para eliminar los rechazos de seguridad, manteniendo identicos los pesos originales del tronco.

La particularidad de esta version es su orientacion a CPU: los tensores siempre activos (proyecciones de atencion y cabeza de salida) se cuantizan a Q4_K, los tensores pequenos sensibles se mantienen en Q8_0, los expertos enrutados conservan la cuantizacion Q3_K_XXS de ISTA y la tabla n-gram se almacena en Q4_0 y se lee de disco con `--lazy-mode on`. El objetivo es ejecutar el modelo en 2 vCPU con 16 GB de RAM, lo que lo hace relevante para despliegues sin GPU.

El repo ocupa 25,2 GB y se distribuye en tres ficheros GGUF. Segun el autor, la divergencia respecto a la referencia ISTA Q3_K_XXS con la misma edicion es minima (KL de 0,054, 91,7% de coincidencia en el token top-1 y +0,3% de perplejidad sobre unas 4.600 fichas de wikitext, documentacion y codigo C).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B) |
| Parametros totales | 56.384.751.488 (metadatos Hub) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_XXS (expertos enrutados), Q4_K (matrices always-on), Q8_0 (tensores sensibles), Q4_0 (tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (3 ficheros, 25,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, heredado del Qwen4-35B-A3B. Incluye una capa MTP (multi-token prediction) fechada el 7 de diciembre, procedente del fichero de ISTA, que permite decodificacion especulativa con draft MTP. La cuantizacion combina tecnicas GSQ-RCO (quantization-aware) de ISTA-DASLab con una matriz de importancia de heterodoxin para las matrices de atencion y la cabeza de salida.

El proceso de "uncensoring" no es un fine-tune ni un LoRA: anade una neurona con compuerta al experto compartido de 11 capas, de modo que los 120 tensores del experto compartido se sustituyen por versiones sin censura en Q8_0 mientras el resto del tronco permanece byte a byte identico. Si se ponen a cero las neuronas anadidas, el modelo vuelve a rechazar. No se han publicado datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo, segun el uso declarado del modelo base Qwen4.
- Decodificacion especulativa mediante MTP (multi-token prediction) con parametros `--spec-type draft-mtp`, `--spec-draft-n-max 3` y `--spec-draft-p-min 0.6`.
- Ejecucion en CPU con llama.cpp b13604 o superior y modo perezoso (`--lazy-mode on`) para no cargar la tabla n-gram en memoria.
- Comportamiento sin rechazos de seguridad (abliterated), con la neurona de edicion anulable.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en servidores sin GPU: el modelo esta disenado para 2 vCPU y 16 GB de RAM, por lo que puede desplegarse en contenedores o VPS economicos donde no hay acelerador disponible.
- Prototipado de asistentes conversacionales sin censura: util para investigacion sobre comportamiento de modelos abliterated y comparacion de rechazos frente al modelo base.
- Generacion de codigo en entornos aislados: el modelo base Qwen4 esta orientado a codigo y la cuantizacion Q4_K de las proyecciones de atencion reduce el ancho de banda de memoria, adecuado para tareas de autocompletado o generacion de scripts en local.
- Evaluacion de tecnicas de cuantizacion: el repo documenta KL, coincidencia top-1 y perplejidad frente a la referencia, lo que lo convierte en un caso de estudio para validar pipelines GSQ-RCO con ediciones de abliteration.
- Decodificacion especulativa con MTP en CPU: sirve para medir el impacto real de draft MTP en latencia cuando no hay GPU, usando los parametros recomendados por el autor.
- Despliegue en Hugging Face Spaces: el autor mantiene un Space asociado con parches AVX-512 VNNI para acelerar los kernels en CPU, util como demo reproducible.
- Analisis de seguridad y red-teaming: al eliminar los rechazos y permitir reactivarlos poniendo a cero las neuronas anadidas, es adecuado para estudiar la eficacia de la edicion "diode" en modelos MoE.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Solo reporta metricas de fidelidad de la cuantizacion frente a ISTA Q3_K_XXS con la misma edicion, medidas sobre unas 4.600 fichas de wikitext, documentacion y codigo C:

| Metrica | Valor |
|---|---|
| Divergencia KL | 0,054 |
| Coincidencia en token top-1 | 91,7% |
| Perplejidad | +0,3% (dentro del ruido) |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que funciona en 2 vCPU y 16 GB de RAM; el repo ocupa 25,2 GB en disco, de los cuales la tabla n-gram (Q4_0) permanece en disco con `--lazy-mode on`.
- GPU recomendadas: no disponible; el modelo esta optimizado para CPU.
- Cabe en GPU consumer: no disponible; el diseno apunta a CPU, no a GPU.
- Opciones de despliegue: llama.cpp b13604 o superior con `llama-server -m Qwen4-35B-A3B-Uncensored-GSQ-RCO-CPU-00001-of-00003.gguf --lazy-mode on --spec-type draft-mtp --spec-draft-n-max 3 --spec-draft-p-min 0.6`. El Space del autor incluye un parche con kernels AVX-512 VNNI mas rapidos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeReCooking2/Qwen4-35B-A3B-Uncensored-GSQ-RCO-CPU-GGUF | 56,4B totales / 3B activos | no disponible | KL 0,054 y +0,3% perplejidad frente a ISTA Q3_K_XXS | apache-2.0 | Hugging Face (0 descargas) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | referencia de cuantizacion GSQ-RCO | no disponible | Hugging Face |
| heterodoxin/qwen4-35b-a3b-uncensored-safetensors | 35B / 3B activos | no disponible | edicion diode en safetensors | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: los rechazos de seguridad se han eliminado; el autor declara que el usuario es responsable del uso.
- La edicion es reversible: si se ponen a cero las neuronas anadidas, el modelo vuelve a rechazar, lo que puede afectar a la consistencia del comportamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks de razonamiento; la cuantizacion Q3_K_XXS en los expertos enrutados puede degradar tareas sensibles a precision.
- El modelo base Qwen4-35B-A3B y sus datos de entrenamiento no estan documentados en esta ficha; se desconocen sesgos, idiomas y contexto real.
- Licencia apache-2.0 declarada en el repo, pero las condiciones del modelo base y de la edicion de heterodoxin no se detallan; verificar antes de uso comercial.
- Requiere llama.cpp b13604 o superior; versiones anteriores no soportan el modo perezoso ni el draft MTP tal como se describe.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria del rendimiento.
- La tabla n-gram permanece en disco y debe leerse con `--lazy-mode on`; sin esa opcion el consumo de memoria aumenta.

## Enlaces

- Hugging Face: https://huggingface.co/WeReCooking2/Qwen4-35B-A3B-Uncensored-GSQ-RCO-CPU-GGUF
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Edicion uncensored en safetensors: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-safetensors
- Space asociado: https://huggingface.co/spaces/WeReCooking2/Qwen4-35B-A3B-Uncensored-CPU
- Parche AVX-512 VNNI: https://huggingface.co/spaces/WeReCooking2/Qwen4-35B-A3B-Uncensored-CPU/tree/main
