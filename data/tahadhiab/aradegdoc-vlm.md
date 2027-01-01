# tahadhiab/aradegdoc-vlm

## Resumen

AraDegDoc-VLM-2B es un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros afinado mediante LoRA sobre Qwen/Qwen3.5-2B por el usuario tahadhiab. Su proposito es la extraccion estructurada de documentos en arabe e ingles con salida en JSON, con un enfasis explicito en la calibracion de la abstencion: el modelo debe dejar campos vacios cuando la informacion no es legible en lugar de inventarla.

La version actual, v2.1.1, incorpora un ajuste especifico para recibos termicos (puntos de venta) y una calibracion de abstencion en tres niveles que reduce la sobreextraccion en campos ilegibles del 13,04 % al 5,80 % frente a la revision v2.1.0. Los pesos se publican como adaptador PEFT en safetensors (41,65 MiB) y tambien como GGUF cuantizado (Q4_K_M y Q8_0, con proyector vision `mmproj`) para su uso con llama.cpp, Ollama y LM Studio.

Es relevante porque combina un modelo base pequeno (2B) con un objetivo muy acotado de extraccion documental y abstencion, lo que permite despliegue en movil y en entornos con VRAM limitada, con artefactos de entrenamiento reproducibles (dataset, benchmark y SDK).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model sobre Qwen/Qwen3.5-2B con adaptador LoRA (PEFT) |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B); adaptador LoRA de 41,65 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (repositorio GGUF asociado); adaptador FP16 en safetensors |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se le aplica un ajuste fino mediante LoRA, publicado como adaptador PEFT en safetensors. El pipeline es image-text-to-text: recibe imagenes de documentos junto con texto y genera salidas estructuradas. El autor publica el historial de revisiones (v2.0.1, v2.1.0 y v2.1.1) con experimentos de ablacion: la v2.1.0 aisla el entrenamiento sobre recibos termicos sinteticos y la v2.1.1 anade la calibracion L3 de abstencion.

Segun los metadatos de entrenamiento de la model card, se realizaron 5.831 exposiciones con un pico de VRAM de entrenamiento de 10,66 GB y un pico de VRAM de inferencia de 4,71 GB. No se indican el numero de tokens de entrenamiento ni la composicion detallada del dataset; se enlaza el dataset tahadhiab/aradegdoc-bench (3.130 muestras). No se especifican datos sobre RLHF ni DPO.

## Capacidades

- Extraccion estructurada de documentos en JSON en arabe e ingles.
- Comprension de imagenes de documentos, incluidos recibos termicos de punto de venta.
- OCR implicito en la conversión imagen-a-texto estructurado.
- Abstencion calibrada: el modelo deja campos vacios cuando el valor es ilegible.
- Conversacion multi-turno (tag conversational).
- Capacidad de validacion de esquema con salida estructurada (los benchmarks reportan Schema Validity).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Extraccion de datos de recibos termicos en movil: el modelo v2.1.1 esta calibrado para minimizar la sobreextraccion en campos ilegibles (OE del 5,80 % en el benchmark), lo que permite lanzar apps Android con aradockit y evitar datos falsos en papeles deteriorados.
- Digitalizacion de formularios arabes en back-office: la salida JSON estructurada con validacion de esquema (CORU Schema Validity 0,98) encaja en flujos que escriben en bases de datos.
- Procesamiento de facturas y comprobantes en entornos con poco hardware: con un pico de inferencia de 4,71 GB y pesos GGUF Q4_K_M, se puede ejecutar en portatiles o dispositivos con GPU modesta.
- Sistemas de gestion contable en paises arabofonos: el soporte nativo de arabe y la abstencion contra valores inventados reducen el riesgo de importes erroneos en conciliaciones.
- Despliegue en produccion con llama.cpp u Ollama: el repositorio GGUF con proyector `mmproj` permite inferencia local sin dependencias cloud.
- Demo y evaluacion comparativa: el Space aradegdoc-demo y el benchmark aradegdoc-bench permiten reproducir metricas antes de adoptar el modelo.

