# TianxingWu/WorldFlow

## Resumen

WorldFlow es un sistema de generación de vídeo texto-a-vídeo (T2V) desarrollado por Tianxing Wu, Yuanzheng Ci, Kaixin Ding, Xin Tao, Pengfei Wan y Ziwei Liu, con código alojado en el repositorio de KlingAIResearch. Su propuesta diferencial es una generación en dos etapas: primero predice la estructura de escena y el movimiento en el espacio de representación nativo de V-JEPA 2.1 (generador de estados) y después renderiza color, textura e iluminación a partir de esos estados y del mismo pie de foto (renderizador RGB). El modelo produce vídeos de 5 segundos a 768 × 448 píxeles y 24 fps a partir de una descripción detallada en inglés.

La arquitectura se basa en un transformer de difusión con flow matching riemanniano adaptado del transformer de vídeo preentrenado de LTX-2.3 dev de Lightricks. Los dos checkpoints principales en BF16 (Stage 1 y renderizador RGB) suman 32,75 GB sin contar las dependencias preentrenadas (LTX-2.3 y Gemma 3 12B). Es relevante ahora porque propone separar la predicción del "mundo" (estado latente de representación) de la síntesis de píxeles, lo que permite reutilizar el estado guardado para generar múltiples modalidades (profundidad, segmentación, flujo óptico, DensePose y pose humana) sin volver a muestrear el movimiento.

