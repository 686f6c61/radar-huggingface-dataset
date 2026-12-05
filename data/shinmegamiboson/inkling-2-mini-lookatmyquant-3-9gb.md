# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9GB es una compresión extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 5.400 millones activos. El autor de la cuantización, shinmegamiboson, aplica el compilador LookAtMyQuant para reducir los 18,89 GB de pesos nativos en texto a 3,85 GB, lo que equivale a 1,18 bits por parámetro de texto y a un factor de compresión de 4,9 veces. El resultado se empaqueta para los runtimes MLX (Apple Silicon) y CUDA (NVIDIA).

La relevancia de esta build radica en que permite ejecutar un modelo MoE de 26.000 millones de parámetros en dispositivos Apple con solo 8 GB de memoria unificada, como un Mac de 8 GB o un iPhone 15 Pro o 16 con el límite de memoria ampliado. Para ello se apoya en un drafter DSpark de 4 bits de 179 MB que habilita decodificación especulativa y mantiene un consumo de 3,54 GiB activos y 4,57 GiB en pico de decodificación.

El precio de esta compresión es una degradación medible: el modelo pierde calidad frente al profesor BF16 original, con un 86,5 % en GSM8K y un 59,2 % en HumanEval sin el límite de tokens de razonamiento, que suben a 88,5 % y 70,7 % respectivamente al aplicar `--max-thinking-tokens 960`. Es, por tanto, una build orientada a escenarios donde la restricción de memoria es el factor dominante y no a producción de alta fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bucle de visitas lógicas; empaquetado con trellis |
| Parámetros totales | 26.400 millones (26,4B) |
| Parámetros activos | 5.400 millones (5,4B) |
| Longitud de contexto | 16.384 tokens verificados en la evaluación de recall; longitud máxima no especificada |
| Tipos de cuantización | 1,18 bits por parámetro de texto (códigos trellis `ht2`/`ht3`/`rtr1`/`rtr4`); drafter DSpark a 4 bits |
| Idiomas soportados | Inglés (en); evaluación multilingüe de 13 idiomas solo como métrica de KL |
| Licencia | Apache 2.0 |
| Formato de pesos | Empaquetado propietario para el runtime LookAtMyQuant (MLX y CUDA); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos con 26,4B parámetros totales y 5,4B activos, lo que sitúa su coste computacional por token en el rango de un modelo denso de 5-6B. La build cuantizada reorganiza los pesos mediante un esquema de "knapsack" con bucle de MoE y un reparto Fisher quirúrgico en grupos de 128 filas: asigna códigos trellis de bloque vectorial y de fila de 4 KB de SRAM (`ht2`, `ht3`, `rtr1`, `rtr4`) a lo largo de 48 visitas lógicas a 1,18 bpp, con suelos dedicados para las capas de atención y promoción selectiva de grupos de valores atípicos con alto valor Fisher.

Sobre esa base se aplica un proceso de QAT proximal DAgger en dos pasadas: destilación de prefijos del estudiante contra el profesor BF16 sobre datos de matemáticas, código, razonamiento y texto en 13 idiomas sin solapamiento, lo que rescata la compresión a 1,18 bpp del colapso típico del PTQ estático. Finalmente, 500 pasos de pulido conjunto de escala y "steering" con plantilla de chat de 6 clases ajustan las columnas de entrada pre-Hadamard. El resultado se acompaña de un drafter DSpark de 4 bits de 179 MB que permite decodificación especulativa con una media de 2,89 tokens por comprobación.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat.
- Razonamiento matemático de varios pasos, con trazas de razonamiento delimitadas por etiquetas think y un límite configurable de tokens de pensamiento.
- Generación de código, evaluada sobre los 164 problemas ejecutables de HumanEval.
- Modo de razonamiento con `reasoning_effort` configurable y cierre controlado de trazas largas.
- Capacidad de visión limitada: 4 de 4 aciertos en la prueba Vision VQA reportada por el autor.
- Soporte de tool calling y flujos agénticos, con métricas KL específicas para las clases de herramientas y agentes.
- Recuperación en contexto largo: 16 de 16 aciertos en la prueba de profundidad-contraste a 16.384 tokens (8 agujas factuales y 8 copias literales).
- Decodificación especulativa mediante el drafter DSpark, con 2,89 tokens por comprobación.
- Multilingüe limitado: el modelo declara solo inglés; la evaluación de 13 idiomas se usa como métrica de fidelidad, no como capacidad soportada.