## Benchmarks y rendimiento

| Modelo / revision | test_paired KV-F1 | Overall OE | Illegible OE (puerta <=0,08) | test_paired FA | CORU Schema Validity | CORU NumErr | CORU FA |
|---|---:|---:|---:|---:|---:|---:|---:|
| v2.0.1 | 0,8871 | 0,0141 | 0,0145 | 0,0129 | 0,8400 | 0,0500 | 0,1920 |
| v2.1.0-synth-thermal | 0,8727 | 0,0316 | 0,1304 | 0,0115 | 1,0000 | 0,0208 | 0,0640 |
| v2.1.1 (main) | 0,8726 | 0,0255 | 0,0580 | 0,0115 | 0,9800 | 0,0250 | 0,1360 |

Notas del autor: la revision v2.1.1 tiene un Overall OE de 0,0255, ligeramente por encima de la puerta sintetica de 0,0200, pero 17,1 veces inferior a Qwen3.5-2B Base (0,4359) y reduce Illegible OE a menos de la mitad frente a v2.1.0. El conjunto CORU (n=50) contiene anotaciones parciales (date_iso: 3/50, total_raw: 16/50), lo que deprime los F1 absolutos. El delta de KV-F1 de v2.1.1 frente a v2.0.1 es +0,0278 (p=0,0140).

## Requisitos de hardware

- VRAM de inferencia reportada por el autor: 4,71 GB de pico.
- VRAM de entrenamiento reportada: 10,66 GB de pico.
- Recomendadas: GPU con al menos 8 GB (RTX 3060/4060, RTX 4070 en adelante); con cuantizacion Q4_K_M y modelo base 2B cabe en GPU consumer.
- En movil, la app Android aradockit (APK de 15,53 MiB) y los pesos GGUF permiten ejecucion en dispositivo, segun el ecosistema publicado.
- Despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama y LM Studio. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (metricas del benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B v2.1.1 | 2B (+LoRA) | No disponible | KV-F1 0,8726; OE 0,0255 en test_paired | Apache-2.0 | HF + GGUF + APK |
| AraDegDoc-VLM-2B v2.0.1 | 2B (+LoRA) | No disponible | KV-F1 0,8871; OE 0,0141 | Apache-2.0 | HF (revision tagueada) |
| Qwen3.5-2B Base | 2B | No disponible | Overall OE 0,4359 | Apache-2.0 | HF |
| Otros VLM de documentos arabes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La revision por defecto en `main` es v2.1.1, pero el autor recomienda v2.0.1 para maxima estrictez de abstencion en el benchmark sintetico.
- El Overall OE de v2.1.1 (0,0255) supera ligeramente la puerta sintetica de 0,0200; en entornos donde el coste de un dato inventado sea critico puede ser preferible v2.0.1.
- El conjunto CORU tiene n=50 y anotaciones parciales, de modo que sus F1 absolutos estan deprimidos y pueden no representar bien el rendimiento real.
- El modelo solo soporta arabe e ingles; otros idiomas no estan documentados.
- No se documenta longitud de contexto maxima ni rendimiento en documentos de multiples paginas.
- Riesgo de alucinacion en campos no presentes o ilegibles; la calibracion L3 reduce este riesgo pero no lo elimina.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B impone sus propios terminos, que conviene revisar.
- El repositorio pesa 3,6 GB pese a que el adaptador es de 41,65 MiB; conviene descargar solo el adaptador y su configuracion.

## Enlaces

- Modelo: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Pesos GGUF: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Dataset: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Demo: https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- SDK PyPI: https://pypi.org/project/aradockit/
- Repositorio SDK + APK: https://github.com/tahadeab-ai/aradockit
- Benchmark y reporte tecnico: https://github.com/tahadeab-ai/aradegdoc-bench
- Registro OTA: https://github.com/tahadeab-ai/edge-modelops-registry
