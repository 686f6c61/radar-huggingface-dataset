# ryugyosoft/onwx

## Resumen

onwx es una aplicación de inferencia de LLM para las NPU XDNA2 integradas en los procesadores AMD Ryzen AI 300 y Ryzen AI Max. No es un modelo de pesos: es un motor de ejecución (inference engine) desarrollado por ryugyosoft que permite cargar y ejecutar localmente modelos de terceros de hasta 35.000 millones de parámetros empleando exclusivamente la NPU, sin usar la GPU. El repositorio de Hugging Face aloja el instalador, la interfaz de escritorio, el servidor de API y los binarios de NPU precompilados por modelo.

El proyecto destaca por la ingeniería de soporte: para cada modelo publica un paquete de kernel XDNA2 compilado de antemano, de modo que la carga en el dispositivo tarda segundos en lugar de exigir una compilación en el equipo del usuario. Además, incluye variantes con pesos ternarios de 2 bits (familia Ternary Bonsai), lo que permite ejecutar modelos de 27.000 millones de parámetros con menos de 10 GB de memoria. La instalación se resuelve con un único comando en PowerShell o Bash y expone la funcionalidad tanto mediante una ventana de escritorio como mediante una API compatible con OpenAI y con Anthropic Messages.

Su relevancia actual radica en que proporciona una alternativa práctica a FastFlowLM en el ecosistema de NPU de AMD, con mediciones publicadas de velocidad de generación y de lectura de prompt, y con una familia de modelos empaquetados que cubre desde 4B hasta 35B-A3B, incluyendo modelos con capacidad de visión.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la ficha describe la aplicación y los modelos empaquetados, no una arquitectura propia; los modelos soportados son transformer y MoE de terceros) |
| Parámetros totales | No disponible como valor único: el catálogo abarca desde 4B hasta 35B-A3B |
| Parámetros activos | No disponible como valor único; MoE de 35B-A3B, 30B-A3B, 15B-A2.5B y modelos densos de 4B, 8B, 9B, 27B y 30B |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos ternarios de 2 bits (familia Ternary Bonsai y Loyal 6GB); cuantizaciones adicionales no disponibles |
| Idiomas soportados | japonés, inglés |
| Licencia | Apache-2.0 (aplicación onwx); los modelos empaquetados siguen la licencia del modelo original |
| Formato de pesos | Paquetes onwx con binarios de NPU precompilados para XDNA2; formatos de pesos base no disponibles |

## Arquitectura y entrenamiento

onwx no entrena un modelo propio: actúa como motor de inferencia especializado en la NPU XDNA2 de AMD. La arquitectura del sistema combina una ventana de escritorio, un servidor local en `http://127.0.0.1:8100/v1` con API compatible con OpenAI y Anthropic Messages, y un conjunto de kernels específicos por modelo que se compilan de antemano y se distribuyen junto al paquete. El motor implementa decodificación especulativa con distintos mecanismos según la familia de modelos: DFlash 2, MTP, EAGLE-3 y DSpark, lo que explica las velocidades de generación registradas en plataformas de muy bajo consumo.

El catálogo empaquetado incluye modelos MoE y densos de terceros (Qwen4 35B-A3B, Qwen3.6 35B-A3B, Cascade-3 30B-A3B de NVIDIA, MiniCPM5 15B-A2.5B de OpenBMB, Muse Glimmer 1.5 30B de Meta, Inkling 2 Mini, LLM-jp 4.1 y 4.2 de 8B, así como la familia Ternary Bonsai en tamaños 4B, 9B y 27B). Para los modelos ternarios, los pesos se transfieren a la NPU manteniendo 2 bits sin expandir, lo que reduce la memoria residente a unos 9 GB en el caso de 27B. No se han publicado datos sobre el proceso de entrenamiento de los modelos, ni de dataset, tokens o técnicas de alineamiento como RLHF o DPO, dado que el proyecto redistribuye pesos de terceros.

## Capacidades

