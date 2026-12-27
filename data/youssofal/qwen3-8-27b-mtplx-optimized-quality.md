# Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Quality es un paquete de pesos cuantizados a 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, preparado por el usuario Youssofal para ejecutarse con MTPLX, un runtime de inferencia optimizado para Apple Silicon. El modelo base, desarrollado por Qwen (Alibaba), es un transformer denso de 27.000 millones de parametros con torre de vision, ventana de contexto de 262.144 tokens y un cabezal de borrador (draft head) propio para decodificacion especulativa.

La relevancia de este paquete radica en que conserva casi toda la distribucion de probabilidad original en BF16 —divergencia KL media de 0,00105 en textos de codigo y 0,0005 en textos mixtos, con un 99,3 % de coincidencia en el top-1— mientras reduce el espacio en disco a 29,97 GB. Está pensado para Macs con Apple Silicon de las series M3, M4 y M5 con 64 GB de memoria unificada o mas (ajustado en 48 GB), y soporta vision, tool calling y agentes de programacion como Claude Code, Codex, OpenCode, Pi y Hermes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision y cabezal de borrador para decodificacion especulativa (multi-token prediction) |
| Parametros totales | 27.000 millones (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica: modelo denso, todos los parametros participan en cada token |
| Longitud de contexto | 262.144 tokens (65.536 tokens en equipos de 48 GB) |
| Tipos de cuantizacion | 8 bits en grupos de 64 para todas las matrices del LM y del cabezal de borrador; convoluciones, normalizaciones y torre de vision (333 tensores) en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mtplx), 29,97 GB de descarga, 30,8 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.000 millones de parametros de Qwen, con torre de vision integrada para entrada image-text-to-text. Al ser denso, todos los parametros se activan en cada token, lo que lo hace mas lento que un modelo MoE de tamano equivalente. Incluye un cabezal de borrador propio que permite a MTPLX proponer hasta tres tokens por adelantado, validados despues por el modelo completo con la regla exacta de rechazo, de modo que las respuestas conservan las probabilidades originales del modelo.

Este paquete concreto no ha sido reentrenado: es una cuantizacion de Qwen/Qwen3.8-27B. La cuantizacion aplica 8 bits en grupos de 64 a todas las matrices del modelo de lenguaje y del cabezal de borrador, manteniendo en 16 bits las convoluciones, las normalizaciones y los 333 tensores de la torre de vision. El autor no proporciona detalles sobre los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que no estan disponibles en esta ficha.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: low, medium y xhigh.
- Generacion y edicion de codigo, con soporte declarado para agentes de programacion (Claude Code, Codex, OpenCode, Pi, Hermes).
- Vision: lectura de capturas de pantalla, diagramas y fotografias mediante la torre de vision completa incluida en el paquete.
- Tool calling y function calling.
- Agentes y razonamiento multi-paso.
- Memoria de conversacion: en un chat, cada mensaje nuevo solo relee lo que ha cambiado respecto a lo ya leido.
- Decodificacion especulativa mediante cabezal de borrador con validacion exacta por rechazo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- API compatible con OpenAI y Anthropic mediante `mtplx serve` en `127.0.0.1:8000`.

## Casos de uso

- Asistente de programacion local: el modelo se ejecuta con `mtplx start claude-code --model Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality`, integrandose directamente como backend de Claude Code, Codex, OpenCode, Pi o Hermes, sin salida de datos a la nube.
- Analisis de capturas y diagramas: la torre de vision completa permite introducir imagenes de interfaz, esquemas tecnicos o fotos y pedir explicaciones o cambios de codigo derivados de la imagen.
- Agentes autonomos con herramientas: el soporte de tool calling y de razonamiento multi-paso habilita flujos de agente que consultan APIs, ejecutan comandos y encadenan decisiones.
- Procesamiento de documentos largos: con 262.144 tokens de contexto en equipos de 64 GB o mas, se pueden analizar repositorios completos, contratos extensos o logs largos en una sola ventana.
- Atencion al cliente y chat multi-turno: las conversaciones de hasta 65.536 tokens en 48 GB, junto con la relectura incremental del contexto, permiten sesiones largas sin recargar todo el historial.
- Inferencia local con privacidad estricta: al ejecutarse integramente en Apple Silicon con MTPLX, el modelo resulta adecuado para entornos donde los datos no pueden salir del equipo.
- Generacion de codigo con calidad casi identica al BF16: con una divergencia KL de 0,00105 en textos de codigo y un 99,3 % de coincidencia en el top-1, es una alternativa practica cuando no caben los pesos originales en 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor sí publica metricas de fidelidad de la cuantizacion frente al modelo original en BF16:

| Paquete | Descarga | Cuantizacion | KL media en codigo | KL media en textos mixtos | Coincidencia top-1 en textos mixtos |
|---|---:|---|---:|---:|---:|
| Bare Speed | 16,31 GB | 4 bits | 0,0376 | no medido | no medido |
| Optimized Speed | 20,70 GB | 4 bits, partes sensibles a 8 bits | 0,0220 | 0,012 | 96,0 % |
| Optimized Quality | 29,97 GB | 8 bits | 0,00105 | 0,0005 | 99,3 % |

