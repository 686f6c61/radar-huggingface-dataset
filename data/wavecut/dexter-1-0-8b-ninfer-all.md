# WaveCut/Dexter-1-0.8B-NInfer-all

## Resumen

Dexter-1 0.8B es un modelo de visión-lenguaje-acción (VLA) de 0,8B parámetros desarrollado por Steelman Labs y empaquetado por WaveCut para su motor de inferencia NInfer-all. El modelo recibe una instrucción corta, una captura de pantalla y la posición del cursor de los últimos dos segundos, y devuelve acciones discretas: movimientos de ratón, clics, arrastres y desplazamientos. Está pensado para computer use y agentes de interfaz gráfica (GUI agents), con un enfoque en bucle cerrado de baja latencia.

El repositorio publica dos checkpoints `.ninfer`: uno en INT8 (recomendado) y otro en BF16. Según la model card, en una RTX 4090 la inferencia INT8 completa un paso en 13,1 ms de mediana cuando la pantalla cambia, frente a 90,6 ms del servidor PyTorch oficial de Steelman Labs. Esta reducción de latencia es lo que permite operar a un ritmo de paso de 133 ms.

La relevancia actual es de infraestructura: el modelo solo funciona con NInfer-all 2026-12-17.1 o superior, pero `ninfer-serve` implementa el protocolo del `dexter-server` de la release original, de modo que el cliente, el servidor MCP y los plugins existentes conectan sin modificaciones. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SteelmanLabs/Dexter-1-0.8B de tipo VLA; detalles internos no publicados en la ficha) |
| Parametros totales | 0,8B (según el nombre del checkpoint; desglose no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada multimodal: instrucción + captura de pantalla + cursor de los últimos dos segundos) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, escala FP16 por cada 64 pesos, escala FP32 por cada 64 activaciones) y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (binario propietario de NInfer-all), variantes `Dexter-1-0.8B-INT8-ninferall-v4.ninfer` (1,08 GiB) y `Dexter-1-0.8B-BF16-ninferall-v4.ninfer` (1,61 GiB) |

## Arquitectura y entrenamiento

No se publica en la información disponible el detalle de la arquitectura interna ni los datos de entrenamiento. La model card indica únicamente que el checkpoint deriva de la revisión `af3ca1d2` de SteelmanLabs (18 de diciembre de 2026), que el modelo consume tres modalidades (instrucción textual, imagen de pantalla y trayectoria del cursor de los dos segundos previos) y que produce acciones de ratón y teclado. Por la nomenclatura de la publicación de WaveCut, la arquitectura contiene al menos componentes de patch embedding, fusionador (merger) y tabla de tokens de posición; en ambos ficheros esos módulos se almacenan en BF16, mientras que normas, sesgos, tabla de posiciones y cabezas de salida permanecen en FP32.

En cuanto a la cuantización, el fichero INT8 equilibra las columnas de cada matriz y selecciona los códigos a partir de los segundos momentos de las entradas de la matriz. La ficha reporta una comparación de fidelidad frente al modelo en FP32: con 51 pasos de paridad, el error medio del puntero en píxeles es de 0,42 (mediana 0,22) para INT8 y de 0,25 (mediana 0,10) para BF16, igualando en ese caso al run BF16 oficial (0,42 / 0,29). No se indica si hubo RLHF, DPO ni proceso de ajuste posterior.

## Capacidades

- Interpretación conjunta de una instrucción en lenguaje natural y una captura de pantalla (1280x800 en las pruebas de la ficha).
- Generación de acciones de ratón: movimiento del puntero, clic, arrastre y desplazamiento.
- Emisión de un estado de paso `complete` o `impossible` cuando la probabilidad del modelo alcanza 0,6.
- Integración en agentes GUI multi-paso mediante el protocolo de `dexter-server`, con cliente y servidor MCP existentes.
- Uso potencial en robótica (etiqueta `pipeline_tag: robotics` en el repositorio).
- Multilingüismo: no disponible en la información publicada.
- Vision general, audio, tool calling y razonamiento explícito: no disponible / no se documentan.

## Casos de uso

- Automatización de escritorios y tareas administrativas: el modelo traduce una instrucción corta ("abre el archivo X y guarda como Y") en movimientos y clics sobre la pantalla actual, y con 13,1 ms de mediana por paso en RTX 4090 permite reaccionar dentro de un bucle de 133 ms.
- Agentes de operación en interfaces heredadas: aplicaciones sin API de automatización (ERC, ERP de escritorio) pueden manejarse con el cliente y los plugins de la release original de Dexter, que conectan con `ninfer-serve` sin cambios.
- Verificación de accesibilidad: el modelo informa de `impossible` cuando la tarea no puede cumplirse con lo visible en pantalla, lo que sirve como comprobación previa a cualquier acción destructiva.
- Guiado de cursor en estaciones de trabajo industriales o robots colaborativos: el repositorio está etiquetado como `robotics` y el modelo consume la trayectoria reciente del cursor, lo que encaja en la bucle de control de manipulación con interfaz gráfica.
- Bucle cerrado en entornos con presupuesto de cómputo reducido: la variante INT8 ocupa 1,2 GiB de VRAM durante el servicio, por lo que cabe junto a otros modelos en una RTX 3090, 4090 o 5090.
- Testing de pipelines MCP: el modelo puede sustituir al servidor PyTorch oficial en pruebas de integración y evaluación de plugins MCP, con mayor frecuencia de paso.
- Investigación en modelos VLA: el par de ficheros (INT8 y BF16) permite medir deriva por cuantización con las métricas de puntero en píxeles que publica la ficha.

## Benchmarks y rendimiento

