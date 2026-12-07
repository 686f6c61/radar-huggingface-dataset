# pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate es un ajuste fino (finetune) del modelo Qwen4-35B-A3B del equipo Qwen, publicado por el usuario pbomaster en Hugging Face. El objetivo declarado del autor es aplicar la metodología del proyecto Heretic (ablación de direcciones de rechazo) para reducir la tendencia del modelo a rechazar peticiones, es decir, un modelo "abliterated" o "uncensored" orientado a investigación. El nombre incluye el sufijo "KO-Gate", que sugiere un ajuste específico para el idioma coreano, coherente con la etiqueta de idioma `ko` de la model card.

El modelo conserva la arquitectura del Qwen4-35B-A3B original: un transformer de mezcla de expertos (MoE) con 35 000 millones de parámetros nominales y aproximadamente 3 000 millones de parámetros activos por token (según la nomenclatura A3B). Sin embargo, el recuento real de parámetros en los ficheros safetensors es de 56 823 261 843 (~56,8 mil millones), lo que indica que el repositorio incluye pesos adicionales más allá de los parámetros activos del backbone, presumiblemente la torre de visión y otras componentes. El tamaño del repositorio es de 113,7 GB.

Es relevante ahora porque combina tres tendencias del ecosistema open source: los modelos MoE eficientes en cómputo, las técnicas de "abliteración" para eliminar el comportamiento de rechazo y la multimodalidad integrada. No obstante, se trata de un modelo de nicho, con solo 444 descargas y 5 likes en el momento de la consulta, y con una model card muy escueta que no documenta datos de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), tipo `qwen4_moe`, con torre de visión integrada |
| Parametros totales | 56 823 261 843 (~56,8 mil millones, según safetensors) |
| Parametros activos | ~3 000 millones (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (repositorio separado); Basalt Q8_0, NVFP4-Q8, NVFP4-Q8-PLE_IQ4_NL (repositorio separado) |
| Idiomas soportados | Coreano (`ko`) declarado; capacidades multilingües del modelo base no documentadas en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal); GGUF y `.basalt` en repositorios derivados |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B: un transformer de mezcla de expertos con enrutamiento por token, diseñado para ofrecer un coste de inferencia cercano al de un modelo de ~3 000 millones de parámetros activos manteniendo la capacidad de un modelo mucho mayor. El repositorio incluye además la torre de visión del modelo original (prefijo `model.visual.*`) y la configuración del procesador, por lo que soporta entradas de imagen y vídeo sin ficheros adicionales. No se incluyen los pesos del drafter de decodificación especulativa DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2) por falta de licencia explícita en dicho repositorio.

El ajuste realizado por pbomaster aplica la metodología del proyecto Heretic (p-e-w/heretic), que consiste en identificar y ablacionar direcciones en el espacio de activaciones asociadas al comportamiento de rechazo, reduciendo así la tasa de respuestas evasivas sin reentrenamiento supervisado completo. La model card no especifica el número de tokens de ajuste, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación posteriores. Tampoco se documenta el procedimiento concreto de "KO-Gate" ni qué modificación adicional introduce respecto a una abliteración estándar.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento multimodal de imagen y vídeo mediante la torre de visión integrada (`model.visual.*`).
- Reducción del comportamiento de rechazo: el modelo está diseñado para responder a peticiones que el modelo base rechazaría, según la metodología Heretic.
- Soporte de coreano como idioma declarado principal.
- Compatibilidad con decodificación especulativa DFlash 2 si se integra manualmente el drafter desde su repositorio original (no incluido).
- Soporte de tool calling y function calling: no documentado en la información disponible; probablemente heredado del modelo base, pero sin confirmación.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.
- Modo de razonamiento explícito (etiquetas think): no documentado en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente el efecto de la abliteración sobre la tasa de rechazo y la calidad de las respuestas, comparándolo con el Qwen4-35B-A3B original en el mismo conjunto de prompts.
- Evaluación de robustez de filtros: sirve como modelo adversario para probar clasificadores de contenido y sistemas de moderación, ya que genera respuestas que los modelos alineados estándar evitarían.
- Procesamiento multimodal en coreano: la torre de visión integrada permite construir pipelines de descripción de imágenes, OCR asistido o análisis de vídeo con instrucciones en coreano, aprovechando el ajuste específico de idioma.
- Generación de texto en coreano con contexto largo: adecuado para resumen de documentos, redacción asistida y extracción de información en coreano, siempre que se valide la ventana de contexto real del modelo base.
- Despliegue en hardware de gama alta con cuantización: los repositorios GGUF y Basalt permiten servir el modelo en configuraciones con memoria limitada, útil para prototipos de investigación en entornos con una sola GPU.
- Experimentación con decodificación especulativa: combinado con el drafter DFlash 2, permite medir el impacto de la aceleración especulativa sobre un modelo MoE multimodal, un caso de interés para investigadores de sistemas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 114 GB solo para pesos, más memoria para caché KV y activaciones; requiere múltiples GPU de 80 GB (por ejemplo, 2× A100/H100 80 GB como mínimo).
- Cuantización Q8: en torno a 57-60 GB de pesos, viable en una H100 80 GB o en 2× RTX 4090 24 GB con reparto de capas.
- Cuantización de 4 bits (IQ4_NL, NVFP4): en torno a 28-30 GB, viable en una RTX 4090 24 GB solo con offload parcial a CPU, o en una A6000 48 GB / L40S 48 GB.
- GPU recomendadas: H100 80 GB, A100 80 GB, L40S 48 GB para producción; RTX 4090 24 GB solo con cuantización agresiva y offload.
- Opciones de despliegue: vLLM y SGLang para el formato safetensors (siempre que soporten la arquitectura `qwen4_moe`); llama.cpp y Ollama para los GGUF del repositorio derivado; Basalt para los ficheros `.basalt`.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3 000 millones de parámetros activos, el throughput por token debería aproximarse al de un modelo denso de ese tamaño, pero la memoria requerida corresponde al total de parámetros.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate | ~56,8 B totales / ~3 B activos | no disponible | Apache 2.0 | Hugging Face (444 descargas) | Finetune abliterado en coreano con visión |
| Qwen/Qwen4-35B-A3B (base) | ~35 B nominales / ~3 B activos | no disponible | Apache 2.0 | Hugging Face (oficial) | Modelo original alineado, sin abliteración |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Hugging Face | Drafter de decodificación especulativa para el base |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real de estas variantes entre sí.

## Limitaciones y advertencias

- La model card declara el modelo como de uso exclusivamente para investigación; el autor no ofrece garantías sobre el contenido generado.
- La abliteración elimina barreras de rechazo, lo que incrementa el riesgo de generar contenido dañino, sesgado o ilegal; no es adecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de alucinación: no hay datos de evaluación que cuantifiquen la fidelidad factual tras el ajuste.
- La longitud de contexto no está documentada en esta ficha; no debe asumirse la del modelo base sin verificación.
- El ajuste está orientado al coreano; el rendimiento en castellano u otros idiomas no está evaluado y puede degradarse respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterado en producción puede contravenir normativas de contenido en determinadas jurisdicciones; la responsabilidad recae en el usuario según la model card.
- El repositorio no incluye el drafter DFlash 2 por ambigüedad de licencia, por lo que la aceleración especulativa requiere una integración manual y una revisión legal independiente.
- La cifra de parámetros totales (56,8 B) difiere de la denominación comercial (35B); conviene verificar el desglose antes de dimensionar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GGUF: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF
- Repositorio Basalt: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Proyecto Heretic: https://github.com/p-e-w/heretic
- Runtime Basalt: https://github.com/jesdga95/basalt
