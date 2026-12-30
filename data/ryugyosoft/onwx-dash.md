# ryugyosoft/onwx-dash

## Resumen

onwx' (onwx-dash) es una aplicación de inferencia para equipos AMD Ryzen AI, no un modelo de pesos propio: su repositorio en Hugging Face (5,4 GB) distribuye el instalador, binarios y documentación de un runtime que ejecuta modelos GGUF de terceros sobre la GPU integrada Radeon (8060S/8050S en Strix Halo, 890M/880M en Ryzen AI 300) con apoyo de la NPU XDNA2 para la fase de lectura de prompt.

La propuesta diferencial es el escalado por USB4: a partir de la versión 1.0 permite conectar dos PC mediante un cable USB4 (transporte TCP/IP o módulo de kernel propio `onwxtp` para acceso directo) y repartir cada capa del modelo entre ambos nodos, con la suma parcial solapada con el cálculo. Frente al modo RPC de llama.cpp, que particiona por rangos de capas y serializa la generación, este esquema paraleliza todas las capas y permite cargar modelos que no caben en un solo equipo: MiniMax M3.1 Flash (428B), DeepSeek V4.1 Flash (748B) o Hy4.1 flash (220B).

Es relevante porque demuestra una vía de bajo coste para servir modelos de cientos de miles de millones de parámetros sin GPUs dedicadas, usando hardware de consumo con 128 GB de memoria unificada a velocidades de decodificación de decenas de tokens por segundo. La versión 2.13 documentada soporta además tool calling, entrada de imagen y modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: runtime de inferencia sobre llama.cpp con ejecución paralela de capas en dos nodos (GPU Radeon + NPU XDNA2 para lectura de prompt) |
| Parametros totales | No aplica al repositorio; admite GGUF de terceros desde 30B hasta 748B (MoE) |
| Parametros activos | No aplica; en los GGUF MoE usados: 11B por token (Hy4.1 flash), 16B (DeepSeek V4.1 Flash), 23B (MiniMax M3.1 Flash), 24B (Mistral 5 Flash), 420B (NemoChonk-Flash-422B-A24B) |
| Longitud de contexto | Hasta 1.048.576 tokens con DeepSeek V4.1 Flash (desde 2.2); 65.536 tokens en MiniMax M3.1 Flash |
| Tipos de cuantizacion | GGUF (IQ4_XS, Q4_K, IQ2_M, Q2_K, UD-Q2_K_XL, UD-IQ2_XXS); el repo indica 5,4 GB de tamano total |
| Idiomas soportados | No disponibles en los metadatos; la documentación cita prompts y respuestas en japonés e inglés |
| Licencia | Apache-2.0 (la del proyecto; los pesos de terceros tienen licencia propia) |
| Formato de pesos | GGUF (con archivos mmproj-F16.gguf de 0,97 GB para visión en DeepSeek V4.1 Flash) |

## Arquitectura y entrenamiento

No hay entrenamiento propio ni pesos de modelo en este repositorio. La arquitectura es la de un motor de inferencia distribuida: el runtime ejecuta el GGUF en la GPU Radeon mediante llama.cpp como backend, la NPU XDNA2 atiende parte de la lectura de prompt, y en modo multinodo cada capa se divide por igual entre dos equipos que calculan simultáneamente. Los intercambios de sumas parciales los gestiona un hilo dedicado que se solapa con el cálculo del siguiente bloque, de modo que la latencia de comunicación queda oculta durante el prefill.

Sobre ese esqueleto hay optimizaciones específicas por modelo: atención que lee solo las filas necesarias para capas selectivas en Hy4.1 flash; una rutina que verifica de una pasada las 15 predicciones del drafter DFlash-2 sobre pesos Q4_K con 16 tokens de verificación en 98 ms frente a 75 ms por token sin decodificación especulativa; y soporte de drafters (DSpark, DFly2.1, MTP) para decodificación especulativa. La versión 2.7 integra el motor nuevo de DeepSeek V4.1 Flash procedente del proyecto gufo con la división entre dos nodos de onwx. En el modo 2.8 se combinan transporte directo USB4 y TCP/IP simultáneamente durante el prompt. No se publica información sobre datos de entrenamiento ni sobre técnicas de alineación.

## Capacidades

