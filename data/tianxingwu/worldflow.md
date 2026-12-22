# TianxingWu/WorldFlow

## Resumen

WorldFlow es un sistema de generación de vídeo texto-a-vídeo (text-to-video) desarrollado por Tianxing Wu, Yuanzheng Ci, Kaixin Ding, Xin Tao, Pengfei Wan y Ziwei Liu, con código publicado bajo el repositorio KlingAIResearch. Su propuesta central, resumida en el título "States Before Pixels", es desacoplar la generación de vídeo en dos etapas: primero un generador de estados que predice la estructura de escena y el movimiento en el espacio de representación nativo de V-JEPA 2.1, y después un renderizador visual que, a partir del mismo texto y de los estados generados, añade color, textura e iluminación.

El modelo produce clips de cinco segundos a 768 × 448 píxeles y 24 fps a partir de una descripción detallada en inglés. Técnicamente se apoya en un transformer de difusión con flow matching (los tags incluyen "riemannian-flow-matching") adaptado del transformer de vídeo preentrenado de LTX-2.3 dev de Lightricks, sobre el que se sustituyen las proyecciones de entrada y salida y se ajusta el transformer completo para emitir tokens de V-JEPA 2.1. Los dos checkpoints principales en BF16 suman 32,75 GB, y el repositorio completo ocupa 65,1 GB.

Su relevancia radica en dos aspectos: por un lado, plantea una alternativa a la generación de vídeo directamente en espacio de píxeles, generando primero una representación latente estructurada; por otro, esa representación intermedia se puede reutilizar para renderizar múltiples modalidades (profundidad, segmentación, flujo óptico, DensePose y pose humana) sin volver a generar el vídeo. Es un modelo de investigación con 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (diffusion transformer) con flow matching, adaptado de LTX-2.3 dev; generador de estados en espacio de representación V-JEPA 2.1 + renderizador RGB |
| Parametros totales | No disponible de forma explícita; los checkpoints BF16 de las dos etapas suman 32,75 GB (26,27 GB etapa 1 + 6,47 GB etapa 2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generación de vídeo, no de texto) |
| Tipos de cuantizacion | No disponible; los checkpoints publicados están en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | LTX-2 Community License Agreement (license: other), con Section 4, Attachment A y Acceptable Use Policy |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

WorldFlow se estructura en dos etapas acopladas. La etapa 1, el generador de estados (stage1.safetensors, 26,27 GB), predice la estructura de escena y el movimiento en el espacio de representación nativo de V-JEPA 2.1, es decir, genera tokens de representación en lugar de píxeles. La etapa 2, el renderizador RGB (rgb.safetensors, 6,47 GB), toma el mismo caption y los estados generados para producir el vídeo final con color, textura e iluminación. Según la model card, para la etapa 1 se reemplazaron las proyecciones de entrada y salida del transformer de vídeo de LTX-2.3 dev y se ajustó el transformer completo para generar tokens de V-JEPA 2.1; cada checkpoint de renderizador contiene únicamente la proyección de estado aprendida y los parámetros de self-attention ajustados.

El sistema depende de componentes congelados de LTX-2.3 dev (capas del renderizador, VAE y conector de texto) y de Gemma 3 12B (google/gemma-3-12b-it-qat-q4_0-unquantized) para codificar el caption. Para preparar datos de entrenamiento se requiere además el encoder V-JEPA 2.1 ViT-G. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible. La innovación técnica destacable es el enfoque de generación en espacio de representación ("States Before Pixels") y el uso de flow matching riemanniano, que permite reutilizar el estado generado para renderizar otras modalidades.

## Capacidades

