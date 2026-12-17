# VisualInference/Matilda-Quokka-1-40B-MLX-5bit

## Resumen

Matilda-Quokka-1-40B-MLX-5bit es una conversion cuantizada a 5 bits en formato MLX del modelo de texto Maincode/Matilda-Quokka-1-40B, realizada por el usuario VisualInference. El modelo original es un transformer hibrido que combina 72 bloques Gated DeltaNet (atencion lineal recurrente) con 24 bloques de atencion completa, lo que le permite manejar contextos muy largos con un coste de cache reducido. Esta version concreta esta pensada para ejecutarse en Apple Silicon mediante MLX-LM.

La relevancia de esta publicacion radica en que ofrece una via practica de ejecutar un modelo de 40B de parametros en equipos con memoria unificada de 32-36 GiB, manteniendo un comportamiento muy cercano al modelo en BF16 (KL de 0.003243 nats por posicion muestreada en el diagnostico corto). El port incluye un loader propio (quokka.py) que aplica un Relay en FP32 despues de la capa 43, por lo que requiere confiar en codigo remoto.

El modelo esta orientado a generacion de texto conversacional y a uso con tool calling y agentes, con soporte de modo de razonamiento configurable (reasoning_effort) y plantilla de chat con etiquetas think.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 72 bloques Gated DeltaNet + 24 bloques de atencion completa, con Relay FP32 tras la capa 43 |
| Parametros totales | 40B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite upstream; no es una recomendacion de memoria) |
| Tipos de cuantizacion | MLX affine de 5 bits con grupos de 64; Relay, proyecciones a/b pequeñas de DeltaNet, convoluciones y normalizacion sin cuantizar |
| Idiomas soportados | No disponible (la model card no lista idiomas; se menciona traduccion de prueba a espanol y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (25.17 GiB de pesos, 5.53 bits por parametro incluyendo metadatos) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida poco comun: 72 bloques Gated DeltaNet, un mecanismo de atencion lineal recurrente con estado recurrente y convoluciones, intercalados con 24 bloques de atencion completa. Esta combinacion reduce el coste de la cache KV frente a un transformer denso equivalente, a costa de mantener un estado recurrente adicional (unos 216 MiB mas buffers de convolucion en batch 1). El loader de MLX aplica el Relay original en FP32 despues de la capa 43, un detalle critico para reproducir el comportamiento del modelo original.

La conversion a MLX utiliza cuantizacion affine con grupos de 64. El Relay, las proyecciones a/b pequeñas de DeltaNet, las convoluciones y los parametros de normalizacion permanecen sin cuantizar. El conversor transpone los filtros de convolucion depthwise y pliega los offsets unitarios en las escalas de RMSNorm en FP32. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y soporte de etiquetas think.
- Modo de razonamiento configurable: por defecto xhigh en la plantilla original; se puede reducir con reasoning_effort="low" o desactivar con enable_thinking=False.
- Tool calling estructurado con argumentos en forma de diccionario y retorno de resultados con rol tool.
- Uso en agentes multi-turno: en las pruebas de humo el modelo emitio 14 llamadas a herramientas, siguio un fichero renombrado, reintento un objetivo de test fallido y recordo un ID de release al final.
- Razonamiento aritmetico basico y resolucion de tareas de codigo (fusion de intervalos solapados).
- Traduccion de saludos a espanol y chino en pruebas de humo.
- Capacidad de seguir rutas movidas y seleccionar tests concretos en un fichero.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agentes de codigo en local sobre Apple Silicon: el modelo puede gestionar sesiones de repositorio con tool calling y contexto largo (hasta 262K tokens teoricos, recomendado 8K-16K en portatil compartido), ejecutando llamadas a herramientas y recordando estado entre turnos.
- Asistente de desarrollo integrado en IDE: con enable_thinking=False para respuestas rapidas o reasoning_effort="low" para tareas de depuracion, el modelo genera codigo y explica decisiones sin salir del equipo del desarrollador.
- Automatizacion de tareas de refactorizacion: el modelo sigue rutas de ficheros renombrados y reintenta objetivos fallidos, lo que lo hace adecuado para pipelines que mueven codigo entre directorios.
- Generacion y validacion de JSON estructurado: la evaluacion del port incluye posiciones de JSON y Git, y el modelo mantiene llamadas a herramientas con argumentos en diccionario, util para APIs internas.
- Traduccion y localizacion ligera: aunque no se documentan idiomas oficiales, las pruebas muestran traduccion a espanol y chino, suficiente para tareas internas de baja criticidad.
- Prototipado de agentes en investigacion: al ser una conversion MLX con loader propio y licencia Apache 2.0, es adecuado para experimentar con arquitecturas hibridas DeltaNet + atencion completa sin depender de GPUs dedicadas.
- Chat multi-turno con memoria de sesion: la cache BF16 anade 96 KiB por token (1.5 GiB a 16K, 3 GiB a 32K), lo que permite conversaciones largas en 36 GiB de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas de fidelidad de la cuantizacion frente a BF16:

| Build MLX | Pesos (GiB) | Bits por peso | Short KL ↓ | Tool KL ↓ | Tool top-1 agreement |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17.11 | 3.76 | 0.054597 | 0.007247 | 99.5% |
| Agent Mixed | 19.00 | 4.17 | 0.026180 | 0.001857 | 100.0% |
| 4-bit | 20.62 | 4.53 | 0.015411 | 0.001755 | 100.0% |
| 5-bit (este) | 25.17 | 5.53 | 0.003243 | 0.000770 | 99.7% |
| 6-bit | 29.71 | 6.53 | 0.000912 | 0.000108 | 100.0% |
| 8-bit | 38.80 | 8.52 | 0.000300 | 0.000017 | 100.0% |

KL es la divergencia media sobre el vocabulario completo frente a BF16 en nats por posicion muestreada. El diagnostico corto usa 136 posiciones de codigo, matematicas, Git y JSON; el de herramientas muestrea 384 posiciones de asistente en una sesion de repositorio de 16.522 tokens. Top-1 agreement no es una tasa de exito de tarea.

Rendimiento medido en un M5 Max de 36 GiB (build Agent Mixed, no el 5-bit): 15.8 tokens/s con cache BF16 a 19.343 tokens de contexto final y 13.7 tokens/s con cache de 8 bits, con asignacion pico MLX de 22.11 y 21.31 GiB respectivamente, en simulacion greedy de seis turnos con thinking desactivado.

## Requisitos de hardware

- VRAM/memoria para inferencia: 25.17 GiB de pesos en 5 bits; con cache BF16 de 96 KiB por token se anaden 1.5 GiB a 16K tokens y 3 GiB a 32K; el estado recurrente DeltaNet suma unos 216 MiB mas buffers de convolucion.
- GPU recomendadas: Apple Silicon con memoria unificada de 32-36 GiB o superior (los datos de rendimiento son de un M5 Max de 36 GiB); en la model card se mencionan pruebas de humo en NVIDIA H200 pero con el runtime MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta (32-36 GiB); no es viable en GPUs de consumo con 8-24 GiB en esta cuantizacion.
- Opciones de despliegue: MLX-LM 0.32.2 con mlx 0.32.5 y transformers 5.27.1, con --trust-remote-code obligatorio por el loader quokka.py; otros frontends pueden requerir soporte nativo de Quokka.
- Latencia y throughput: 15.8 tokens/s (cache BF16) y 13.7 tokens/s (cache 8-bit) en M5 Max de 36 GiB con Agent Mixed; no se publican cifras para el build 5-bit.
- En portatil compartido se recomienda empezar con 8K-16K de contexto total y vigilar la presion de memoria; en las pruebas macOS ya usaba swap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-5bit (este) | 40B | 262.144 | MLX 5-bit (25.17 GiB) | Apache 2.0 | Hugging Face, requiere MLX-LM y trust_remote_code |
| Matilda-Quokka-1-40B-MLX-4bit | 40B | 262.144 | MLX 4-bit (20.62 GiB) | Apache 2.0 | Hugging Face, mismo loader |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | 40B | 262.144 | MLX mixta 4.17 bits (19.00 GiB) | Apache 2.0 | Hugging Face, mismo loader |
| Maincode/Matilda-Quokka-1-40B | 40B | 262.144 | BF16 sin cuantizar | Apache 2.0 | Hugging Face, runtime Transformers |

No se dispone de datos de benchmarks frente a modelos de otros autores, por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Las pruebas de humo del port son verificaciones basicas y no establecen paridad con benchmarks ni fiabilidad sostenida en agentes.
- Requiere ejecutar codigo remoto (quokka.py) con --trust-remote-code; la model card recomienda revisar el loader antes de habilitarlo.
- Depende de MLX-LM en Apple Silicon; otros frontends pueden no funcionar sin soporte nativo de Quokka.
- El limite de 262.144 tokens es el del modelo upstream y no una recomendacion de memoria; en 36 GiB conviene limitarse a 8K-16K en equipos compartidos.
- La cuantizacion a 5 bits introduce divergencia frente a BF16 (KL de 0.003243 en el diagnostico corto); el top-1 agreement del 99.7% en herramientas no garantiza exito de tarea.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, lo que impide evaluar riesgos de alucinacion o sesgo de forma cuantitativa.
- No se listan idiomas soportados oficialmente; el multilingue se apoya solo en pruebas anecdoticas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el loader deben cumplir sus propios avisos.
- En las pruebas con Agent Mixed en M5 Max ya habia swap activo y este aumento durante la ejecucion, lo que puede degradar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Loader MLX: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit/blob/main/quokka.py
- Build 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
- Build 8-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