El repositorio ocupa 65,1 GB e incluye siete checkpoints en formato safetensors: dos de generación T2V y cinco renderizadores multimodales opcionales de 6,47 GB cada uno. La licencia es la LTX-2 Community License Agreement, con restricciones de uso comercial y obligación de identificar el contenido como generado por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con flow matching (flow matching riemanniano); generador de estados en espacio de representacion V-JEPA 2.1 + renderizador RGB |
| Parametros totales | No disponible (checkpoints: Stage 1 26,27 GB; RGB renderer 6,47 GB; renderizadores multimodales 6,47 GB cada uno, en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (salida: video de 5 s a 768 × 448 px y 24 fps) |
| Tipos de cuantizacion | BF16 (checkpoints publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | LTX-2 Community License Agreement (license: other), con Acceptable Use Policy |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

WorldFlow descompone la generación de vídeo en dos etapas. El Stage 1 (generador de estados) parte del transformer de vídeo preentrenado de LTX-2.3 dev al que se reemplazan las proyecciones de entrada y salida y se ajusta el transformer completo para predecir tokens de V-JEPA 2.1, es decir, la estructura de escena y el movimiento en el espacio de representación del codificador V-JEPA 2.1 (ViT-G). El Stage 2 (renderizador RGB) toma el mismo pie de foto, codificado con Gemma 3 12B, y los estados generados para sintetizar color, textura e iluminación. LTX-2.3 aporta las capas congeladas del renderizador, el VAE y el conector de texto; Gemma 3 12B actúa como codificador de la descripción textual.

Cada renderizador multimodal adicional (profundidad, segmentación, flujo óptico, DensePose y pose humana) contiene únicamente la proyección de estado aprendida y los parámetros de self-attention ajustados, y se aplica sobre el estado guardado por la etapa 1. El entrenamiento se describe como fine-tuning de los transformadores preentrenados con flow matching riemanniano; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Para preparar datos de entrenamiento se requiere el codificador V-JEPA 2.1 ViT-G.

## Capacidades

- Generación de vídeo texto-a-vídeo: clips de 5 segundos a 768 × 448 y 24 fps a partir de descripciones detalladas en inglés.
- Generación en espacio de representación: predice estructura y movimiento como tokens de V-JEPA 2.1 antes de renderizar píxeles.
- Renderizado multimodal condicionado por el estado guardado: profundidad, segmentación, flujo óptico, DensePose y pose humana, alineados con el vídeo RGB.
- Reutilización de estados: un mismo `state.safetensors` permite generar varias modalidades sin repetir el muestreo del movimiento.
- Generación por lotes (batch mode) de múltiples prompts con semilla fija.
- Ajuste fino: la documentación indica que la mayoría de tareas de fine-tuning deben partir de Stage 1, y Stage 2 para adaptar la apariencia visual.
- Soporte de expansión de prompts mediante plantilla externa con un LLM para convertir prompts cortos en descripciones detalladas.
- No se documentan tool calling, function calling, modo agente ni capacidades de audio o de razonamiento multi-paso.

## Casos de uso

- Prototipado creativo y previsualización de escenas: generar clips de 5 segundos a partir de descripciones detalladas para validar conceptos antes de una producción, aprovechando la salida fija de 768 × 448 y 24 fps.
- Generación de vídeo con anotaciones automáticas: usar el estado guardado para producir en una sola pasada el RGB y mapas de profundidad, segmentación, flujo óptico, DensePose y pose humana alineados, útil para construir datasets sintéticos etiquetados.
- Investigación en representación de mundo: evaluar cómo el modelo predice estructura y movimiento en el espacio de V-JEPA 2.1, comparándolo con generadores que operan directamente en píxeles.
- Datasets sintéticos para entrenamiento de modelos de visión: generar pares vídeo–anotación (pose, profundidad, segmentación) para tareas de percepción sin coste de anotación manual.
- Ajuste fino sobre dominios concretos: partir de Stage 1 para adaptar el generador de estados a un dominio y de Stage 2 para ajustar la apariencia visual, según las indicaciones del repositorio.
- Generación por lotes en pipelines de investigación: el modo batch con semilla fija permite reproducir conjuntos de clips para experimentos comparativos controlados.
- Visualización de flujo óptico y pose para análisis de movimiento: renderizadores dedicados permiten inspeccionar el movimiento generado en un formato interpretable más allá del RGB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los dos checkpoints T2V en BF16 suman 32,75 GB (26,27 GB de Stage 1 y 6,47 GB de RGB renderer), a lo que se añaden las dependencias preentrenadas (LTX-2.3 dev y Gemma 3 12B) y las activaciones de inferencia; la VRAM total no se documenta.
- Entorno requerido: Linux, Python 3.11 o 3.12 y GPU CUDA con soporte BF16.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño de los pesos en BF16 la inferencia no cabe en GPUs de consumo de menos de 40 GB de VRAM (p. ej. RTX 4090 de 24 GB) sin recortes adicionales no documentados.
- Opciones de despliegue: el repositorio proporciona el comando `worldflow-generate` (instalación con `pip install -e .`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Cada renderizador multimodal adicional añade 6,47 GB de descarga y se ejecuta sobre el estado ya guardado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldFlow | T2V en dos etapas, diffusion transformer + V-JEPA 2.1 | No disponible (32,75 GB en BF16 para T2V) | Vídeo de 5 s, 768 × 448, 24 fps | LTX-2 Community License | Hugging Face + GitHub |
| LTX-2.3 dev (Lightricks) | T2V, diffusion transformer | 22B (dev) | No disponible | LTX-2 Community License | Hugging Face |
| V-JEPA 2.1 (Meta) | Codificador de representación de vídeo | No disponible (se cita ViT-G) | No es generativo | No disponible | GitHub / Meta |

WorldFlow reutiliza el transformer preentrenado de LTX-2.3 dev y el codificador V-JEPA 2.1, por lo que no son alternativas independientes sino componentes de su cadena. No se dispone de datos de rendimiento publicado para comparar con otros generadores T2V.

## Limitaciones y advertencias

- La licencia LTX-2 Community License Agreement se aplica a los siete checkpoints, incluidos la sección 4, el apéndice A y la Acceptable Use Policy; es necesario confirmar si se requiere licencia comercial para el uso previsto y los checkpoints se publican para investigación.
- Obligación de identificar claramente el contenido generado como AI-generated; al redistribuir pesos hay que adjuntar la licencia y la política de uso, mantener atribución y avisos de modificación y notificar las restricciones a los destinatarios.
- Solo soporta inglés; los prompts deben ser detallados y el repositorio proporciona una plantilla de expansión de prompts para convertir prompts cortos.
- Salida restringida a 5 segundos, 768 × 448 y 24 fps; no se documenta soporte de resoluciones o duraciones variables.
- Riesgo de alucinación visual y artefactos propios de modelos de difusión; la model card advierte de que todos los vídeos mostrados son generados por IA.
- Requiere aceptar los términos de Gemma en Hugging Face y disponer de acceso autenticado para descargar `google/gemma-3-12b-it-qat-q4_0-unquantized` y los pesos de LTX-2.3.
- La preparación de datos de entrenamiento depende del codificador V-JEPA 2.1 ViT-G, lo que añade una dependencia externa para el fine-tuning.
- No se documentan sesgos conocidos ni métricas de evaluación; el repositorio cuenta con 0 descargas y 3 likes en el momento de la consulta, por lo que no hay evidencia pública de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TianxingWu/WorldFlow
- Paper (arXiv): https://arxiv.org/abs/2612.35523
- Página del proyecto: https://tianxingwu.github.io/pages/WorldFlow/
- Vídeo de demostración: https://tianxingwu.github.io/pages/WorldFlow/#video
- Código: https://github.com/KlingAIResearch/WorldFlow
- Licencia: https://huggingface.co/TianxingWu/WorldFlow/blob/main/LICENSE
- Plantilla de expansión de prompts: https://github.com/KlingAIResearch/WorldFlow/blob/main/examples/prompt-expansion.md
- Prompts de ejemplo: https://github.com/KlingAIResearch/WorldFlow/blob/main/examples/prompts.txt
- LTX-2.3 dev (Lightricks): https://huggingface.co/Lightricks/LTX-2.3
- Gemma 3 12B IT QAT Q4_0 unquantized: https://huggingface.co/google/gemma-3-12b-it-qat-q4_0-unquantized
- V-JEPA 2 (codificador V-JEPA 2.1): https://github.com/facebookresearch/vjepa2#models
