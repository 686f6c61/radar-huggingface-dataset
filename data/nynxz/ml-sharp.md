# nynxz/ml-sharp

## Resumen

SHARP (Sharp Monocular View Synthesis in Less Than a Second) es un modelo de investigación de Apple Machine Learning Research para síntesis de vistas monoculares: a partir de una única imagen de entrada genera una representación 3D (Gaussian splatting) que permite renderizar nuevas vistas de la escena. Este repositorio concreto, publicado por el usuario `nynxz`, no contiene el modelo original de Apple, sino una conversión de los pesos a formato `safetensors` en precisión fp16 para su uso con el nodo personalizado ComfyUI-AppleSharp.

El problema que resuelve es la reconstrucción de escenas 3D y la síntesis de vistas noveles a partir de una sola fotografía, una tarea relevante para pipelines de generación de contenido 3D, efectos visuales y flujos creativos en ComfyUI. La conversión elimina dependencias del formato pickle de PyTorch, reduce el peso del checkpoint de 2,81 GB (fp32) a 1,25 GB (fp16) y descarta 160 parámetros de entrenamiento no utilizados (~187 MB), como las cabezas de clasificación ImageNet del ViT y el UNet de alineación de profundidad.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión derivado, con licencia restrictiva (Apple AMLR, solo investigación no comercial), sin pipeline declarado en Hugging Face, sin idiomas documentados y sin benchmarks publicados en la información disponible. No es un modelo de lenguaje y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el modelo original SHARP combina estimación de geometría (ViT) y composición de Gaussian splatting para síntesis de vistas |
| Parametros totales | No disponible (el checkpoint fp16 ocupa 1,25 GB; el original fp32, 2,81 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión y síntesis de vistas, no de texto) |
| Tipos de cuantizacion | fp16 (pesos publicados); el nodo ComfyUI-AppleSharp ejecuta inicialización de geometría, composición gaussiana y desproyección de covarianza en fp32 |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apple Machine Learning Research Model License Agreement (apple-amlr); uso restringido a fines de investigación no comerciales |
| Formato de pesos | safetensors (`geometry_estimation/sharp_fp16.safetensors`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de su propósito: síntesis de vistas monoculares mediante 3D Gaussian splatting. El pipeline, según la model card del repositorio derivado, incluye una fase de estimación de geometría, una fase de composición gaussiana y una fase de desproyección de covarianza, que el nodo ComfyUI-AppleSharp ejecuta en fp32 aunque los pesos estén en fp16. El checkpoint original de Apple se distribuye como `sharp_2572gikvuh.pt` en fp32 (2,81 GB), lo que sugiere un modelo de tamaño medio, pero no se especifica el número de parámetros.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de visión de este tipo). La conversión documentada incluye la eliminación de 160 parámetros exclusivos de entrenamiento: las cabezas de clasificación ImageNet del ViT (`*.head.{weight,bias}`) y el UNet de alineación de profundidad (`depth_alignment.*`), lo que confirma que el modelo original se entrenó con objetivos auxiliares que no son necesarios en inferencia.

## Capacidades

- Síntesis de vistas noveles a partir de una única imagen monocular (monocular view synthesis).
- Generación de representaciones 3D mediante 3D Gaussian splatting.
- Estimación de geometría y profundidad implícita para la reconstrucción de la escena.
- Integración en ComfyUI mediante el nodo personalizado ComfyUI-AppleSharp.
- Inferencia rápida según el título del trabajo original ("in Less Than a Second"), aunque no se aportan mediciones concretas en la información disponible.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión adicionales (detección, segmentación, OCR) ni modos especiales como thinking.

## Casos de uso

- Reconstrucción 3D para previsualización en ComfyUI: cargar una imagen en el nodo ComfyUI-AppleSharp y generar una representación gaussiana para renderizar vistas alternativas de la escena dentro del mismo grafo.
- Generación de contenido 3D para videojuegos y prototipado: producir una escena 3D aproximada a partir de una fotografía de referencia para iterar sobre ángulos de cámara antes de un modelado manual.
- Efectos visuales y previsualización cinematográfica: crear vistas sintéticas de un plano a partir de un fotograma para explorar movimientos de cámara en preproducción.
- Investigación en visión por computador: servir como línea base reproducible para experimentos de síntesis de vistas monoculares y Gaussian splatting, dado su carácter de investigación.
- Comercio electrónico y fotografía de producto: generar vistas adicionales de un objeto a partir de una sola foto para fichas de producto, siempre que el uso encaje en la licencia de investigación no comercial.
- Educación y demostraciones técnicas: ilustrar conceptos de reconstrucción 3D y splatting en entornos docentes o talleres, aprovechando el formato safetensors y la integración con ComfyUI.
- Automatización de pipelines creativos en ComfyUI: encadenar el modelo con otros nodos de imagen para flujos de trabajo de conversión de foto a escena 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint fp16 ocupa 1,25 GB, pero el nodo ejecuta varias fases en fp32, por lo que el consumo real de memoria será superior al tamaño de los pesos; no se aportan cifras.
- GPU recomendadas: no disponibles. Por el tamaño del checkpoint, es plausible que quepa en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos (1,25 GB) sugiere que podría ejecutarse en GPUs con 8 GB o más de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-AppleSharp. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el trabajo original sugiere inferencia en menos de un segundo, pero no se aportan mediciones en esta información.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos de síntesis de vistas monoculares (como LRM, Zero-1-to-3 o variantes de Gaussian splatting) que permitan una comparación rigurosa. La comparación más directa sería con el checkpoint original de Apple (`sharp_2572gikvuh.pt`, fp32, 2,81 GB), del que este repositorio es una conversión: mismo modelo, distinto formato (safetensors fp16, 1,25 GB) y con parámetros de entrenamiento eliminados.

## Limitaciones y advertencias

- Licencia restrictiva: la Apple Machine Learning Research Model License Agreement limita el uso a fines de investigación no comerciales; cualquier uso en producción comercial requiere revisión legal y probablemente autorización de Apple.
- Artefacto derivado no oficial: el repositorio es una conversión de terceros (`nynxz`), no una publicación de Apple; no hay garantía de equivalencia numérica exacta con el modelo original.
- Sin pipeline declarado en Hugging Face y sin idiomas documentados: la integración está pensada exclusivamente para ComfyUI-AppleSharp.
- Sin benchmarks publicados: no hay evidencia en esta información sobre calidad de síntesis, artefactos o fidelidad geométrica.
- Riesgo de artefactos en la síntesis de vistas: los modelos de Gaussian splatting monoculares suelen producir inconsistencias en regiones ocluidas o con poca textura; no se documenta el comportamiento concreto de SHARP.
- Dependencia de un nodo personalizado: el uso requiere ComfyUI-AppleSharp, cuyo mantenimiento y compatibilidad con versiones de ComfyUI no están garantizados.
- Eliminación de parámetros de entrenamiento: aunque la model card indica que no se usan en inferencia, cualquier discrepancia con el checkpoint original debe verificarse empíricamente.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al ser un modelo entrenado con datos de imágenes, puede heredar sesgos de representación del dataset original (no especificado).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nynxz/ml-sharp
- Repositorio oficial de Apple SHARP: https://github.com/apple-aiml-research/ml-sharp
- Licencia del modelo (Apple AMLR): https://github.com/apple-aiml-research/ml-sharp/blob/main/LICENSE_MODEL
- Nodo ComfyUI-AppleSharp: no se proporciona URL directa en la información disponible (se menciona `ComfyUI-AppleSharp/scripts/convert.py` en la model card).
