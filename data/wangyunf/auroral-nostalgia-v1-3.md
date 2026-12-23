# wangyunf/AURORAL-Nostalgia-v1.3

## Resumen

AURORAL Nostalgia v1.3 (极光旧梦 1.3) es un LoRA de estilo para generación de texto a imagen, desarrollado por el usuario wangyunf y diseñado para funcionar sobre el modelo base Krea 2. Su objetivo es aportar una estética cinematográfica con grano de película y una iluminación concreta, corrigiendo en esta versión defectos de generación de vestuario y de iluminación facial desigual (el denominado efecto de cara dividida) que el propio autor atribuye al modelo base y no al LoRA.

El artefacto se distribuye en cuatro rangos de LoRA (r128, r64, r32 y r16), con ficheros safetensors de entre 109 MB y 872 MB, y se carga mediante la librería diffusers o en flujos de ComfyUI con el nodo `LoraLoaderModelOnly`. La versión 1.3 es de descarga gratuita desde el 23 de diciembre de 2026, tras versiones anteriores con distintos regímenes de acceso.

Es relevante ahora porque el ecosistema de LoRAs de estilo para modelos de difusión de última generación permite ajustar estética sin reentrenar el modelo completo, y este caso ilustra bien las prácticas habituales: múltiples rangos para balancear fidelidad y tamaño, uso de un codificador de texto multimodal (`qwen3vl_4b`) y un VAE específico (`qwen_image_vae`), y una licencia propia que permite uso comercial pero prohíbe la redistribución de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión Krea 2 |
| Parametros totales | No disponible (depende del rango: ficheros de 109 MB a 872 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a imagen) |
| Tipos de cuantizacion | No disponible (los ficheros se ofrecen en rangos r16, r32, r64 y r128) |
| Idiomas soportados | No disponible (el prompt se procesa con el codificador de texto del modelo base, `qwen3vl_4b`) |
| Licencia | auroral-nostalgia (licencia propia; permite uso comercial, prohíbe reventa y redistribución de los ficheros) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Krea 2 para modificar su comportamiento estilístico sin alterar los pesos originales. El repositorio ofrece cuatro variantes según el rango: r128 (872 MB), r64 (436 MB), r32 (218 MB) y r16 (109 MB), cada una con su hash SHA-256 publicado. El autor indica explícitamente que debe cargarse un único fichero y no apilar varios.

El flujo de uso documentado emplea el modelo base Krea 2 Turbo (`krea2_turbo_nvfp4` o cualquier variante de Krea 2), el codificador de texto `qwen3vl_4b` con `type=krea2` y el VAE `qwen_image_vae`. La inferencia recomendada usa el sampler euler con programador simple, 10 pasos, CFG 1.0 y lado corto de 1024 píxeles, con el prompt negativo vacío. El autor recomienda prompts largos de seis secciones (sujeto, cámara, luz, fondo, paleta y estilo) y señala que no es necesario usar palabras de activación. No se han publicado datos sobre el conjunto de entrenamiento, el número de imágenes utilizadas ni si hubo etapas de ajuste adicionales.

## Capacidades

- Generación de imágenes a partir de texto con estética cinematográfica y grano de película.
- Aplicación de un estilo consistente sobre el modelo base Krea 2, sin necesidad de palabras de activación.
- Control de la intensidad del estilo mediante `strength_model` (valor recomendado 1.0, con margen de ajuste entre 1.0 y 1.5).
- Mitigación de artefactos de vestuario y de iluminación facial desigual introducidos por el modelo base.
- Compatibilidad con prompts estructurados en seis secciones para mayor control compositivo.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o vídeo, al ser un adaptador de texto a imagen.
- Capacidad multilingüe no documentada; depende del codificador de texto del modelo base.

## Casos de uso

