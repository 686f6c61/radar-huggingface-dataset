# OSMIA1/OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un mixto de expertos (MoE) disperso de 35.000 millones de parametros con 3.000 millones activos por token y una ventana de contexto de 1M de tokens. Las cuantizaciones se generan con dos tecnicas desarrolladas en el IST-DASLab (Institute of Science and Technology Austria): GSQ (Gumbel-Softmax Quantization), que aprende de forma conjunta la rejilla por coordenada y las escalas por grupo, y RCO (Riemannian Constrained Optimization), que asigna un tipo de cuantizacion distinto a cada tensor bajo una restriccion estricta de tamano total.

El repositorio ofrece ocho builds en dos familias: cuatro con tipos IQ para los expertos enrutados (de IQ2_S a 2,75 bits por peso hasta IQ3_S a 3,50 bits) y cuatro con tipos escalares exclusivamente (Q3_K_XXS a 3,00 bits, Q3_K a 3,50 bits, Q3_K_XL a 4,00 bits y Q4_K_S a 4,50 bits). El autor recomienda Q3_K como mejor compromiso entre velocidad y calidad, y los builds escalares con el motor Strata para cargas de alta concurrencia.

La relevancia actual reside en que demuestra que la cuantizacion no uniforme guiada por sensibilidad permite comprimir un MoE de 35B con atencion hibrida a menos de 4 bits por peso manteniendo un comportamiento cercano al modelo base en benchmarks de razonamiento, generacion de codigo y agentes. Los archivos resultantes son GGUF estandar, desplegables en llama.cpp. El repositorio es re-upload del original ISTA-DASLab con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida: 40 capas, 30 con Gated DeltaNet (atencion lineal) y 10 con Qwen Sparse Attention, en patron de 3 capas lineales seguido de 1 capa de atencion dispersa |
| Parametros totales | 35B (34,5B de pesos sobre los que se mide el bit-width) + 20B de embedding n-gram; 20.480.458.752 parametros reportados en los metadatos del Hub |
| Parametros activos | 3B por token (8 de 256 expertos enrutados por capa/activacion, mas un experto compartido) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Ocho builds: IQ2_S (2,75 bits/peso), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50). Asignacion por tensor; embedding de tokens en BF16; embedding n-gram en BF16 o Q8_0 en archivo aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded, patron `Qwen4-35B-A3B-GSQ-RCO-<ID>-00001-of-00002.gguf`), sin safetensors en el repositorio |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un MoE disperso de 35B parametros con 3B activos por token. La red tiene 40 capas que alternan dos mecanismos de atencion en un patron repetitivo de tres capas de Gated DeltaNet (atencion lineal) seguidas de una capa de Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. Adicionalmente el modelo incorpora un embedding n-gram de 20B de parametros, que llama.cpp lee desde SSD y no ocupa VRAM.

No hay informacion disponible en la ficha sobre corpus de entrenamiento, numero de tokens, proceso de RLHF/DPO o decodificacion especulativa del modelo base. La innovacion tecnica documentada queda en el plano de la cuantizacion post-entrenamiento: GSQ aprende las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial en 2 a 3 bits; RCO reformula la restriccion de presupuesto de tamano como una variedad de Riemann suave en el espacio de logits, permitiendo optimizacion basada en gradiente directamente sobre la perdida de tarea sin hiperparametros especificos de restriccion. Como los expertos enrutados concentran 32,2B de los 34,5B de pesos medidos, la mayor parte del presupuesto de bits se decide alli, asignando un tipo de cuantizacion por capa (no por experto, algo que GGUF no puede expresar) de forma separada para las proyecciones gate/up y down.

## Capacidades

- Generacion de texto con ventana de contexto de 1M de tokens.
- Razonamiento y resolucion de problemas de matematicas y ciencia: el autor publica curvas de AIME25 y GPQA-Diamond.
- Generacion y edicion de codigo: benchmarks LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1 aparecen en las graficas del modelo base frente a las cuantizaciones.
- Flujos agente y multi-paso: Terminal-Bench 2.1 y DeepSWE 1.1 sugieren evaluacion orientada a agentes de terminal y tareas de ingenieria de software.
- Capacidades multimodal imagen-texto: el `pipeline_tag` del repositorio es `image-text-to-text`, aunque la ficha no detalla pesos de vision.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Multilingue: no disponible; el campo de idiomas del Hub aparece vacio.
- Modo "thinking" o etiquetas think: no disponible.
- Sparse attention y linear attention hibridas para contextos largos con coste subcuadratico en 30 de las 40 capas.

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto, el modelo puede mantener conversaciones multi-turno con el historial e incluso documentacion de producto completa dentro de la ventana, reduciendo la necesidad de recuperacion externa en el prompt.
- Generacion de codigo en produccion: los benchmarks de LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1 indican que el modelo esta orientado a tareas de programacion y agentes; puede integrarse en pipelines de revision de codigo o generacion de parches con el build Q3_K recomendado.
- Agentes de terminal y automatizacion de desarrollo: el formato GGUF se integra con llama.cpp y permite ejecutar agentes multi-paso sobre entornos de tipo terminal en hardware modesto gracias a los 3B parametros activos.
- Razonamiento cientifico y matematico asistido: las graficas publicadas de AIME25 y GPQA-Diamond muestran que las cuantizaciones GSQ-RCO preservan el rendimiento base en tareas de razonamiento, adecuado para tutoria o generacion de derivaciones.
- Despliegue en una sola GPU consumer: con builds IQ2_S (2,75 bits/peso) el modelo cabe en hardware de 24 a 48 GB de VRAM, permitiendo prototipos y demos locales de un MoE de 35B.
- Procesamiento de documentos largos: la combinacion de ventana de 1M tokens y atencion lineal en 30 capas reduce el coste cuadratico, util para analisis de informes extensos o logs.
- Servicios de alta concurrencia: el autor recomienda los builds escalares junto con el motor Strata cuando hay muchas peticiones simultaneas, util para backends compartidos.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden reproducir las curvas GSQ-RCO frente al modelo base y comparar IQ frente a escalares en un MoE real.

