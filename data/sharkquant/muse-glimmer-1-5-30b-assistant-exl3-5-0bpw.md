# SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw es un modelo borrador (draft model) cuantizado en formato EXL3 a 5,0 bits por peso, publicado por SharkQuant a partir del asistente BF16 original de Meta (`meta-models/Muse-Glimmer-1.5-30B-assistant`). Su funcion no es generar respuestas finales, sino proponer tokens que el modelo objetivo Muse-Glimmer 1.5 30B (tambien en EXL3 5.0 bpw) verifica, acelerando la decodificacion especulativa mediante el mecanismo DFlash-2.

El checkpoint ocupa 1,9 GB en el Hub y sus metadatos declaran 939.537.920 parametros de pesos completos, lo que corresponde a un modelo auxiliar mucho menor que el objetivo de 30B. Se distribuye en safetensors para la libreria exllamav3 y bajo licencia Apache 2.0. Su relevancia practica es directa: permite duplicar aproximadamente el throughput de generacion del modelo objetivo en GPU Blackwell con un coste de VRAM adicional inferior a 2 GB.

La cuantizacion se realizo con ExLlamaV3 1.7.4 usando la ruta DFlash-2 sin calibracion, un objetivo de 5,0 bpw y el codebook `mul1`, con reempaquetado de pesos y actualizacion de configuracion sin entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador para decodificacion especulativa DFlash-2; arquitectura detallada no disponible) |
| Parametros totales | 939.537.920 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso configura una cache de 8.192 tokens; el borrador usa bloques de 16 posiciones y puede proponer hasta 15 tokens) |
| Tipos de cuantizacion | EXL3 a 5,0 bpw con codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo es un asistente de decodificacion especulativa basado en DFlash-2: propone hasta 15 tokens por bloque de 16 posiciones que el modelo objetivo verifica en paralelo, aceptando o rechazando cada propuesta. El checkpoint deriva del asistente BF16 original de Meta mediante conversion con ExLlamaV3 1.7.4, sin entrenamiento adicional, empleando la ruta DFlash-2 sin calibracion, cuantizacion EXL3 a 5,0 bpw y codebook `mul1`. Los pesos se reempaquetaron y la configuracion se actualizo para su uso con exllamav3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base recibio RLHF o DPO. Tampoco se detalla la arquitectura interna del borrador (numero de capas, dimensiones o atencion) mas alla de su rol como draft model emparejado con el objetivo de 30B y del uso de bloques de 16 posiciones.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa: propone hasta 15 tokens por bloque de 16 posiciones, que el modelo objetivo Muse-Glimmer 1.5 30B verifica.
- Aceleracion de inferencia: en las pruebas del autor, el par objetivo + borrador multiplica por mas de dos el throughput en completado de codigo y por 1,3-1,7 en prosa y chat.
- Compatibilidad con decodificacion greedy: el ejemplo oficial usa `GreedySampler` con `num_draft_tokens=7`.
- Integracion con exllamav3: carga mediante `Model.from_config` y `Cache` con `max_history=16`.
- No es un modelo autonomo: no genera respuestas finales por si solo, requiere el modelo objetivo y su tokenizador.
- Soporte de vision, tool calling, agentes, modo thinking o capacidades multilingues: no disponible (el autor indica que no ha evaluado vision ni uso de herramientas con este par).

## Casos de uso

- Aceleracion de inferencia en produccion con ExLlamaV3: cargar el objetivo Muse-Glimmer 1.5 30B EXL3 5.0 bpw junto a este borrador y obtener hasta 145,81 tokens/s en completado de codigo frente a 68,58 tokens/s del objetivo solo, con un coste adicional de ~1,9 GB de VRAM.
- Servidores de chat de baja latencia: en conversacion sobre Python el par alcanza 117,21 tokens/s con 7 draft tokens frente a 68,72 del objetivo solo, adecuado para servicios interactivos con batch size 1.
- Generacion de codigo asistida en IDE: el mayor incremento se observa en completado de Python (2,1x), el caso de uso mas frecuente de autocompletado en editores.
- Redaccion y completado de prosa: mejora de 68,73 a 89,52 tokens/s con 7 draft tokens, util en herramientas de escritura donde la latencia percibida importa.
- Despliegue en GPU de gama alta con VRAM ajustada: el borrador cabe en menos de 2 GB, por lo que puede convivir con el objetivo de 30B en una unica GPU (el autor lo probo en una NVIDIA RTX PRO 6000 Blackwell Server Edition).
- Evaluacion de configuraciones de decodificacion especulativa: el checkpoint permite comparar 7 frente a 15 draft tokens y medir la tasa de aceptacion (`accepted_draft_tokens`) en distintos workloads.