- Generación de texto y código con modelos GGUF de terceros, con decodificación especulativa opcional selectivamente por modelo.
- Modo de razonamiento activable desde la interfaz ("Pensar") en DeepSeek V4.1 Flash.
- Tool calling y función de llamada a herramientas desde la versión 2.2.1.
- Entrada de imagen para modelos multimodales desde la versión 2.3 (mmproj-F16.gguf, 0,4–2,6 s por imagen en la GPU del nodo principal).
- Paralelismo de capas entre dos equipos por USB4, lo que amplía el tamaño máximo de modelo desplegable.
- Ejecución híbrida GPU + NPU para lectura de prompt (1,2–2,7 veces más rápida que llama.cpp solo con GPU en un equipo, según el autor).
- API compatible OpenAI en `http://localhost:8110/v1` e interfaz de chat en `http://localhost:8110/chat`.
- Gestión de modelos desde la bandeja del sistema y descarga integrada con unión de GGUF divididos.
- Soporte de Windows 10/11 y Linux (Ubuntu 24.04 o superior; el modo de dos equipos requiere Ubuntu).
- Reparto de capas en modo híbrido SSD/RAM para tablas Engram (DeepSeek V4.1 Flash, Hy4.1 flash).

## Casos de uso

- Inferencia de modelos de 400B a 748B en dos equipos de consumo: permite ejecutar DeepSeek V4.1 Flash (301 GB en UD-IQ2_XXS) o MiniMax M3.1 Flash (144 GB) repartiendo capas entre dos Ryzen AI Max con 128 GB cada uno, algo inviable en un solo equipo.
- Asistentes de código con contexto largo: los 1.048.576 tokens de ventana en DeepSeek V4.1 Flash dan cabida a repositorios completos, con 1.300–1.450 tok/s de prefill y 42–63 tok/s de generación.
- Automatización con herramientas: el soporte de tool calling de la versión 2.2.1 y la API OpenAI compatible permiten conectar el modelo a agentes y pipelines de integración existentes sin cambiar de cliente.
- Análisis de documentos e imágenes: la ruta multimodal de la versión 2.3 procesa imágenes en 0,4–2,6 s por unidad, útil para captura de formularios o revisión de capturas de pantalla.
- Servicio local en portátiles o mini-PC con Radeon 890M/880M: la ejecución GPU + NPU acelera el prefill entre 1,2 y 2,7 veces frente a llama.cpp y reduce la espera percibida en el primer token.
- Escritura y revisión en japonés: las mejoras de la versión 2.11 con el drafter japonés aceleran las respuestas un 14–22 % en un equipo y un 32–36 % en dos, llegando a 23–24 tok/s en modo multinodo.
- Laboratorio de evaluación de modelos abiertos: el mismo GGUF produce resultados casi idénticos a llama.cpp en CPU (31–32 de 32 tokens iniciales coincidentes en MiniMax M3.1), lo que permite validar hipótesis sin cambiar de referencia.

## Benchmarks y rendimiento

El proyecto no publica benchmarks académicos (MMLU, HumanEval, GSM8K). Las cifras disponibles son de rendimiento de inferencia sobre Ryzen AI Max+ 395:

| Escenario | Equipos | Prompt (tok/s) | Generacion (tok/s) | Notas |
|---|---|---|---|---|
| MiniMax M3.1 Flash 428B (UD-Q2_K_XL, 144 GB) | 2 x 128 GB | 290 (2k), 220 (8k), 180 (30k) | ~19 (8k: ~16; 30k: ~14) | Carga ~2 min; ~74 GB por nodo + 75 MB por 1.000 tokens |
| DeepSeek V4.1 Flash 748B (UD-IQ2_XXS, 301 GB) | 2 x 128 GB | ~1.300–1.450 (2.7.1) | 42–63 con drafter, ~33 sin el | 2,6 s para 3,4k tokens; 33 s para 48k; 149 s para 196k |
| NemoChonk-Flash-422B-A24B / Mistral 5 Flash (Q2_K 192 GB) | 2 x 128 GB | 420–480 | 21–29 con MTP | IQ2_M (158 GB) en 2.8–2.11 |
| Hy4.1 flash 220B (IQ4_XS, 122,6 GB) | 1 x 128 GB | ~400 (llama.cpp: ~310) | 33–45 en código y matemáticas; 48–54 y 22 en japonés en dos nodos | ~87 GB en GPU; tabla Engram desde SSD |
| Muse Glimmer 1.5 30B (INT4, 15,7 GB) | 1 / 2 | 470 / ~650 | ~59 código, ~47 razonamiento / ~73 en código | 98 ms verificar 16 tokens frente a 75 ms por token |

## Requisitos de hardware

