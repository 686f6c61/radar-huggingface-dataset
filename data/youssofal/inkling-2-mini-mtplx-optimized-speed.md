# Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed

## Resumen

Inkling-2-Mini-MTPLX-Optimized-Speed es una cuantización de punto medio (17,24 GB) del modelo open-weight Inkling 2 Mini de Thinking Machines Lab, empaquetada por el usuario Youssofal para su ejecución local en Macs con Apple Silicon mediante el runtime MTPLX, que implementa decodificación especulativa basada en multi-token prediction (MTP).

El modelo base es un Mixture-of-Experts de 26.400 millones de parámetros totales con 3.400 millones activos por token, cabezal de borrador propio y una ventana de contexto de hasta 1.048.576 tokens. Este paquete concreto combina expertos en 4 bits (NVFP4) con una capa en 8 bits (MXFP8), atención y salida en 8 bits, y está orientado a máxima velocidad de decodificación en hardware Apple.

Su relevancia radica en hacer viable un MoE de este tamaño en memoria unificada de 32 GB o más, con soporte de visión y tool calling, y con integración directa en herramientas de agentes de código como Claude Code, Codex u OpenCode a través de la CLI de MTPLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), según tags del repositorio y model card |
| Parámetros totales | 26.400 millones (modelo base) |
| Parámetros activos | 3.400 millones (modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens; según RAM: 135.168 (32 GB), 212.992 (36 GB), 405.504 (48 GB), 716.800 (64 GB), 1.048.576 (96 GB o más) |
| Tipos de cuantización | Expertos en 4 bits (NVFP4) con una capa en 8 bits (MXFP8); atención, salida y tabla de palabras en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, librería mtplx (MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un transformer de tipo Mixture-of-Experts con 26.400 millones de parámetros totales y 3.400 millones activos por token. Incluye un cabezal de borrador (draft head) que habilita decodificación especulativa mediante multi-token prediction, técnica que MTPLX aprovecha para acelerar la generación en Apple Silicon. El pipeline declarado es image-text-to-text, lo que implica soporte multimodal de visión.

Este paquete es una cuantización posterior del modelo original: los parámetros de atención, salida y tabla de palabras se almacenan en 8 bits, los expertos mayoritariamente en 4 bits (NVFP4) con una capa concreta en 8 bits (MXFP8). Se mencionan técnicas como transformadas de Hadamard en los tags, aunque la model card no detalla su aplicación. No se han publicado detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible. La configuración de muestreo recomendada es la de Thinking Machines: temperatura 1.0, sin top-p y sin top-k.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con ventanas de contexto muy extensas.
- Programación y asistencia de código, con integraciones declaradas para Claude Code, Codex, OpenCode, pi y hermes.
- Tool calling y function calling, citados explícitamente en los tags.
- Uso como agente y razonamiento en varios pasos.
- Capacidades de visión mediante pipeline image-text-to-text (entrada de imagen y texto).
- Decodificación especulativa por multi-token prediction (MTP) para acelerar la inferencia.
- Servicio de API compatible con OpenAI y Anthropic en local (`mtplx serve`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Programación asistida en local con Claude Code: el modelo se arranca con `mtplx start claude-code --model Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed` y actúa como backend del agente de código, aprovechando la ventana de contexto de hasta 1.048.576 tokens para mantener repositorios completos en memoria.
- Agentes autónomos multi-paso: el soporte de tool calling y MTP permite ejecutar bucles de razonamiento y llamadas a herramientas con baja latencia (hasta 123,8 tok/s de decodificación medida) en un MacBook Pro.
- Revisión de código y análisis de repositorios extensos: con 135.168 a 1.048.576 tokens de contexto según RAM, puede analizar monorepos, historiales y ficheros de configuración en una única sesión.
- Asistencia con imágenes: el pipeline image-text-to-text permite consultas sobre capturas de pantalla de errores, diagramas de arquitectura o documentación escaneada sin salir del entorno local.
- Atención al cliente automatizada offline: el servidor OpenAI/Anthropic embebido en `127.0.0.1:8000` permite montar un chat multi-turno en una máquina Apple sin dependencias de nube.
- Evaluación de modelos en investigación: el paquete Documenta métricas de fidelidad frente a los pesos oficiales (KL medio 0,0195; 96,5% de coincidencia top-1), útil para estudiar el impacto de cuantizaciones agresivas en un MoE.
- Desarrollo de herramientas de código en CI local: uso como backend en pipelines de generación de tests o documentación ejecutados en equipos Mac Studio.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor con MTPLX 2.13 (22 de noviembre de 2026, MacBook Pro con M5 Max y 128 GB):

| Medición | Resultado |
|---|---:|
| Velocidad de decodificación pico | 123,8 tok/s (respuesta más rápida registrada, 166 tokens) |
| Primer token de un prompt de 4.142 tokens | 1,73 s (lectura a 2.397 tok/s) |

Fidelidad frente a los pesos oficiales de Thinking Machines (256 posiciones, prompt de 4.142 tokens):

| Paquete | Divergencia KL media | Coincidencia top-1 |
|---|---:|---:|
| Bare Speed | 0,0297 | 93,4% |
| Optimized Speed | 0,0195 | 96,5% |
| Optimized Quality | pesos oficiales | — |

Nota: ambas mediciones se hicieron antes de un reajuste posterior de la atención y la salida de los paquetes Bare Speed y Optimized Speed; el autor indica que este paquete no se ha vuelto a medir desde la versión 2.13. También se indica que superó 6 de 6 pequeñas pruebas de código en esa fecha. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima práctica: 32 GB para el paquete completo (tamaño en disco 17,24 GB). El autor lo califica como ajustado en 24 GB.
- Chips compatibles: Apple M3, M4 y M5 (se citan M5 Max y M5 Ultra en los tags). Para M1 y M2 existen variantes FP16 específicas.
- No cabe en GPU de consumo dedicadas: no hay soporte CUDA declarado; está orientado a Apple Silicon mediante MLX.
- Despliegue: runtime MTPLX 2.13 o superior (3.2 recomendado en M1 a M4), instalable con `brew install youssofal/mtplx/mtplx` o `pip install mtplx`; requiere macOS 14 o posterior.
- Modos: aplicación MTPLX, `mtplx start` para lanzar agentes de código, y `mtplx serve` para exponer API OpenAI y Anthropic.
- Longitud de contexto efectiva según memoria: 135.168 tokens (32 GB), 212.992 (36 GB), 405.504 (48 GB), 716.800 (64 GB), 1.048.576 (96 GB o más).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización / formato | Fidelidad frente a original |
|---|---|---|---|---:|---:|
| Inkling-2-Mini-MTPLX-Optimized-Speed | 26,4 B totales / 3,4 B activos | hasta 1.048.576 | Apache 2.0 | 4 bits NVFP4 + 8 bits MXFP8, MLX | KL 0,0195 / top-1 96,5% |
| Inkling-2-Mini-MTPLX-Bare-Speed | 26,4 B / 3,4 B | hasta 1.048.576 | Apache 2.0 | 4 bits NVFP4, MLX | KL 0,0297 / top-1 93,4% |
| Inkling-2-Mini-MTPLX-Optimized-Quality | 26,4 B / 3,4 B | hasta 1.048.576 | Apache 2.0 | pesos oficiales casi sin cuantizar | referencia |
| thinkingmachines/Inkling-2-Mini | 26,4 B / 3,4 B | 1.048.576 | Apache 2.0 | pesos originales | — |

Los tres paquetes MTPLX difieren solo en agresividad de cuantización (16,02 GB, 17,24 GB y 20,19 GB de descarga). El autor también referencia Qwen 4 35B-A3B y Qwen 3.5 9B como alternativas orientadas a menor memoria, sin más datos comparativos disponibles.

## Limitaciones y advertencias

- El paquete se ha congelado en la versión 2.13 de MTPLX: el propio autor indica que no se ha remedido tras un reajuste posterior de atención y salida.
- Las mediciones de velocidad proceden de un único equipo (M5 Max, 128 GB) y una única ejecución para el primer token; no hay latencias sostenidas publicadas.
- No se dispone de lista de idiomas soportados, por lo que el comportamiento fuera de inglés no está documentado.
- Sacrificio de fidelidad inevitable respecto a los pesos oficiales (KL media 0,0195, 96,5% de coincidencia top-1); puede degradar tareas sensibles a la precisión numérica.
- La decodificación especulativa con MTP añade riesgo de inexactitud en contextos muy largos o con poca memoria libre disponible.
- Riesgo habitual de alucinación en MoE cuantizados; no hay evaluación de sesgos en la información disponible.
- Licencia Apache 2.0 permisiva para uso comercial sin restricciones declaradas, aunque conviene verificar la licencia del modelo base de Thinking Machines.
- Requiere macOS 14 o superior y Apple Silicon; no hay rutas de despliegue para CUDA ni vLLM.
- Las versiones 3.0 y 3.1 de MTPLX podían leer ligeramente mal un prompt en M1 a M4; se recomienda 3.2 o superior en esa gama.
- El recuento de parámetros del repositorio figure como no verificado; no debe inferirse tamaño de pesos ni VRAM a partir del mismo.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime MTPLX: https://mtplx.com
- Comparativas de rendimiento: https://mtplx.com/compare/
- Página del modelo en MTPLX: https://mtplx.com/models/inkling-2-mini/
- Variante Bare Speed: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Bare-Speed
- Variante Optimized Quality: https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Quality
- Variante FP16 (M1/M2): https://huggingface.co/Youssofal/Inkling-2-Mini-MTPLX-Optimized-Speed-FP16
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
