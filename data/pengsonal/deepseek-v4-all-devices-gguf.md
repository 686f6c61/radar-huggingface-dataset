# pengsonal/DeepSeek-V4-All-Devices-GGUF

## Resumen
DeepSeek-V4-All-Devices-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario pengsonal que agrupa y ordena por requisitos de hardware distintas variantes de la familia DeepSeek V4 y V4.1, tanto versiones oficiales como versiones "uncensored" derivadas de estas. El repositorio no contiene un modelo entrenado desde cero, sino pesos cuantizados en formato GGUF listos para su uso con llama.cpp y herramientas compatibles, e incluye tablas que mapean RAM/VRAM disponible a un fichero concreto.

Los ficheros principales para dispositivos de consumo son destilaciones de 4B y 9B basadas en Qwen3.5, entrenadas sobre salidas de DeepSeek V4, no el modelo completo de DeepSeek. El autor advierte explícitamente de que el V4-Flash completo tiene 284B de parámetros con 13B activos y que el V4.1-Flash combina 552B más 196B del módulo Engram, lo que exige estaciones de trabajo o servidores con 128 GB o más de memoria.

La relevancia de este repositorio radica en su utilidad práctica: ofrece una guía de despliegue en local desde móviles con 4-6 GB de RAM hasta servidores multigpu, con versiones "abliterated"/"heretic" que reducen el número de negativas del modelo. Es un recurso de despliegue, no una contribución de investigación: la arquitectura y el entrenamiento corresponden a los modelos base subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; se corresponde con el modelo base DeepSeek V4 / V4.1 y, en destilaciones, con Qwen3.5 (transformer denso de 4B o 9B) |
| Parametros totales | 4.326.350.848 en el caso de la variante de 4B (dato de metadatos del Hub); 284B (V4-Flash), 552B + 196B Engram (V4.1-Flash) para el modelo completo |
| Parametros activos | 13B en V4-Flash (arquitectura MoE); no disponible para las destilaciones |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K, Q8_0 en destilaciones 4B/9B; Q2_K_XL, Q2_K y versiones de 2 bits (86,72-98,59 GB) para V4-Flash; safetensors completos (159,62-166,89 GB) |
| Idiomas soportados | No disponible |
| Licencia | other (etiqueta "mixed-mit-apache-2.0") |
| Formato de pesos | GGUF (repositorio principal) y safetensors (modelo completo) |

## Arquitectura y entrenamiento
El repositorio no documenta entrenamiento propio. Las variantes de 4B y 9B son destilaciones de modelos Qwen3.5 entrenadas con salidas de DeepSeek V4, según indica la model card. El modelo completo DeepSeek-V4-Flash es una arquitectura MoE de 284B de parámetros totales con 13B activos, y DeepSeek-V4.1-Flash incorpora un módulo adicional Engram de 196B junto a los 552B del tronco principal. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

Las variantes "uncensored" derivan de procesos de abliteración o manipulación de pesos en los modelos de referencia (etiquetados como "heretic" o "abliterated"), orientados a reducir la tasa de negativas del asistente. La model card advierte de que esta reducción no garantiza cero rechazos y no se incluyen destilaciones de R1. No se documentan innovaciones técnicas propias del repositorio, como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto conversacional en formato GGUF compatible con llama.cpp y endpoints compatibles.
- Las variantes "uncensored" reducen las negativas en comparación con los modelos oficiales, manteniendo la misma arquitectura destilada de Qwen3.5.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información.
- Capacidad de agentes y razonamiento multi-paso: no disponible en detalle; depende del modelo base.
- Capacidades multilingües: no disponibles.
- Capacidad especial destacable: el repositorio organiza los ficheros por dispositivo, permitiendo seleccionar la cuantización según RAM o VRAM disponible.
- En la variante de DeepSeek-V4.1-Flash, la arquitectura incluye el módulo Engram, aunque no se detallan sus capacidades específicas.

