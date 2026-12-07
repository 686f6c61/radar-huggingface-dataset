# Xylolabs/Phi-4-reasoning-MLX-4bit

## Resumen

Phi-4-reasoning-MLX-4bit es una cuantizacion en 4 bits del modelo microsoft/Phi-4-reasoning, realizada por Xylolabs y optimizada para el framework MLX de Apple Silicon. Se trata de un modelo de lenguaje de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) disenado especificamente para tareas de razonamiento, con especial enfasis en matematicas y codigo. La cuantizacion emplea una tecnica de calibracion Hessian OBS (Optimal Brain Surgeon) con precision mixta (4-bit, 6-bit y 8-bit en capas seleccionadas) y affine quantization con group size 64, manteniendo normas, escalas y sesgos en BF16.

El modelo base, Phi-4-reasoning, es un transformer denso desarrollado por Microsoft que se apoya en cadenas de razonamiento extensas (long chain-of-thought) para resolver problemas complejos. Esta version cuantizada reduce el peso del repositorio a 8,57 GB, lo que permite ejecutar un modelo de 14B en equipos Apple Silicon con 16 GB de memoria unificada, ampliando el contexto hasta 32K en configuraciones de 24 GB o superiores.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de razonamiento de tamano medio en hardware de consumo Apple, con una perdida de fidelidad medida y documentada (KL divergence de 0,0167 en WikiText-2 y 93,70% de acuerdo top-1 frente a la referencia BF16), lo que permite evaluar el compromiso entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3 segun tags de Hugging Face) |
| Parametros totales | 14.659.507.200 (aproximadamente 14,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K segun configuracion de memoria (8K en 16 GB) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit) con affine quantization, group size 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Phi-4-reasoning es un transformer denso de aproximadamente 14,7 mil millones de parametros. La model card del autor de la cuantizacion no detalla la composicion del dataset de entrenamiento del modelo original ni el numero de tokens utilizados, por lo que esa informacion no esta disponible en la documentacion proporcionada. Si se sabe que el modelo esta orientado al razonamiento mediante cadenas de pensamiento largas, y que la familia Phi-3/Phi-4 se ha entrenado con datos sinteticos y curados de alta calidad enfocados en matemeticas, codigo y logica.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion: Xylolabs aplica calibracion Hessian OBS (Optimal Brain Surgeon) sobre el checkpoint BF16 de referencia (commit 1de18ec9), con asignacion de precision mixta (4-bit, 6-bit y 8-bit) por capa y quantizacion affine con group size 64. Las normas, escalas y sesgos se mantienen en BF16 para preservar la estabilidad numerica. El resultado es un artefacto de 8,57 GB con una divergencia KL media de 0,016709 frente a la referencia en WikiText-2 y 0,009729 en prosa reservada, con un acuerdo top-1 del 93,70% y 95,21% respectivamente. La model card no describe innovaciones de decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante cadenas de pensamiento extensas (long chain-of-thought).
- Resolucion de problemas matematicos y de logica formal, principal punto fuerte del modelo base.
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Soporte de conversacion multi-turno (pipeline text-generation y conversational segun tags).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base esta disenado para razonamiento extendido, aunque la model card de la cuantizacion no detalla integraciones de agentes.
- Modo thinking: el modelo base emplea cadenas de razonamiento; la model card no especifica etiquetas think concretas.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y demostraciones paso a paso gracias a su entrenamiento orientado a cadenas de razonamiento largas, adecuado para herramientas educativas o de verificacion.
- Generacion de codigo en portatiles Apple Silicon: con 8,57 GB de peso y MLX, se puede integrar en editores o asistentes locales en un MacBook con 16 GB de memoria unificada, sin depender de la nube.
- Analisis de documentos tecnicos largos: con contexto de hasta 32K tokens en equipos de 24 GB o mas, permite resumir papers, documentacion o contratos extensos en una sola pasada.
- Prototipado de agentes de razonamiento en local: util para investigadores que necesitan iterar sobre prompts de chain-of-thought sin costes de API, aprovechando la licencia MIT.
- Educacion y tutoria automatizada: el modelo puede explicar conceptos de matematicas y programacion con razonamiento detallado, apropiado para plataformas de aprendizaje que requieran privacidad de datos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia practica para medir el impacto de la cuantizacion 4-bit frente a la version 8-bit del mismo autor, util en estudios de compresion de modelos.
- Procesamiento de texto offline en entornos con restricciones de red: al ejecutarse localmente con MLX, permite desplegar generacion de texto en equipos aislados o con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de tareas estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---|---|
| Tamano | 8,57 GB | 15,58 GB |
| WikiText-2 KL | 0,016709 | 0,000518 |
| WikiText-2 top-1 | 93,70% | 98,29% |
| Held-out KL | 0,009729 | 0,000409 |
| Held-out top-1 | 95,21% | 98,58% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,57 GB de pesos mas overhead de contexto; cabe en 16 GB de memoria unificada con contexto de 8K.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); el modelo usa MLX, por lo que no esta pensado para GPUs NVIDIA.
- Cabe en consumer hardware: si, en MacBook Air, Mac mini, MacBook Pro y Mac Studio con memoria unificada de 16 GB o superior.
- Configuracion de contexto por memoria: 16 GB permite 8K; 24 GB, 36 GB, 48 GB, 64 GB, 128 GB y 256 GB permiten 32K.
- Opciones de despliegue: `mlx_lm.generate` (segun la model card); otras herramientas del ecosistema MLX no se detallan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-MLX-4bit | 14,7B | 8K-32K segun memoria | 4-bit mixta MLX | MIT | Hugging Face |
| Xylolabs/Phi-4-reasoning-MLX-8bit | 14,7B | 32K | 8-bit MLX | MIT | Hugging Face |
| microsoft/Phi-4-reasoning (BF16) | 14,7B | No disponible | BF16 | MIT | Hugging Face |

La comparacion con modelos de otros autores (por ejemplo, variantes cuantizadas de Qwen o Llama de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una perdida de fidelidad medible: 93,70% de acuerdo top-1 en WikiText-2 frente al 98,29% de la version 8-bit, lo que puede degradar tareas de razonamiento sensible.
- El modelo esta disenado para MLX y Apple Silicon; no es directamente compatible con CUDA, vLLM ni llama.cpp sin conversion adicional.
- La model card no documenta sesgos conocidos, riesgos de alucinacion especificos ni limitaciones idiomaticas del modelo base.
- Idiomas soportados no especificados; se desconoce el rendimiento en castellano y otras lenguas distintas del ingles.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base microsoft/Phi-4-reasoning y de los datos de entrenamiento originales antes de uso comercial.
- El contexto maximo practico depende de la memoria unificada; en equipos de 16 GB se limita a 8K, lo que puede ser insuficiente para documentos largos.
- No se han publicado benchmarks de tareas estandar, por lo que el rendimiento real en matematicas, codigo o razonamiento no esta cuantificado en la informacion disponible.
- El numero de descargas (56) y likes (0) indica una adopcion muy baja, con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-MLX-8bit
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md
