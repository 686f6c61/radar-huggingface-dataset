# ReDiverse/ReDiverse

## Resumen

ReDiverse es un conjunto de adaptadores LoRA desarrollados por el equipo homónimo ReDiverse para mejorar la diversidad en la generación de imágenes y vídeo a partir de texto. No se trata de un modelo base autónomo, sino de pesos de ajuste fino (1,4 GB en total) que se aplican sobre modelos de difusión consolidados como Stable Diffusion XL, Stable Diffusion 3 Medium, DMD2, Wan2.1-T2V-14B y MiniMax-H3, entre otros. El problema que aborda es la tendencia de los modelos de difusión a colapsar hacia un conjunto reducido de salidas visuales (modos repetidos, demografía homogénea, composiciones estereotipadas), un fenómeno documentado como pérdida de diversidad generativa.

La propuesta técnica combina destilación (distillation) con técnicas de fomento de diversidad, según indican los tags del repositorio y la referencia al paper arXiv:2611.18550. El repositorio está marcado como acceso restringido (gated), requiere aceptar condiciones específicas y se distribuye bajo una licencia propia denominada `rediverse-weights`, distinta de las licencias permisivas habituales.

La relevancia actual reside en que permite a equipos que ya trabajan con pipelines de difusión estándar incorporar un ajuste ligero (LoRA) para ampliar la variedad de salidas sin reentrenar el modelo base, algo crítico en aplicaciones creativas, generación de datasets sintéticos y sistemas de recomendación visual donde la monotonía de resultados penaliza la utilidad.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusión (SDXL, SD3 Medium, DMD2, Wan2.1-T2V-14B, MiniMax-H3) |
| Parametros totales | no disponible (pesos LoRA, 1,4 GB en total; no se indica el rango ni el número de parámetros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se procesa mediante el text encoder del modelo base) |
| Licencia | rediverse-weights (licencia propia, acceso restringido) |
| Formato de pesos | no disponible (repositorio de 1,4 GB; presumiblemente safetensors para LoRA, sin confirmar) |

## Arquitectura y entrenamiento

ReDiverse no es un transformer autoregresivo ni un modelo de lenguaje, sino una colección de adaptadores LoRA pensados para inyectarse en modelos de difusión latent existentes. Los modelos base listados abarcan dos familias: generación de imagen (Stable Diffusion XL, Stable Diffusion 3 Medium, DMD2) y generación de vídeo texto-a-vídeo (Wan2.1-T2V-14B en sus variantes Diffusers y StepDistill/CfgDistill, además de MiniMax-H3 y su variante Turbo). Este enfoque multi-base sugiere que el equipo entrenó adaptadores específicos por cada modelo, reutilizando el mismo objetivo de diversidad.

La información disponible indica el uso de destilación (tag `distillation`) y una referencia al paper arXiv:2611.18550, que no se ha podido consultar en detalle. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en difusión). Tampoco se detalla la innovación concreta más allá de la combinación de destilación y fomento de diversidad, por lo que cualquier afirmación adicional sobre el método sería especulativa. El tamaño total del repositorio (1,4 GB) es coherente con varios adaptadores LoRA de rango moderado para modelos de gran tamaño como Wan2.1-14B.

## Capacidades

- Generación de imágenes texto-a-imagen mediante LoRA sobre SDXL, SD3 Medium y DMD2, orientada a aumentar la variedad de salidas.
- Generación de vídeo texto-a-vídeo mediante LoRA sobre Wan2.1-T2V-14B y MiniMax-H3 (incluida la variante Turbo).
- Fomento de diversidad generativa: el objetivo declarado es reducir el colapso de modos y ampliar la distribución de resultados.
- Compatibilidad con pipelines de difusión estándar (Diffusers) al ser adaptadores LoRA, lo que facilita su integración.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- Capacidades multilingües: dependen exclusivamente del text encoder del modelo base; no se documentan idiomas específicos.
- No dispone de modo thinking, visión de entrada ni audio.

## Casos de uso

