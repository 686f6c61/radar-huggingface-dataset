# Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Quality-FP16 es un empaquetado del modelo Qwen/Qwen3.8-27B, desarrollado por el usuario Youssofal, optimizado para su ejecución en Apple Silicon mediante la librería MTPLX. Se trata de una cuantización dinámica de 8 bits del checkpoint base, con los tensores restantes en precisión FP16 (en lugar de bf16) para compatibilidad con chips M1 y M2, que no manejan bien bf16. El paquete conserva el mismo layout, profundidad de decodificación especulativa y ventana de contexto que su modelo padre.

El modelo base Qwen3.8-27B es un transformer multimodal de 27 mil millones de parámetros con capacidad de visión (pipeline image-text-to-text), orientado a generación de texto, razonamiento y código. Este empaquetado concreto resuelve el problema de ejecutar dicho modelo en Macs con memoria unificada limitada, empleando decodificación especulativa multi-token (MTP) nativa sobre Metal. La relevancia actual radica en que permite obtener velocidades de decodificación de decenas de tokens por segundo en hardware de consumo Apple, con una fidelidad respecto al checkpoint bf16 del 99,3 % en top-1 y KL de 0,0005.

La licencia es Apache 2.0 y el tamaño del repositorio es de 31,7 GB (descarga de 30,0 GB). El modelo está pensado para ejecutarse en Macs con al menos 36 GB de memoria unificada en el caso de esta variante de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), con cabeza MTP para decodificacion especulativa; familia Qwen3.8 |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Cuantizacion dinamica de 8 bits en pesos; tensores flotantes restantes (escalas, sesgos, normas, convolucion y estado GDN, cabeza MTP) en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mtplx, MLX) |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint Qwen/Qwen3.8-27B, un transformer multimodal de 27B parámetros. La model card menciona componentes GDN (convolución y parámetros de estado) y una cabeza MTP (multi-token prediction) empleada para decodificación especulativa. La cuantización es dinámica de 8 bits sobre los pesos, manteniendo en FP16 los tensores flotantes restantes para compatibilidad con M1 y M2; el manifiesto `MTPLX_FP16_CONVERSION_MANIFEST.json` del repositorio detalla cada tensor convertido y preservado, con sha256 por shard.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es la decodificación especulativa multi-token nativa de MTPLX, que según el autor es exacta a cualquier temperatura (aceptación de borradores mediante regla de ratio de probabilidad más remuestreo residual) y ofrece de dos a tres veces la velocidad de la decodificación simple. La profundidad MTP configurada es 3.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Generación y edición de código, con mención explícita a flujos tipo opencode y claude-code en las etiquetas.
- Razonamiento de varios pasos (la model card cita "long xhigh reasoning").
- Capacidades de visión: pipeline image-text-to-text e imagen-texto.
- Decodificación especulativa multi-token con muestreo oficial de Qwen 3.8 (temperatura 1,0, top-p 0,95, top-k 20).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la evaluación de calidad incluye un aviso multilingüe, pero no se detallan idiomas).

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede integrarse en editores y CLIs de programación (opencode, claude-code) ejecutándose íntegramente en el Mac, con velocidades medidas de 48,3 tok/s en tarea de código y 33,2 tok/s en razonamiento largo sobre M5 Max.
- Reescritura y refactorización de archivos: la model card reporta 87,6 tok/s reescribiendo un archivo recién generado con ajustes por defecto, lo que lo hace adecuado para iteraciones rápidas sobre código existente.
- Análisis de documentos e imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Conversaciones de contexto largo: con 262.144 tokens de ventana puede mantener sesiones extensas de chat técnico o resumir repositorios y documentación completos.
- Prototipado de agentes locales: la decodificación especulativa exacta a cualquier temperatura permite usar muestreo agresivo sin degradar la fidelidad, útil en bucles de agente con múltiples llamadas.
- Desarrollo sin conexión y con privacidad de datos: al ejecutarse en local vía MTPLX (app o `mtplx serve`), los datos no salen del equipo, adecuado para código propietario o información sensible.
- Evaluación de calidad frente al checkpoint bf16: el paquete permite reproducir el checkpoint de referencia con 99,3 % de acuerdo top-1, útil para validación de pipelines.

## Benchmarks y rendimiento

