# Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed

## Resumen

Qwen3.8-27B-MTPLX-Bare-Speed es un empaquetado cuantizado en 4 bits del modelo Qwen/Qwen3.8-27B (27.000 millones de parámetros, ventana de contexto de 262.144 tokens) preparado por el usuario Youssofal para ejecutarse sobre Apple Silicon mediante el runtime MTPLX. El pack ocupa 16,31 GB de descarga e incluye la torre de visión completa, lo que lo convierte en la variante más ligera de las tres builds MTPLX publicadas para este modelo.

El interés del empaquetado reside en el uso de decodificación especulativa con la cabeza de borrador (draft head) propia del modelo: MTPLX propone hasta tres tokens por adelantado y el modelo completo los valida con la regla de rechazo exacta, de modo que la distribución de salida se mantiene idéntica a la del modelo original a cambio de una pequeña penalización de cómputo en los borradores fallidos.

Está pensado para Macs con 32 GB de memoria o más (chips M3, M4 y M5), con soporte de visión, tool calling y agentes de código (Claude Code, Codex, OpenCode, Pi, Hermes). La licencia es Apache-2.0 y los pesos se distribuyen en formato safetensors para la librería `mtplx`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B), con cabeza de borrador para decodificación especulativa; sin datos de detalles internos en la información disponible |
| Parámetros totales | 27.000 millones (según la model card; el recuento de parámetros de Hugging Face figura como no verificado) |
| Parámetros activos | No aplica: modelo denso, todos los parámetros participan en cada token |
| Longitud de contexto | 262.144 tokens en el modelo original; MTPLX planifica 77.824 tokens con 32 GB de memoria, 126.976 con 36 GB y 262.144 con 48 GB o más |
| Tipos de cuantización | 4 bits en grupos de 64 para todas las matrices del LLM y de la cabeza de borrador; convoluciones, normalizaciones y torre de visión (333 tensores) en 16 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `mtplx`), 16,31 GB de descarga (17,2 GB de tamaño de repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer denso de 27.000 millones de parámetros «para programación, razonamiento e imágenes», según la model card, con una ventana de contexto de 262.144 tokens y una cabeza de borrador propia para multi-token prediction (MTP). Al ser denso, todos los parámetros se activan en cada token, lo que lo hace más lento que un modelo MoE del mismo tamaño. No se especifican en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El pack Bare Speed no modifica la arquitectura: cuantiza a 4 bits por grupos de 64 todas las matrices del lenguaje y de la cabeza de borrador, y mantiene en 16 bits las convoluciones, las normalizaciones y los 333 tensores de la torre de visión. La inferencia usa decodificación especulativa: se proponen hasta tres tokens con la cabeza de borrador y el modelo completo los verifica con la regla de rechazo exacta, de forma que las probabilidades de salida coinciden con las del modelo original. Existe un modo «S-Mode» que relaja la exactitud a cambio de velocidad, pero está desactivado por defecto (`--s-mode`).

## Capacidades

- Generación de texto, razonamiento y programación en un modelo denso de 27.000 millones de parámetros con 262.144 tokens de contexto nominal.
- Comprensión de imágenes: pipeline `image-text-to-text`; la torre de visión está completa en el pack y lee capturas de pantalla, diagramas y fotografías.
- Tool calling y function calling (etiquetado como `tool-calling` en la ficha de Hugging Face).
- Uso como agente de código: integración documentada con Claude Code, Codex, OpenCode, Pi y Hermes.
- Conversaciones multi-turno con memoria incremental: «un chat conserva lo que ha leído; el siguiente mensaje lee solo lo nuevo».
- Modos de esfuerzo de razonamiento configurables: bajo, medio y xhigh (etiquetas think internas del modelo).
- Muestreo por defecto del autor original: temperatura 1.0, top-p 0.95, top-k 20.

## Casos de uso

- Asistente de programación en local con Claude Code, Codex u OpenCode: `mtplx start claude-code --model Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed` descarga el pack, lo arranca y abre la herramienta de agente sobre él; adecuado porque el modelo soporta tool calling y el pack está optimizado para decodificación especulativa, con 65,2 tokens por segundo en tareas de código (M5 Max, esfuerzo medio).
- Generación de respuestas largas de razonamiento: en las pruebas del autor genera respuestas de 52.740 tokens a 32,4 tokens por segundo y de 34.000-37.000 tokens a 35,7 y 32,0 tokens por segundo con esfuerzo máximo, gracias a la ventana de 262.144 tokens y la cabeza de borrador.
- Análisis de capturas de pantalla y diagramas: al incluir la torre de visión completa, permite pasar imágenes junto al prompt para tareas de depuración visual, lectura de diagramas de arquitectura o revisión de interfaces.
- Servidor local compatible con OpenAI y Anthropic: `mtplx serve --model ...` expone ambas APIs en `127.0.0.1:8000`, de modo que aplicaciones clientes existentes pueden consumir el modelo sin reescritura.
- Flujos agenticos multi-paso en local con contexto largo: con 48 GB o más de memoria el runtime planifica conversaciones de hasta 262.144 tokens, útil para sesiones de agente que acumulan salida de herramientas y ficheros leídos.
- Prototipado de pipelines de IA sin dependencia de la nube en Macs de 32 o 36 GB: el pack de 16,31 GB es la variante que cabe con holgura en esos equipos (Optimized Speed, de 20,70 GB, queda como «ajuste apretado»).

## Benchmarks y rendimiento

El autor publica una comparación de fidelidad frente a Qwen/Qwen3.8-27B en BF16, con divergencia KL media sobre 2.389 textos mixtos de código, prosa, JSON y otros lenguajes. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Pack | Descarga | Cuantización | KL media (código) | KL media (textos mixtos) | Misma primera palabra (top-1, mixtos) |
|---|---:|---|---:|---:|---:|
| Bare Speed | 16,31 GB | 4 bits | 0,0376 | No medido | No medido |
| Optimized Speed | 20,70 GB | 4 bits, partes sensibles en 8 bits | 0,0220 | 0,012 | 96,0 % |
| Optimized Quality | 29,97 GB | 8 bits | 0,00105 | 0,0005 | 99,3 % |

Rendimiento declarado del pack Bare Speed en un MacBook Pro con M5 Max, MTPLX 2.7.0, muestreo del autor original y respuestas de cualquier longitud (el pack no se ha vuelto a medir en versiones posteriores):

| Prueba | Tokens por segundo |
|---|---:|
| Tarea de código, esfuerzo medio | 65,2 |
| Respuestas de 34.000 y 37.000 tokens, esfuerzo máximo | 35,7 y 32,0 |
| Una respuesta de 52.740 tokens | 32,4 |

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (M3, M4 y M5), macOS 14 o posterior, con la librería MTPLX instalable vía Homebrew (`brew install youssofal/mtplx/mtplx`) o pip (`pip install mtplx`).
- Memoria unificada: 32 GB o más para este pack; con 36 GB o más el propio runtime sugiere Qwen 4 35B-A3B como primera opción. Con 16 a 31 GB en M3/M4/M5 el autor recomienda Bonsai 2 27B; los Macs M1/M2 de 32-36 GB deben usar la variante FP16.
- Longitud de conversación planificada por MTPLX según memoria: 77.824 tokens con 32 GB, 126.976 con 36 GB y 262.144 con 48 GB o más.
- No cabe en GPU consumer de NVIDIA: el pack está en formato safetensors para MLX/MTPLX, no en GGUF, y el runtime solo está documentado para Mac.
- Opciones de despliegue: aplicación MTPLX, CLI `mtplx start <herramienta>` y `mtplx serve` con API compatible con OpenAI y Anthropic en `127.0.0.1:8000`.
- Throughput: 65,2 tokens por segundo en código con esfuerzo medio y 32-36 tokens por segundo en respuestas de decenas de miles de tokens, medido en M5 Max. No hay datos de latencia medidos en otros chips.

## Comparativa con modelos similares

| Pack | Descarga | Cuantización | KL media (código) | Memoria recomendada | Licencia |
|---|---:|---|---:|---|---|
| Bare Speed (este) | 16,31 GB | 4 bits | 0,0376 | Desde 32 GB | Apache-2.0 |
| Qwen3.8-27B-MTPLX-Optimized-Speed | 20,70 GB | 4 bits + 8 bits en partes sensibles | 0,0220 | 48 GB o más (ajuste apretado en 32-36 GB) | Apache-2.0 |
| Qwen3.8-27B-MTPLX-Optimized-Quality | 29,97 GB | 8 bits | 0,00105 | 64 GB o más | Apache-2.0 |
| Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed | No disponible | Ternaria | No disponible | 16-31 GB | No disponible |

Frente a las otras builds del mismo modelo, Bare Speed reduce la descarga ~21 % respecto a Optimized Speed y ~46 % respecto a Optimized Quality, a cambio de una divergencia KL en código 1,7 veces mayor que Optimized Speed (0,0376 frente a 0,0220). Los datos de KL en textos mixtos y de coincidencia top-1 no se han medido para este pack.

## Limitaciones y advertencias

- Es un modelo denso de 27.000 millones de parámetros activados por token: el propio autor advierte de que es más lento que un MoE de tamaño equivalente.
- No hay mediciones de benchmarks de tareas (razonamiento, código, matemáticas) para el pack; la única evidencia publicada es la divergencia KL frente al modelo base.
- El pack Bare Speed no tiene medidas de KL en textos mixtos ni de coincidencia en la primera palabra, por lo que su fidelidad en dominios distintos del código es desconocida.
- El rendimiento se ha medido solo en M5 Max con MTPLX 2.7.0; el autor indica que no se ha vuelto a medir en versiones posteriores de la aplicación.
- La librería `mtplx` y el formato atan la ejecución a macOS 14+ y Apple Silicon; no hay pesos GGUF ni soporte documentado para CUDA, vLLM, llama.cpp, Ollama o TGI.
- Con 32 o 36 GB la longitud de conversación efectiva se recorta a 77.824 y 126.976 tokens respectivamente, lejos de los 262.144 nominales.
- El modo S-Mode relaja la exactitud para ganar velocidad; está desactivado por defecto y conviene no activarlo en usos que exijan fidelidad al modelo original.
- El recuento de parámetros de Hugging Face está marcado como no verificado; el dato de 27.000 millones procede de la model card.
- Idioma: la ficha de Hugging Face no declara idiomas soportados, por lo que la calidad multilingüe no se puede verificar con la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base es de Qwen y conviene revisar su model card original por si impone condiciones adicionales no recogidas aquí.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- MTPLX (web oficial): https://mtplx.com
- Comparativa de packs MTPLX: https://mtplx.com/compare/
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Variante Optimized Quality: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Alternativa de menor memoria: https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Alternativa Qwen 4 35B-A3B: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Alternativa Qwen 3.5 9B FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
