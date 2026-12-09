# ryugyosoft/Ternary-Bonsai-2.5-27B-onwx

## Resumen

Ternary-Bonsai-2.5-27B-onwx es una conversión del modelo Ternary-Bonsai-2.5-27B de Prism ML (a su vez un reentrenamiento con pesos ternarios del Qwen3.8-27B de Alibaba) empaquetada específicamente para onwx, una aplicación que ejecuta modelos de lenguaje exclusivamente sobre la NPU XDNA2 de los procesadores AMD Ryzen AI. El repositorio incluye tanto los pesos del modelo como los programas NPU precompilados (xclbin e instrucciones) necesarios para la inferencia, de modo que no hay compilación en el equipo del usuario.

La relevancia de esta ficha reside en su enfoque de despliegue: un modelo de 27 000 millones de parámetros cuantizado a 2 bits (ternario, con valores -1, 0 y +1) que cabe en unos 9,2 GB de memoria y se ejecuta íntegramente en la NPU de un portátil o mini-PC con Ryzen AI Max+ 395, sin GPU dedicada. La arquitectura combina capas de atención con Gated DeltaNet (atención lineal con estado recurrente), y el autor reporta mejoras notables de la versión 2.5 sobre la 2 en tareas agénticas de código (SWE-bench Verified de 60,8 a 75,6).