## Benchmarks y rendimiento

Resultados publicados por el autor: mediana de tokens por segundo en una NVIDIA RTX PRO 6000 Blackwell Server Edition, batch size 1, decodificacion greedy, 128 tokens generados por ejecucion, tres ejecuciones por prompt tras warm-up, con el mismo objetivo EXL3 5.0 bpw en las tres columnas.

| Prompt | Objetivo solo | 7 draft tokens | 15 draft tokens |
|---|---:|---:|---:|
| Completado de Python | 68,58 | 145,81 | 141,45 |
| Completado de prosa | 68,73 | 89,52 | 86,91 |
| Chat sobre Python | 68,72 | 117,21 | 116,05 |

Las 18 salidas generadas con borrador coincidieron con los token IDs del objetivo solo. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte de que los resultados pueden variar con otro hardware, muestreo, carga de trabajo o longitud de contexto, y que no ha evaluado peticiones de contexto largo, vision ni uso de herramientas.

## Requisitos de hardware

- VRAM estimada: ~1,9 GB para el borrador (tamano del repo), adicionales a la VRAM del modelo objetivo de 30B en EXL3 5.0 bpw.
- Cache: el ejemplo oficial usa 8.192 tokens de cache para ambos modelos con `max_history=16`.
- GPU probada: NVIDIA RTX PRO 6000 Blackwell Server Edition.
- Compatibilidad con GPU consumer: no disponible; el modelo requiere CUDA y ExLlamaV3, y el rendimiento medido corresponde a una GPU de servidor Blackwell.
- Despliegue: exclusivamente exllamav3 (revision 01194eba7a506a160ec9e05c8e172f2361a0b519), con PyTorch con CUDA y Hugging Face CLI para la descarga. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 89,52-145,81 tokens/s segun prompt con 7 draft tokens, frente a 68,58-68,73 tokens/s del objetivo solo.
- Latencia: no disponible (las mediciones incluyen prefill y generacion, excluyen la carga de modelos).

## Comparativa con modelos similares

No se dispone de informacion sobre otros borradores DFlash-2 o draft models comparables en la documentacion proporcionada. La unica comparacion documentada es contra el objetivo sin borrador:

| Configuracion | Tokens/s (completado Python) | Tokens/s (prosa) | Tokens/s (chat Python) | VRAM adicional |
|---|---:|---:|---:|---:|
| Objetivo solo | 68,58 | 68,73 | 68,72 | 0 GB |
| Objetivo + borrador (7 draft) | 145,81 | 89,52 | 117,21 | ~1,9 GB |
| Objetivo + borrador (15 draft) | 141,45 | 86,91 | 116,05 | ~1,9 GB |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el objetivo SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw y su tokenizador no puede generar respuestas; ambos checkpoints deben mantenerse en directorios separados.
- Dependencia de version: requiere la revision concreta de ExLlamaV3 1.7.4 (commit 01194eba7a506a160ec9e05c8e172f2361a0b519); otras versiones pueden no cargar el formato.
- Rendimiento no validado en contexto largo, vision ni tool use, segun el propio autor.
- Los benchmarks cubren solo tres prompts cortos en una unica GPU; no hay datos de escalado con batch, muestreo no greedy ni otras arquitecturas.
- En los datos medidos, 15 draft tokens rinde ligeramente peor que 7 en los tres prompts, por lo que el ajuste del numero de propuestas es sensible al workload.
- Sesgos, riesgo de alucinacion e idiomas soportados: no disponible; el borrador hereda el comportamiento del modelo base, pero no se documenta.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a `LICENSE` y `USAGE_POLICY.md` del repositorio, no incluidos en la informacion disponible, por lo que conviene revisarlos antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Modelo objetivo emparejado: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Asistente BF16 original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/tree/f8417c127ef82fd30337acd210ea2a89c9f9f65c
- ExLlamaV3 (revision usada): https://github.com/turboderp-org/exllamav3/tree/01194eba7a506a160ec9e05c8e172f2361a0b519
- Detalles de conversion: ./PROVENANCE.json (en el repositorio)
- Licencia: ./LICENSE (en el repositorio)
- Politica de uso: ./USAGE_POLICY.md (en el repositorio)