- Generación de datasets sintéticos diversos: al aplicar el LoRA sobre SDXL o SD3, se obtienen imágenes con mayor variabilidad demográfica y compositiva, útil para entrenar clasificadores o sistemas de visión con menor sesgo de representación.
- Creación de contenido publicitario: equipos creativos pueden generar múltiples variantes visuales de un mismo concepto sin que el modelo colapse hacia una única estética, acelerando la exploración de conceptos.
- Prototipado de vídeo generativo: con el adaptador sobre Wan2.1-T2V-14B, se pueden producir clips de prueba con mayor variedad de movimientos y encuadres para previsualizar storyboards.
- Investigación en diversidad generativa: el repositorio sirve como referencia reproducible para estudiar cómo los LoRA afectan a la distribución de salidas frente al modelo base.
- Aumento de datos para entrenamiento de modelos de difusión: generar imágenes diversas para destilar o aumentar datasets propios.
- Aplicaciones de diseño de personajes y assets: variar rasgos y estilos manteniendo el mismo prompt, útil en videojuegos o animación.
- Evaluación comparativa de modelos base: al existir adaptadores para varias bases (SDXL, SD3, Wan2.1, MiniMax-H3), permite comparar el efecto de la diversidad en cada arquitectura bajo un mismo ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas cuantitativas (FID, CLIP score, diversidad de modos) en los datos accesibles, y el paper referenciado (arXiv:2611.18550) no se ha podido verificar en esta ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; depende del modelo base. Los LoRA añaden una sobrecarga mínima (habitualmente menos de 1 GB adicional).
- Para SDXL: inferencia viable en GPUs consumer con 8-12 GB de VRAM (RTX 3060 Ti, RTX 4070) en fp16.
- Para SD3 Medium: se recomienda 12-16 GB de VRAM (RTX 4070 Ti, RTX 4080).
- Para Wan2.1-T2V-14B: requiere GPUs de gama alta, típicamente A100 40/80 GB o H100 para vídeo a resolución completa; en consumer es inviable sin cuantización agresiva.
- Para MiniMax-H3: no disponible el requisito exacto; previsiblemente similar a otros modelos de vídeo de gran tamaño.
- Opciones de despliegue: Diffusers (carga de LoRA mediante `load_lora_weights`), ComfyUI, y potencialmente vLLM no aplica (no es un LLM). llama.cpp y Ollama no son adecuados para difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDiverse | LoRA sobre difusión (imagen y vídeo) | 1,4 GB (adaptadores) | no aplica | rediverse-weights (restringida) | Gated en Hugging Face |
| SDXL (base) | Difusión texto-a-imagen | ~2,6 B (UNet) | no aplica | CreativeML Open RAIL++-M | Abierta |
| SD3 Medium (base) | Difusión texto-a-imagen (MMDiT) | ~2 B | no aplica | Stability AI Community License | Abierta con condiciones |
| Wan2.1-T2V-14B (base) | Difusión texto-a-vídeo | 14 B | no aplica | Apache 2.0 (según versión) | Abierta |

No se dispone de datos de rendimiento comparativo (FID, diversidad, CLIP score) para situar a ReDiverse frente a alternativas como LoRA de diversidad de la comunidad o ajustes específicos. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia `rediverse-weights`: no es una licencia estándar de código abierto; deben revisarse los términos para uso comercial, que no se detallan en la información disponible.
- Dependencia del modelo base: el comportamiento, los idiomas y la calidad final dependen enteramente del modelo de difusión sobre el que se aplique el LoRA.
- Sin datos de benchmarks: no hay evidencia cuantitativa publicada sobre la mejora real de diversidad ni sobre posibles degradaciones de calidad (fidelidad al prompt, coherencia).
- Riesgo de sesgos: al ser un ajuste orientado a diversidad, puede alterar la distribución de salidas de formas no previstas; no se documentan evaluaciones de sesgo.
- Alucinación: en el contexto de difusión, se traduce en imágenes o vídeos incoherentes con el prompt; no se documenta su incidencia.
- Documentación escasa: no se especifican formatos de pesos, rangos LoRA, pasos de entrenamiento ni hiperparámetros, lo que dificulta la reproducibilidad.
- Fecha de creación futura (2026): los metadatos indican fechas que pueden ser erróneas o corresponder a un entorno de prueba; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ReDiverse/ReDiverse
- Paper referenciado: arXiv:2611.18550 (no verificado)
- Modelo base DMD2: https://huggingface.co/tianweiy/DMD2
- Modelo base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Modelo base SD3 Medium: https://huggingface.co/stabilityai/stable-diffusion-3-medium-diffusers
- Modelo base Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B-Diffusers
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
