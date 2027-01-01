# Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantizacion en 8 bits en formato MLX del modelo MoE Qwen4-35B-A3B de Qwen, publicada por el usuario Xylolabs. El modelo deriva del checkpoint oficial Qwen/Qwen4-35B-A3B y ha sido modificado mediante tecnicas de "abliteration" (eliminacion selectiva de direcciones de rechazo en los pesos) y etiquetado como "uncensored" y "aggressive" por el autor, lo que indica una reduccion deliberada de las negativas del modelo ante peticiones sensibles.

Con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B), se trata de un modelo de mezcla de expertos pensado para inferencia eficiente en Apple Silicon mediante el framework MLX. La cuantizacion a 8 bits reduce la huella de memoria respecto al checkpoint original, manteniendo una precision cercana a la de los pesos en bf16. Su relevancia radica en ofrecer una alternativa local, sin filtros de contenido, orientada a desarrolladores que necesitan ejecutar un modelo grande en hardware de consumo con chip M-series.

El repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face para acceder a los pesos. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer (qwen4_moe) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); no se indican otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, una mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que permite un coste computacional por token equivalente al de un modelo mucho mas pequeno. Los pesos se presentan cuantizados a 8 bits en el formato nativo de MLX, disenado para ejecucion eficiente en Apple Silicon (gestion unificada de memoria y kernels optimizados para los chips M1/M2/M3/M4).

No se dispone de informacion detallada sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el procedimiento exacto de abliteration aplicado por Xylolabs. El autor no documenta en la informacion disponible la metodologia de cuantizacion ni la magnitud de la degradacion introducida por la modificacion de pesos. No se han publicado innovaciones tecnicas adicionales especificas de esta variante.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y respuesta multi-turno, segun la arquitectura MoE del modelo base.
- Capacidad de codigo y matematicas heredada del modelo base Qwen4-35B-A3B (no verificable en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Comportamiento "uncensored": el autor declara reduccion de negativas ante contenido sensible, sin especificar el alcance.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo permite producir narrativa, dialogos o guiones sobre tematicas que otros modelos rechazan por sus politicas de seguridad, algo util en proyectos editoriales o de investigacion sobre contenido sensible.
- Investigacion academica sobre alineacion y seguridad: los modelos abliterated son objeto de estudio para analizar como se distribuyen las direcciones de rechazo en los pesos y como afectan a la capacidad general.
- Prototipado local en Apple Silicon: gracias al formato MLX 8 bits, se puede ejecutar en un Mac con chip M-series sin depender de la nube, útil para desarrolladores que trabajan en entornos sin conexion.
- Asistentes conversacionales de dominio tecnico: la arquitectura MoE con 3B activos ofrece una relacion calidad/coste favorable para tareas de generacion de codigo y explicaciones tecnicas en local.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de la cuantizacion 8 bits y de la abliteration frente al checkpoint original Qwen/Qwen4-35B-A3B.
- Desarrollo de aplicaciones de chat sin restricciones corporativas: equipos que necesitan un modelo que no bloquee consultas legales o de seguridad (por ejemplo, analisis de vulnerabilidades) pueden usarlo sin las negativas tipicas de los modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 60,3 GB, aunque el tamano de pesos efectivo para inferencia en 8 bits se situa en torno a los 35 GB; la memoria unificada necesaria depende del backend MLX y del margen para cache KV.
- GPU recomendadas: exclusivamente Apple Silicon (chips M1/M2/M3/M4 con al menos 48-64 GB de memoria unificada), ya que el formato MLX no es directamente compatible con GPUs NVIDIA o AMD.
- Cabe en consumer GPU: si, en Macs con memoria unificada de 64 GB o superior; en GPUs de consumo con 24 GB no cabe a 8 bits.
- Opciones de despliegue: MLX (libreria mlx / mlx-lm); no es compatible de forma nativa con vLLM, llama.cpp, Ollama o TGI sin reconversion previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | Gated en Hugging Face |
| Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B / 3B activos | no disponible | Apache 2.0 | Gated en Hugging Face, solo MLX |
| Otras variantes abliterated Qwen (no disponibles) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que esta variante es una cuantizacion modificada. No se dispone de datos de rendimiento que permitan comparar calidad frente al base.

## Limitaciones y advertencias

- La abliteration reduce las negativas del modelo pero puede degradar su coherencia, su adherencia a instrucciones y su rendimiento en benchmarks; no hay datos publicados que cuantifiquen este efecto.
- Riesgo elevado de alucinacion: los modelos modificados sin alineacion completa tienden a producir contenido plausible pero falso con mayor frecuencia.
- Sesgos conocidos: no documentados por el autor, pero heredados del modelo base y potencialmente amplificados por la eliminacion de filtros.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el autor no especifica si la modificacion introduce terminos adicionales; el acceso esta restringido (gated) y requiere aceptar condiciones.
- Compatibilidad limitada: el formato MLX solo funciona en Apple Silicon; no se puede desplegar en servidores NVIDIA sin conversion previa a otro formato.
- Idiomas no declarados: no se puede asumir soporte multilingue sin verificacion.
- Contexto desconocido: no se indica la longitud de contexto del modelo base ni de la cuantizacion.
- Eliminacion de filtros de seguridad: el uso en produccion de cara al publico puede incumplir politicas de contenido de plataformas o normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria MLX: https://github.com/ml-explore/mlx