El modelo está orientado a generación de texto y conversación, con soporte de modo de razonamiento y llamada a herramientas, y declara idiomas japonés e inglés. La licencia es Apache-2.0, heredada del modelo base. El rendimiento medido en un Ryzen AI Max+ 395 es de aproximadamente 115 tokens/s en lectura de prompt y 7,0 tokens/s en generación, con aceleración por decodificación especulativa (MTP) hasta unos 8,3-8,9 tokens/s en código y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) y capas de atención; pesos ternarios |
| Parametros totales | 27 000 millones (heredados del Qwen3.8-27B base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262 144 tokens (límite del modelo) |
| Tipos de cuantizacion | Ternaria de 2 bits (valores -1, 0, +1) con escalas bf16 cada 128 pesos; aproximadamente 2,1 bits por peso |
| Idiomas soportados | Japonés, inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de onwx: `blobs/L*.wgt` (pesos por capa en orden de lectura de la NPU), `embed.npz`, planes NPU en `plans/` (xclbin e instrucciones) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-27B, reentrenado por Prism ML con pesos ternarios (-1, 0, +1) en el marco del proyecto Ternary-Bonsai. La arquitectura conserva el esquema híbrido del modelo original: capas de atención estándar combinadas con capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en contextos largos. La versión 2.5 incorpora mejoras específicas para uso agéntico: codificación con múltiples llamadas a herramientas y tareas de varios pasos.

La conversión a onwx reorganiza los pesos ternarios en el orden de lectura de los 32 motores de IA de la NPU XDNA2, manteniendo el formato MLX de 2 bits (signo ternario en 2 bits más escalas bf16 cada 128 pesos). Durante la generación, 16 motores calculan productos matriz-vector mientras leen los pesos, 8 motores gestionan DeltaNet y 4 la atención. En la lectura de prompt, los pesos ternarios se expanden a bfp16 en la propia NPU justo antes de cada capa (sin retenerlos, con un incremento de memoria de unos 0,5 GB). La caché de atención aplica una rotación de Hadamard por cabeza y se almacena en int8, con una divergencia de distribución (KL) de aproximadamente 0,0003. El autor indica que no se han publicado detalles sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno en japonés e inglés.
- Modo de razonamiento (thinking mode), con etiquetas think gestionadas por la plantilla de chat.
- Llamada a herramientas (tool calling / function calling), reforzada en la versión 2.5.
- Razonamiento agéntico de varios pasos: el autor reporta mejoras en SWE-bench Verified, AppWorld y Terminal-Bench 2.1.
- Generación de código y tareas de terminal/CLI.
- Decodificación especulativa (MTP) integrada en onwx 1.4.0 o superior, con salida idéntica a temperatura 0.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8100/v1`.
- Sin capacidad de visión: el autor indica explícitamente que no lee imágenes.
- Sin soporte de audio declarado.

## Casos de uso

- Asistencia de código en local sobre portátil: un desarrollador puede ejecutar el modelo en la NPU de un Ryzen AI 300 o Max mientras usa la GPU integrada para otras tareas, aprovechando el soporte de tool calling para integrarlo en editores o terminales.
- Automatización de tareas de terminal: con Terminal-Bench 2.1 reportado en 60,1, el modelo es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en un bucle.
- Agentes de múltiples pasos con herramientas: AppWorld reportado en 90,5 indica buen desempeño en tareas con varias llamadas a API y estado intermedio, útil para prototipos de agentes empresariales.
- Atención al cliente en japonés e inglés: la ventana de 262 144 tokens permite mantener conversaciones largas con historial extenso, aunque la latencia de generación (7-9 tokens/s) limita su uso a asistentes no interactivos en tiempo real.
- Procesamiento por lotes de documentos largos: la lectura de prompt a unos 115 tokens/s y el soporte de hasta 262K tokens permiten resumir o extraer información de documentos extensos en equipos sin GPU dedicada.
- Despliegue en entornos con restricciones de hardware: al ejecutarse solo en NPU con unos 9,2 GB de memoria, encaja en mini-PC o portátiles Copilot+ donde no hay GPU discreta ni se quiere consumir la GPU integrada.
- Inferencia de bajo consumo: al usar exclusivamente la NPU, el consumo energético y la thermal son menores que en GPU, adecuado para estaciones de trabajo silenciosas.

## Benchmarks y rendimiento

Datos reportados por el autor (Prism ML) para la versión 2.5 frente a la 2:

| Benchmark | Bonsai 2 27B | Bonsai 2.5 27B |
|---|---|---|
| SWE-bench Verified | 60,8 | 75,6 |
| AppWorld | 51,2 | 90,5 |
| Terminal-Bench 2.1 | 52,8 | 60,1 |

Rendimiento de inferencia medido en Ryzen AI Max+ 395 (Windows), onwx 1.3.2 / 1.4.0:

| Métrica | Valor |
|---|---|
| Lectura de prompt | ~19,5 s para 2000 tokens (~115 tok/s) |
| Generación de texto | ~7,0 tok/s |
| Generación con MTP (código) | ~8,3 tok/s |
| Generación con MTP (razonamiento) | ~8,9 tok/s |
| Memoria en uso | ~9,2 GB + ~34 MB por 1K tokens de contexto |
| Descarga | 7,8 GB |
| Tiempo de carga | ~9 s (sin compilación) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI: series Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395).
- Memoria del sistema: 16 GB mínimo; en uso real unos 9,2 GB más ~34 MB por cada 1000 tokens de contexto.
- Windows 11 con controlador NPU de AMD 32.0.203 o superior; Ubuntu es experimental (requiere amdxdna y XRT).
- No requiere GPU dedicada; la inferencia se ejecuta íntegramente en la NPU.
- Modo de energía: el modo estándar reduce la frecuencia de la NPU y ralentiza un 20 % aproximadamente; se recomienda `xrt-smi configure --pmode performance`.
- Despliegue: aplicación onwx (instalación vía PowerShell o script de Ubuntu) con servidor compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es específico de la NPU.
- Latencia y throughput: ver tabla de benchmarks; la generación es de 7-9 tokens/s, adecuada para uso interactivo pausado pero no para alto rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento reportado |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-onwx | 27B (ternario 2 bits) | 262 144 | Apache-2.0 | NPU XDNA2 AMD | SWE-bench Verified 75,6; ~7-9 tok/s en Ryzen AI Max+ 395 |
| Ternary-Bonsai-2-27B-onwx | 27B (ternario 2 bits) | 262 144 | Apache-2.0 | NPU XDNA2 AMD | SWE-bench Verified 60,8; misma velocidad y memoria según el autor |
| Ternary-Bonsai-2.5-27B (MLX 2 bits) | 27B (ternario 2 bits) | 262 144 | Apache-2.0 | Apple Silicon (MLX) | Mismos benchmarks que la versión onwx; no disponible la velocidad en este formato |
| Qwen3.8-27B (modelo base) | 27B (bf16) | no disponible | no disponible | GPU | No disponible |

La comparativa con modelos de tamaño similar en formato bf16 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo japonés e inglés declarados; el rendimiento en castellano no está garantizado ni documentado.
- Sin capacidad de visión: no procesa imágenes.
- El throughput de generación (7-9 tokens/s) es bajo para aplicaciones interactivas en tiempo real o de alto volumen.
- Dependencia total de hardware AMD Ryzen AI con NPU XDNA2 y del ecosistema onwx; no es portable a GPU NVIDIA, Apple Silicon ni CPU sin reconversión.
- El soporte en Ubuntu es experimental y requiere controladores y XRT específicos.
- La interferencia con las funciones de IA de Copilot+ en Windows puede degradar el rendimiento de la NPU.
- La cuantización ternaria de 2 bits puede degradar la calidad frente al modelo base en tareas sensibles; no se han publicado evaluaciones de calidad por tarea en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la cadena de licencias del modelo base Qwen3.8-27B (no disponible en esta ficha).
- El formato de pesos es propietario de onwx; la reutilización fuera de esa aplicación requiere conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onwx
- Modelo base (MLX 2 bits): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- Versión anterior del modelo para onwx: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-27B-onwx
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