## Casos de uso

- Inferencia local en Apple Silicon de 8 GB: el modelo cabe en un Mac de 8 GB o en un iPhone 15 Pro o 16 con el límite de memoria ampliado, junto al drafter de 179 MB, lo que permite asistentes conversacionales totalmente offline en hardware de consumo.
- Asistente de matemáticas paso a paso en el dispositivo: con un 88,5 % en GSM8K y el límite de 960 tokens de razonamiento, puede resolver problemas aritméticos y algebraicos escolares mostrando los pasos, sin conexión a red.
- Generación de código en entornos con memoria restringida: con un 70,7 % estricto en HumanEval, es adecuado para autocompletado y generación de funciones en editores o portátiles de gama baja donde no cabe un modelo mayor.
- Prototipado de agentes con tool calling: las métricas KL de las clases de herramientas (0,3107) y agentes (0,2563) indican que conserva razonablemente el comportamiento de llamada a funciones, útil para demos de agentes en local.
- Procesamiento de documentos largos en el dispositivo: los 16.384 tokens de contexto verificados con 16 de 16 aciertos en recuperación permiten resumir o extraer datos de informes y contratos sin salir del dispositivo.
- Servicio HTTP local de bajo consumo: el comando `lamq serve` expone una API en el puerto indicado con interfaz web, útil para montar un endpoint de generación en una estación de trabajo con GPU NVIDIA modesta o en un Mac.
- Evaluación e investigación de técnicas de cuantización extrema: la familia de builds (de 3,9 a 12,8 GB) con métricas KL y benchmarks publicados sirve como banco de pruebas reproducible para estudiar el compromiso entre bits por parámetro y calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los pesos empaquetados, con `max_new_tokens = 1.536`, decodificación greedy y `reasoning_effort="none"`, sobre `openai/gsm8k` (`test[:200]`) y los 164 problemas ejecutables de `openai/openai_humaneval`. La columna "sin límite → con límite" refleja la puntuación sin y con `--max-thinking-tokens 960`.

| Build | GB de texto | bpp | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|
| Original BF16 (profesor) | 18,89 | 5,80 | 0,0000 | 94,0 % → 94,5 % | 89,6 % → 97,0 % |
| 12,8 GB | 12,74 | 3,92 | 0,0465 | 94,5 % → 96,0 % | 90,9 % → 95,7 % |
| 11,2 GB | 11,16 | 3,43 | 0,0461 | 95,0 % → 97,5 % | 88,4 % → 95,1 % |
| 8,9 GB | 8,85 | 2,72 | 0,0530 | 95,0 % → 96,5 % | 84,8 % → 94,5 % |
| 5,4 GB | 5,38 | 1,65 | 0,1440 | 92,5 % → 93,5 % | 76,8 % → 85,4 % |
| 4,7 GB | 4,72 | 1,45 | 0,1668 | 90,5 % → 94,5 % | 67,1 % → 78,0 % |
| Esta build (3,9 GB) | 3,85 | 1,18 | 0,2329 | 86,5 % → 88,5 % | 59,2 % → 70,7 % |

Métricas adicionales de esta build:

| Métrica | Valor |
|---|---:|
| KL media con plantilla de chat, 6 clases | 0,2329 |
| KL herramientas / agentes | 0,3107 / 0,2563 |
| KL razonamiento / código / prosa | 0,1752 / 0,3001 / 0,1184 |
| KL multilingüe / filas de copia | 0,2368 / 0,3171 |
| KL TextMix crudo (en, chat, código / 13 idiomas) | 0,2189 / 0,6058 |
| Recall de contraste a 16k (con límite / margen crudo) | 16/16 (+4,16 / +4,28 nats; 8/8 agujas, 8/8 copias) |
| Vision VQA | 4/4 |

