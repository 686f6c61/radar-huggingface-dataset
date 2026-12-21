# prithivMLmods/microsoft-Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B es un agente GUI multimodal para Android desarrollado por Microsoft, publicado el 4 de diciembre de 2026 y afinado a partir de Qwen/Qwen3.5-4B. Con 4,33 mil millones de parámetros, recibe la captura de pantalla actual del teléfono, la tarea en lenguaje natural y los resúmenes de pasos previos, y emite un bloque de razonamiento, un resumen de paso y una acción estructurada en XML (`click`, `type`, `scroll`, `navigate`, `answer`) normalizada sobre una rejilla de coordenadas `[0, 1000]`.

El modelo se entrenó con siete rondas de "Data–Model Co-Evolution" y LoRA de rango 16 (`α=32`) sobre todas las capas lineales del modelo de lenguaje, manteniendo congelados el codificador de visión y el proyector. La ventana de contexto es de 262.144 tokens, lo que permite mantener el historial completo de una trayectoria de interacción. En AndroidWorld (116 tareas, media de 3 ejecuciones) eleva la tasa de éxito del 37,4 % del Qwen3.5-4B base al 54,3 %.

La relevancia práctica está en que es un agente de "computer use" móvil de tamaño medio, con licencia MIT y harness abierto, que puede ejecutarse en local. Esta variante GGUF, publicada por prithivMLmods, añade cuantizaciones con imatrix y soporte de Multi-Token Prediction (MTP) para decodificación especulativa sin modelo borrador separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) derivado de Qwen/Qwen3.5-4B, con LoRA rango 16 en capas lineales del LM |
| Parametros totales | 4.326.350.848 (aprox. 4,33 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (el modelo base microsoft/Sico-GUI-4B se distribuye para Transformers) |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 88,6 GB (todas las cuantizaciones) |
| Decodificación especulativa | Sí, mediante MTP integrado en los pesos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con codificador de visión y proyector. El ajuste se realizó con LoRA de rango 16 y `α=32` sobre todas las capas lineales del modelo de lenguaje, con el codificador de visión y el proyector congelados. El entrenamiento se llevó a cabo en siete rondas de Data–Model Co-Evolution, acumulando aproximadamente 3,4 días de cómputo en 8 GPU NVIDIA H20.

La ronda final empleó 102.817 ejemplos: 90.830 de trayectorias de emulador y 11.987 de capacidades de interfaz generadas mediante State Machine Graph (SMG). El bucle de salida incluye un bloque de razonamiento, un resumen de paso y una llamada a herramienta en XML con coordenadas normalizadas a `[0, 1000]`. La variante GGUF añade MTP (Multi-Token Prediction): cabezas adicionales en el propio modelo que predicen varios tokens futuros por pasada, lo que permite decodificación especulativa local sin un modelo borrador externo. Las cuantizaciones IQ se generaron con calibración por matriz de importancia (imatrix).

## Capacidades

- Generación de texto y razonamiento multimodal: procesa la captura de pantalla del dispositivo junto con la instrucción en lenguaje natural.
- Control de interfaz Android: acciones `click`, `type`, `scroll`, `navigate` y `answer` emitidas como `<tool_call>` XML con coordenadas en rejilla `[0, 1000]`.
- Razonamiento multi-paso: mantiene resúmenes de pasos previos a lo largo de trayectorias largas gracias a los 262.144 tokens de contexto.
- Soporte de tool calling / function calling mediante el esquema XML estructurado.
- Comportamiento de agente: planificación y ejecución iterativa sobre el estado observado de la pantalla.
- Modo de razonamiento explícito: el modelo emite un bloque de pensamiento antes de la acción (etiquetas think).
- Decodificación especulativa con MTP integrado en los pesos GGUF.
- Multilingüe: limitado al inglés según la model card.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el agente ejecuta tareas de extremo a extremo sobre el emulador y valida flujos de interfaz, sustituyendo scripts frágiles por instrucciones en lenguaje natural; su contexto de 262.144 tokens permite conservar toda la trayectoria de prueba.
- Asistencia remota a usuarios móviles: dado un objetivo descrito por el usuario, el modelo inspecciona la pantalla y propone o ejecuta los toques y desplazamientos necesarios, útil en soporte técnico de primer nivel.
- Agentes de compra o reserva en apps nativas: completar formularios y navegar por menús con acciones `type` y `navigate`, con la salida XML lista para ser consumida por un ejecutor de acciones.
- Investigación en computer-use agents: banco de pruebas reproducible con harness y plantilla de system prompt abiertos, licencia MIT y evaluación pública en AndroidWorld para comparar estrategias de planificación.
- Despliegue en dispositivo o en un servidor modesto: las cuantizaciones IQ4_XS (2,62 GB) e IQ4_NL (2,71 GB) permiten inferencia local con llama.cpp u Ollama en equipos sin GPU de datacenter.
- Generación de datos sintéticos de trayectorias: el modelo puede etiquetar capturas con acciones y resúmenes de paso para ampliar datasets de entrenamiento de agentes GUI.
- Integración en pipelines de automatización con vLLM (versión 0.24.0 indicada por el autor) para servir el modelo en BF16 a varios clientes concurrentes.

## Benchmarks y rendimiento

| Modelo | Parametros | AndroidWorld (116 tareas, media de 3 ejecuciones) |
|---|---|---|
| Sico-GUI-0.8B | 0,8 B | 29,0 % |
| Sico-GUI-2B | 2 B | 41,1 % |
| Qwen3.5-4B (base) | 4 B | 37,4 % |
| Sico-GUI-4B | 4,33 B | 54,3 % |
| Sico-GUI-9B | 9 B | 61,5 % |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni mediciones de latencia o throughput para las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): BF16 8,67 GB; IQ4_XS 2,62 GB; IQ4_NL 2,71 GB; IQ3_M 2,26 GB; IQ2_M 1,87 GB. Hay que sumar la memoria del codificador de visión, la caché KV (crítica con 262.144 tokens de contexto) y el overhead del runtime.
- GPU recomendadas: el entrenamiento se hizo en 8× NVIDIA H20; para inferencia en BF16 se recomienda A100 40 GB, H100 o L40S. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o RTX 3090 son suficientes para pesos y contexto moderado.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ4_XS, IQ4_NL o Q3_K_L en GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070) si se limita la longitud de contexto; las variantes IQ2 (1,68-1,87 GB) caben incluso en equipos con poca VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, vLLM 0.24.0 y Transformers para el modelo base; el formato GGUF con MTP está pensado para llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El MTP integrado está orientado a reducir la latencia de decodificación frente a la generación autorregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld | Licencia | Formato |
|---|---|---|---|---|---|
| Sico-GUI-4B (este) | 4,33 B | 262.144 | 54,3 % | MIT | GGUF, Transformers |
| Sico-GUI-2B | 2 B | no disponible | 41,1 % | MIT | no disponible |
| Sico-GUI-9B | 9 B | no disponible | 61,5 % | MIT | no disponible |
| Qwen3.5-4B (base) | 4 B | no disponible | 37,4 % | no disponible | Transformers |