Las metricas comparan con el modelo original en BF16 sobre 2.389 fragmentos mixtos de codigo, prosa, JSON y otros lenguajes. Asimismo, el autor reporta un rendimiento de 48,3 tokens por segundo en una tarea de codigo con esfuerzo medio en la app de Mac sobre un MacBook Pro con M5 Max (MTPLX 2.7.0, muestreo de Qwen), y de 33,2 y 33,1 tokens por segundo en respuestas de 34.000 y 46.000 tokens con el esfuerzo mas alto.

## Requisitos de hardware

- Memoria unificada: 64 GB o mas para la configuracion recomendada en M3, M4 y M5; ajuste posible con 48 GB. No es viable con 16-31 GB: el autor recomienda en ese caso Bonsai 2 27B o Qwen 3.5 9B.
- Chips compatibles: Apple Silicon M3, M4 y M5 (etiquetas del repositorio incluyen M5 Max y M5 Ultra, MacBook Pro y Mac Studio). Para M1 y M2 existe una variante equivalente en FP16.
- VRAM estimada: los pesos ocupan 29,97 GB, por lo que el requisito real es memoria unificada suficiente para pesos mas cache KV; a 48 GB el contexto maximo planificado es de 65.536 tokens, y a 64 GB o mas es de 262.144 tokens.
- Despliegue: MTPLX (`brew install youssofal/mtplx/mtplx` o `pip install mtplx`), con comandos `mtplx start` y `mtplx serve`; requiere macOS 14 o posterior y una version actual de MTPLX.
- Rendimiento estimado: 48,3 tokens por segundo en tarea de codigo y 33,1-33,2 tokens por segundo con contextos muy largos y esfuerzo maximo, segun el autor en un M5 Max.
- No esta pensado para GPU NVIDIA; el formato MLX es especifico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Optimized-Quality (este) | 27.000 millones, denso | 262.144 tokens (65.536 en 48 GB) | MLX 8 bits, 29,97 GB | Apache 2.0 | Apple Silicon con MTPLX |
| Qwen/Qwen3.8-27B (original) | 27.000 millones, denso | 262.144 tokens | BF16 | Apache 2.0 | GPUs convencionales y otros runtimes |
| Qwen3.8-27B-MTPLX-Optimized-Speed | 27.000 millones, denso | 262.144 tokens | MLX 4/8 bits mixtos, 20,70 GB | Apache 2.0 | Apple Silicon con MTPLX |
| Qwen3.8-27B-MTPLX-Bare-Speed | 27.000 millones, denso | no disponible | MLX 4 bits, 16,31 GB | Apache 2.0 | Apple Silicon con MTPLX |
| Bonsai 2 27B (mismo modelo segun el autor, memoria reducida) | no disponible | no disponible | MLX con cuantizacion ternaria | Apache 2.0 | Apple Silicon con MTPLX |

Nota: no se dispone de datos comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Riesgo de alucinacion**: el autor no documenta tasas de alucinacion; como todo LLM, puede generar contenido plausible pero incorrecto, y la decodificacion especulativa no lo mitiga (aunque tampoco altera las probabilidades del modelo: cada borrador se verifica con la regla exacta de rechazo).
- **Idiomas**: la lista de idiomas soportados no esta disponible en la ficha; el autor no detalla el soporte multilingue del modelo base.
- **Cuota de memoria**: en equipos de 48 GB el contexto maximo planificado baja a 65.536 tokens, muy por debajo de los 262.144 tokens del modelo original.
- **Plataforma exclusiva**: los pesos estan en formato MLX y solo se ejecutan con MTPLX en Apple Silicon; no son utilizables en vLLM, llama.cpp, Ollama ni GPU NVIDIA.
- **Rendimiento medido con una sola configuracion**: los datos de velocidad (48,3 y 33 tokens por segundo) provienen de un M5 Max con MTPLX 2.7.0 y no se han remedido en versiones posteriores del runtime.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B; el autor no incluye restricciones adicionales.
- **Modo S-Mode**: intercambia exactitud por velocidad y esta desactivado por defecto; activarlo puede degradar la fidelidad de las respuestas.
- **Formato de cuantizacion**: las matrices del LM y del cabezal de borrador estan en 8 bits en grupos de 64; la torre de vision y las normalizaciones permanecen en 16 bits, lo que explica el tamano relativamente elevado del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- MTPLX: https://mtplx.com
- Comparativa de MTPLX: https://mtplx.com/compare/
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Variante Bare Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Bonsai 2 27B (cuantizacion ternaria): https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Qwen 4 35B-A3B (sugerido desde 36 GB): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Qwen 3.5 9B FP16 (para equipos M1/M2 de 16-31 GB): https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