Rendimiento en Apple M5 Max con el drafter de 4 bits: 1.353 tok/s en prefill con T=512, 75,2 tok/s en decodificación serial, 118,3 tok/s en decodificación con borrador para matemáticas y 96,3 tok/s para código.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 3,81 GB (3,54 GiB) activos y 4,91 GB (4,57 GiB) en pico de decodificación, incluido el drafter de 179 MB.
- Cabe en dispositivos Apple de 8 GB, como Macs de 8 GB o iPhone 15 Pro o 16 con `increased-memory-limit`.
- GPU recomendadas: Apple Silicon (M5 Max es la referencia medida); en NVIDIA, el runtime CUDA soporta generación Triton y decodificación DSpark nativa PTX mediante `--drafter auto`.
- No se especifican requisitos mínimos para GPU NVIDIA de consumo; el tamaño reducido sugiere compatibilidad con tarjetas de 8 GB o más, pero no hay datos publicados.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve` con interfaz web) y API de Python mediante `runtime_mlx.Runtime`. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos en Apple M5 Max: 1.353 tok/s de prefill a T=512 y entre 75,2 y 118,3 tok/s de decodificación según el modo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-LookAtMyQuant-3.9GB | 26,4B totales / 5,4B activos | 16k verificado | 88,5 % (con límite) | 70,7 % (con límite) | Apache 2.0 | Runtime LookAtMyQuant (MLX, CUDA) |
| Inkling-2-Mini-LookAtMyQuant-5.4GB | 26,4B totales / 5,4B activos | 16k verificado | 93,5 % (con límite) | 85,4 % (con límite) | Apache 2.0 | Runtime LookAtMyQuant (MLX, CUDA) |
| Inkling-2-Mini BF16 original | 26,4B totales / 5,4B activos | no disponible | 94,5 % (con límite) | 97,0 % (con límite) | Apache 2.0 | Pesos BF16 estándar |
| Modelos densos de 5-7B cuantizados a 4 bits | 5-7B | variable | no disponible | no disponible | variable | llama.cpp, Ollama, vLLM |

La comparación más directa es interna a la familia LookAtMyQuant: cada escalón de compresión gana memoria a costa de calidad. Frente a un modelo denso de 5-7B en 4 bits, esta build ofrece 5,4B parámetros activos con mayor huella efectiva en disco pero menor que el modelo completo en BF16, aunque no hay datos públicos que permitan una comparación de rendimiento directa.

## Limitaciones y advertencias

- Degradación de calidad significativa: el 70,7 % en HumanEval con límite de razonamiento queda lejos del 97,0 % del profesor BF16, y el 88,5 % en GSM8K frente al 94,5 % original.
- El límite `--max-thinking-tokens 960` es necesario para que el modelo cierre las trazas de razonamiento; sin él, las puntuaciones caen a 86,5 % en GSM8K y 59,2 % en HumanEval.
- La divergencia respecto al profesor es alta en código (KL de 0,3001) y en herramientas (0,3107), lo que desaconseja su uso en pipelines de código en producción sin validación adicional.
- Idioma: solo declara inglés; la evaluación de 13 idiomas mide fidelidad respecto al profesor, no capacidad real de generación multilingüe.
- Riesgo de alucinación inherente al modelo base y agravado por la compresión a 1,18 bpp; no hay evaluación específica de factualidad publicada.
- Dependencia de un runtime propietario: requiere el paquete LookAtMyQuant desde GitHub, sin soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integración con infraestructura existente.
- El formato de pesos no es estándar (no safetensors ni GGUF), lo que complica la auditoría y la conversión a otros ecosistemas.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini y del runtime.
- Build de nicho con pocas descargas (195) y 3 likes en el momento de la consulta; no hay validación independiente de los resultados publicados.
- El repositorio ocupa 11,3 GB aunque los pesos de texto sean 3,85 GB, probablemente por incluir artefactos adicionales; verificar el contenido antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark de 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio web de LookAtMyQuant: https://lookatmyquant.com/
