# w2kun/AdaDS

## Resumen

AdaDS (Adaptive Diffusion Sampling) es un adaptador para estimación de profundidad métrica que parte de una imagen RGB y un *prompt* de profundidad de baja resolución y degradado arbitrariamente. Lo desarrollan Kun Wang, Yun Zhu, Pan Zhou y Na Zhao, y se presentó en NeurIPS 2026. El modelo no es un transformer generativo de texto, sino un componente de difusión especializado en visión por computador: un módulo de calibración y muestreo de ruido de 40,3 millones de parámetros que se acopla sobre el modelo base congelado Marigold-LCM.

El problema que resuelve es concreto: en muchos flujos de trabajo de reconstrucción 3D, robótica o realidad aumentada se dispone de mapas de profundidad de baja calidad (por ejemplo, de un sensor LiDAR disperso, de un depth sensor de móvil o de una estimación previa). AdaDS refina ese *prompt* degradado, estima su incertidumbre y selecciona de forma adaptativa el *timestep* de arranque del proceso de difusión, inyectando ruido aprendido para situar la muestra intermedia en una región de alta densidad de la distribución de profundidad aprendida por Marigold-LCM.

Es relevante ahora porque evita reentrenar un modelo de difusión de profundidad completo: solo se distribuye un adaptador de 0,2 GB que reutiliza el VAE y el UNet congelados de Marigold-LCM. La ficha se basa únicamente en la model card y los metadatos de Hugging Face, por lo que muchos datos técnicos figuran como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de calibración y muestreo de ruido sobre difusión (Marigold-LCM congelado) |
| Parámetros totales | 40,3 M (solo el adaptador; el UNet y VAE base no se incluyen) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (tarea de visión, independiente del idioma) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adads.safetensors`) |

## Arquitectura y entrenamiento

AdaDS se construye sobre Marigold-LCM, un modelo de difusión latente para estimación de profundidad monocular. El adaptador añade dos componentes: una red de calibración que refina el *prompt* de profundidad degradado y estima su incertidumbre, y un muestreador de ruido que, a partir de esa incertidumbre, elige un *timestep* de arranque adaptativo e inyecta ruido aprendido para que la muestra intermedia caiga en una zona de alta densidad de la distribución de profundidad del modelo base. El UNet y el VAE de Marigold-LCM permanecen congelados durante la inferencia.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO (no aplica en una tarea de regresión densa como esta). La innovación técnica destacable es precisamente el muestreo adaptativo: en lugar de partir siempre de un *timestep* fijo, el modelo ajusta el punto de arranque de la difusión según la calidad del *prompt* de entrada, lo que permite tolerar degradaciones arbitrarias (ruido, baja resolución, huecos) sin reentrenar el modelo base.

## Capacidades

- Estimación de profundidad métrica densa a alta resolución a partir de una imagen RGB.
- Refinamiento de *prompts* de profundidad de baja resolución y degradados arbitrariamente.
- Estimación de incertidumbre del *prompt* de profundidad para guiar el muestreo.
- Selección adaptativa del *timestep* de arranque en el proceso de difusión.
- Inyección de ruido aprendido para alinear la muestra con la distribución del modelo base.
- Integración como adaptador sobre Marigold-LCM sin reentrenar el UNet ni el VAE.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente visual de regresión de profundidad.

## Casos de uso

- Reconstrucción 3D a partir de sensores dispersos: dado un mapa de profundidad LiDAR de baja densidad junto a una imagen RGB, AdaDS refina el mapa y produce profundidad métrica densa apta para generar mallas o nubes de puntos.
- Robótica móvil con *depth sensors* de bajo coste: se usa para elevar la calidad de mapas de profundidad de cámaras estéreo o ToF antes de planificación de trayectorias, aprovechando que el adaptador tolera degradaciones arbitrarias.
- Realidad aumentada en móvil: se refina la profundidad estimada por el dispositivo para colocar objetos virtuales con oclusión correcta, sin necesidad de ejecutar un modelo de difusión completo desde cero.
- Post-proceso de pipelines de fotogrametría: se toma un mapa de profundidad aproximado de baja resolución y se mejora con la imagen RGB de alta resolución para obtener profundidad métrica precisa.
- Mejora de datasets de profundidad: se reprocesan capturas antiguas o degradadas para generar *ground truth* de mayor calidad en entrenamiento de otros modelos.
- Navegación asistida y análisis de escenas: se genera profundidad métrica a partir de una imagen y un *prompt* aproximado para tareas de evitación de obstáculos o medición de distancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador ocupa 0,2 GB, pero la inferencia requiere cargar además el UNet y el VAE de Marigold-LCM, cuyo consumo no se detalla en la model card.
- GPU recomendadas: no disponibles. Por el tamaño del adaptador y del modelo base de difusión, se espera que requiera una GPU con al menos varios GB de VRAM, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: el repositorio oficial proporciona `infer.py` sobre el código de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdaDS | 40,3 M (adaptador) + base Marigold-LCM | No disponible | Profundidad métrica con *prompt* degradado | No disponible | Hugging Face + GitHub |
| Marigold-LCM (base) | No disponible en esta ficha | No disponible | Profundidad monocular por difusión | No disponible | Hugging Face |
| Otros estimadores de profundidad monocular | No disponible | No disponible | Profundidad monocular | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La licencia no está indicada en los metadatos ni en la model card: no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos conocidos; al ser un modelo de profundidad, puede heredar sesgos del dataset de entrenamiento de Marigold-LCM (por ejemplo, dominancia de escenas urbanas o interiores).
- Riesgo de alucinación en regiones sin textura o con oclusiones, habitual en modelos de difusión de profundidad.
- El rendimiento depende de la calidad y del tipo de degradación del *prompt* de profundidad de entrada; no se especifican límites.
- No hay información sobre idiomas ni sobre contexto textual: la tarea es puramente visual.
- El adaptador requiere el modelo base Marigold-LCM para funcionar; no es autónomo.
- El repositorio tiene 0 descargas y 1 *like* en el momento de la consulta, por lo que la validación comunitaria es mínima.
- No se han publicado resultados de benchmarks en la información disponible, lo que impide verificar las afirmaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/w2kun/AdaDS
- Paper (arXiv): https://arxiv.org/abs/2602.09510
- Código: https://github.com/w2kun/AdaDS
- Modelo base: https://huggingface.co/prs-eth/marigold-depth-lcm-v1-0
