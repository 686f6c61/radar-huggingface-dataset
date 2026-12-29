# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit

## Resumen
NVIDIA-Nemotron-Labs-Dory2.0-4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA, publicado el 22 de diciembre de 2026. Su rasgo más distintivo es su arquitectura híbrida de tipo *looped*: un bloque compartido de 24 capas (Gated Delta Product o GDP combinado con atención) se aplica entre una y cuatro veces por token, de modo que un único checkpoint puede aumentar el cómputo de inferencia sin añadir parámetros.

Esta ficha corresponde a una cuantización de 4 bits en formato MLX publicada por Xylolabs (fecha de creación de la ficha: 23 de diciembre de 2026), derivada del checkpoint original en BF16 de NVIDIA. El modelo está orientado a razonamiento general en un espacio reducido y declara una longitud de contexto de hasta 256K tokens, con licencia OpenMDW-1.1.

Su relevancia actual radica en dos puntos: por un lado, permite ajustar en tiempo de inferencia el número de bucles (`n_recurrent_loops`, entre 1 y 4) para intercambiar velocidad por precisión sin cambiar de modelo; por otro, la versión de 4 bits ocupa 2,38 GB, lo que la hace ejecutable en Apple Silicon mediante `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid Gated Delta Product (GDP) + atención; bloque compartido de 24 capas aplicado de 1 a 4 veces por token (Elastic Latent Recurrence) |
| Parametros totales | 4B |
| Parametros activos | No es MoE; el cómputo se escala repitiendo bucles, no activando parámetros |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 4-bit (MLX) en este repositorio; el autor publica también variantes MLX de 6-bit y 8-bit. El checkpoint base está en BF16 |
| Idiomas soportados | Inglés |
| Licencia | OpenMDW-1.1 (pesos); `dory2.py` bajo Apache-2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |
| Tamano del repo | 2,4 GB |
| Revision del modelo base | `d6a003a079` de nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Fecha de lanzamiento del modelo base | 22 de diciembre de 2026 |
| Descargas / likes | 54 / 0 |

## Arquitectura y entrenamiento
Dory2.0 combina capas de Gated Delta Product (GDP), una familia de modelos de estado recurrente, con mecanismos de atención. Sobre esa base, NVIDIA entrena el modelo con *Elastic Latent Recurrence*: un mismo bloque de 24 capas se reutiliza repetidamente en cada paso de generación, con un número de bucles configurable de 1 a 4. El valor por defecto recomendado por NVIDIA es 2. El resultado es que el coste computacional por token puede variar en producción sin necesidad de cargar otro checkpoint, algo poco habitual en modelos de 4B.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, el corte temporal de los datos ni si se emplearon técnicas de post-entrenamiento como RLHF o DPO: todos esos datos aparecen como "TODO" en la model card original. La model card de la cuantización sí documenta la precisión de la conversión a 4 bits frente al BF16 original, medida como divergencia KL media sobre WikiText-2, texto de chat y textos de coreano y código (pese a que el modelo solo declara inglés).

## Capacidades
- Generación de texto conversacional en inglés con modo de razonamiento (la model card etiqueta el modelo como *reasoning*).
- Ajuste del presupuesto de cómputo en inferencia mediante `n_recurrent_loops` (1 a 4), con precisión creciente a más bucles.
- Contexto largo de hasta 256K tokens para documentos extensos y conversaciones multiturno.
- Ejecución local en Apple Silicon mediante `mlx-lm` 0.32.2.
- Servidor compatible con la API de OpenAI a través de `mlx_lm.server` (puerto 8080 por defecto).
- Soporte de decodificación con temperatura y top-p configurables; en los ejemplos de la model card se recomienda `--temp 1.0 --top-p 0.95` y hasta 8192 tokens de salida.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multistep.

## Casos de uso
- Razonamiento y QA local en Mac: desplegar el modelo con `mlx_lm.generate` o `mlx_lm.server` en un equipo Apple Silicon, seleccionando 2 bucles por defecto para equilibrar latencia y precisión, y subiendo a 4 en consultas que requieran más exactitud.
- Asistente conversacional con contexto largo: gracias a la ventana de hasta 256K tokens, puede mantener el hilo de conversaciones extensas o procesar documentos largos en inglés en una sola pasada.
- Generación de código y explicaciones técnicas en inglés: la model card documenta métricas de precisión sobre texto de código, aunque no hay benchmarks de HumanEval; es apto para tareas de apoyo en desarrollo y documentación.
- Prototipado de investigación sobre modelos recurrentes: investigadores pueden estudiar el efecto del número de bucles en la calidad de salida sin cambiar de checkpoint, lo que facilita experimentos controlados de *compute scaling*.
- Despliegue en entornos con memoria limitada: con 2,38 GB de pesos en 4 bits, el modelo cabe en portátiles con 16 GB de memoria unificada, útil para demos offline y pruebas de integración fuera de la nube.
- Servicio interno compatible con OpenAI: usar `mlx_lm.server` para sustituir llamadas a APIs externas por un endpoint local en pipelines de evaluación o entornos de desarrollo sin conexión.
- Evaluación de cuantizaciones: el repositorio incluye tablas de divergencia KL y coincidencia top-1 frente al BF16, útil para decidir entre las variantes de 4, 6 y 8 bits según la tolerancia a pérdida de precisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card de la cuantización sí publica métricas de fidelidad respecto al modelo BF16 de referencia:

| Cuantización | Tamano | KL, 1 bucle | KL, 2 bucles | KL, 4 bucles | Top-1, 2 bucles |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,32 GB | 0,0009 | 0,0009 | 0,0009 | 98,40% |
| Xylolabs MLX 6-bit | 3,37 GB | 0,0042 | 0,0040 | 0,0039 | 97,14% |
| Xylolabs MLX 4-bit (esta ficha) | 2,38 GB | 0,0374 | 0,0348 | 0,0330 | 91,80% |

La divergencia KL mide la diferencia entre las probabilidades del siguiente token de la versión cuantizada y las del BF16 con el mismo número de bucles (menor es mejor); top-1 indica la coincidencia exacta en la elección de token. Las métricas se calculan sobre WikiText-2, chat y texto retenido de coreano y código. Los valores detallados y comparaciones con archivos de otros publicadores están en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware
- Almacenamiento: 2,4 GB para la cuantización de 4 bits (2,38 GB en pesos). Las variantes de 6 y 8 bits ocupan 3,37 GB y 4,32 GB respectivamente.
- Inferencia: el formato MLX está pensado para Apple Silicon (serie M). No hay estimaciones de VRAM publicadas para GPU NVIDIA o AMD.
- Compatibilidad de memoria: con 2,38 GB de pesos y decodificación hasta 8K tokens de salida, cabe razonablemente en equipos Apple Silicon de 16 GB o más de memoria unificada; el tamaño concreto de KV cache y estado recurrente no está documentado.
- Despliegue: `mlx-lm==0.32.2` con `--trust-remote-code` para cargar la definición del modelo en `dory2.py`. Opciones: `mlx_lm.generate` (CLI), `mlx_lm.server` (API compatible con OpenAI en puerto 8080) y la API de Python `mlx_lm.load`.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de tareas que permitan una comparativa rigurosa. La única comparación documentada es entre las distintas cuantizaciones del propio modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Dory2.0-4B MLX 4-bit (Xylolabs) | 4B | 256K | OpenMDW-1.1 | MLX safetensors | 2,38 GB; KL media 0,0348 con 2 bucles |
| Dory2.0-4B MLX 6-bit (Xylolabs) | 4B | 256K | OpenMDW-1.1 | MLX safetensors | 3,37 GB; KL media 0,0040 |
| Dory2.0-4B MLX 8-bit (Xylolabs) | 4B | 256K | OpenMDW-1.1 | MLX safetensors | 4,32 GB; KL media 0,0009 |
| Dory2.0-4B BF16 (NVIDIA) | 4B | 256K | OpenMDW-1.1 | safetensors | Referencia original |

Comparativa con otros modelos de 4B de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado y no se garantiza.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni benchmarks de seguridad.
- Precisión tras cuantización: la versión de 4 bits presenta una KL de 0,0348 con 2 bucles y un top-1 de 91,80% frente al BF16; un 8,2% de discrepancias en tokens puede ser apreciable en tareas sensibles, por lo que conviene considerar las variantes de 6 u 8 bits.
- Ejecución obligatoria con `--trust-remote-code`: el modelo requiere cargar código remoto (`dory2.py`, licencia Apache-2.0). Debe revisarse antes de desplegar en producción.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon; no hay conversiones publicadas a GGUF, ni soporte en vLLM, Ollama o TGI.
- Licencia OpenMDW-1.1: es una licencia propia de NVIDIA; antes de uso comercial conviene revisar sus términos, distintos de las licencias permisivas estándar. Las etiquetas del repo indican `license:other`.
- Datos de entrenamiento no transparentes: la model card original no especifica corte temporal, composición del dataset ni procesos de alineación.
- Capacidades avanzadas no documentadas: no hay evidencia de soporte de tool calling, visión, audio ni uso como agente.
- Modelo recién publicado: 0 likes y 54 descargas, sin comunidad consolidada ni reportes independientes de calidad.

## Enlaces
- [Repositorio en Hugging Face (cuantización 4-bit)](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit)
- [Modelo base en BF16 (NVIDIA)](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)
- [Cuantización MLX 8-bit de Xylolabs](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit)
- [Cuantización MLX 6-bit de Xylolabs](https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit)
- [Guía de ejecución en Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/nvidia-nemotron-labs-dory2.0-4b-mlx-4bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [Texto de la licencia OpenMDW-1.1](https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1)
- [Página de desarrollador de Nemotron](https://developer.nvidia.com/nemotron)
- [Discord de NVIDIA AI Developer](https://discord.gg/9xpKQtVvrk)
- Paper de referencia: arXiv:2610.12582 (citado en las etiquetas del repositorio)
