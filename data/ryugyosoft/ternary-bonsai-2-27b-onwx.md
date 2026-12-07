# ryugyosoft/Ternary-Bonsai-2-27B-onwx

## Resumen

Ternary-Bonsai-2-27B-onwx es una conversión del modelo Ternary-Bonsai-2-27B de Prism ML (a su vez un reentrenamiento con pesos ternarios de Qwen3.8-27B) para ejecutarse exclusivamente sobre la NPU XDNA2 de los procesadores AMD Ryzen AI. Lo publica el usuario ryugyosoft como parte del ecosistema onwx, una aplicación que permite correr LLM en la NPU de un PC con Windows sin GPU dedicada. El repositorio incluye tanto los pesos en formato ternario de 2 bits como los programas NPU precompilados (xclbin e instrucciones) necesarios para la inferencia.

El modelo resuelve un problema concreto: desplegar un modelo de 27B de parámetros en hardware de consumo sin tarjeta gráfica, aprovechando la NPU integrada de las plataformas Strix Point y Strix Halo. Al mantener los pesos en 2 bits (unos 2,1 bits por peso) y ejecutar toda la cadena de cálculo (matrices, DeltaNet, atención y LM head) en los 32 motores de IA de la NPU, el consumo de memoria se sitúa en torno a 8,8 GB más unos 34 MB por cada 1.000 tokens de contexto.