- Inferencia local de LLM sobre NPU XDNA2 sin utilización de la GPU.
- Soporte de modelos MoE y densos de entre 4.000 y 35.000 millones de parámetros.
- Decodificación especulativa mediante DFlash 2, DSpark, MTP y EAGLE-3 según el modelo empaquetado.
- Pesos ternarios de 2 bits ejecutados nativamente en la NPU, con modelos de 27B en menos de 10 GB de memoria.
- Capacidad multimedia en determinados modelos: Qwen4 35B-A3B, Qwen3.6 35B-A3B, Qwen3.5 4B y 9B, y Ternary Bonsai 2 4B y 9B admiten entrada de imagen y vídeo.
- Modo de razonamiento extendido en los modelos LLM-jp 4.1 y 4.2 de 8B (el autor los describe como modelos de pensamiento) y velocidad de generación diferenciada para matemáticas con razonamiento en Qwen4.
- Soporte de llamadas a herramientas (tool calling), destacado explícitamente en el modelo Loyal 6GB, orientado a invocación de herramientas.
- Orientación a agentes y codificación en Cascade-3 30B-A3B.
- Idiomas: japonés e inglés.
- Servidor local con API compatible con OpenAI y con Anthropic Messages.
- Instalación mediante un solo comando en Windows (PowerShell) y en Ubuntu (Bash, experimental).

## Casos de uso

- Asistentes de chat local en portátiles con Ryzen AI: la aplicación expone una ventana de escritorio y un servidor local, por lo que un desarrollador puede conversar con Qwen4 35B-A3B o Qwen3.5 9B sin salida a la nube y sin activar la GPU, con generación de 17 a 45 tokens por segundo en el primer caso.
- Integración en herramientas de desarrollo mediante API: el endpoint `http://127.0.0.1:8100/v1` es compatible con OpenAI y Anthropic Messages, lo que permite apuntar clientes existentes (por ejemplo, editores de código o frameworks de agentes) al motor sin escribir adaptadores específicos.
- Automatización de tareas con invocación de herramientas: el modelo Loyal 6GB está orientado a tool calling y puede actuar como planificador que consulta funciones locales en flujos de agentes de varios pasos.
- Generación de código en entornos con restricciones de hardware: Cascade-3 30B-A3B, diseñado para codificación agéntica, mantiene unos 18 GB de memoria total y 31 tokens por segundo en Ryzen AI Max+ 395, adecuado para pipelines de desarrollo en equipos sin GPU dedicada.
- Análisis de imagen y vídeo en local: los modelos Qwen con soporte multimedia permiten describir o etiquetar capturas y fotogramas sin enviar contenido sensible a servicios externos.
- Procesamiento de documentos largos en japonés en el sector público o editorial: LLM-jp 4.1 y 4.2 de 8B, con 690 tokens por segundo de lectura de prompt, encajan en tareas de resumen y revisión de textos nipones con menos de 5 GB de memoria.
- Despliegue de modelos grandes con presupuesto de memoria reducido: Ternary Bonsai 2.5 27B y Loyal 6GB ejecutan 27.000 millones de parámetros en unos 9 GB de RAM gracias a los pesos de 2 bits, útil en equipos de 16 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares). El autor sí publica mediciones de velocidad en Ryzen AI Max+ 395 con Windows y la NPU en modo performance:

| Modelo | Generación (tok/s) | Lectura de prompt (tok/s) | Memoria |
|---|---|---|---|
| Qwen4 35B-A3B | 17-45 | 1.281 (8K) | ~22 GB |
| Qwen3.6 35B-A3B | 20-23 | 719 (8K) | ~20 GB |
| Cascade-3 30B-A3B | 31 | 700 (4K) | ~18 GB |
| MiniCPM5 15B-A2.5B | 20-53 | 1.294 (8K) | ~9,7 GB |
| Muse Glimmer 1.5 30B | 5-18 | 414 (8K) | ~17 GB |
| Inkling 2 Mini | 12 | 250 (4K) | ~16,4 GB |
| Ternary Bonsai 2.5 27B | 7-9 | 301 (8K) | ~9,2 GB |
| Loyal 6GB | 7 | 260-310 | ~8,4 GB |
| Ternary Bonsai 2 27B | 6,9 | 301 (8K) | ~8,8 GB |
| Ternary Bonsai 2 9B | 20 | 899 (8K) | ~4,1 GB |
| Ternary Bonsai 2 4B | 29 | 1.200 (8K) | ~3,3 GB |
| Qwen3.5 9B | 14-37 | 1.233 (8K) | ~7,2 GB |
| Qwen3.5 4B | 18 | 1.680 (8K) | ~3,4 GB |
| LLM-jp 4.2 8B | 12-23 | 690 (4K) | ~4,8 GB |
| LLM-jp 4.1 8B | 15-27 | 690 (4K) | ~4,8 GB |

Comparación con FastFlowLM 1.0.17 en el mismo equipo con Qwen4 35B-A3B (onwx / FastFlowLM, tok/s): explicación de cálculo 45,1 / 52,5; matemáticas con razonamiento 35,6 / 43,0; código 28,6 / 34,7; comparación en tabla 25,9 / 30,1; código en japonés 26,6 / 30,9; conversación en inglés 19,4 / 19,0; redacción en japonés 18,1 / 15,4; conversación en japonés 20,1 / 15,9; relato en inglés 16,8 / 14,7. En lectura de prompt, onwx alcanza 984, 1.224, 1.320, 1.281, 1.215 y 1.219 tok/s frente a 906, 1.183, 1.047, 979, 916 y 840 de FastFlowLM para longitudes de 1K a 32K. En Qwen3.5 9B, FastFlowLM es entre 1,3 y 1,6 veces más rápido en lectura de prompt.

## Requisitos de hardware

- Procesador obligatorio: AMD Ryzen AI 300 o Ryzen AI Max con NPU XDNA2. No está soportado el NPU de Intel Core Ultra (el autor remite a una aplicación hermana, onw).
- Sistema operativo: Windows 11 con controlador NPU de AMD (versión 32.0.203 o posterior verificada) o Ubuntu 26.04, este último con preparación previa y carácter experimental.
- Memoria del sistema: mínimo 16 GB; el consumo real depende del modelo, entre unos 3,3 GB (Ternary Bonsai 2 4B) y unos 22 GB (Qwen4 35B-A3B).
- Almacenamiento: unos 0,5 GB de aplicación más entre 2 y 34 GB de modelo.
- GPU: no se utiliza; no es necesario un acelerador gráfico dedicado.
- Conexión a internet durante la primera descarga.
- Despliegue: paquete instalable con un comando, ventana de escritorio y servidor local en el puerto 8100 con API compatible con OpenAI y Anthropic Messages. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de la tabla anterior corresponden a Ryzen AI Max+ 395 en modo performance; el tiempo de carga se describe como de unos segundos gracias a los binarios de NPU precompilados.

## Comparativa con modelos similares

| Proyecto | Plataforma | Modelos soportados | Rendimiento (Qwen4 35B-A3B) | Licencia |
|---|---|---|---|---|
| onwx (ryugyosoft) | NPU XDNA2 de AMD Ryzen AI | Catálogo empaquetado de 4B a 35B-A3B, con variantes ternarias | Hasta 45,1 tok/s en generación; 1.320 tok/s de prompt | Apache-2.0 en la aplicación; los modelos mantienen su licencia |
| FastFlowLM 1.0.17 | NPU XDNA2 de AMD | No disponible en la información proporcionada | Hasta 52,5 tok/s en generación; 1.183 tok/s de prompt; 1,3-1,6 veces más rápido en lectura de prompt con Qwen3.5 9B | No disponible |
| onw (ryugyosoft) | NPU de Intel Core Ultra | No disponible | No disponible | No disponible |
| Modelos base (Qwen4 35B-A3B, LLM-jp, Cascade-3, etc.) | GPU o CPU con motores convencionales | No aplica | No disponible | Según cada modelo |

