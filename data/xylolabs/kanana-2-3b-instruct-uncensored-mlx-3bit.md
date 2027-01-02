# Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-3bit

## Resumen
Kanana 2 3B Instruct Uncensored MLX 3bit es una cuantizacion de 3 bits en formato MLX del modelo kakaocorp/kanana-2-3b-instruct, publicada por Xylolabs. Se trata de una variante "abliterated" y sin censura del modelo base, orientada a ejecucion local en chips Apple mediante el framework MLX, con pesos en safetensors y una etiqueta de "other" que remite a la licencia kanana-open-license-agreement.

El modelo resuelve la necesidad de ejecutar un asistente conversacional de 3 mil millones de parametros en hardware Apple Silicon con una huella de memoria reducida (el repositorio ocupa 1,6 GB), manteniendo el soporte de coreano e ingles declarado por los metadatos. Su relevancia actual radica en que combina una fuerte compresion (3 bits), un formato nativo para macOS (MLX) y una eliminacion de mecanismos de rechazo (abliteration) que interesa a quienes estudian alineamiento o necesitan respuestas sin filtros para tareas creativas y analiticas.

La ficha se apoya exclusivamente en los metadatos de Hugging Face disponibles; no se han publicado resultados de benchmarks, detalles de arquitectura interna ni datos de entrenamiento. El acceso es restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (segun tag qwen3); detalles internos no disponibles |
| Parametros totales | 3 mil millones (segun nombre y modelo base); recuento sin verificar |
| Parametros activos | No disponible (no se indica MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (MLX), etiqueta 3-bit |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license-agreement (license:other) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento
No se dispone de informacion detallada sobre la arquitectura interna mas alla de los tags, que apuntan a una familia basada en Qwen3. El modelo parte de kakaocorp/kanana-2-3b-instruct y ha sido cuantizado a 3 bits para el framework MLX. La etiqueta "abliterated" indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para retirar los mecanismos de seguridad del modelo original, y la etiqueta "uncensored" refuerza ese proposito.

No hay datos disponibles sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF o DPO, ni la tecnica de abliteration exacta empleada. Tampoco se documenta el impacto de la cuantizacion a 3 bits en la calidad del modelo.

## Capacidades
- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a instrucciones heredada del modelo base kanana-2-3b-instruct.
- Comportamiento "uncensored": el modelo no aplica los rechazos tipicos del modelo alineado original.
- Soporte de tool calling y function calling: no disponible en los metadatos.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles segun la etiqueta.
- Modo de pensamiento (thinking): no disponible; la etiqueta qwen3 no confirma su activacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Ejecucion local en Mac con Apple Silicon: al estar cuantizado a 3 bits en MLX y ocupar 1,6 GB el repositorio, se puede cargar en un MacBook con memoria unificada de 8 GB o superior para asistencia conversacional offline sin depender de la nube.
- Generacion creativa sin restricciones: el proceso de abliteration permite usar el modelo para relatos o guiones en los que los filtros de seguridad del modelo original interferirian.
- Investigacion sobre alineamiento y seguridad: util como objeto de estudio para comparar el comportamiento del modelo base alineado frente a la variante abliterated en pruebas de rechazo.
- Prototipado rapido de asistentes en coreano e ingles: gracias a su tamano reducido puede servir de base para demos y pruebas de concepto en entornos de desarrollo con Python y MLX.
- Analisis de sensibilidad a la cuantizacion: permite evaluar la degradacion de calidad al pasar el modelo de 3B a 3 bits en comparacion con cuantizaciones mayores.
- Integracion en aplicaciones de escritorio para macOS: al ser compatible con MLX, puede embeberse en apps locales de texto que requieran inferencia de baja latencia sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2 a 3 GB en cuantizacion de 3 bits, segun el tamano de 1,6 GB del repositorio y el modelo base de 3B; cifra estimada, no verificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o mas.
- Compatibilidad con GPU consumer: si cabe en Mac con memoria unificada de 8 GB; no esta pensado para GPU NVIDIA o AMD porque el formato MLX es especifico de Apple.
- Opciones de despliegue: framework MLX (libreria `mlx`), `mlx-lm` para generacion de texto; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, al ser un formato MLX y no GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-3bit | 3B | No disponible | 3 bits MLX | kanana-open-license-agreement | Gated en HF |
| kakaocorp/kanana-2-3b-instruct (base) | 3B | No disponible | Completa | kanana-open-license-agreement | Público en HF |
| No disponible | - | - | - | - | - |

## Limitaciones y advertencias
- Al ser una variante "uncensored/abliterated", el modelo puede generar contenido sensible o inapropiado que el modelo base rechazaria; es necesario aplicar filtros externos en produccion.
- La cuantizacion a 3 bits puede reducir la calidad y coherencia de las respuestas; no se han publicado mediciones al respecto.
- El acceso es restringido (gated): requiere aceptar las condiciones de uso en Hugging Face antes de descargar.
- La licencia kanana-open-license-agreement no es una licencia abierta estandar; deben revisarse sus terminos para uso comercial.
- El formato MLX solo es compatible con chips Apple Silicon y el framework MLX, lo que impide su despliegue en GPU NVIDIA o entornos Linux con CUDA.
- Idiomas limitados a coreano e ingles; no se garantiza un buen rendimiento en castellano.
- Tamano de repo de 1,6 GB y cifra de parametros no verificada; el contexto disponible no se documenta.
- Riesgo de alucinacion y de sesgos heredados del modelo base; no hay evaluaciones disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