## Casos de uso
- Despliegue en teléfonos móviles: la cuantización Q3_K_M del modelo 4B ocupa 2,32 GB, adecuada para dispositivos con 4-6 GB de RAM y 3,3-4,3 GB libres, ideal para asistentes personales offline.
- Portátiles antiguos con 8 GB de RAM: la Q4_K_M del 4B (2,78 GB) permite inferencia local con llama.cpp sin GPU dedicada.
- GPUs de consumo de 8 GB: la Q6_K (3,56 GB) o Q8_0 (4,61 GB) del 4B mantienen buena calidad dentro de 4,6-6,6 GB de VRAM libre, útil para prototipos de chatbots.
- Estaciones de trabajo con 16 GB+ de RAM o 32 GB+ en GPU: la Q8_0 del 9B (9,79 GB) sirve para desarrollo de aplicaciones de razonamiento y generación de código en local.
- Servidores de investigación con 128 GB+ en clúster (Mac o workstation): el V4-Flash completo en cuantización de 2 bits (86,72-98,59 GB) permite evaluar un modelo de escala industrial en entornos privados.
- Entornos multigpu con vLLM (~170 GB de VRAM): los safetensors completos de V4-Flash (159,62-166,89 GB) se emplean para servir el modelo en producción con mayor precisión.
- Desarrollos con requisitos de producción que prefieran menos negativas: las variantes "uncensored"/"abliterated" sirven para experimentos de investigación en los que se necesita control sobre las respuestas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Teléfono: cuantización Q3_K_M del 4B (2,32 GB), requiere 3,3-4,3 GB libres de RAM.
- Portátil antiguo / PC 8 GB: Q4_K_M del 4B (2,78 GB) con 3,8-4,8 GB libres.
- GPU de 8 GB: Q6_K del 4B (3,56 GB) con 4,6-5,6 GB de VRAM libre, o Q8_0 (4,61 GB) con 5,6-6,6 GB libres.
- PC 8 GB de RAM sin GPU: Q3_K_M del 9B (4,74 GB), en configuración ajustada con 5,7-6,7 GB libres.
- PC 16 GB de RAM o GPU de 8 GB: Q4_K_M del 9B (5,78 GB), con 6,8-7,8 GB libres.
- GPU de 12 GB: Q6_K del 9B (7,56 GB) con 8,6-9,6 GB libre.
- GPU de 16 GB+ o 32 GB de RAM: Q8_0 del 9B (9,79 GB) con 10,8-11,8 GB libre.
- Estación de trabajo o Mac con 128 GB+: V4-Flash completo 2 bits (86,72-98,59 GB).
- Servidor multigpu: safetensors completos (159,62-166,89 GB) con unos 170 GB de VRAM para vLLM.
- Opciones de despliegue: llama.cpp, formato GGUF (compatible con ggml-org/unsloth/huihui-ai), vLLM para los safetensors y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pengsonal/DeepSeek-V4-All-Devices-GGUF | 4B y 9B (destilaciones Qwen3.5) y pesos completos referenciados | No disponible | Sin benchmarks publicados en la información | other (mixed-mit-apache-2.0) | Hugging Face, 42.993 descargas, 105 likes |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF (oficial) | 4B | No disponible | No disponible | No disponible | Hugging Face |
| mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF (oficial) | 9B | No disponible | No disponible | No disponible | Hugging Face |
| DeepSeek-V4-Flash / DeepSeek-V4.1-Flash (completos) | 284B (13B activos) / 552B + 196B Engram | No disponible | No disponible | No disponible | deepseek-ai en Hugging Face |

## Limitaciones y advertencias
- Las variantes de 4B y 9B son destilaciones de Qwen3.5 entrenadas sobre salidas de DeepSeek V4; no son el modelo DeepSeek V4 completo y probablemente rindan por debajo de este en tareas complejas.
- Las versiones "uncensored"/"abliterated" reducen las negativas, pero no las eliminan; pueden generar contenido inapropiado y suponen un riesgo en aplicaciones expuestas al usuario.
- Los modelos completos (V4-Flash y V4.1-Flash) precisan 128 GB+ de memoria o un servidor multigpu, lo que los hace inviables en hardware de consumo.
- No hay datos de sesgos, idiomas soportados, longitud de contexto ni benchmarks oficiales en la información disponible.
- La licencia "other" con la etiqueta "mixed-mit-apache-2.0" condiciona el uso; es necesario revisar los términos del apartado "sources and license" antes de usarlo comercialmente.
- Riesgo de alucinación: habitual en modelos de este tamaño; no se han publicado evaluaciones específicas para esta cuantización.
- Al no documentarse la composición del dataset de las destilaciones, no puede garantizarse la calidad en dominios especializados.

## Enlaces
- Repositorio principal: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF
- Modelo base 4B (Qwen3.5 uncensored): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base 9B (Qwen3.5 uncensored): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Cuantizaciones oficiales 4B: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- Cuantizaciones oficiales 9B: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- DeepSeek-V4-Flash (completo): https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Cuantizaciones V4-Flash de unsloth: https://huggingface.co/unsloth/DeepSeek-V4-Flash-GGUF
- Cuantizaciones V4-Flash de ggml-org: https://huggingface.co/ggml-org/DeepSeek-V4-Flash-GGUF
- Versión abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4-Flash-0731-abliterated-GGUF
- Destilación V4.1-Flash-1017 de Jackrong: https://huggingface.co/Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF
- Apartado de licencia: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF#sources-and-license
