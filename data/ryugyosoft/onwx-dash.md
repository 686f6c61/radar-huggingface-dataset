# ryugyosoft/onwx-dash

## Resumen
onwx' (onwx-dash) es una aplicación de inferencia local para equipos AMD Ryzen AI que combina la GPU Radeon integrada con la NPU XDNA2 para acelerar la carga de prompt y ejecutar modelos GGUF de gran tamaño. Desarrollada por ryugyosoft, está orientada a Ryzen AI Max (Strix Halo, Radeon 8060S/8050S) y Ryzen AI 300 (Radeon 890M/880M) en Windows y Linux, e incluye interfaz de chat, API compatible con OpenAI y gestión de modelos desde la bandeja del sistema.

Su característica más destacable es la inferencia distribuida por USB4: dos equipos Ryzen AI Max pueden repartir por capas un único modelo y calcular en paralelo, intercambiando las sumas parciales por detrás del cómputo. Con dos máquinas de 128 GB se han ejecutado modelos de hasta 748B parámetros (DeepSeek V4.1 Flash, 301 GB en cuantización) con generación de 42-63 tok/s y contexto de hasta 1.048.576 tokens en la versión 2.7.1.

El repositorio tiene 4,4 GB y licencia Apache 2.0. No se trata de un modelo de pesos en sí, sino del software y la documentación que habilitan la ejecución de modelos de terceros (Meta Muse Glimmer, Mistral 5, DeepSeek V4.1, MiniMax M3.1, Nemotron 3.5) sobre hardware consumer de AMD mediante tensor-parallel por USB4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de inferencia sobre llama.cpp y motor propio para DeepSeek (gufo-org); ejecuta modelos Transformer densos y MoE GGUF |
| Parametros totales | no disponible (depende del modelo gestionado; soporta desde ~22 GB hasta 301 GB en GGUF) |
| Parametros activos | no disponible (los modelos MoE gestionados tienen activaciones de 16B-24B por token, p. ej. DeepSeek V4.1 Flash: 16B activos de 748B) |
| Longitud de contexto | Hasta 1.048.576 tokens (versión 2.2, modelo DeepSeek V4.1 Flash); 65.536 tokens en MiniMax M3.1 Flash |
| Tipos de cuantizacion | GGUF: Q4_K, UD-Q2_K_XL, UD-IQ2_XXS, IQ2_M; operaciones int8 experimentales en matrices para verificación de borrador (DFlash-2) |
| Idiomas soportados | no disponible (la documentación está en japonés e inglés; no se declara lista de idiomas del software) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cargados por llama.cpp y por el motor gufo para DeepSeek) |

## Arquitectura y entrenamiento
onwx' es un runtime de inferencia, no un modelo entrenado; por tanto no tiene datos de entrenamiento propios. Distribuye el cómputo de un GGUF entre GPU Radeon y NPU XDNA2, y en modo de dos equipos aplica un esquema tensor-parallel en el que cada PC mantiene la mitad de las capas y ambos calculan simultáneamente. Esta arquitectura contrasta con la división por capas de llama.cpp RPC, donde un equipo espera al otro y la generación resulta más lenta que en una sola máquina.

Entre las innovaciones técnicas documentadas figuran: la ocultación del intercambio de sumas parciales tras el cómputo mediante hilos dedicados; dos modos de transporte USB4 (TCP/IP y conexión directa con el módulo de kernel onwxtp que combina dos cables); la lectura bajo demanda de tablas Engram desde el SSD del equipo principal para DeepSeek V4.1 Flash; y, desde la versión 2.9, la verificación agrupada de borradores especulativos DFlash-2 (verificación de 16 tokens en 98 ms frente a 75 ms por token individual). Existe soporte de tool calling desde la versión 2.2.1 y de entrada de imágenes desde la 2.3 mediante un proyector mmproj-F16.gguf de 0,97 GB.