No se dispone de datos de otros agentes GUI móviles comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en control de interfaz Android; su rendimiento fuera de tareas GUI no está documentado.
- Idioma: solo inglés según la model card; las instrucciones en castellano no están soportadas oficialmente.
- Las cuantizaciones de 2 y 3 bits (IQ2_*, IQ3_XXS) presentan pérdida de calidad reconocida por el autor; para producción se recomienda IQ4_XS o IQ4_NL como mínimo.
- Riesgo de alucinación de acciones: el modelo puede emitir coordenadas o elementos de interfaz inexistentes en la pantalla; conviene validar las acciones antes de ejecutarlas en un dispositivo real.
- El contexto de 262.144 tokens implica un consumo de caché KV elevado; en hardware limitado habrá que truncar el historial de pasos.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse antes de redistribuir.
- El repositorio GGUF tiene 0 descargas y 1 like en el momento de la consulta; es una cuantización de terceros (prithivMLmods), no oficial de Microsoft.
- El soporte de MTP depende del runtime: solo los clientes de llama.cpp que implementen MTP aprovecharán la decodificación especulativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo del que deriva: https://huggingface.co/Qwen/Qwen3.5-4B
- Pesos BF16: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF/blob/main/microsoft-Sico-GUI-4B.BF16.gguf
- Cuantización recomendada IQ4_XS: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF/blob/main/microsoft-Sico-GUI-4B.IQ4_XS.gguf
- Cuantización recomendada IQ4_NL: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF/blob/main/microsoft-Sico-GUI-4B.IQ4_NL.gguf
