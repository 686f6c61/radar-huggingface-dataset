# thate10/m-148afef698d4d3cc

## Resumen

Muse Glimmer es un modelo de lenguaje causal de aproximadamente 30.000 millones de parametros (29,6B incluyendo el codificador visual) desarrollado por Meta Superintelligence Lab, con fecha de publicacion en agosto de 2026. Se trata de un transformer denso con un codificador de percepcion dedicado, destilado a partir de Muse Spark y disenado especificamente para tareas agenticas autonomas que puedan ejecutarse en hardware de consumo sin necesidad de infraestructura en la nube ni acceso a red.

El modelo integra en una sola pieza razonamiento multi-paso, uso fiable de herramientas (tool calling), comprension multimodal (texto e imagen intercalados) y recuperacion ante fallos. Su ventana de contexto supera los 131.072 tokens y emplea un patron de atencion hibrido (tres capas locales con ventana deslizante de 2048 y una global), atencion con compuertas y GQA con ratio 16:1. El codificador de percepcion es un ViT-G/14 de unos 1,8B de parametros con 50 capas.

La relevancia del modelo reside en su optimizacion para despliegue local: mediante cuantizacion a 4 bits el modelo baja de 20 GB, lo que permite ejecutarlo en GPUs de 24 o 32 GB con una degradacion medida de entre el 0,2 % y el 1,0 % en 15 benchmarks. Ademas incorpora decodificacion especulativa mediante un drafter basado en DFlash que predice bloques de 16 tokens, con aceleraciones de hasta 3,1x en una RTX 5090. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (~32 GB VRAM), K-Quant-17GB (~24 GB VRAM), ~4-bit en general |
| Idiomas soportados | Mas de 100 idiomas (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso con 52 capas, dimension oculta de 6656, FFN de tipo SwiGLU con dimension intermedia de 19.968 y 32 cabezas de consulta frente a 2 de clave-valor (GQA 16:1), con dimension de cabeza de 128. El patron de atencion alterna tres capas locales (ventana deslizante de 2048) por cada capa global, e incorpora atencion con compuertas. La codificacion posicional es RoPE con theta de 500.000, aplicada solo en las capas locales. El vocabulario es de 202.048 entradas (200.000 tokens BPE mas 2.048 especiales). El codificador de percepcion acepta hasta 4.096 tokens visuales por imagen.

El modelo fue destilado a partir de Muse Spark. Los datos de entrenamiento son contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 4 de enero de 2026. La model card no detalla el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. Como innovacion destacable, incluye un drafter de decodificacion especulativa basado en DFlash: un modelo de difusion por bloques de 5 capas que predice bloques de 16 tokens en una sola pasada y cuya salida es verificada en paralelo por el modelo principal, con capas de caracteristicas ocultas en las capas {1, 13, 25, 37, 49} del modelo objetivo.

## Capacidades

- Generacion de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extendidos.
- Comprension multimodal de entrada: texto e imagenes intercalados (capturas de pantalla, graficos, documentos), con salida unicamente de texto.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos extensos.
- Recuperacion ante fallos: diagnostica errores de herramientas y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds de agentes como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable, para ajustar el equilibrio entre calidad y velocidad.
- Capacidades multilingues en mas de 100 idiomas.
- Ejecucion local sin infraestructura de nube ni acceso a red.
- Decodificacion especulativa integrada para acelerar la generacion manteniendo la calidad de salida.

## Casos de uso

- Agentes de automatizacion de tareas de extremo a extremo: el modelo puede operar dentro de scaffolds (OpenClaw, Hermes Agent) para resolver peticiones multi-turno completas, incluyendo escritura y depuracion de codigo, gracias a su contexto de 131.072+ tokens.
- Asistente de desarrollo en local: con soporte de tool calling y compatibilidad con SWE-Bench, puede integrarse en flujos de trabajo de programacion y depuracion sin enviar codigo a la nube, lo que resulta adecuado por privacidad.
- Analisis de documentos y graficos: el codificador de percepcion permite interpretar capturas de pantalla, graficos y documentos junto a la conversacion, util para extraccion de datos o resumen de informes.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y recuperacion ante fallos, manteniendo coherencia en interacciones extensas.
- Automatizacion de flujos con herramientas externas: su uso preciso de esquemas de funciones permite orquestar llamadas a APIs y reintentar ante respuestas inesperadas.
- Despliegue en estaciones de trabajo de consumo: al caber en 24-32 GB de VRAM con cuantizacion, es apto para agentes locales en portatiles de gama alta (M4 Max, M5 Max) y GPUs de consumo como la RTX 5090.
- Procesamiento multilingue: con mas de 100 idiomas, sirve para tareas de traduccion, resumen o clasificacion en entornos multilingues.

## Benchmarks y rendimiento

La model card menciona evaluaciones en DeepSearch QA, MCP-Atlas, tau3-Bench y SWE-Bench, pero no proporciona cifras numericas de resultados. Los unicos datos cuantitativos publicados son de velocidad de generacion y degradacion por cuantizacion:

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

| Configuracion | Full precision | K-Quant-Dynamic | K-Quant-17GB |
|---|---|---|---|
| Degradacion | - | 0,2 % | 1,0 % |
| VRAM objetivo | 64 GB | 32 GB | 24 GB |

No se han publicado resultados numericos de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 64 GB en precision completa, 32 GB con K-Quant-Dynamic, 24 GB con K-Quant-17GB (aproximadamente 4 bits).
- GPUs recomendadas: Nvidia RTX 5090 para maximo rendimiento (233,4 tok/s con especulacion); GPUs de 32 GB o 64 GB para configuraciones superiores.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (K-Quant-17GB) y 32 GB (K-Quant-Dynamic).
- Apple Silicon: validado en M4 Max (37,8 tok/s con especulacion) y M5 Max (50,2 tok/s con especulacion).
- Opciones de despliegue: la model card no especifica frameworks concretos (vLLM, llama.cpp, Ollama, TGI); indica compatibilidad con transformers y endpoints_compatible segun los tags.
- El espacio de 24-32 GB debe alojar simultaneamente los pesos, la cache KV, el codificador de percepcion y el drafter de decodificacion especulativa.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativo de otros modelos en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Licencia | Despliegue local |
|---|---|---|---|---|
| Muse Glimmer | ~29,6B | 131.072+ | Apache 2.0 | Si (24-32 GB cuantizado) |
| Alternativas de ~30B | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en los datos facilitados.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la model card; al entrenarse con datos publicos y de productos de Meta, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de error especificas.
- El corte de conocimiento es el 4 de enero de 2026, por lo que no cubre informacion posterior.
- La salida es unicamente de texto; la entrada de imagen no genera imagenes.
- La model card no especifica el numero de tokens de entrenamiento ni el proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de su comportamiento en produccion.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar las condiciones de los datos de terceros y de productos de Meta empleados en el entrenamiento.
- El rendimiento depende fuertemente de la cuantizacion: la configuracion de 24 GB introduce una degradacion del 1,0 % en 15 benchmarks.
- No se han publicado resultados numericos de benchmarks de calidad, por lo que no es posible validar las afirmaciones de rendimiento de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/thate10/m-148afef698d4d3cc
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper de DFlash (decodificacion especulativa): https://arxiv.org/abs/2602.06036
- Paper adicional referenciado en tags: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