## Capacidades
- Generación de texto multi-turno, razonamiento (modo "pensar" activable o controlado por el modelo) y conversación de largo contexto.
- Tool calling y function calling desde la versión 2.2.1, incluido en el modelo DeepSeek V4.1 Flash y MiniMax M3.1 Flash.
- Entrada de imágenes en DeepSeek V4.1 Flash (versión 2.3, ~0,4-2,6 s por imagen en GPU), con codificador visual `mmproj-F16.gguf`.
- Ejecución de modelos MoE de gran escala (DeepSeek V4.1 Flash 748B, Mistral 5 Flash 422B, MiniMax M3.1 Flash 428B) repartidos entre dos máquinas.
- Decodificación especulativa con borradores DFlash-2 (Muse Glimmer 1.5 30B) y DSpark (DeepSeek V4.1 Flash).
- Modo de dos equipos por USB4 con transporte TCP/IP o directo (onwxtp), con ajuste de pesos en SSD del equipo principal para tablas Engram.
- Servidor HTTP con API compatible OpenAI en `/v1` y chat web en `http://localhost:8110/chat`.
- Gestión de modelos desde la bandeja del sistema y descarga con ensamblado automático de GGUF divididos.

## Casos de uso
- Inferencia local de modelos de gran tamaño en hardware consumer: con dos Ryzen AI Max de 128 GB se ejecutan modelos de 144-301 GB que no caben en una sola máquina, a 19-63 tok/s según el modelo y la longitud de contexto.
- Servidor privado de chat y API para empresas con equipos Strix Halo: la API compatible con OpenAI sigue el esquema `/v1` y la conversación se realiza sobre la ventana de contexto extendida del modelo ejecutado.
- Atención al cliente con contexto prolongado sobre DeepSeek V4.1 Flash: hasta 1.048.576 tokens y 1.300-1.450 tok/s de lectura de prompt permiten mantener conversaciones muy extensas (4,8万 tokens en ~33 s de prefilling).
- Automatización con agentes y tool calling: la compatibilidad de function calling en DeepSeek y MiniMax facilita orquestar herramientas y flujos multi-paso en local.
- Análisis multimodal de documentos: el codificador `mmproj-F16.gguf` permite procesar imágenes (0,4-2,6 s por imagen) junto a texto en el mismo contexto.
- Desarrollo y prototipado de código asistido: Muse Glimmer 1.5 30B rinde ~59 tok/s en generación de código en una sola máquina, ~73 tok/s con dos; útil para autocompletado y revisión local sin dependencia de nube.
- Investigación sobre decodificación especulativa y paralelismo distribuido: la documentación aporta configuraciones comparadas frente a llama.cpp en una y dos máquinas, útil para estudiar rendimiento de borradores y transferencia por USB4.
- Despliegue en infraestructura de dos estaciones: el modelo reside en el equipo principal y este envía la mitad por USB4 al auxiliar en cada carga (~2-3 min de inicialización), simplificando la gestión de ficheros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K. Sí se incluyen mediciones de rendimiento de inferencia (tok/s) y de coincidencia de respuestas frente a llama.cpp:

| Métrica | 1 Ryzen AI Max+ 395 | 2 Ryzen AI Max+ 395 |
|---|---|---|
| Muse Glimmer 1.5 30B (INT4, Q4_K) generación código / razón | ~59 / ~47 tok/s (sin borrador ~14) | ~73 tok/s (código) |
| Muse Glimmer 1.5 30B carga de prompt | ~470 tok/s | ~650 tok/s |
| Mistral 5 Flash 422B generación / prompt | no disponible | ~20-22 / ~350 tok/s (con MTP; 14 tok/s en división por capas) |
| DeepSeek V4.1 Flash 748B generación / prompt | no disponible | 42-63 / ~1.300-1.450 tok/s (v2.7.1) |
| MiniMax M3.1 Flash 428B generación / prompt | no aplica (no cabe) | ~19 / ~180-290 tok/s |
| Carga de DeepSeek V4.1 Flash | no disponible | ~3 min (modelo solo en equipo principal) |

Comparativa de coincidencia con llama.cpp en CPU sobre el mismo GGUF: 32/32 tokens iguales en los prompts probados con DeepSeek V4.1 (v2.7).

