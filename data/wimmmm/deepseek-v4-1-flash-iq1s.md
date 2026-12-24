# wimmmm/deepseek-v4.1-flash-iq1s

## Resumen

`wimmmm/deepseek-v4.1-flash-iq1s` es una cuantizacion community del checkpoint mixto de expertos `deepseek-ai/DeepSeek-V4.1-Flash-1017` (modelo de DeepSeek) publicada por el usuario `wimmmm`. El paquete incluye un archivo de pesos de 243,21 GiB (`deepseek41-vanilla-baked.rad`) en formato propietario de Radiance, preparado para ejecutarse sobre GPUs AMD RDNA4 (gfx1201) mediante el runtime Radiance, no sobre llama.cpp. Se trata de una conversion solo texto: se omiten los tensores de vision y de DSpark, y se desactiva la decodificacion especulativa.

Su relevancia radica en que permite levantar un modelo MoE de clase muy grande con un contexto configurado de 1.048.576 tokens sobre hardware de consumo profesional AMD (probado con 4 x Radeon AI PRO R9700 de 32 GiB y 251 GiB de RAM de sistema), combinando cuantizacion agresiva de los expertos enrutados con tiering en disco y en memoria host. La cuantizacion no altera el comportamiento del modelo (sin abliteracion), aunque el autor advierte de que la cuantizacion puede cambiar las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), conversion solo texto del checkpoint oficial |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configurado) |
| Tipos de cuantizacion | UD-IQ1_S e IQ2_XXS en expertos enrutados; Q6_K, Q5_K y Q8_0 en atencion y expertos compartidos; Q6_K en embeddings y cabeza de salida; IQ4_NL en Engram |
| Idiomas soportados | no disponibles (no se documentan en la model card) |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propietario de Radiance), 243,21 GiB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts. El autor no describe el entrenamiento del modelo base, sino la conversion: `rad-convert` (Radiance 2.4.1) transformo el tronco FP8 y los expertos MXFP4 del checkpoint oficial mediante una matriz de importancia especifica de release (tomada de `unsloth/DeepSeek-V4.1-Flash-1017-GGUF`). Las estadisticas de gate y up se fusionaron y las entradas de capa se difundieron a nombres por experto.

La cuantizacion es mixta: entre los expertos enrutados, 34 capas gate/up y 20 capas down usan IQ1_S, mientras que las 6 capas gate/up restantes y 20 capas down usan IQ2_XXS. Atencion y expertos compartidos combinan Q6_K, Q5_K y Q8_0, con algunos tensores pequenos mantenidos en coma flotante. Los embeddings y la cabeza de salida estan en Q6_K y el modulo Engram en IQ4_NL, con tablas hash derivadas del tokenizador y la configuracion correspondientes. La plantilla de chat minima se reconstruyo en el fork de Radiance: no implementa toggle de razonamiento ni llamadas a herramientas, y deja el razonamiento al template embebido y al runtime. Vision y DSpark se omiten, por lo que no hay decodificacion especulativa. Tambien se aplico un parche local que desactiva la correccion del router de vision (`rc.vl = 0`).

## Capacidades

- Generacion de texto en ingles y probable soporte multilingue heredado del modelo base (no documentado en la ficha).
- Razonamiento mediante plantilla embebida, sin toggle explicito de modo pensamiento.
- Contexto largo configurable de hasta 1.048.576 tokens (con evidencia empirica limitada: una prueba needle de 100.000 tokens paso en el fork).
- Sin soporte de tool calling ni function calling en la plantilla de chat.
- Sin capacidades de vision (tensores omitidos en la conversion).
- Sin decodificacion especulativa (`num-speculative-tokens: 0`).
- Servidor compatible con API estilo OpenAI (`/v1/chat/completions`) via Radiance.

## Casos de uso

- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto configurado, el modelo puede ingerir libros tecnicos, contratos o expedientes completos en una sola peticion, aunque la fiabilidad de recuperacion a 1M no esta demostrada empiricamente (solo se valido a 100k).
- Analisis de codigo sobre repositorios completos: el contexto amplio permite pasar varios modulos o un proyecto pequeno, util para revisiones de seguridad o generacion de documentacion; sin tool calling, la integracion debe hacerse mediante prompts encadenados desde el cliente.
- Asistencia en investigacion con hardware AMD: es una de las pocas rutas documentadas para ejecutar un MoE de gran escala en GPUs RDNA4 con ROCm, empleando tiering de expertos en disco y pool de memoria host.
- Laboratorios con presupuesto de VRAM limitado: con 4 x 32 GiB de VRAM, 251 GiB de RAM y 200 GB de host pool, sirve como banco de pruebas para evaluar cuantizaciones IQ1/IQ2 frente al modelo FP8 original.
- Despliegue en nodos privados sin GPU NVIDIA: el stack Radiance + Podman + ROCm ofrece una alternativa a vLLM/TGI para entornos con GPUs AMD y aislamiento por contenedor.
- Evaluacion comparativa de cuantizaciones: el paquete incluye hashes SHA-256 y scripts de verificacion, util para estudios de reproducibilidad sobre el impacto de IQ1_S frente al checkpoint oficial.
- Generacion de texto por lotes (hasta 4 secuencias activas concurrentes) en tareas offline como clasificacion, resumen o extraccion sobre corpus medianos, donde el throughput agregado priman sobre la latencia individual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pruebas de humo: la ejecucion a 1M de contexto fallo al menos la sonda de velocidad de entrenamiento (se esperaba 120); en pruebas previas con contexto mas corto se obtuvieron 6/8 respuestas limpias y dos con ruido. Tambien se menciona una prueba needle de 100.000 tokens superada en el fork. No hay numeros de MMLU, HumanEval, GSM8K ni similares.