Datos publicados por el autor (MTPLX 2.11.3, 16 de septiembre de 2026, MacBook Pro M5 Max, ventiladores al máximo, muestreo oficial del modelo):

| Ejecucion | tok/s |
|---|---|
| Optimized Speed reescribiendo un archivo propio, ajustes por defecto (MTPLX 2.10.0) | 87,6 |
| Bare Speed en tarea de codigo nueva, muestreo oficial Qwen 3.8 (MTPLX 2.7.0) | 65,2 |
| Optimized Speed en respuesta de chat de 3k tokens (MTPLX 2.10.0) | 64,3 |
| Record 27B en generacion nueva: Qwen 3.6 27B Optimized Speed, bench de 192 tokens, 2 de julio de 2026 | 81,74 |

Calidad del paquete frente al checkpoint bf16 Qwen3.8-27B (teacher-forced sobre 2.389 posiciones de código, prosa, JSON y un aviso multilingüe):

| Variante | Acuerdo top-1 | KL |
|---|---|---|
| Optimized Speed (4-bit dinamico) | 96,0 % | 0,012 |
| Optimized Quality (8-bit dinamico) | 99,3 % | 0,0005 |

Exactitud de la decodificación especulativa: mil extracciones de cuatro tokens por la vía rápida coinciden con mil de la vía simple dentro del propio ruido de esta última (temperatura 1, top-p 0,95, top-k 20). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 36 GB o más para esta variante Optimized Quality (el padre requiere 32 GB o más; pico medido del padre en M5 Max: 32,7 GB).
- Chips compatibles: Apple Silicon M1 a M5 (MacBook Pro, MacBook Air, Mac mini y Mac Studio). Esta build FP16 está destinada a M1 y M2; en M3 o superior el autor recomienda el modelo padre en bf16.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el paquete es específico de MLX y Apple Silicon.
- Despliegue: app de macOS de MTPLX o línea de comandos `pip install mtplx` y `mtplx serve --model Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16`.
- Latencia y throughput: cifras publicadas solo para M5 Max (48,3 tok/s en código y 33,2 tok/s en razonamiento largo con el padre); el autor no ha publicado números para M1 ni M2 de esta build.
- Descarga: 30,0 GB; tamaño del repositorio: 31,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a bf16 | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este modelo (Optimized Quality FP16) | 27B | 262.144 | 99,3 % top-1, KL 0,0005 | Apache 2.0 | Apple Silicon (MTPLX/MLX) |
| Qwen3.8-27B Optimized Quality (padre, bf16) | 27B | 262.144 | referencia | Apache 2.0 | Apple Silicon M3+ |
| Qwen3.8-27B Optimized Speed FP16 | 27B | 262.144 | 96,0 % top-1, KL 0,012 (4-bit) | Apache 2.0 | Apple Silicon M1/M2 |
| Qwen3.8-27B Bare Speed FP16 | 27B | 262.144 | no disponible | Apache 2.0 | Apple Silicon M1/M2 |

No se dispone de datos de comparación con modelos de otros ecosistemas (por ejemplo, despliegues GGUF o vLLM del mismo checkpoint) en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no funciona en GPU NVIDIA ni en CPU x86; requiere la librería MTPLX y macOS.
- Requiere 36 GB de memoria unificada; en equipos con menos memoria no es viable.
- Destinado a M1 y M2; en M3 o superior el autor recomienda el modelo padre en bf16, por lo que usar esta build en hardware más nuevo no es la opción óptima.
- No se han publicado velocidades para M1 ni M2, por lo que el rendimiento real en esos chips es desconocido.
- La cuantización de 8 bits introduce una pequeña desviación respecto al checkpoint bf16 (99,3 % de acuerdo top-1, no 100 %).
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de lo indicado por el modelo base.
- El recuento de parámetros (27B) procede de la denominación del modelo y no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y de la herramienta MTPLX por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo padre (Optimized Quality): https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality
- Hermano Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Hermano Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- MTPLX: https://mtplx.com
- Benchmarks: https://mtplx.com/benchmarks/
- Notas de version 2.11.3: https://mtplx.com/releases/2.11.3/
- Guia para ejecutar Qwen 3.8 27B en Mac: https://mtplx.com/models/qwen3.8-27b/
