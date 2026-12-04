# Syninresearch/Muse-Glimmer-30B

## Resumen

Muse Glimmer es un modelo de lenguaje causal de 30.000 millones de parámetros con un codificador de percepción dedicado, destilado a partir de Muse Spark y disenado especificamente para tareas agénticas autonomas en hardware de consumo. Lo desarrolla Meta Superintelligence Lab y se publica bajo licencia Apache 2.0. Su propuesta central es integrar razonamiento multi-paso, uso fiable de herramientas, comprension multimodal y recuperacion ante fallos en un unico modelo que funciona localmente, sin infraestructura en la nube ni acceso a red.

La arquitectura es un transformer causal denso con atencion local/global intercalada (patron [Local, Local, Local, Global]), ventana deslizante de 2048 tokens, atencion con compuertas y GQA con ratio 16:1. Incorpora un codificador visual ViT-G/14 de aproximadamente 1.800 millones de parametros que acepta texto e imagen intercalados. El contexto declarado supera los 131.072 tokens y el vocabulario alcanza los 202.048 tokens.

Su relevancia actual reside en la optimizacion para despliegue local: mediante cuantizacion a 4 bits el modelo baja de 20 GB, lo que permite ejecutarlo en GPUs de 24 o 32 GB con una degradacion medida de entre el 0,2 % y el 1,0 % en tareas agénticas. Ademas incluye un modelo borrador de decodificacion especulativa basado en DFlash que multiplica por 3,1 la velocidad en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | 29.776.626.688 (~29,6B, incluye el codificador visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision (64 GB VRAM), K-Quant-Dynamic (32 GB VRAM), K-Quant-17GB (24 GB VRAM); pesos a ~4 bits en las variantes cuantizadas |
| Idiomas soportados | Mas de 100 idiomas en entrenamiento; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimension oculta de 6656, FFN de tipo SwiGLU con dimension intermedia de 19.968, 32 cabezas de consulta y 2 de clave/valor (GQA 16:1), dimension de cabeza 128 y codificacion posicional RoPE con theta de 500.000 aplicada solo en las capas locales. El patron de atencion alterna tres capas locales con ventana deslizante de 2048 tokens por cada capa global, y la atencion incorpora compuertas. El codificador de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch de 14, que admite hasta 4096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. La fecha de corte de conocimiento es el 4 de enero de 2026. La model card no detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Entre las innovaciones tecnicas destacan la decodificacion especulativa mediante un borrador DFlash de difusion por bloques: 5 capas, tamano de bloque 16, atencion de ventana deslizante en todas las capas, 32 cabezas de consulta y 8 de clave/valor, y capas de caracteristicas ocultas uniformes sobre las capas {1, 13, 25, 37, 49} del modelo objetivo. Tambien incorpora un mecanismo de esfuerzo de razonamiento controlable para ajustar calidad frente a velocidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos prolongados.
- Recuperacion ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Comprension multimodal de entrada: texto e imagenes intercalados, incluyendo capturas de pantalla, graficos y documentos.
- Finalizacion de tareas agénticas de extremo a extremo en entornos con scaffold.
- Compatibilidad con patrones de orquestacion agéntica como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Capacidades multilingues sobre mas de 100 idiomas.
- Salida exclusivamente de texto (la imagen es solo modalidad de entrada).

## Casos de uso

- Agentes autonomas de busqueda profunda: el modelo puede encadenar busquedas, sintetizar resultados y verificar respuestas en tareas tipo DeepSearch QA gracias a su contexto de mas de 131.000 tokens y su capacidad de razonamiento multi-paso.
- Automatizacion de ingenieria de software: con soporte para SWE-Bench, puede escribir y depurar codigo dentro de scaffolds, integrarse en pipelines de CI/CD y resolver issues multi-turno de principio a fin.
- Orquestacion de herramientas via MCP: su manejo de esquemas precisos y su recuperacion ante fallos lo hacen adecuado para flujos con MCP-Atlas donde las llamadas a herramientas pueden devolver resultados inesperados.
- Asistencia en escritorio local con capturas de pantalla: el codificador de percepcion permite interpretar pantallas, graficos y documentos junto a la conversacion, habilitando agentes que operan sobre interfaces visuales sin conexion.
- Atencion al cliente multi-turno en local: el contexto largo y el soporte de mas de 100 idiomas permiten gestionar conversaciones extensas en entornos con requisitos de privacidad y sin acceso a la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: con la variante K-Quant-17GB cabe en 24 GB de VRAM y, junto al borrador DFlash, alcanza velocidades de conversacion fluida en una RTX 5090 (233,4 tok/s con especulacion).
- Procesamiento de documentos y graficos en pipelines internos: la entrada intercalada de texto e imagen permite extraer y razonar sobre informacion de informes y diagramas manteniendo el contexto completo de la tarea.

## Benchmarks y rendimiento

La model card menciona evaluacion en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no publica los valores numericos obtenidos en ellos. Los unicos datos cuantitativos disponibles son los de degradacion por cuantizacion y velocidad de generacion.

| Metrica | Full precision | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion media (15 benchmarks) | - | 0,2 % | 1,0 % |
| VRAM objetivo | 64 GB | 32 GB | 24 GB |

| Hardware | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 64 GB en precision completa, 32 GB con K-Quant-Dynamic y 24 GB con K-Quant-17GB.
- GPU recomendadas: RTX 5090 para el perfil de 24-32 GB; GPUs de 64 GB (A100 80 GB, H100) para precision completa.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y en tarjetas de 24 GB con la variante K-Quant-17GB.
- Tambien validado en Apple Silicon: MacBook con M4 Max y M5 Max, con 37,8 y 50,2 tok/s respectivamente usando el borrador DFlash.
- Opciones de despliegue: transformers como libreria principal; el repositorio incluye endpoints compatibles. La model card no detalla soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 233,4 tok/s en RTX 5090 con especulacion (batch 1, decodificacion greedy); 74,9 tok/s sin ella.
- El presupuesto de memoria debe cubrir simultaneamente los pesos cuantizados, la cache KV, el codificador de percepcion y el borrador de decodificacion especulativa.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Muse Glimmer-30B | ~29,6B (denso) | 131.072+ | Apache 2.0 | Agentes locales multimodales con decodificacion especulativa |
| Alternativas de ~30B denso | no disponible | no disponible | no disponible | no disponible |

No disponible: la informacion proporcionada no incluye modelos comparables con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse con datos publicos, de terceros y de productos de Meta, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no cuantifica tasas de error factual.
- La fecha de corte de conocimiento es el 4 de enero de 2026, por lo que no cubre informacion posterior.
- Aunque se declaran mas de 100 idiomas de entrenamiento, no se publica evaluacion por idioma ni lista de idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero la model card no incluye clausulas adicionales de uso aceptable; conviene revisar las politicas de Meta aplicables al ecosistema del modelo.
- El rendimiento depende del scaffold: los resultados agénticos se miden dentro de entornos de orquestacion concretos (OpenClaw, Hermes Agent), no en uso aislado.
- La cuantizacion K-Quant-17GB introduce una degradacion media del 1,0 % en 15 benchmarks, aceptable pero no nula.
- El modelo solo genera texto; la imagen es exclusivamente modalidad de entrada.
- El repositorio tiene un volumen de descargas muy bajo (27) y ninguna valoracion, lo que limita la validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Syninresearch/Muse-Glimmer-30B
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificacion especulativa por difusion de bloques): https://arxiv.org/abs/2602.06036
- Referencia adicional citada en los tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
