# OSMIA1/OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF de tipo "dynamic" (UD, Unsloth Dynamic) de un modelo Qwen4 de 35B con arquitectura Mixture-of-Experts (A3B, aproximadamente 3B de parametros activos), publicado por el usuario OSMIA1 en Hugging Face. Se trata de un re-upload del repositorio SC117/Qwen4-35B-A3B-abliterated-UD-GGUF, que a su vez deriva de la cuantizacion base de Unsloth (unsloth/Qwen4-35B-A3B-GGUF).

La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en los pesos (habitualmente mediante tensor transplant y LoRA), orientada a reducir los comportamientos de negativa del modelo y obtener una version menos censurada. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), y el modelo esta etiquetado con capacidades de razonamiento y contexto largo.

Su relevancia practica radica en que ofrece una distribucion GGUF lista para llama.cpp con cuantizacion dinamica, pensada para despliegue local en GPU de consumo, y en que documenta un caso de uso de red-teaming y evaluacion de seguridad sobre modelos abliterated. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) de tipo transformer, segun las etiquetas del repositorio (moe, mixture-of-experts); no se detalla la configuracion interna |
| Parametros totales | 35B (segun el nombre del modelo; el recuento de parametros del repo figura como no verificado) |
| Parametros activos | Aproximadamente 3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | No disponible (etiquetado como "long-context", sin cifra concreta) |
| Tipos de cuantizacion | GGUF con cuantizacion dinamica Unsloth (UD); la model card menciona "ALL 9 TIERS" sin enumerar los niveles concretos |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 de 35B con arquitectura Mixture-of-Experts y aproximadamente 3B de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 35B. Esta distribuido en formato GGUF mediante cuantizacion dinamica de Unsloth, una tecnica que asigna precisiones distintas a capas y tensores segun su sensibilidad, buscando preservar calidad con menor huella de memoria.

Sobre esa base se ha aplicado un proceso de "abliteration" (ablacion de rechazo) mediante tecnicas de tensor transplant y LoRA, segun las etiquetas del repositorio. Este procedimiento modifica los pesos para atenuar la direccion interna asociada a las respuestas de negativa, produciendo una variante "uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento, con etiqueta explicita "reasoning" en el repositorio; la model card no detalla si existe modo de razonamiento con etiquetas think.
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text), aunque no se especifica el detalle del adaptador de vision.
- Contexto largo, segun la etiqueta "long-context", sin cifra concreta publicada.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored" por la ablacion aplicada, orientado a reducir rechazos.
- No se documenta soporte de tool calling, function calling ni uso agentico multi-paso en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo esta etiquetado explicitamente para red-teaming; se usaria para generar respuestas adversariales y medir la robustez de filtros y clasificadores de seguridad en pipelines de evaluacion.
- Investigacion sobre abliteration: permite comparar el comportamiento del modelo abliterated frente al base Qwen4-35B-A3B para cuantificar el impacto de la ablacion en calidad, coherencia y tasas de rechazo.
- Despliegue local en GPU de consumo: al ser GGUF con cuantizacion dinamica y MoE de ~3B activos, es adecuado para ejecucion con llama.cpp en equipos con VRAM limitada, con contexto largo.
- Generacion de texto en ingles y chino: util para tareas de redaccion, resumen y traduccion entre ambos idiomas en entornos sin acceso a API.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de captioning o respuesta a preguntas sobre imagenes, aunque la calidad del adaptador de vision no esta documentada.
- Experimentacion con cuantizacion dinamica: los distintos tiers GGUF permiten estudiar el compromiso entre tamano de archivo, velocidad y calidad en un modelo MoE de 35B.
- Entornos de laboratorio sin restricciones de contenido: para pruebas internas donde se necesita un modelo que no aplique negativas por defecto, con la advertencia de que su uso en produccion requiere revision propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 272,4 GB en total porque incluye multiples tiers GGUF. Un tier cuantizado de un modelo de 35B suele requerir entre 20 y 40 GB de VRAM segun el nivel de cuantizacion, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion; por tamano, un modelo MoE de 35B con ~3B activos es candidato a GPUs de 24 GB o superiores (RTX 4090, A6000) en cuantizaciones bajas, y a A100/H100 para cuantizaciones altas o contexto largo, sin datos confirmados.
- Cabe en GPU de consumo: probablemente en cuantizaciones bajas en GPUs de 24 GB, pero no se especifica.
- Opciones de despliegue: llama.cpp (formato GGUF, libreria gguf); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales, ~3B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Variante abliterated de Qwen4-35B-A3B |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos | No disponible | No disponible | GGUF en Hugging Face | Modelo base cuantizado, sin abliteration |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales, ~3B activos | No disponible | No disponible | GGUF en Hugging Face | Origen del re-upload |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B totales, ~3B activos | No disponible | No disponible | GGUF en Hugging Face | Variante de cuantizacion GSQ |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas inapropiadas o incorrectas; requiere evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- Longitud de contexto no documentada con cifra concreta.
- El recuento de parametros del repositorio figura como no verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- El repositorio ocupa 272,4 GB por incluir multiples tiers GGUF; la descarga completa no es necesaria para usar un unico tier.
- Aunque la licencia declarada es Apache 2.0, el modelo base y las variantes intermedias no documentan su licencia en la informacion disponible; conviene verificar las condiciones antes de uso comercial.
- No se documenta soporte de tool calling ni uso agentico, por lo que no es adecuado para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de origen: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Discord del autor: https://discord.gg/hKrYsatX9X
