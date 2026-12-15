# WaveCut/Dexter-1-0.8B-NInfer-all

## Resumen

Dexter-1-0.8B-NInfer-all es un artefacto cuantizado del modelo Dexter-1 0.8B de Steelman Labs, publicado por WaveCut para su fork NInfer-all del motor de inferencia NInfer. Dexter-1 es un modelo de visión-lenguaje-acción (VLA) orientado a agentes de ordenador (*computer-use* / GUI agents): recibe una instrucción corta, una captura de pantalla y los últimos dos segundos de movimiento del cursor, y devuelve acciones de ratón como movimientos, clics, arrastres y desplazamientos.

La relevancia de este artefacto está en la latencia: el autor reporta pasos de inferencia de entre 2,8 y 29,6 ms (mediana) según GPU y cuantización, frente a los 86-91 ms del servidor PyTorch de la release original. Esto lo hace apto para control interactivo en tiempo real de escritorios y, por extensión, de entornos robóticos o de automatización. El repositorio ocupa 2,9 GB e incluye dos ficheros de pesos en formato propietario `.ninfer` (INT8 y BF16), con 0,8B parámetros y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) para computer-use; detalles internos no disponibles |
| Parametros totales | 0,8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos y activaciones, escala FP16 por 64 pesos, escala FP32 por 64 activaciones) y BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); no hay safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base SteelmanLabs/Dexter-1-0.8B ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card del artefacto cuantizado solo describe el pipeline de inferencia: el modelo consume una instrucción textual, una captura de pantalla (los benchmarks usan JPEG de 1280x800) y el historial de cursor de los últimos dos segundos, y produce logits de gesto, probabilidades de estado y coordenadas de puntero.

La innovación técnica destacable de este artefacto es la cuantización INT8 con escalas por bloque (FP16 por cada 64 pesos y FP32 por cada 64 activaciones), columnas balanceadas y códigos elegidos a partir de los segundos momentos de las entradas de cada matriz. Las normas, sesgos, tabla de posiciones y cabezas de salida se mantienen en FP32, mientras que el patch embedding, el merger y la tabla de tokens quedan en BF16. El autor reporta que el fichero INT8 se aleja del modelo original en FP32 de forma comparable al propio BF16 de la release (error medio de puntero de 0,42 px frente a 0,42 px en 51 pasos).

## Capacidades

- Control de ratón basado en pantalla: movimientos de puntero, clics, arrastres y desplazamientos a partir de una instrucción y una captura.
- Seguimiento de cursor: incorpora los últimos dos segundos de movimiento del cursor como entrada.
- Clasificación de gestos y estado: emite logits de gesto y probabilidades de estado además de las coordenadas.
- Agentes GUI de un solo paso: el modelo responde con una acción por paso; la planificación multi-paso corresponde al cliente o al servidor MCP.
- Integración con MCP: `ninfer-serve` habla el protocolo del `dexter-server` de la release, por lo que el cliente, el servidor MCP y los plugins originales conectan sin cambios.
- Inferencia en tiempo real: pasos de 2,8 a 29,6 ms según GPU y cuantización.
- Capacidades multilingües: no disponibles.
- Tool calling, visión general, audio, modo de razonamiento: no disponibles o no aplicables según la documentación.

## Casos de uso

- Automatización de escritorio en tiempo real: el modelo puede cerrar el bucle percepción-acción en menos de 30 ms en una RTX 3090 con INT8, lo que permite controlar interfaces gráficas con latencia imperceptible para el usuario.
- Agentes GUI con MCP: al ser compatible con el protocolo del `dexter-server` original, se puede sustituir el servidor PyTorch por `ninfer-serve` sin tocar el cliente ni los plugins, reduciendo la latencia de 90 ms a 13 ms en una RTX 4090.
- Testing automatizado de aplicaciones: un agente basado en Dexter-1 puede recorrer flujos de UI (formularios, menús, arrastres) validando que los controles responden, con la ventaja de que el modelo interpreta la pantalla en lugar de depender de selectores frágiles.
- Asistencia a usuarios con movilidad reducida: el modelo traduce instrucciones en lenguaje natural en movimientos de cursor precisos (error mediano de 0,10-0,29 px en los fixtures de paridad), útil para control por voz o comandos.
- Robótica y teleoperación: la etiqueta `robotics` y el pipeline asociado indican uso en entornos donde una pantalla actúa como interfaz de control; el modelo puede generar secuencias de clic y arrastre sobre paneles de control.
- Despliegue en estaciones de trabajo con GPU de consumo: con 1,2 GiB de VRAM en INT8, cabe en RTX 3090, 4090 y 5090, lo que permite ejecutar agentes GUI localmente sin depender de la nube.
- Evaluación de paridad de cuantización: los fixtures de paridad y las métricas de distancia al modelo FP32 permiten a investigadores medir el impacto de INT8 en tareas de control.

## Benchmarks y rendimiento

Tiempo por paso en milisegundos (mediana y, entre paréntesis, percentil 95) sobre 130 pasos consecutivos por WebSocket, con capturas JPEG de 1280x800:

| Escenario | RTX 3090 | RTX 4090 | RTX 5090 |
|---|---:|---:|---:|
| Pantalla nueva, INT8 | 29,6 (34,5) | 13,1 (13,9) | 11,1 (11,5) |
| Pantalla nueva, BF16 | 44,1 (48,6) | 20,5 (21,1) | 16,2 (16,6) |
| Pantalla nueva, servidor PyTorch de la release | no disponible | 90,6 (102,3) | no disponible |
| Misma pantalla, cursor movido, INT8 | 17,2 (20,7) | 7,8 (8,1) | 6,6 (6,6) |
| Misma pantalla, cursor movido, BF16 | 27,4 (33,6) | 11,9 (12,1) | 11,4 (11,4) |
| Misma pantalla, cursor movido, servidor PyTorch | no disponible | 87,0 (90,9) | no disponible |
| Misma pantalla, cursor en reposo, INT8 | 5,2 (5,3) | 2,8 (3,2) | 3,0 (3,3) |
| Misma pantalla, cursor en reposo, BF16 | 10,4 (11,0) | 4,4 (4,7) | 5,4 (5,5) |
| Misma pantalla, cursor en reposo, servidor PyTorch | no disponible | 86,7 (92,6) | no disponible |

A ritmo de un paso cada 133 ms (el del cliente de la release), con el reloj de la GPU bajando entre pasos, INT8 tarda 30,2 / 17,8 / 5,9 ms en RTX 3090, 14,3 / 8,5 / 3,4 ms en RTX 4090 y 11,2 / 6,7 / 3,2 ms en RTX 5090; el servidor PyTorch tarda 91,4 / 90,8 / 89,3 ms en RTX 4090.

Distancia al modelo de la release en FP32 (RTX 4090, medias sobre los pasos):

| Métrica | Fichero BF16 | Fichero INT8 | Release BF16 |
|---|---:|---:|---:|
| Puntero, píxeles, 51 pasos: media, mediana | 0,25; 0,10 | 0,42; 0,22 | 0,42; 0,29 |
| Puntero, píxeles, 480 pasos: media, mediana | 1,12; 0,017 | 2,56; 0,036 | 1,69; 0,026 |
| Pasos de 480 con puntero a más de 8 píxeles | 7 | 13 | 14 |
| Logits de gesto, 51 y 480 pasos | 0,023; 0,022 | 0,042; 0,038 | 0,056; 0,049 |
| Mismo gesto, 51 y 480 pasos | 51; 480 | 51; 478 | 51; 480 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en servicio: 1,2 GiB con el fichero INT8 (1,08 GiB en disco) y 1,7 GiB con el fichero BF16 (1,61 GiB en disco).
- GPU recomendadas: RTX 3090 (350 W), RTX 4090 (450 W) y RTX 5090 (575 W), todas a sus límites de potencia por defecto. Cabe en cualquier GPU de consumo con más de 2 GiB de VRAM libre, aunque las latencias reportadas corresponden a esas tres.
- Despliegue: exclusivamente mediante NInfer-all, el fork de NInfer del autor. Se puede instalar desde las releases de GitHub o ejecutar la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2,8-29,6 ms por paso en INT8 y 4,4-44,1 ms en BF16 según escenario y GPU; el servidor PyTorch de la release ronda los 86-91 ms en RTX 4090.
- Throughput: no disponible de forma explícita; a 133 ms por paso el cliente de la release opera a unas 7,5 acciones por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1-0.8B-NInfer-all (INT8) | 0,8B | no disponible | 13,1 ms/paso en RTX 4090 (pantalla nueva) | Apache-2.0 | Solo NInfer-all |
| SteelmanLabs/Dexter-1-0.8B (release, servidor PyTorch) | 0,8B | no disponible | 90,6 ms/paso en RTX 4090 | no disponible en la información | Servidor PyTorch de la release |
| Dexter-1-0.8B-BF16-ninfer-v3 | 0,8B | no disponible | 20,5 ms/paso en RTX 4090 (pantalla nueva) | Apache-2.0 | Solo NInfer-all |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de un fork: el artefacto solo funciona en NInfer-all; el NInfer upstream no lo soporta. Esto implica un riesgo de mantenimiento si el fork deja de actualizarse.
- Formato propietario: los pesos `.ninfer` no son compatibles con safetensors, GGUF ni otras herramientas estándar, lo que impide reutilizarlos fuera de NInfer-all.
- Licencia: Apache-2.0 permite uso comercial, pero la release original de Steelman Labs no declara licencia en la información disponible; conviene verificar la del modelo base antes de producción.
- Alucinación y errores de acción: en los 480 pasos de evaluación, el fichero INT8 tiene 13 pasos con el puntero a más de 8 píxeles del objetivo (frente a 7 en BF16 y 14 en la release), y 2 pasos con gesto distinto (478 de 480 correctos).
- Sensibilidad a la cuantización: el error medio de puntero en 480 pasos sube de 1,12 px (BF16) a 2,56 px (INT8), por lo que tareas de precisión fina pueden requerir el fichero BF16.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingüe ni una ventana de contexto larga.
- Dependencia de la pantalla: el modelo está entrenado sobre capturas de 1280x800 en JPEG; resoluciones o codificaciones distintas no están validadas en la información disponible.
- Sin benchmarks estándar: no hay métricas de MMLU, HumanEval ni similares que permitan comparar con modelos de lenguaje generales.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Dexter-1-0.8B-NInfer-all
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor: https://selit.ski/#contact