- Generación de vídeo texto-a-vídeo: clips de 5 segundos a 768 × 448 píxeles y 24 fps a partir de un caption detallado en inglés.
- Generación en dos etapas: produce un estado intermedio (state.safetensors) reutilizable, además del vídeo RGB (rgb.mp4).
- Renderizado multimodal opcional desde el mismo estado: profundidad, segmentación, flujo óptico, DensePose y pose humana, cada uno con su propio checkpoint de 6,47 GB.
- Condicionamiento por texto mediante Gemma 3 12B como encoder de caption.
- Modo batch para procesar múltiples prompts desde un fichero (ejemplos/prompts.txt).
- Control de reproducibilidad mediante semilla (--seed).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Previsualización de vídeo publicitario: generar clips de 5 segundos a 768 × 448 y 24 fps a partir de descripciones detalladas en inglés, útil para prototipar storyboards antes de una producción real, con control de semilla para reproducir tomas concretas.
- Generación de datos sintéticos multimodal: al renderizar desde el mismo estado profundidad, segmentación, flujo óptico, DensePose y pose humana, el sistema produce pares vídeo RGB + anotaciones geométricas alineadas temporalmente, aprovechables para entrenar modelos de percepción.
- Investigación en representación de vídeo: el estado intermedio en espacio V-JEPA 2.1 permite estudiar la separación entre estructura/movimiento y apariencia, y comparar la calidad de la representación frente a la generación directa en píxeles.
- Prototipado de pipelines de vídeo condicionado: la reutilización de state.safetensors para renderizar nuevas modalidades sin regenerar el vídeo reduce el coste computacional en experimentos iterativos.
- Evaluación de modelos de mundo: los clips generados y sus estados asociados sirven como entradas controladas para probar modelos de predicción de dinámica o de comprensión de escena.
- Fine-tuning de dominio: la model card indica que la mayoría de tareas de ajuste fino deben partir de la etapa 1, y la etapa 2 para adaptar la apariencia visual, lo que permite especializar el modelo en un estilo o dominio concreto.
- Docencia y demostraciones: el modo batch y la CLI worldflow-generate facilitan reproducir un conjunto fijo de prompts (ocho ejemplos incluidos) para comparativas cualitativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Los dos checkpoints BF16 principales suman 32,75 GB (26,27 GB + 6,47 GB), sin contar las dependencias preentrenadas (LTX-2.3 dev, Gemma 3 12B y, para entrenamiento, V-JEPA 2.1 ViT-G).
- Se requiere Linux, Python 3.11 o 3.12 y una GPU CUDA con soporte BF16.
- Cada renderizador multimodal adicional ocupa 6,47 GB; descargar solo los necesarios.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos en BF16 y las dependencias (Gemma 3 12B en versión QAT q4_0), es previsible que no quepa en GPUs de consumo de gama media, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible; la model card solo exige CUDA con BF16.
- Opciones de despliegue: el repositorio oficial (github.com/KlingAIResearch/WorldFlow) con el comando worldflow-generate y descarga vía hf download; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldFlow | Text-to-video en dos etapas (estado + render) | 32,75 GB en BF16 (dos checkpoints) | 5 s, 768 × 448, 24 fps | LTX-2 Community License | Hugging Face (TianxingWu/WorldFlow) |
| LTX-2.3 dev (Lightricks) | Text-to-video, transformer de vídeo | No disponible en la información | No disponible | Licencia propia de Lightricks | Hugging Face (Lightricks/LTX-2.3) |
| V-JEPA 2.1 (Meta) | Modelo de representación de vídeo (encoder) | ViT-G (tamano no detallado) | No aplica (encoder) | No disponible en la información | GitHub facebookresearch/vjepa2 |

WorldFlow no es un modelo independiente: reutiliza el transformer de vídeo de LTX-2.3 dev y el encoder V-JEPA 2.1, por lo que la comparación directa con esos componentes es la más pertinente. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Riesgo de alucinación: al ser un modelo generativo de vídeo, puede producir contenido visual plausible pero incorrecto respecto al prompt; la model card no cuantifica este riesgo.
- Idioma: solo inglés; los captions deben estar en inglés y se recomienda usar la plantilla de expansión de prompts con un LLM para convertir prompts cortos en descripciones detalladas.
- Duración y resolución fijas: 5 segundos a 768 × 448 y 24 fps; no se documentan modos de mayor duración o resolución.
- Licencia: todos los checkpoints son derivados y están gobernados por la LTX-2 Community License Agreement, incluidas la Section 4, el Attachment A y la Acceptable Use Policy. Es obligatorio identificar el material generado como AI-generated; al redistribuir los pesos hay que adjuntar esos documentos, mantener la atribución y los avisos de modificación, y notificar las restricciones a los receptores. Puede requerirse una licencia comercial adicional según el uso.
- Dependencias con acceso restringido: es necesario aceptar los términos de Gemma 3 12B y disponer de una cuenta de Hugging Face con acceso.
- Repositorio de 65,1 GB y pesos BF16 de 32,75 GB: el despliegue exige almacenamiento y GPU con BF16, lo que limita su uso en entornos de consumo.
- Modelo de investigación con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de validación en producción.
- No se documentan benchmarks, latencias ni requisitos de VRAM explícitos, lo que dificulta la evaluación previa al despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TianxingWu/WorldFlow
- Página del proyecto: https://tianxingwu.github.io/pages/WorldFlow/
- Código: https://github.com/KlingAIResearch/WorldFlow
- Vídeo de demostración: https://tianxingwu.github.io/pages/WorldFlow/#video
- Instrucciones de fine-tuning: https://github.com/KlingAIResearch/WorldFlow#fine-tuning
- Plantilla de expansión de prompts: https://github.com/KlingAIResearch/WorldFlow/blob/main/examples/prompt-expansion.md
- Prompts de ejemplo: https://github.com/KlingAIResearch/WorldFlow/blob/main/examples/prompts.txt
- Licencia: https://huggingface.co/TianxingWu/WorldFlow/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/TianxingWu/WorldFlow/blob/main/ACCEPTABLE_USE_POLICY.pdf
- LTX-2.3 dev: https://huggingface.co/Lightricks/LTX-2.3
- Gemma 3 12B (QAT q4_0): https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-unquantized
- V-JEPA 2 (encoder): https://github.com/facebookresearch/vjepa2#models
