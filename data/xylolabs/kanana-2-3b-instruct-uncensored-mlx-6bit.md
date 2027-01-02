# Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-6bit

## Resumen
kanana-2-3b-instruct-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX de kanana-2-3b-instruct, un modelo de generacion de texto instructivo de 3.000 millones de parametros desarrollado originalmente por Kakao Corp (kakaocorp). La version distribuida por Xylolabs aplica una tecnica de "abliteration" (etiquetada como abliterated y uncensored) para reducir los mecanismos de rechazo del modelo base, y se empaqueta en formato MLX para ejecucion optimizada en Apple Silicon.

El modelo deriva de la familia Qwen3 (tag qwen3 en el repositorio) y esta orientado a generacion de texto y conversacion en coreano e ingles. Su relevancia practica radica en ofrecer una version ligera (repositorio de 2,7 GB) ejecutable en hardware de consumo de Apple, con pesos pre-cuantizados a 6 bits, para tareas conversacionales y de generacion donde el equipo trabaja en macOS o Apple Silicon.

La distribucion es de acceso restringido (gated): requiere aceptar las condiciones de la licencia kanana-open-license-agreement en Hugging Face antes de la descarga. No dispone de likes y registra 538 descargas en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (no se detalla variante ni configuracion en la informacion disponible) |
| Parametros totales | 3B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license-agreement (license:other) |
| Formato de pesos | safetensors (formato MLX), cuantizacion 6-bit |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base kakaocorp/kanana-2-3b-instruct, etiquetada como qwen3 en el repositorio. Se trata de un transformer denso de aproximadamente 3.000 millones de parametros, orientado a instrucciones y dialogo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF, DPO o RLVR en el modelo base dentro de la informacion proporcionada.

La modificacion principal de esta version es la "abliteration", un proceso de edicion de pesos aplicado al modelo instructivo que elimina o atenua direcciones de activacion asociadas a comportamientos de rechazo. El resultado es una variante "uncensored" que responde a peticiones que el modelo base podria denegar. Posteriormente, los pesos se cuantizan a 6 bits y se convertiran al formato MLX (libreria mlx, afines a Apple Silicon). No se documenta el metodo exacto de abliteration ni la perdida de rendimiento asociada.

## Capacidades
- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Seguimiento de instrucciones (modelo instructivo).
- Comportamiento sin rechazos (uncensored) en el rango de peticiones que el base denegaba, segun la etiqueta abliterated.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible; al derivar de una arquitectura qwen3 es plausible, pero no hay documentacion especifica en la ficha.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: limitadas a coreano e ingles segun los tags.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso
- Asistentes conversacionales en coreano para productos dirigidos al mercado surcoreano: el modelo esta entrenado y validado principalmente para ko y en, lo que evita degradaciones tipicas de modelos multilingues genericos en ese idioma.
- Prototipado local en macOS y Apple Silicon: al estar en formato MLX y cuantizado a 6 bits, permite ejecutar inferencia en un Mac con memoria unificada de forma nativa, sin depender de CUDA.
- Generacion de texto en entornos con requisitos de "sin filtros": la abliteration reduce el numero de respuestas de rechazo, util en aplicaciones de escritura creativa o analisis donde los filtros del modelo base resultan restrictivos, siempre que el uso cumpla la licencia.
- Investigacion sobre seguridad y alineacion: util como caso de estudio para medir el efecto de la abliteration en un modelo 3B y comparar tasas de rechazo, sesgos y degradacion de calidad frente al base kakaocorp/kanana-2-3b-instruct.
- Integracion en pipelines que ya usan la libreria MLX: los pesos safetensors en formato MLX se cargan directamente con el paquete de MLX en Python, sin conversion adicional.
- Chat de bajo coste en produccion con hardware reducido: con 3B de parametros y 6 bits, la huella de memoria es pequena (repositorio de 2,7 GB), adecuada para instancias con poca VRAM o para uso en dispositivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: no se han publicado cifras en la informacion; el repositorio ocupa 2,7 GB en 6 bits, lo que da una cota inferior orientativa para pesos, pero no se infiere el pico de memoria en inferencia (la ficha advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir VRAM).
- GPU recomendadas: no disponible en la informacion. Por el formato MLX, el destino natural es Apple Silicon; el uso en GPU NVIDIA requeriria conversion a otro formato.
- Cabe en GPU de consumo: en Apple Silicon (M-series) es el escenario previsto; en GPU NVIDIA de consumo no hay datos confirmados.
- Opciones de despliegue: libreria MLX (mlx, mlx-lm). vLLM, llama.cpp, Ollama, TGI: no documentadas para estos pesos en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-6bit (este) | 3B | no disponible | ko, en | kanana-open-license-agreement (gated) | MLX safetensors 6-bit | Base qwen3, abliterated, solo Apple Silicon |
| kakaocorp/kanana-2-3b-instruct | 3B | no disponible | ko, en | kanana-open-license-agreement | no disponible | Modelo base sin abliterar ni cuantizar a MLX |
| Otros modelos de 3B tipo Qwen3 | 3B | no disponible | multilingue | no disponible | safetensors, GGUF | Referencia de categoria; comparativa de rendimiento no disponible |

No se dispone en la informacion proporcionada de resultados de benchmarks ni de fichas comparativas que permitan afirmar superioridad o inferioridad tecnica frente a alternativas.

## Limitaciones y advertencias
- Acceso restringido: el repositorio esta gated; es imprescindible aceptar la kanana-open-license-agreement en Hugging Face antes de descargar.
- Licencia no comercial estandar: kanana-open-license-agreement impone condiciones especificas de uso; es necesario revisar las restricciones para uso comercial antes de desplegar en produccion.
- Comportamiento uncensored: la abliteration reduce los rechazos, lo que aumenta el riesgo de generar contenido sensible, sesgado o potencialmente danino. No se documenta el impacto en precision, factualidad ni en tasas de alucinacion.
- Idiomas: solo coreano e ingles; el rendimiento en castellano u otros idiomas no esta garantizado y no hay evaluacion publicada.
- Longitud de contexto no disponible: no se puede planificar el despliegue en tareas que requieran ventanas largas sin verificacion adicional.
- Formato MLX: no es portable directamente a vLLM, TGI ni llama.cpp sin reconversion, y el soporte en GPU NVIDIA no esta confirmado.
- Base sin benchmarks publicados en la informacion: no hay datos para estimar calidad frente al modelo original ni frente a otras alternativas 3B.
- Sin documentacion del proceso de abliteration: se desconoce que capas o direcciones se editaron y con que metodo, lo que complica auditar el comportamiento resultante.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Libreria MLX: no incluida en la busqueda web; se referencia por el tag y la libreria del repositorio.