## Requisitos de hardware
- VRAM/vRAM unificada estimada: 11 GB por equipo para Nemotron 3.5 Bolt 74B-A9B; 68-79 GB para DeepSeek V4.1 Flash repartido (79 GB principal, 97 GB auxiliar con borrador); 74 GB por PC para MiniMax M3.1 Flash más 75 MB por 1.000 tokens de contexto.
- GPU objetivo: Radeon 8060S/8050S (Ryzen AI Max, Strix Halo) y Radeon 890M/880M (Ryzen AI 300); NPU XDNA2 para acelerar la lectura de prompt. No hay soporte documentado para GPUs NVIDIA en esta información.
- Configuración mínima práctica: una sola máquina Ryzen AI Max para modelos hasta ~30B en INT4; dos máquinas Ryzen AI Max de 128 GB para modelos de 422-748B.
- Opciones de despliegue: instalación mediante `install.ps1` (Windows PowerShell) o `install.sh` (Ubuntu 24.04 o superior); servidor local en `localhost:8110` con API `/v1`; uso de llama.cpp como referencia compatible de los GGUF; motor gufo para DeepSeek V4.1 Flash.
- Transporte USB4: TCP/IP directo o módulo de kernel `onwxtp` para transporte directo (dos cables); no requiere configuración manual de red en modo TCP/IP.
- Latencia y throughput conocidos: 8 tok/s por hilo de verificación especulativa en Muse Glimmer (16 tokens en 98 ms), ~350 tok/s de prompt en Mistral 5 Flash con dos equipos, ~33 s para 48.000 tokens de prefilling y ~149 s para 196.000 tokens en DeepSeek V4.1.

## Comparativa con modelos similares

| Runtime | Inferencia local | Reparto entre máquinas | Soporte NPU AMD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onwx' (onwx-dash) | Sí (GGUF) | Sí, tensor-parallel por USB4 | Sí (XDNA2, carga de prompt) | Apache 2.0 | Hugging Face (ryugyosoft/onwx-dash) |
| llama.cpp | Sí (GGUF) | Sí, RPC por capas | No | MIT (proyecto upstream) | GitHub y Hugging Face |
| onwx (mismo autor) | Sí, solo NPU | no disponible | Sí (XDNA2 exclusiva) | no disponible en la información | Hugging Face (ryugyosoft/onwx) |
| gufo-org/gufo | Sí, motor DeepSeek | No documentado como runtime general | No documentado | no disponible | GitHub (gufo-org/gufo) |

En la documentación del autor, llama.cpp con RPC por capas rinde menos que onwx' en modo de dos máquinas (Mistral 5 Flash: 14 vs 20-22 tok/s de generación; DeepSeek: ~250 vs ~350 tok/s de prompt).

## Limitaciones y advertencias
- Es un software de inferencia, no un modelo: cualquier uso debe evaluar por separado el modelo GGUF subyacente y su licencia (Muse Glimmer, Mistral 5, DeepSeek, MiniMax tienen términos propios).
- El modo de dos máquinas depende de USB4 y de Ubuntu 26.04 en las pruebas; el módulo `onwxtp` añade una dependencia de kernel que puede requerir compilación o compatibilidad de versión.
- La memoria de DeepSeek V4.1 Flash exige un SSD con espacio suficiente en el equipo principal para leer las tablas Engram (~140 GB adicionales durante el ensamblado de GGUF).
- La descarga de deepseek y minimax dividida requiere espacio libre extra (~50-140 GB) para unir los ficheros.
- No se documenta lista de idiomas ni evaluación de sesgos; la interfaz y documentación están en japonés e inglés, por lo que el soporte multilingüe depende del modelo cargado.
- La coincidencia con llama.cpp no es exacta (orden de las sumas parciales distinto); es esperable divergencia en tareas sensibles al redondeo.
- El rendimiento depende del modelo y del tipo de contenido (código frente a prosa) y puede caer con contextos largos (MiniMax: de 19 a 14 tok/s al pasar a 30.000 tokens).
- La entrada de imágenes no está soportada en MiniMax M3.1 Flash y en llama.cpp sí en DeepSeek V4.1 Flash; comprobar compatibilidad por modelo antes de producción.
- No se dispone de información sobre soporte de GPUs no AMD ni de hardware sin Ryzen AI; no asumir portabilidad fuera de las plataformas indicadas.

## Enlaces
- Hugging Face: https://huggingface.co/ryugyosoft/onwx-dash
- onwx (versión solo NPU): https://huggingface.co/ryugyosoft/onwx
- Instalador Windows: https://huggingface.co/ryugyosoft/onwx-dash/resolve/main/install.ps1
- Instalador Linux: https://huggingface.co/ryugyosoft/onwx-dash/resolve/main/install.sh
- Modelos referenciados en la documentación:
  - https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
  - https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
  - https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
  - https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Motor gufo para DeepSeek V4.1: https://github.com/gufo-org/gufo (ruta `src/models/deepseek41flash`)
- Servidor local de la aplicación: http://localhost:8110/chat y http://localhost:8110/v1
