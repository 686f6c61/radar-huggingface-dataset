# ryugyosoft/onwx-dash

## Resumen

onwx-dash (nombre interno de la aplicación onwx') es un software de inferencia local para equipos con AMD Ryzen AI que combina la GPU integrada Radeon y la NPU XDNA2 para ejecutar modelos de lenguaje en formato GGUF. Lo desarrolla ryugyosoft y se distribuye como repositorio en Hugging Face con scripts de instalación para Windows y Linux (Ubuntu 24.04 o superior). No es un modelo de pesos entrenado por el autor, sino un runtime con interfaz de chat, API compatible con OpenAI y gestión de modelos desde la bandeja del sistema.

Su rasgo diferencial es la ejecución distribuida entre dos PC conectados por USB4: cada máquina almacena la mitad de las capas y ambas calculan en paralelo, con intercambio de sumas parciales oculto tras el cálculo. Esto permite cargar modelos que no caben en los 128 GB de un único Ryzen AI Max, como MiniMax M3.1 Flash (428B, 144 GB en cuantización UD-Q2_K_XL), DeepSeek V4.1 Flash (748B MoE, 301 GB en UD-IQ2_XXS) o el denso Muse Glimmer 1.5 30B, además de Nemotron 3.5 Bolt 74B-A9B. La versión 2.11 reporta hasta 1.048.576 tokens de contexto en DeepSeek V4.1 Flash repartido entre dos equipos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aplicación de inferencia (runtime); soporta modelos transformer densos y MoE en GGUF |
| Parámetros totales | No aplica (no es un modelo); los modelos que ejecuta van de 30B a 748B |
| Parámetros activos | No aplica (depende del modelo cargado; p. ej. 16B/token en DeepSeek V4.1 Flash, 23B/token en MiniMax M3.1 Flash, 24B/token en Mistral 5 Flash) |
| Longitud de contexto | Hasta 1.048.576 tokens (DeepSeek V4.1 Flash en modo 2 equipos); 65.536 tokens en MiniMax M3.1 Flash |
| Tipos de cuantización | GGUF: UD-IQ2_XXS, IQ2_M, UD-Q2_K_XL, Q2_K, Q4_K, INT4, int8 en matriz de cálculo; mmproj-F16 para visión |
| Idiomas soportados | No disponible (depende del modelo cargado; se menciona soporte de japonés en Muse Glimmer 1.5 30B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también usa drafters GGUF, p. ej. DFlash-2 y DSpark; mmproj-F16.gguf para visión) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, sino de una aplicación de escritorio y motor de inferencia escrito para la plataforma AMD Ryzen AI. Según la documentación, los pesos GGUF se ejecutan en la GPU Radeon integrada (Radeon 8060S/8050S en Ryzen AI Max, 890M/880M en Ryzen AI 300) mientras la NPU XDNA2 atiende una parte de la carga del prompt. En modo de un solo equipo, el proceso de prompt es entre 1,2 y 2,7 veces más rápido que llama.cpp solo con GPU, y algo más aún con la NPU cooperando.

La innovación principal está en el modo de dos equipos por USB4 en Linux: en lugar de repartir capas en secuencia con RPC de llama.cpp (donde un equipo espera al otro), cada capa se computa simultáneamente en ambos PC y un hilo dedicado intercambia las sumas parciales durante el cálculo. Hay dos modos de transporte: TCP/IP (conectar el cable y el software descubre la máquina remota) y transferencia directa con el módulo de kernel `onwxtp`. La versión 2.9 añadió decodificación especulativa que verifica 15 predicciones del drafter DFlash-2 en una sola lectura de pesos Q4_K (comprobación de 16 tokens en 98 ms, cálculo de un token en 75 ms). No se documenta ningún proceso de entrenamiento con RLHF o DPO, porque el repositorio no aloja pesos propios.

## Capacidades

- Chat multirretorno con contexto largo (hasta 1.048.576 tokens en DeepSeek V4.1 Flash entre dos equipos).
- API compatible con OpenAI en `http://localhost:8110/v1` y chat web en `http://localhost:8110/chat`.
- Ejecución distribuida entre dos PC por USB4 (Linux), con tensores divididos y cómputo paralelo.
- Aceleración del procesado de prompt en la NPU XDNA2.
- Decodificación especulativa con drafters (DFlash-2 en Muse Glimmer 1.5 30B, DSpark en DeepSeek V4.1 Flash, MTP en Mistral 5 Flash).
- Soporte de tool calling (desde la versión 2.2.1).
- Entrada de imágenes mediante mmproj-F16.gguf (desde la versión 2.3; 0,4 a 2,6 segundos por imagen en la GPU principal).
- Modo de razonamiento seleccionable ("pensar") en los modelos compatibles.
- Gestión de modelos desde la bandeja del sistema y descarga con fusión automática de GGUF divididos.

## Casos de uso

- Ejecución de modelos de más de 400B en escritorio: dos Ryzen AI Max de 128 GB repartidos por USB4 soportan MiniMax M3.1 Flash (144 GB) a unos 19 tok/s y DeepSeek V4.1 Flash (301 GB) a 42-63 tok/s, con lo que un desarrollador puede evaluar modelos MoE frontera sin GPU de centro de datos.
- Asistentes locales de código con contexto muy largo: DeepSeek V4.1 Flash con 1M de tokens permite analizar repositorios completos y conversaciones de 100.000 tokens con un coste de unos 0,8 GB de memoria extra por PC.
- Procesado de documentos extensos con entrada de imagen: mmproj-F16 permite pasar capturas o PDFs rasterizados junto con texto para extracción y resumen en local.
- Agentes con llamadas a herramientas: el soporte de tool calling y el endpoint compatible con OpenAI permiten conectar el runtime a frameworks de agentes existentes sin cambios de código cliente.
- Desarrollo y pruebas sin conexión: la licencia Apache 2.0 y la instalación con un comando facilitan la instalación en estaciones de trabajo de investigación con hardware AMD Ryzen AI.
- Evaluación comparada de cuantizaciones: el mismo modelo en UD-IQ2_XXS, IQ2_M o UD-Q2_K_XL se puede medir en velocidad y fidelidad (la documentación indica coincidencia casi total con llama.cpp en los primeros 32 tokens).
- Aceleración de modelos de 30B en un solo equipo: Muse Glimmer 1.5 30B INT4 (15,7 GB) alcanza unos 59 tok/s en código y 47 tok/s en razonamiento con especulación en un Ryzen AI Max+ 395.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento que sí aparecen en la model card son mediciones de velocidad del runtime:

| Escenario | Hardware | Generación | Prompt |
|---|---|---|---|
| Muse Glimmer 1.5 30B (INT4) | 1x Ryzen AI Max+ 395 | ~59 tok/s código, ~47 tok/s razonamiento (sin especulación ~14) | ~470 tok/s |
| Muse Glimmer 1.5 30B (INT4) | 2x Ryzen AI Max+ 395, USB4 | ~73 tok/s código | ~650 tok/s |
| Mistral 5 Flash 422B (IQ2_M/Q2_K) | 2x Ryzen AI Max+ 395, USB4 | ~21-29 tok/s (MTP) | ~420-480 tok/s |
| MiniMax M3.1 Flash 428B (UD-Q2_K_XL) | 2x Ryzen AI Max, 128 GB cada uno | ~19 tok/s (16 en contexto de 8k, 14 en 30k) | ~180-290 tok/s |
| DeepSeek V4.1 Flash 748B (UD-IQ2_XXS) | 2x Ryzen AI Max+ 395, 128 GB cada uno | 42-63 tok/s (sin especulación ~33) | ~1.300-1.450 tok/s (v2.7.1) |

## Requisitos de hardware

- GPU integrada Radeon en Ryzen AI Max (8060S/8050S) o Ryzen AI 300 (890M/880M); NPU XDNA2 opcional para acelerar el prompt.
- Modo de dos equipos: Ryzen AI Max+ 395 con 128 GB por máquina, enlace USB4 (un cable basta) y Ubuntu 26.04; el modelo se almacena solo en el PC principal.
- Memoria por máquina en DeepSeek V4.1 Flash: ~79 GB en la principal y ~97 GB en la secundaria (drafter incluido); MiniMax M3.1 Flash ~74 GB por máquina más unos 75 MB por cada 1.000 tokens de contexto.
- Espacio en disco: además del modelo, la fusión de GGUF divididos exige ~140 GB libres en DeepSeek V4.1 Flash y ~50 GB en MiniMax M3.1 Flash.
- No se documenta compatibilidad con GPU discretas NVIDIA o AMD.
- Opciones de despliegue: instalador para Windows (`install.ps1`) y Linux (`install.sh`); servidor local con API OpenAI y chat web en el puerto 8110.
- Latencias y tiempos de carga indicados: ~3 min de carga de DeepSeek V4.1 Flash, ~2 min de MiniMax M3.1 Flash; prompt de 3.400 tokens en ~2,6 s y de 196.000 tokens en ~149 s en DeepSeek V4.1 Flash.

## Comparativa con modelos similares

La comparación pertinente es con otros runtimes de inferencia local, no con modelos:

| Runtime | Plataformas | Aceleración de hardware | Modo multi-equipo | Licencia |
|---|---|---|---|---|
| onwx-dash | Windows, Linux en Ryzen AI Max y Ryzen AI 300 | GPU Radeon + NPU XDNA2 | Reparto por capas con cómputo paralelo por USB4 (Linux) | Apache 2.0 |
| llama.cpp (+ RPC) | Multiplataforma | GPU discreta, CPU, algunas NPU | Sí, reparto secuencial de capas (referencia de la documentación) | MIT (no indicado en la información) |
| onwx | Ryzen AI | Solo NPU | No disponible | Apache 2.0 (repositorio relacionado del mismo autor) |

## Limitaciones y advertencias

- No hay evaluación de sesgos, alucinación ni calidad lingüística del runtime; depende del modelo GGUF cargado.
- El modo de dos equipos está limitado a Linux (Ubuntu 26.04) y requiere Ryzen AI Max; en Windows no se documenta.
- La transferencia directa por USB4 requiere el módulo de kernel `onwxtp`, lo que limita su uso a entornos con permisos de carga de módulos.
- Los GGUF divididos exigen espacio libre adicional (~140 GB en DeepSeek V4.1 Flash) durante la fusión.
- Los resultados difieren ligeramente de una ejecución en un solo equipo por el cambio de orden en las sumas, y del resultado de llama.cpp en los primeros tokens en casos de empate en probabilidades.
- La entrada de imagen no está disponible en MiniMax M3.1 Flash; en DeepSeek V4.1 Flash requiere descargar mmproj-F16.gguf (0,97 GB).
- La documentación está en japonés (con README en inglés) y no hay idiomas del modelo declarados en los metadatos.
- Repositorio con 0 descargas y 4 likes en el momento de la consulta; proyecto muy reciente (creado en octubre de 2026).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/onwx-dash
- README en inglés: https://huggingface.co/ryugyosoft/onwx-dash/blob/main/README_en.md
- Aplicación relacionada (solo NPU): https://huggingface.co/ryugyosoft/onwx
- Muse Glimmer 1.5 30B GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Mistral 5 Flash Preview GGUF: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- DeepSeek V4.1 Flash GGUF: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- MiniMax M3.1 Flash GGUF: https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
