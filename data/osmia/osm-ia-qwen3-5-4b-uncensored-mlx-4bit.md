# OSMIA/OSM-IA-Qwen3.5-4B-Uncensored-MLX-4bit

## Resumen

OSM-IA-Qwen3.5-4B-Uncensored-MLX-4bit es una cuantizacion en formato MLX de 4 bits de un modelo derivado de Qwen3.5 de 4.000 millones de parametros, publicado por el usuario OSMIA como re-subida de la conversion realizada por avan-ag. El modelo original es `DavidAU/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING`, un fine-tune orientado a escritura creativa y roleplay con las restricciones de seguridad atenuadas mediante tecnicas de abliteration ("heretic").

La relevancia de esta ficha es acotada: se trata de una variante muy especializada, con solo 10 descargas y 0 likes en el momento de la consulta, pensada para ejecucion local en hardware Apple Silicon mediante el framework MLX. No esta disenada como modelo de proposito general sino como base para generacion narrativa sin filtros editoriales, con soporte declarado de ingles y chino.

Al tratarse de una cuantizacion de un fine-tune comunitario, no existen datos publicados sobre arquitectura interna, dataset de entrenamiento ni resultados de benchmarks; toda la informacion tecnica disponible procede de los metadatos de Hugging Face y de la model card del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), tamano del repo 2,4 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits en formato MLX de `Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING`, convertida con mlx-lm version 0.31.1. La arquitectura subyacente corresponde a la familia Qwen3.5, un transformer de 4.000 millones de parametros, pero la model card no documenta numero de capas, dimensiones de atencion, ventana de contexto ni mecanismos de atencion concretos.

El fine-tune original incorpora tecnicas de abliteration ("heretic") para reducir los rechazos del modelo base, junto con etiquetas que sugieren un modo de razonamiento variable ("Auto-Variable...THINKING", etiquetas think). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto narrativo y creativo: ficcion, ciencia ficcion, romance y otros generos.
- Generacion de tramas y subtramas, continuacion de escenas y storytelling.
- Roleplay conversacional con estilo de prosa vivida ("vivid prosing").
- Modo de razonamiento variable con etiquetas think (segun el nombre del modelo base).
- Soporte multilingue limitado a ingles y chino.
- Comportamiento "uncensored": menor tasa de rechazos en contenido sensible o adulto.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Escritura de ficcion asistida: el modelo puede continuar escenas y desarrollar tramas y subtramas en generos como ciencia ficcion o romance, aprovechando su fine-tune especifico en narrativa.
- Roleplay conversacional: su entrenamiento orientado a personajes y dialogo lo hace adecuado para bots de rol con personalidad definida en entornos locales.
- Prototipado de narrativa interactiva: util para juegos de texto o aventuras conversacionales donde se requiere generar prosa variada sin filtros editoriales.
- Generacion de borradores de guion o relato corto: sirve como primer borrador que el autor edita despues, reduciendo el tiempo de arranque creativo.
- Experimentacion en investigacion sobre alineacion y abliteration: permite estudiar como cambia el comportamiento de un modelo Qwen3.5 tras atenuar sus restricciones de seguridad.
- Ejecucion local en Apple Silicon: al estar en formato MLX 4-bit con 2,4 GB de pesos, es viable en Mac con memoria unificada moderada para tareas de generacion de texto sin conexion.
- Fine-tuning posterior o adaptacion con LoRA: su licencia Apache 2.0 facilita reutilizarlo como base para ajustes especificos de estilo o dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 2,4 GB en 4-bit MLX; se necesita memoria adicional para el contexto y el runtime de MLX (estimacion orientativa de 4-6 GB de memoria unificada en total).
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4) con memoria unificada; no esta pensado para GPU NVIDIA porque MLX es un framework de Apple.
- Cabe en equipos consumer: si, en Mac con al menos 8 GB de memoria unificada; el margen es mayor con 16 GB o mas.
- Opciones de despliegue: mlx-lm (libreria oficial de carga y generacion); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX y no GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.5-4B-Uncensored-MLX-4bit | 4B (sin verificar) | no disponible | Apache 2.0 | MLX 4-bit | Fine-tune "uncensored" para escritura creativa, solo Apple Silicon |
| DavidAU/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING | 4B | no disponible | Apache 2.0 | safetensors (bf16) | Modelo base del anterior, sin cuantizar |
| avan-ag/Qwen3.5-4B-Uncensored-MLX-4bit | 4B | no disponible | Apache 2.0 | MLX 4-bit | Conversion original de la que esta ficha es re-subida |

No se dispone de datos comparativos de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un fine-tune "uncensored" derivado de Qwen3.5, hereda los sesgos del modelo base y anade la ausencia de filtros de seguridad, lo que puede producir contenido ofensivo o inapropiado.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad; en tareas factuales el riesgo es alto, especialmente al estar orientado a ficcion.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; el espanol no esta soportado oficialmente y la calidad sera inferior. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune original deben respetar tambien sus propios terminos; conviene revisar la licencia de Qwen3.5 y del fine-tune de DavidAU antes de uso comercial.
- Caveat de produccion: es un modelo de 4B cuantizado a 4 bits, con calidad degradada respecto al bf16 original; no es adecuado para tareas criticas sin evaluacion previa.
- Dependencia de plataforma: el formato MLX solo funciona en hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- Popularidad minima: 10 descargas y 0 likes; sin evidencia de comunidad ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3.5-4B-Uncensored-MLX-4bit
- Conversion original: https://huggingface.co/avan-ag/Qwen3.5-4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-4B-Claude-4.6-OS-Auto-Variable-HERETIC-UNCENSORED-THINKING
- Discord del autor: https://discord.gg/hKrYsatX9X