## Benchmarks y rendimiento

La ficha del autor publica graficas comparando el modelo base con los builds IQ y escalares en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1. Los valores numericos concretos no aparecen en la informacion proporcionada, solo las graficas y la afirmacion de que "no hay diferencia significativa entre Q3_K y los builds mayores Q3_K_XL y Q4_K_S".

| Benchmark | Modelo base | IQ builds | Escalar builds |
|---|---|---|---|
| AIME25 | No disponible (grafica) | No disponible (grafica) | No disponible (grafica) |
| GPQA-Diamond | No disponible (grafica) | No disponible (grafica) | No disponible (grafica) |
| LiveCodeBench v6 | No disponible (grafica) | No disponible (grafica) | No disponible (grafica) |
| Terminal-Bench 2.1 | No disponible (grafica) | No disponible (grafica) | No disponible |
| DeepSWE 1.1 | No disponible (grafica) | No disponible (grafica) | No disponible (grafica) |

## Requisitos de hardware

- VRAM estimada: dependiente del build. Con 34,5B pesos medidos mas embedding de tokens en BF16, los builds IQ2_S (2,75 bits/peso) parten de aproximadamente 12-15 GB solo para pesos cuantizados; Q3_K (3,50 bits/peso) ronda los 15-20 GB; Q4_K_S (4,50 bits/peso) supera los 20 GB. El embedding n-gram (20B) y el embedding de tokens BF16 pueden residir en sistema y SSD en llama.cpp, no en VRAM.
- GPU recomendadas: no disponible en la documentacion del autor. Por tamano, encajan H100/A100/L40S para produccion, y para escritorio GPUs de 24-48 GB (RTX 4090, RTX 5090, A6000, RTX PRO) con los builds IQ.
- Consumidores: los builds IQ2_S e IQ3 rondan el rango de una RTX 4090 de 24 GB con offload parcial; los builds Q4_K_S requieren dos GPUs consumer o una GPU de 48 GB.
- Opciones de despliegue: llama.cpp (soporte Qwen4 nativo, segun la ficha), motor Strata para los builds escalares en alta concurrencia; vLLM, Ollama y TGI no estan mencionados para estos GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada. El autor solo indica que con alta concurrencia conviene usar builds escalares junto con Strata.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B/3B activos | 1M | safetensors en el Hub de Qwen | No disponible en la ficha | https://huggingface.co/Qwen/Qwen4-35B-A3B |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B/3B activos | 1M | GGUF, 8 builds | Apache 2.0 | https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (repositorio original; el objeto de esta ficha es su re-upload) |
| OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B/3B activos | 1M | GGUF, 8 builds | Apache 2.0 | https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Cuantizaciones uniformes GGUF de Qwen4 | No disponible | No disponible | GGUF | Apache 2.0 | No disponible |

No hay datos de rendimiento numericos para comparar mas alla de las graficas del autor, que muestran los builds GSQ-RCO frente al modelo base sin cuantizar.

## Limitaciones y advertencias

- Los resultados de benchmarks solo se presentan como graficas; no hay cifras tabuladas en la ficha y no se puede cuantificar la degradacion exacta por build.
- La asignacion de tipo de cuantizacion es por capa y no por experto, limitacion impuesta por el formato GGUF, lo que puede dejar una precision de expertos por debajo de la optima.
- El campo de idiomas del Hub esta vacio: el soporte multilingue real del modelo base no esta documentado en esta ficha.
- Riesgo de alucinacion: no documentado en la ficha; aplicable por defecto en modelos generativos de codigo y razonamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- El repositorio es un re-upload; conviene verificar integridad contra el original ISTA-DASLab.
- El embedding n-gram de 20B en BF16 implica varios decenas de GB en disco; los repositorios suman 194,9 GB.
- Aplicabilidad de la licencia Apache 2.0: heredada del modelo base; la ficha no incluye terminos adicionales, pero conviene revisar la licencia del base Qwen/Qwen4-35B-A3B antes de uso comercial.
- Pipeline declarado `image-text-to-text` frente a una descripcion textual centrada en texto y codigo: no hay detalle sobre pesos de vision en el repositorio GGUF.

## Enlaces

- Repositorio en Hugging Face (objeto de la ficha): https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio original de IST-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo GSQ: https://arxiv.org/abs/2604.18556
- Articulo RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion IST-DASLab: https://github.com/IST-DASLab
- Discord del autor: https://discord.gg/hKrYsatX9X
