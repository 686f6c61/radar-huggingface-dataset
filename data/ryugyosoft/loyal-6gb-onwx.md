# ryugyosoft/Loyal-6GB-onwx

## Resumen

Loyal-6GB-onwx es una conversión del modelo Loyal 6GB de LoyalAI (a su vez derivado de Qwen3.8-27B) preparada por ryugyosoft para su ejecución en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. Se trata de un modelo de lenguaje de 27.000 millones de parámetros con pesos mayoritariamente ternarios (-1, 0, +1) pensado para asistencia en local sobre PC de consumo: seguir instrucciones, invocar herramientas correctamente y completar tareas de varios pasos.

El valor de esta ficha radica en que el paquete no contiene solo pesos: incluye programas NPU compilados (xclbin e instrucciones) y los blobs reordenados para que los motores de IA de la NPU lean las matrices ternarias directamente. La arquitectura combina capas DeltaNet con compuertas y capas de atención, con una ventana de contexto máxima de 262.144 tokens. El repositorio ocupa 8,3 GB porque almacena los pesos en un formato de unos 2,1 bits por parámetro, en lugar del empaquetado de 1,69 bits del GGUF original.

La relevancia actual es doble: por un lado, es una muestra de cuantización ternaria extrema (2 bits) aplicada a un modelo de 27B; por otro, demuestra un flujo de despliegue alternativo a GPU, apoyado en aceleradores NPU integrados en portátiles y mini-PC con Ryzen AI 300 y Ryzen AI Max. La licencia Apache-2.0 permite uso comercial, aunque la conversión no es oficial de Loyal AI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas DeltaNet con compuertas (Gated DeltaNet) + capas de atención; pesos ternarios; base Qwen3.5/Qwen3.8-27B |
| Parametros totales | 27.000 millones (27B), según el modelo base |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | Ternaria 2 bits (aprox. 2,1 bits/parámetro en NPU); LM head en Q3_K; embeddings en Q2_K; caché KV int8 con rotación Hadamard; GGUF original de 1,69 bits |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Blobs binarios propios de onwx (`blobs/L*.wgt`, `head.q3k`, `embed.q2k`, `*.st`, `*.pf`) + planes NPU (`plans/`, xclbin) + `tokenizer.json` |
| Modelo base | LoyalAI/loyal-6gb (origen: Qwen/Qwen3.8-27B) |
| Aplicación requerida | onwx 2.4.0 o superior |
| Tamaño del repositorio | 8,3 GB |
| Memoria en ejecución | Aprox. 8,4 GB + unos 34 MB por cada 1k tokens de contexto |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del 27B base: una combinación de capas Gated DeltaNet (un mecanismo de estado recurrente con estado lineal) y capas de atención estándar, con pesos ternarios en la práctica totalidad de las matrices. Durante la generación token a token, 16 motores de IA de la NPU calculan el producto matriz-vector, de los cuales 8 atienden capas DeltaNet y 4 capas de atención. El prellenado de prompts de 256 tokens o más se realiza en bloques de 1.024 o 2.048 tokens usando los 32 motores NPU, con bloques de coma flotante (bfp16) en las unidades matriciales y expansión de los pesos ternarios a bfp16 justo antes de cada capa (lo que añade unos 0,5 GB de memoria). Las capas DeltaNet usan forma paralela por chunks y la atención usa FlashAttention con caché int8; la diferencia frente al procesado token a token se mide en una KL de unos 0,002.

El LM head no es ternario: se almacena en Q3_K y se resuelve en dos fases, un tamizado con una aproximación ternaria creada con GPTQ que reduce a 512 candidatos y un recálculo exacto en CPU con AVX-512 sobre esos 512 candidatos. La divergencia medida frente al cálculo completo con los pesos originales es KL media 0,002 y coincidencia del top-1 en las 200 posiciones medidas. Las claves y valores de atención se rotan con matrices de Hadamard por cabeza antes de cuantizarse a int8 (KL 0,0003). Los embeddings (Q2_K) se leen de disco. No crea una cabeza MTP, por lo que no existe decodificación especulativa. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; sí se indica que esta es la primera checkpoint y que Loyal AI continúa entrenándolo.

