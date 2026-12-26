# Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-14B-MLX-4bit es la conversion a formato MLX 4-bit, empaquetada por Outlier-Ai, del modelo de razonamiento DeepSeek-R1-Distill-Qwen-14B publicado originalmente por DeepSeek. El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B de parametros, entrenado para emitir cadenas de razonamiento largas (chain-of-thought) antes de la respuesta final, lo que lo hace especialmente util en matematicas, logica y problemas de varios pasos.

La relevancia de esta variante concreta es practica: el repositorio solo modifica el formato en disco (safetensors cuantizados a 4 bits con group size 64 y cuantizacion simetrica, mas `chat_template.jinja` y tokenizer) para que pueda ejecutarse de forma local en Apple Silicon mediante `mlx-lm` 0.31.x, sin nube y en Mac equipados con M1, M2, M3 o M4. El repo ocupa 8,3 GB y conserva la licencia MIT del modelo original, lo que permite uso comercial.

El modelo soporta diez idiomas declarados (ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe) y etiquetas de think para activar el modo de razonamiento. Conviene tener en cuenta que esta publicacion es una conversion de terceros y no forma parte de los modelos que Outlier distribuye en su aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (decodificador denso), base DeepSeek-R1-Distill-Qwen-14B |
| Parametros totales | ~14B (segundo nombre del modelo base; no se reporta el recuento exacto en la informacion disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit, group size 64, simetrica |
| Idiomas soportados | Ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | Safetensors MLX 4-bit (shards de `model.safetensors`, `config.json`, tokenizer y `chat_template.jinja`) |

## Arquitectura y entrenamiento

El modelo es un destilado de DeepSeek-R1 sobre la arquitectura Qwen2 de 14B. La destilacion consiste en transferir el comportamiento de razonamiento de DeepSeek-R1 (emision de cadenas de pensamiento extensas delimitadas por etiquetas think antes de la respuesta final) a un modelo Qwen2 ya preentrenado, de modo que el resultado es un decodificador denso con capacidad de razonamiento multi-paso. Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si se uso RLHF, DPO u otro esquema de alineacion) no estan detallados en la informacion disponible.

Esta publicacion concreta no reentrena ni modifica los pesos: solo aplica una cuantizacion a 4 bits en el formato de MLX (group size 64, simetrica) y añade los ficheros de configuracion y plantilla de chat necesarios para cargarla con `mlx-lm`. No se documenta en la model card ninguna innovacion tecnica adicional (por ejemplo, decodificacion especulativa o atencion lineal); las etiquetas de la card mencionan soporte de function calling, pero sin detalles de como se implemento.

## Capacidades

- Generacion de texto conversacional con modo chat e instrucciones.
- Razonamiento explicito en cadena de pensamiento mediante etiquetas think, con ejemplos en la card para problemas matematicos, cuadriculas de logica y problemas de palabras.
- Resolucion de problemas de matematicas basicos y de varios pasos (el widget incluye un problema de maquinas/tiempo y un problema de trenes que se encuentran).
- Razonamiento logico y de deduccion simple (el widget incluye una cuadricula de asignacion de mascotas).
- Soporte de function calling, segun las etiquetas del repositorio (sin documentacion tecnica adicional en la card).
- Capacidad multilingue limitada a los diez idiomas declarados en la etiqueta `language`.
- Ejecucion local y offline en Apple Silicon via MLX, orientada a privacidad (sin llamadas a la nube).

## Casos de uso