## Limitaciones y advertencias

- Plataforma muy restringida: solo funciona en procesadores AMD Ryzen AI 300 o Ryzen AI Max con NPU XDNA2; no hay versión para GPU de NVIDIA, CPU ni NPU de Intel.
- El soporte de Ubuntu es experimental y requiere una preparación documentada en DETAILS.md antes del script de instalación.
- El consumo de memoria crece con la longitud de la conversación, de modo que los márgenes de 16 GB pueden quedar ajustados en los modelos de 20 a 22 GB.
- Rendimiento inferior a FastFlowLM en generación de código, matemáticas y tablas comparativas con Qwen4 35B-A3B, y como mínimo 1,3 veces por debajo en lectura de prompt con Qwen3.5 9B.
- Solo admite japonés e inglés; no se documenta soporte de otros idiomas.
- La licencia Apache-2.0 cubre la aplicación onwx, no los modelos empaquetados: los pesos de terceros están sujetos a sus propias licencias, que deben revisarse modelo por modelo antes de su uso comercial.
- No se han publicado benchmarks de calidad ni evaluaciones de sesgo o alucinación: el autor solo informa de rendimiento en tokens por segundo.
- El repositorio tiene un tamaño declarado de 0,0 GB y tan solo 1 descarga registrada en la fecha de consulta, lo que indica un proyecto muy reciente y sin validación externa amplia; el historial muestra creación en octubre de 2026 y actualización en diciembre de 2026.
- Los modelos ternarios de 2 bits reducen la memoria pero también la fidelidad numérica; el propio autor registra velocidades de 7 a 9 tok/s en el 27B, aptas para tareas de baja interactividad.

## Enlaces

- Hugging Face del proyecto: https://huggingface.co/ryugyosoft/onwx
- Documentación detallada: https://huggingface.co/ryugyosoft/onwx/blob/main/DETAILS.md
- Historial de cambios: https://huggingface.co/ryugyosoft/onwx/blob/main/CHANGELOG.md
- README en inglés: https://huggingface.co/ryugyosoft/onwx/blob/main/README_en.md
- Instalador de Windows: https://huggingface.co/ryugyosoft/onwx/resolve/main/install.ps1
- Instalador de Ubuntu: https://huggingface.co/ryugyosoft/onwx/resolve/main/install.sh
- Aplicación hermana para NPU de Intel: https://huggingface.co/ryugyosoft/onw
- FastFlowLM (comparativa): https://github.com/FastFlowLM/FastFlowLM
- Paquete Qwen4 35B-A3B: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onwx
- Paquete Qwen3.6 35B-A3B: https://huggingface.co/ryugyosoft/Qwen3.6-35B-A3B-onwx
- Paquete Cascade-3 30B-A3B: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B-onwx
- Paquete MiniCPM5 15B-A2.5B: https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onwx
- Paquete Muse Glimmer 1.5 30B: https://huggingface.co/ryugyosoft/Muse-Glimmer-1.5-30B-onwx
- Paquete Inkling 2 Mini: https://huggingface.co/ryugyosoft/Inkling-2-Mini-onwx
- Paquete Ternary Bonsai 2.5 27B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onwx
- Paquete Loyal 6GB: https://huggingface.co/ryugyosoft/Loyal-6GB-onwx
- Paquete Ternary Bonsai 2 27B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-27B-onwx
- Paquete Ternary Bonsai 2 9B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-9B-onwx
- Paquete Ternary Bonsai 2 4B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-4B-onwx
- Paquete Qwen3.5 9B: https://huggingface.co/ryugyosoft/Qwen3.5-9B-onwx
- Paquete Qwen3.5 4B: https://huggingface.co/ryugyosoft/Qwen3.5-4B-onwx
- Paquete LLM-jp 4.2 8B: https://huggingface.co/ryugyosoft/llm-jp-4.2-8b-onwx
- Paquete LLM-jp 4.1 8B: https://huggingface.co/ryugyosoft/llm-jp-4.1-8b-onwx