La model card publica tiempos por paso (mediana y percentil 95 entre paréntesis, en milisegundos, sobre 130 pasos consecutivos por WebSocket con capturas JPEG de 1280x800), no métricas estándar de MMLU, HumanEval o GSM8K.

| Escenario | RTX 3090 | RTX 4090 | RTX 5090 |
|---|---:|---:|---:|
| Nueva pantalla, INT8 | 29,6 (34,5) | 13,1 (13,9) | 11,1 (11,5) |
| Nueva pantalla, BF16 | 44,1 (48,6) | 20,5 (21,1) | 16,2 (16,6) |
| Nueva pantalla, servidor PyTorch de la release | no disponible | 90,6 (102,3) | no disponible |
| Misma pantalla, cursor movido, INT8 | 17,2 (20,7) | 7,8 (8,1) | 6,6 (6,6) |
| Misma pantalla, cursor movido, BF16 | 27,4 (33,6) | 11,9 (12,1) | 11,4 (11,4) |
| Misma pantalla, cursor en reposo, INT8 | 5,2 (5,3) | 2,8 (3,2) | 3,0 (3,3) |
| Misma pantalla, cursor en reposo, BF16 | 10,4 (11,0) | 4,4 (4,7) | 5,4 (5,5) |

Además, la ficha reporta que a un ritmo de paso de 133 ms la frecuencia de la GPU cae entre pasos, y los tiempos INT8 suben a 30,2, 14,3 y 11,2 ms en 3090, 4090 y 5090 para pantalla nueva, y a 5,9, 3,4 y 3,2 ms con el cursor en reposo. El servidor PyTorch de la release marca 91,4, 90,8 y 89,3 ms en la RTX 4090 en esas mismas condiciones.

Fidelidad frente a FP32 (media y mediana del error del puntero en píxeles, RTX 4090):

| Metrica | BF16 fichero | INT8 fichero | Release BF16 |
|---|---:|---:|---:|
| 51 pasos: media, mediana | 0,25, 0,10 | 0,42, 0,22 | 0,42, 0,29 |
| 480 pasos: media, mediana | 1,12, 0,017 | 2,56, 0,036 | 1,69, 0,02 |

## Requisitos de hardware

- VRAM durante el servicio: 1,2 GiB con el fichero INT8 (1,08 GiB de pesos) y 1,7 GiB con el BF16 (1,61 GiB de pesos).
- GPU medidas en la ficha: RTX 3090 (350 W), RTX 4090 (450 W) y RTX 5090 (575 W), todas a límite de potencia por defecto. El modelo cabe en cualquier GPU consumer con al menos 2 GiB de VRAM libre.
- Despliegue: exclusivamente mediante NInfer-all 2026-12-17.1 o posterior (`ninfer-serve`), con binarios para Linux y Windows o las imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` (esta última para Pascal y Volta). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: entre 2,8 ms (cursor en reposo, RTX 4090, INT8) y 44,1 ms (pantalla nueva, RTX 3090, BF16); ver tabla de benchmarks.
- Throughput: no publicado como cifra de pasos por segundo; equivale a un paso cada 11-13 ms en RTX 4090/5090 con INT8 en pantalla nueva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de paso | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dexter-1 0,8B NInfer-all INT8 (este) | 0,8B | no disponible | 13,1 ms en RTX 4090, pantalla nueva | `.ninfer` | Apache 2.0 | Hugging Face, requiere NInfer-all |
| Dexter-1 0,8B BF16 NInfer-all (este) | 0,8B | no disponible | 20,5 ms en RTX 4090, pantalla nueva | `.ninfer` | Apache 2.0 | Hugging Face, requiere NInfer-all |
| Dexter-1 0,8B original (SteelmanLabs) | 0,8B | no disponible | 90,6 ms en RTX 4090, pantalla nueva (medido con el servidor de la release en la ficha de WaveCut) | PyTorch | no disponible en esta ficha | Hugging Face (SteelmanLabs/Dexter-1-0.8B) |
| Otros modelos VLA de 0,8B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información disponible alternativas de modelos VLA o de computer use de la misma escala con datos publicados en esta ficha.

## Limitaciones y advertencias

- Dependencia del entorno de ejecución: los ficheros solo cargan en NInfer-all 2026-12-17.1 o superior; no son portables a vLLM, llama.cpp, Transformers estándar ni otros runners sin conversión.
- Deriva por cuantización: el fichero INT8 empeora el error medio del puntero en píxeles respecto a BF16 (0,42 frente a 0,25 en los 51 pasos de paridad; 2,56 frente a 1,12 en los 480 pasos). En entornos con precisión de clic crítica, usar la variante BF16.
- Sesgos conocidos, alucinación e idiomas: la model card no documenta sesgos, tasas de alucinación ni idiomas soportados; la ausencia de esta información obliga a validar en el dominio de uso antes de producción.
- Tarea muy restringida: el modelo devuelve acciones de ratón y teclado sobre lo visible en la captura; no se documenta razonamiento abierto ni tool calling, y las tareas imposibles se marcan como `impossible` con umbral de probabilidad de 0,6, por lo que puede rechazar falsamente tareas viables.
- Coste de entorno: la cuantización INT8 requiere el binario de NInfer-all, que el autor mantiene con fondos propios y anuncia una petición de patrocinio, lo que supone un riesgo de mantenimiento a largo plazo.
- Licencia Apache 2.0: permite uso comercial con atribución; sin embargo, el uso combinado con el runtime NInfer-all debe atenderse a su propia licencia, no detallada en la ficha.
- Idiomas: no disponible en la ficha, de modo que la cobertura multilingüe de las instrucciones no puede asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Dexter-1-0.8B-NInfer-all
- Modelo base SteelmanLabs/Dexter-1-0.8B: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor (patrocinio): https://selit.ski/#contact