- Tutoria de matematicas en local: el modelo puede recibir un problema de palabras o algebraico y mostrar el razonamiento paso a paso antes de la respuesta; es adecuado para un tutor privado en Mac sin conexion a internet.
- Asistente de escritorio offline con guiones de logica: la combinacion de modo think y diez idiomas permite atender consultas de razonamiento en un escritorio personal sin enviar datos a terceros.
- Automatizacion de tareas de desarrollo en Mac: con las etiquetas de function calling, puede integrarse en agentes locales que consulten herramientas o APIs en pipelines personales de scripting.
- Analisis de documentos tecnicos privados: el modelo puede ejecutarse con `mlx-lm` para resumir o responder preguntas sobre contenido sensible que no puede salir del portatil o del Mac Studio.
- Generacion de explicaciones en varios idiomas: soporte de en, zh, fr, es, pt, de, ru, ja, ko y ar para prototipos de atencion multilingue en aplicaciones locales.
- Prototipado rapido de agentes multi-paso: el modo de pensamiento permite encadenar razonamiento antes de invocar funciones, lo que facilita experimentos de agentes en entornos de desarrollo antes de portar el modelo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de Outlier provienen de experimentos internos y no corresponde a las pruebas de lanzamiento del repositorio; no se incluyen tablas con MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Tamaño en disco del repositorio: 8,3 GB, lo que da una idea del espacio necesario para descargar los pesos cuantizados a 4 bits.
- El repositorio esta pensado para Apple Silicon (M1, M2, M3 y M4), con backend Metal, y carga mediante `mlx-lm` 0.31.x.
- No se proporciona una estimacion explicita de VRAM; en CUDA no es directamente ejecutable con MLX, aunque el mismo modelo base existe en otros formatos para GPU NVIDIA.
- No se recomiendan GPU concretas (A100, H100, RTX 4090) porque la conversion es para Apple Silicon y no incluye informacion para CUDA.
- No cabe en una GPU de consumidor con menos de 8 GB de memoria unificada; equipos Mac con 16 GB o mas de memoria unificada son el objetivo natural, aunque el autor no publica umbrales.
- Opciones de despliegue documentadas: `mlx-lm` (CLI `mlx_lm.generate` y API de Python). No se documenta vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado en la info |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit (este) | ~14B | No disponible | MIT | MLX 4-bit safetensors | Publicado por Outlier-Ai, 1.034 descargas |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit (Outlier-Ai) | ~7B | No disponible | MIT (heredada) | MLX 4-bit safetensors | 1.932 descargas |
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit (Outlier-Ai) | ~32B | No disponible | MIT (heredada) | MLX 4-bit safetensors | 1.353 descargas |
| DeepSeek-R1-Distill-Llama-8B-MLX-4bit (Outlier-Ai) | ~8B | No disponible | MIT (heredada) | MLX 4-bit safetensors | 1.148 descargas |

La comparativa cuantitativa de rendimiento (benchmarks) no esta disponible en la informacion proporcionada; la diferencia entre estas variantes es el tamaño del modelo base (Qwen 7B, Qwen 14B, Qwen 32B y Llama 8B) y, en todos los casos, el repositorio solo cambia el formato.

## Limitaciones y advertencias

- Es una conversion de terceros (Outlier-Ai) y no una publicacion oficial de DeepSeek; el autor indica explicitamente que este modelo no se distribuye en su aplicacion.
- Riesgo de alucinacion presente, como en todo modelo de razonamiento generativo; las cadenas de pensamiento pueden contener pasos plausibles pero incorrectos.
- No se documenta la longitud de contexto; conviene asumir un contexto limitado y no diseñar aplicaciones que dependan de ventanas largas hasta verificarlo con la configuracion del modelo base.
- Calidad multilingue desigual: los diez idiomas declarados no implican el mismo nivel de rendimiento; los casos del widget solo estan en ingles.
- La cuantizacion a 4 bits introduce perdida de precision frente a los pesos originales; el autor no publica evaluaciones comparativas del impacto de la cuantizacion.
- La licencia MIT heredada permite uso comercial, pero el texto canonico y posibles restricciones adicionales deben consultarse en la model card del modelo base.
- La ejecucion esta limitada a Apple Silicon via MLX; no hay soporte documentado para Linux/CUDA ni para servidores de inferencia convencionales.
- Las etiquetas de function calling y agentes no cuentan con documentacion tecnica en la card; su comportamiento real debe validarse antes de usar en produccion.
- No se publican resultados de benchmarks; cualquier afirmacion de rendimiento debe contrastarse con pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Otras conversiones de Outlier: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit, https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit, https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- Modelos propios de Outlier mencionados en la card: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit, https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Aplicacion Outlier: https://outlier.host/ y datos en https://outlier.host/data/