- GPU y CPU: AMD Ryzen AI Max (Strix Halo, Radeon 8060S/8050S) y Ryzen AI 300 (Radeon 890M/880M); la NPU XDNA2 se usa para el prefill.
- Memoria: un equipo con 128 GB de memoria unificada para modelos de hasta 220B; dos equipos con 128 GB para el rango 228B–748B (en DeepSeek V4.1 Flash el nodo principal usa ~79 GB y el auxiliar ~97 GB con drafter).
- En Windows, Hy4.1 flash exige configurar 96 GB de memoria dedicada a GPU en AMD Software o BIOS y ~90 GB libres en la unidad C:; la velocidad cae entre un 10 y un 20 % frente a Ubuntu y el modo de dos equipos no está disponible.
- Interconexión: cable USB4 (transporte TCP/IP o módulo `onwxtp`); la versión 2.13 soporta además 2 cables para mayor ancho de banda.
- Almacenamiento: SSD en el nodo principal para las tablas Engram; se requiere ~140 GB libres extra si se descargan GGUF divididos desde la interfaz.
- Cuantizaciones habituales: int4/INT4 para modelos de 30B en un equipo; Q4_K y IQ4_XS para 220B; IQ2/UD-Q2 para modelos de 400B a 748B.
- Despliegue: instalador PowerShell para Windows (`install.ps1`) y shell para Ubuntu (`install.sh`); no dependencia de vLLM, Ollama o TGI, al ser un runtime propio con API OpenAI.
- Latencia y throughput: los valores están en la tabla de benchmarks; el prefill escala de forma sublineal con la longitud del contexto (149 s para 196k tokens en DeepSeek V4.1 Flash).

## Comparativa con modelos similares

| Proyecto | Alcance | Multinodo | Much Nodos | Interconexión | Licencia | Disposicion |
|---|---|---|---|---|---|---|
| onwx-dash | Runtime GPU+NPU con paralelismo total de capas | Sí, 2 equipos | Hasta 748B GGUF | USB4 TCP/IP o directo (`onwxtp`) | Apache-2.0 | Hugging Face (repo del proyecto) |
| llama.cpp (backend RPC) | Runtime GGUF en CPU/GPU | Sí | Particionado por rangos de capas | RPC sobre red | MIT | GitHub y Hugging Face |
| onwx (mismo autor) | Runtime solo NPU XDNA2 | No documentado | Modelos pequeños | No aplica | Apache-2.0 | Hugging Face |
| Ollama / vLLM | Runtimes de servidor | vLLM multi-GPU/NVLink; Ollama no | No aptos para este hardware en 400B+ | NVLink / InfiniBand | MIT / Apache-2.0 | GitHub |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; los parámetros, el contexto y el idioma dependen íntegramente del GGUF de terceros que se cargue (Hy4.1, DeepSeek V4.1 Flash, MiniMax M3.1, Mistral 5, Muse Glimmer), cada uno con su propia licencia y sus propios avisos de alucinación y sesgo.
- El modo de dos equipos solo funciona en Linux (Ubuntu); en Windows está restringido a un equipo y rinde un 10–20 % menos que en Ubuntu.
- Los modelos de 428B y 748B se ejecutan en cuantizaciones de 2 bits (UD-Q2_K_XL, UD-IQ2_XXS); el autor indica únicamente coincidencia de 30–32 de los 32 primeros tokens con llama.cpp, pero no hay evaluación de degradación de calidad de los GGUF.
- El número de descargas del repositorio es 0 y el proyecto es de autor único sin auditoría independiente documentada; la interfaz y la documentación principal (README) están en japonés.
- La memoria disponible se reduce por contexto: 75 MB por cada 1.000 tokens en MiniMax M3.1 Flash y ~0,8 GB por cada 10.000 tokens en DeepSeek V4.1 Flash (hasta 1M tokens).
- Requiere espacio en disco y ajustes de firmware (memoria dedicada a GPU) en Windows; el bloqueo por configuración incorrecta no se describe en la documentación.
- Los requisitos de la licencia Apache-2.0 del proyecto no se extienden a los pesos descargados; verificarlos por separado.
- Al no publicarse benchmarks de calidad, no hay evidencia comparable de MMLU, HumanEval o GSM8K para decidir usos en producción.

## Enlaces

- Repositorio del proyecto: https://huggingface.co/ryugyosoft/onwx-dash
- Aplicación solo NPU del mismo autor: https://huggingface.co/ryugyosoft/onwx
- Hy4.1 flash GGUF (Xylolabs): https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Muse Glimmer 1.5 30B GGUF (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Mistral 5 Flash / NemoChonk-Flash-422B-A24B GGUF: https://huggingface.co/ggml-org/NemoChonk-Flash-422B-A24B-Preview-GGUF
- DeepSeek V4.1 Flash GGUF (Unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- MiniMax M3.1 Flash GGUF (Unsloth): https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF
- Motor de DeepSeek V4.1 Flash citado (gufo): https://github.com/gufo-org/gufo
- Instalador Windows: https://huggingface.co/ryugyosoft/onwx-dash/resolve/main/install.ps1
- Instalador Linux: https://huggingface.co/ryugyosoft/onwx-dash/resolve/main/install.sh
- README en inglés: https://huggingface.co/ryugyosoft/onwx-dash/blob/main/README_en.md