## Capacidades

- Generación de texto en japonés e inglés, con soporte de modo de razonamiento (etiquetas think) y uso de herramientas (tool calling).
- Ejecución de tareas agénticas y razonamiento de varios pasos: el modelo base destaca en seguimiento de instrucciones y llamadas a funciones (IFBench 75,9, BFCL v4 75,0, τ³-bench 84,2).
- Procesado de contexto largo de hasta 262.144 tokens, aunque con mayor latencia a medida que crece la entrada.
- Prellenado eficiente de prompts largos en NPU (unos 260-310 tokens/s en Ryzen AI Max+ 395).
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8100/v1`, consumible desde código Python con el cliente oficial.
- Interfaz de chat en la aplicación onwx con parámetros recomendados (temperatura 1,0, top-p 0,95, top-k 20, penalización de aparición 1,5).
- Sin capacidades de visión: no procesa imágenes. No se mencionan capacidades de audio.

## Casos de uso

- Asistente personal en portátil o mini-PC con Ryzen AI: el modelo corre en la NPU sin ocupar la GPU ni el 8,4 GB completos en RAM, lo que permite usar la máquina para otras tareas mientras responde. Adecuado por su bajo consumo y su enfoque en seguimiento de instrucciones.
- Automatización de herramientas locales (gestión de archivos, calendarios, consultas a APIs): el modelo base obtiene 75,0 en BFCL v4 y 75,9 en IFBench, métricas directamente ligadas a la generación correcta de llamadas a funciones en flujos de varios pasos.
- Atención al cliente en japonés e inglés con contextos largos: la ventana de 262.144 tokens permite arrastrar historiales extensos o documentación de producto, a costa de un prellenado más lento (unos 12 s por cada 4.000 tokens).
- Análisis de documentos extensos en local: el prellenado por bloques de 1.024/2.048 tokens en los 32 motores NPU procesa entradas largas a unos 260-310 tokens/s, viable para informes de decenas de miles de tokens sin salir del equipo.
- Prototipado de agentes con API compatible con OpenAI: el servidor local en el puerto 8100 permite integraciones con frameworks existentes cambiando la base URL, sin dependencias de nube.
- Despliegue en flotas de portátiles corporativos con Ryzen AI 300: al no requerir GPU dedicada, el mismo paquete (8,3 GB) se distribuye en equipos con 16 GB o más de RAM y Windows 11, con los requisitos de onwx 2.4.0 y drivers NPU 32.0.203 o superiores.
- Generación asistida en entornos con redes aisladas: el modelo y los programas NPU se descargan una sola vez y la inferencia es completamente local, sin tráfico saliente tras la instalación.

## Benchmarks y rendimiento

Resultados del modelo base Loyal 6GB (LoyalAI/loyal-6gb) según la model card, comparados con el modelo ternario de 27B Bonsai 2.5:

| Benchmark | Loyal 6GB | Bonsai 2.5 27B |
|---|---|---|
| IFBench | 75,9 | 71,0 |
| BFCL v4 | 75,0 | 67,2 |
| τ³-bench | 84,2 | 73,9 |

Mediciones de inferencia de esta conversión en Ryzen AI Max+ 395 (onwx 2.4.0, Windows):

| Métrica | Valor |
|---|---|
| Carga de prompt (1.000 tokens) | Aprox. 3,6 s |
| Carga de prompt (2.000 tokens) | Aprox. 6,6 s |
| Carga de prompt (4.000 tokens) | Aprox. 12 s |
| Prellenado sostenido | Aprox. 260-310 tok/s |
| Generación | Aprox. 7,0 tok/s (Ubuntu: aprox. 6,9 tok/s) |
| Carga del modelo | Aprox. 3 s (sin compilación) |
| Descarga | 8,3 GB |

No se han publicado resultados de benchmarks genéricos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador obligatorio: NPU XDNA2 de AMD Ryzen AI. Series compatibles: Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395), con 32 motores de IA.
- Memoria: 16 GB de RAM o más; el modelo ocupa aproximadamente 8,4 GB más unos 34 MB por cada 1.000 tokens de contexto (la expansión a bfp16 añade unos 0,5 GB durante el prellenado).
- Sistema operativo: Windows 11 con driver NPU de AMD, versión 32.0.203 o posterior (verificado). Ubuntu es experimental y requiere el driver amdxdna y XRT.
- No es ejecutable en GPU NVIDIA o AMD dedicadas ni en CPU: el paquete depende de planes NPU compilados y de pesos en el orden de lectura de los motores XDNA2. No se dispone de opciones vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Despliegue: instalación de la aplicación onwx 2.4.0 o superior (Windows mediante script PowerShell; Ubuntu mediante `curl ... | bash`) y descarga del modelo desde la pestaña de modelos.
- Latencia y throughput estimados: 7,0 tok/s de generación y 260-310 tok/s de prellenado en Ryzen AI Max+ 395; el modo de energía estándar reduce el reloj de la NPU y ralentiza la ejecución en torno a un 20 % (ajustable con `C:\Windows\System32\AMD\xrt-smi.exe configure --pmode performance`).
- Contención: si las funciones de IA de Copilot+ en Windows ocupan la NPU, la inferencia se ralentiza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Ejecución | Rendimiento (IFBench / BFCL v4 / τ³-bench) |
|---|---|---|---|---|---|
| Loyal-6GB-onwx | 27B, ternario 2 bits | 262.144 | Apache-2.0 | NPU XDNA2 (onwx) | Resto del modelo base: 75,9 / 75,0 / 84,2 |
| Loyal 6GB (LoyalAI/loyal-6gb) | 27B, ternario; GGUF 6,2 GB (1,69 bits) | No disponible | Apache-2.0 | GPU/CPU según GGUF | 75,9 / 75,0 / 84,2 |
| Bonsai 2.5 27B | 27B, ternario | No disponible | No disponible | No disponible | 71,0 / 67,2 / 73,9 |
| Qwen3.8-27B (modelo origen) | 27B, precisión completa | No disponible | No disponible | GPU | No disponible |

La comparativa más directa es con Loyal 6GB original, del que hereda calidad y licencia: la conversión empaqueta más bytes (8,3 GB frente a 6,2 GB del GGUF) para adaptarse a la NPU y sacrifica la portabilidad a GPU a cambio de ejecución local sin GPU dedicada. Frente a Bonsai 2.5 27B, el modelo base Loyal gana en las tres métricas publicadas.

## Limitaciones y advertencias

- Restricción hardware severa: solo funciona en NPUs XDNA2 de AMD Ryzen AI; no hay rutas de despliegue alternativas en este repositorio.
- Idiomas limitados a japonés e inglés; no se documenta el comportamiento en castellano.
- Sin visión y sin audio; el modelo no procesa imágenes.
- Riesgo de alucinación habitual en modelos de 2 bits: la cuantización ternaria agresiva y la aproximación del LM head (KL medio 0,002 frente a los pesos exactos) introducen degradación acumulada que debe evaluarse por caso de uso.
- La penalización de aparición recomendada (1,5) puede degradar tareas que repiten tokenos: nombres, identificadores o código; en esos casos debe reducirse hacia 0.
- El modelo base está en su primera checkpoint y sigue en entrenamiento según FondAI, lo que implica posible inestabilidad o regresiones.
- La conversión no es oficial de FondAI; LoyaL AI ha publicado ajustes de muestreo recomendados que conviene respetar.
- Consumo de disco y descarga elevados (8,3 GB) pese al nombre "6GB" del modelo original.
- Ubuntu es experimental y requiere driver amdxdna y XRT; el soporte principal es Windows 11.
- La licencia Apache-2.0 permite uso comercial, pero los términos de los modelos origen (LoyalAI/loyal-6gb y Qwen) deben verificarse para cumplimiento.
- No hay decodificación especulativa (sin cabeza MTP), lo que limita el throughput de generación a 7 tok/s.
- La contención de la NPU con las funciones de IA del sistema (Copilot+) puede reducir el rendimiento sin aviso.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ryugyosoft/Loyal-6GB-onwx
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Modelo base Loyal 6GB: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo origen Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- README en inglés del modelo: https://huggingface.co/ryugyosoft/Loyal-6GB-onwx/blob/main/README_en.md
- Script de instalación de onwx para Windows: https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