La arquitectura subyacente combina atención con capas Gated DeltaNet, según las etiquetas del modelo, y soporta modo de razonamiento y tool calling. El contexto máximo es de 262.144 tokens. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque el despliegue está atado al ecosistema onwx y al hardware AMD Ryzen AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas Gated DeltaNet y atención (derivada de Qwen3.8-27B) |
| Parametros totales | 27B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria de 2 bits (pesos en {-1, 0, +1}, ~2,1 bits por peso, escalas bf16 cada 128 pesos); caché KV en int8; cálculo en bfp16 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de onwx (`blobs/L*.wgt`, `embed.npz`, planes NPU en `plans/`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3.8-27B, reentrenado por Prism ML con pesos ternarios y posteriormente convertido por ryugyosoft al formato de onwx. La arquitectura combina capas de atención con capas Gated DeltaNet, un mecanismo de estado recurrente lineal que reduce el coste de cómputo en secuencias largas. Los pesos se almacenan en el formato MLX de 2 bits original (signo ternario en 2 bits más escalas bf16 cada 128 pesos), reordenados según el orden de lectura de los motores de la NPU.

La inferencia se reparte entre los 32 motores de IA de la NPU: 16 motores calculan productos matriz-vector leyendo los pesos, 8 se encargan de DeltaNet y 4 de la atención. Para el prellenado de prompts largos (bloques de 1.024 y 2.048 tokens) se usan los 32 motores procesando capa a capa, con cálculo en bloque de coma flotante (bfp16) y expansión de los pesos ternarios en la propia NPU justo antes de cada capa (incremento de memoria de unos 0,5 GB). La caché de atención se rota por cabeza con matrices de Hadamard y se guarda en int8. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento (thinking mode) activable, con etiquetas think.
- Soporte de tool calling / function calling.
- Razonamiento multi-paso orientado a agentes.
- Procesamiento de contexto largo de hasta 262.144 tokens.
- Inferencia íntegra en NPU, sin uso de GPU.
- API compatible con OpenAI en `http://127.0.0.1:8100/v1`.
- No tiene capacidad de visión: no procesa imágenes.

## Casos de uso

- Asistente conversacional local en portátiles con Ryzen AI: el modelo corre en la NPU dejando la CPU y la iGPU libres, con un consumo de memoria de unos 8,8 GB, adecuado para equipos con 16 GB o más.
- Automatización de atención al cliente en japonés e inglés: la ventana de 262.144 tokens permite manejar historiales de conversación muy largos y documentación de referencia en el mismo contexto.
- Agentes con tool calling en entornos de escritorio: la API compatible con OpenAI permite integrarlo en frameworks de agentes existentes sin adaptadores, ejecutando llamadas a funciones locales.
- Procesamiento de documentos largos en local: resúmenes y extracción de información sobre prompts de decenas de miles de tokens, con prellenado por bloques de 1.024/2.048 tokens (unos 8,5 minutos para 60.000 tokens en Ryzen AI Max+ 395).
- Generación de código asistida en un IDE local: el modo de razonamiento y el soporte de tool calling permiten integrarlo en asistentes de programación que invocan herramientas del sistema.
- Prototipado y evaluación de modelos ternarios sin infraestructura cloud: útil para investigadores que quieran medir el impacto de la cuantización a 2 bits en tareas concretas sobre hardware de consumo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en sectores con requisitos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia en Ryzen AI Max+ 395 con onwx 0.4.0 y modo de energía performance:

| Metrica | Valor |
|---|---|
| Prellenado de prompt | ~9,3 s para 1.000 tokens; ~28 s para 4.000 tokens (~110-150 tok/s) |
| Generación | ~6,9 tok/s |
| Tamano de descarga | 7,6 GB |
| Memoria usada | ~8,8 GB + ~34 MB por cada 1.000 tokens de contexto |
| Tiempo de carga | de pocos segundos a decenas de segundos (sin compilación) |
| Diferencia de prellenado por bloques vs. token a token | KL ≈ 0,002 en la distribución de salida |
| Impacto de la caché KV int8 | KL ≈ 0,0003 |

## Requisitos de hardware

- NPU XDNA2 de AMD Ryzen AI: series Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) y Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395).
- Windows 11 con driver NPU de AMD versión 32.0.203 o superior; Ubuntu es experimental (requiere driver amdxdna y XRT).
- Memoria RAM mínima de 16 GB; uso real en torno a 8,8 GB más contexto.
- No requiere GPU dedicada; toda la inferencia ocurre en la NPU.
- Despliegue mediante la aplicación onwx (instalación vía PowerShell en Windows o script curl en Ubuntu), que expone un servidor con API compatible con OpenAI.
- El modo de energía de la NPU debe fijarse en performance (`xrt-smi.exe configure --pmode performance`); en modo estándar el rendimiento cae alrededor de un 20 %.
- Throughput medido: ~6,9 tok/s de generación y ~110-150 tok/s de prellenado en Ryzen AI Max+ 395.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato de pesos y los planes NPU son específicos de onwx.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-27B-onwx | 27B | 262.144 | Ternaria 2 bits | Apache-2.0 | NPU AMD XDNA2 (onwx) |
| Ternary-Bonsai-2-27B (Prism ML, MLX 2-bit) | 27B | no disponible en la información | Ternaria 2 bits | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B (modelo original) | 27B | no disponible en la información | BF16 y otras | no disponible en la información | GPU |

La comparación con alternativas de la misma categoría (modelos de ~27B cuantizados agresivamente para hardware de consumo) no está disponible con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés e inglés de forma declarada; el rendimiento en castellano no está verificado.
- No procesa imágenes ni audio.
- El despliegue está atado a onwx y a la NPU XDNA2 de AMD; no funciona en GPU, CPU genérica ni Apple Silicon con este formato.
- La cuantización ternaria de 2 bits implica una pérdida de calidad frente al modelo original en precisión completa; no se han publicado evaluaciones que la cuantifiquen.
- Riesgo de alucinación inherente a los modelos generativos; no hay datos específicos de mitigación en la información disponible.
- El prellenado de contextos muy largos es lento: unos 8,5 minutos para ~60.000 tokens en el hardware de referencia, y empeora con la longitud.
- La ejecución en Ubuntu es experimental y requiere configuración manual de drivers.
- Las funciones de IA de Copilot+ que usan la NPU pueden degradar el rendimiento si se ejecutan en paralelo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-27B-onwx
- Modelo base (Prism ML, MLX 2-bit): https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