- Producción de imágenes de estilo cinematográfico para proyectos audiovisuales: el LoRA aplica una estética de grano de película y luz concreta sobre Krea 2, adecuada para storyboards, carteles conceptuales o fondos de escena con una dirección visual coherente.
- Generación de retratos con iluminación controlada: la corrección del efecto de cara dividida en la versión 1.3 permite obtener rostros con luz más uniforme, útil en encargos de retrato o avatares.
- Diseño de vestuario y moda conceptual: la corrección de artefactos en la ropa hace que el LoRA sea más fiable para generar figurines y propuestas de vestuario donde la estructura de la prenda importa.
- Prototipado rápido de conceptos visuales en equipos de dirección de arte: con 10 pasos de muestreo y CFG 1.0, el flujo es rápido y permite iterar sobre variantes de estilo antes de pasar a producción.
- Integración en flujos de ComfyUI para pipelines de generación por lotes: el nodo `LoraLoaderModelOnly` con `strength_model` ajustable permite automatizar series de imágenes con un estilo homogéneo.
- Comisiones y trabajos por encargo: la licencia permite entregas comerciales y trabajos derivados, lo que habilita su uso en encargos de ilustración o diseño siempre que no se redistribuyan los ficheros del modelo.
- Ajuste de estética en proyectos de investigación sobre modelos de difusión: las cuatro variantes de rango (r16 a r128) permiten estudiar el compromiso entre tamaño del adaptador y fidelidad estilística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye métricas cuantitativas (FID, CLIP score, comparativas automáticas) ni comparaciones numéricas con otros LoRAs.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Krea 2 y del VAE, no del LoRA, cuyo tamaño adicional es de 109 MB a 872 MB.
- GPU recomendadas: no disponibles en la documentación; el flujo de referencia usa Krea 2 Turbo en formato nvfp4, lo que sugiere orientación a GPUs NVIDIA con soporte de precisión reducida.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: librería diffusers (etiqueta `library_name: diffusers`) y flujos de ComfyUI mediante el nodo `LoraLoaderModelOnly`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles; el autor recomienda 10 pasos de muestreo con sampler euler y CFG 1.0, lo que reduce el coste frente a configuraciones de más pasos.

## Comparativa con modelos similares

No se dispone de información sobre LoRAs comparables de estilo cinematográfico para Krea 2 en la documentación proporcionada. Como referencia estructural, el propio autor publica versiones anteriores del mismo adaptador:

| Modelo | Rango / tamaño | Estado | Licencia |
|---|---|---|---|
| AURORAL Nostalgia v1.3 | r16 a r128 (109 MB a 872 MB) | Gratuito desde 2026-12-23 | auroral-nostalgia |
| AURORAL Nostalgia v1.2 | No disponible | 1000 Buzz | auroral-nostalgia |
| AURORAL Nostalgia v1.1 | No disponible | Gratuito | auroral-nostalgia |
| AURORAL Nostalgia v1.0 | No disponible | Gratuito | auroral-nostalgia |

No se han encontrado en la información disponible otros LoRAs de estilo para Krea 2 con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los problemas de iluminación facial desigual (cara dividida) proceden del modelo base Krea 2; la versión 1.3 los mitiga, pero el autor no afirma eliminarlos por completo.
- Debe cargarse un único fichero de LoRA; apilar varias variantes (r16, r32, r64, r128) no está soportado.
- La licencia permite uso comercial, trabajos derivados, fusiones y encargos, pero prohíbe expresamente la reventa y la redistribución de los ficheros del modelo.
- No hay información sobre sesgos del adaptador ni sobre el dataset de entrenamiento, por lo que no puede evaluarse su comportamiento en dominios alejados del estilo cinematográfico.
- El resultado depende fuertemente del modelo base y del codificador de texto (`qwen3vl_4b`); cambiar de base o de VAE puede degradar el estilo.
- No se documentan capacidades multilingües propias; el soporte de idiomas recae en el codificador de texto del modelo base.
- El repositorio tiene 871 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.
- No se han publicado benchmarks ni evaluaciones cuantitativas, por lo que las afirmaciones de mejora de calidad son cualitativas y provienen del autor.

## Enlaces

- Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia-v1.3
- Espejo de descarga: https://hf-mirror.com/wangyunf/AURORAL-Nostalgia-v1.3
- GitHub Releases v1.3: https://github.com/AURORAL793/AURORAL-Nostalgia-v1.3/releases/tag/v1.3
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Versiones anteriores (v1.0 a v1.2): https://huggingface.co/wangyunf/AURORAL-Nostalgia
- Tutorial en Bilibili: https://www.bilibili.com/video/BV15zk9zeEpU/