Datos de ejecucion medidos el 2026-12-08 en 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB), 251 GiB de RAM y 96 nucleos de CPU, con TP4, cache KV en FP8, host pool de 200.000 MiB y hasta 4 secuencias activas: la ficha describe throughput agregado en una unica ejecucion con generacion greedy y hasta 128 tokens por peticion, pero la informacion proporcionada no incluye las cifras concretas (el texto se corta).

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica una estimacion cerrada; la configuracion probada usa 4 GPUs de 32 GiB con tiering en disco (`weights-disk-tier: true`) y pool de memoria host de 200.000 MiB.
- GPU recomendadas: 4 x Radeon AI PRO R9700 (gfx1201, 32 GiB) es la configuracion de referencia; el runtime esta orientado a RDNA4 con ROCm.
- Cabida en GPU de consumo: no documentada; el paquete de 243,21 GiB no cabe en una unica GPU de consumo, y no se describen configuraciones alternativas.
- Espacio en disco: al menos 244 GiB para el modelo, mas cache y espacio de runtime.
- Opciones de despliegue: Radiance (unico runtime soportado, imagen `quay.io/wvdschel/radiance:bakon-ds41-novl-b8542e34455d`), via Podman con acceso a `/dev/kfd` y `/dev/dri`. No apto para llama.cpp, Ollama, vLLM ni TGI.
- Memoria del host: la configuracion de ejemplo requiere 251 GiB de RAM y `ulimit memlock=-1`; el servicio Podman debe permitir suficiente memoria bloqueada.
- Latencia y throughput: no disponibles en la informacion proporcionada (el apartado de la model card se corta antes de las cifras); se sabe que con 8 peticiones concurrentes y 4 secuencias maximas hay encolamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Tamaño en disco | Licencia | Runtime |
|---|---|---|---|---|---|
| `wimmmm/deepseek-v4.1-flash-iq1s` | Cuantizacion UD-IQ1_S de `DeepSeek-V4.1-Flash-1017`, solo texto | 1.048.576 | 243,21 GiB | MIT | Radiance |
| `deepseek-ai/DeepSeek-V4.1-Flash-1017` | Modelo base MoE (tronco FP8, expertos MXFP4) | no disponible | no disponible | no disponible | no disponible |
| `unsloth/DeepSeek-V4.1-Flash-1017-GGUF` | Cuantizaciones GGUF del mismo modelo | no disponible | no disponible | no disponible | llama.cpp y otros |

No hay datos de rendimiento ni equivalencia de calidad documentados en la informacion disponible que permitan una comparacion numerica entre estas variantes.

## Limitaciones y advertencias

- Cuantizacion IQ1_S muy agresiva en parte de los expertos: puede degradar la calidad y modificar las salidas respecto del checkpoint oficial, tal como indica el propio autor.
- Sin soporte de tool calling ni de toggle de razonamiento en la plantilla de chat; los benchmarks historicos se hicieron con respuestas directas, por lo que el impacto de la plantilla minimal en tareas agenticas no esta caracterizado.
- La prueba a 1M de contexto fallo al menos una sonda de velocidad; solo esta documentada una prueba needle de 100.000 tokens. No debe asumirse fiabilidad de recuperacion a 1M.
- En pruebas previas de humo se obtuvieron 6/8 respuestas limpias y dos con ruido; no hay evaluaciones estandarizadas.
- Requiere el fork de Radiance `ds41-novl` con el parche local (`rc.vl = 0`), cuya rama no tiene URL publica verificada: riesgo de reproducibilidad.
- El ejemplo de despliegue usa `--privileged`, `--network host` y acceso a `/dev/kfd` y `/dev/dri`, sin autenticacion en localhost; no es un despliegue seguro para entornos compartidos.
- Un unico runtime funciona (no llama.cpp/Vulkan), con una solo imagen de contenedor probable: baja portabilidad.
- La descarga debe verificarse con el SHA-256 indicado para detectar corrupcion.
- No se documentan sesgos, idiomas soportados ni limitaciones linguisticas; al no estar disponibles, no pueden evaluarse.
- Licencia MIT, pero las condiciones y avisos del modelo base no figuran en la informacion disponible; verificar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/wimmmm/deepseek-v4.1-flash-iq1s
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Matriz de importancia (GGUF): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Rama WIP de baKon: https://codeberg.org/bakon/radiance/src/branch/deepseek41-wip
- Imagen de contenedor: https://quay.io/repository/wvdschel/radiance?tab=tags
