# Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit

## Resumen

Outlier-Nano-1.7B-MLX-4bit es una cuantizacion en 4 bits del modelo Qwen/Qwen3-1.7B, empaquetada en formato MLX para su ejecucion en Apple Silicon (chips M1, M2, M3 y M4). El artefacto lo publica Outlier-Ai, que lo distribuye como parte de su aplicacion local para macOS. El modelo base es un transformer denso de 1.720.574.976 parametros (1,7 mil millones) desarrollado por el equipo Qwen de Alibaba, con licencia Apache 2.0 y soporte declarado para 15 idiomas, entre ellos el castellano.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo pequeno orientado a inferencia local y offline en hardware de consumo, sin GPU dedicada ni conexion a la nube. Por otro, la propia model card lo marca explicitamente como "research checkpoint" y "superseded": un artefacto de investigacion de una generacion anterior de la linea Outlier, que el autor ya no recomienda como descarga de produccion. La card indica que no se distribuye en la aplicacion Outlier y que las cifras que pudiera contener proceden de experimentos internos, no de las pruebas de release.

Por tanto, esta ficha describe el artefacto tal y como esta publicado, pero debe leerse con la advertencia de que el autor lo considera obsoleto dentro de su catalogo. El modelo base Qwen3-1.7B sigue siendo una referencia valida para tareas de generacion de texto y conversacion en el rango de los 2 mil millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX); la card menciona la etiqueta "awq" entre los tags, sin detallar el esquema exacto |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); repo de 1,9 GB |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un modelo entrenado desde cero. La arquitectura subyacente corresponde a Qwen3-1.7B, un transformer denso de la familia Qwen3, afinado para instrucciones y conversacion segun los tags de la card ("instruct", "chat", "conversational"). Outlier-Ai aplica una cuantizacion de 4 bits en formato MLX, el framework de Apple para ejecutar modelos sobre Metal en chips de la serie M. La card incluye la etiqueta "awq" entre los tags, aunque no especifica si la cuantizacion final emplea exactamente ese esquema o una variante propia de MLX.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; la model card no aporta esos datos y no deben inferirse. La card advierte que este checkpoint puede contener "adaptadores, overlays o variantes de cuantizacion experimentales" que no llegaron al producto final, y que cualquier afirmacion tecnica de revisiones anteriores de la card debe considerarse provisional. No se documentan innovaciones como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat e instruct.
- Soporte declarado de function calling y tool use (tags "function-calling" y "tool-use").
- Capacidades multilingues en 15 idiomas, incluido el castellano.
- Ejecucion local y offline sobre Apple Silicon mediante MLX y Metal.
- Inferencia en dispositivo (on-device) orientada a edge computing.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede gestionar dialogos multi-turno completamente offline en un Mac con chip M1 o superior, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado rapido de aplicaciones de chat: al ocupar 1,9 GB en disco y ejecutarse con MLX, permite iterar sobre prompts y flujos conversacionales en un portatil sin infraestructura adicional.
- Automatizacion de tareas con tool calling: los tags indican soporte de function calling, de modo que puede integrarse en flujos que invoquen APIs o scripts locales desde una aplicacion de escritorio.
- Procesamiento de texto en lote sobre documentos confidenciales: resumenes, extraccion de entidades o clasificacion ejecutados en local para material que no puede salir de la organizacion.
- Educacion y experimentacion: modelo de tamano reducido para estudiar cuantizacion de 4 bits, comportamiento de modelos pequenos y despliegue en hardware de consumo.
- Reproducibilidad de investigacion: la card lo preserva explicitamente "para reproducibilidad y referencia historica", por lo que sirve para replicar experimentos de una linea anterior de Outlier.
- Asistencia multilingue ligera: con 15 idiomas declarados, puede emplearse en tareas de traduccion o redaccion basica en castellano, frances, aleman, portugues, etc., dentro de las limitaciones de un modelo de 1,7 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que cualquier cifra que apareciera en revisiones anteriores procede de experimentos internos y no de pruebas de release, por lo que no se reproducen numeros.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo pesa 1,9 GB en 4 bits; en la practica se necesita algo mas de memoria unificada para el contexto y el runtime de MLX, aunque no se dispone de una cifra oficial.
- Hardware objetivo: Apple Silicon exclusivamente (M1, M2, M3, M4), segun los tags y la libreria MLX.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de este artefacto; al estar en formato MLX no se ejecuta directamente en CUDA sin conversion.
- Cabe en cualquier Mac con chip de la serie M; el limite practico es la memoria unificada disponible del equipo.
- Despliegue: MLX y ecosistema mlx-community; la card menciona la aplicacion Outlier para Mac instalable via Homebrew (`brew install --cask outlier-host/tap/outlier`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Outlier-Nano-1.7B-MLX-4bit | 1,7 B | No disponible | Apache 2.0 | Hugging Face (MLX) | Artefacto de investigacion marcado como obsoleto por el autor |
| Qwen/Qwen3-1.7B (base) | 1,7 B | No disponible | Apache 2.0 | Hugging Face | Modelo original sin cuantizar; referencia de capacidades |
| Outlier-Nano-4B-MLX-4bit | 4 B | No disponible | No disponible | Hugging Face | Tier de entrada actual de Outlier, segun la card |
| Outlier-Lite-9B-MLX-4bit | 9 B | No disponible | No disponible | Hugging Face | Tier Lite actual de Outlier, segun la card |

La comparativa se limita a los modelos citados en la propia model card; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Artefacto obsoleto: la model card lo califica de "superseded" y "research checkpoint"; el autor no lo recomienda como descarga de produccion.
- No se distribuye en la aplicacion Outlier y puede contener adaptadores o variantes experimentales no validadas.
- Las afirmaciones tecnicas de revisiones anteriores de la card se declaran provisionales.
- Riesgo de alucinacion inherente a un modelo de 1,7 B; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible; cabe esperar los del corpus de entrenamiento del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica y el rendimiento real en los 15 idiomas declarados, especialmente en castellano, no esta verificado con benchmarks publicos.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del artefacto desaconseja emplearlo en produccion sin validacion propia.
- Dependencia de hardware Apple Silicon: no es portable a CUDA sin conversion de formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-1.7B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tier de entrada actual: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Tier por defecto actual: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Tier multimodal: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Modelo de razonamiento: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Modelo de codigo: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Sitio del autor: https://outlier.host/
