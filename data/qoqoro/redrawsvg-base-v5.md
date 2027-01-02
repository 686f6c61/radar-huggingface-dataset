# qoqoro/RedrawSVG-Base-V5

## Resumen

RedrawSVG Base V5 es un modelo multimodal de vision a SVG desarrollado por el usuario qoqoro. Su proposito es convertir imagenes (en concreto diagramas) en codigo SVG editable, resolviendo el problema de redibujar graficos de forma vectorial y estructurada en lugar de limitarse a describirlos. Se distribuye como modelo base autonomo con pesos BF16 sin fusionar, pensado para remezclar y ajustar con adaptadores LoRA.

El modelo se apoya en una arquitectura de tipo mezcla de expertos (MoE) con inferencia acelerada mediante un runtime propio basado en Triton y CUDA Graphs, e incluye un pulidor de SVG y fuentes Inter WOFF2. Los metadatos del Hub indican 3.336.106.240 parametros totales de pesos y un tamano de repositorio de 6,7 GB.

Su relevancia actual radica en que ofrece un checkpoint base limpio para construir variantes especializadas de generacion de SVG a partir de imagenes, algo poco comun frente a modelos de descripcion o de vision-lenguaje generalistas. El autor recomienda, para uso directo sin remezcla, el checkpoint `qoqoro/RedrawSVG-Peel6JC-EMA-l075`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-to-SVG con mezcla de expertos (MoE); codigo de modelado personalizado (`custom_code`) |
| Parametros totales | 3.336.106.240 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en BF16; runtime Triton/CUDA-Graph) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (`model-00001-of-000001.safetensors`, BF16, 2.710 tensores) |

## Arquitectura y entrenamiento

RedrawSVG Base V5 es un modelo multimodal de tipo vision-to-SVG que combina un codificador de imagen con un decodificador autoregresivo basado en mezcla de expertos (MoE), tal y como se desprende de la mencion al empaquetado rapido de MoE en el runtime. Los pesos se distribuyen sin fusionar en un unico fichero safetensors BF16 con 2.710 tensores, sin deltas LoRA incorporados, lo que lo convierte en un punto de partida limpio para ajuste fino y remezcla de adaptadores.

El paquete incluye codigo de modelado personalizado, un runtime de inferencia rapido con Triton y captura de CUDA Graphs (`v5_runtime/`), un pulidor de SVG y las fuentes Inter en WOFF2. El autor indica que se puede cargar tanto mediante el script `infer.py` (con soporte integrado de mezcla de multi-adaptadores) como mediante `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo SVG vectorial a partir de imagenes de diagramas.
- Conversion de imagenes a texto estructurado (pipeline `image-to-text`).
- Remezcla de adaptadores LoRA con escalas por modulo (por ejemplo `core` y `proj`) antes del empaquetado MoE y la captura de CUDA Graphs.
- Inferencia por linea de comandos y por API Python, con carga directa de la imagen y escritura del `.svg` resultante.
- Ajuste fino sobre el checkpoint base gracias a los pesos BF16 sin fusionar.
- Soporte de parametros de muestreo configurables (temperatura, top-p, semilla, max_new_tokens).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Modos especiales (thinking, vision, audio): vision si; otros no disponibles.

## Casos de uso

- Digitalizacion de diagramas corporativos: convertir capturas o escaneos de diagramas de flujo en SVG editable, usando el prompt `<image> SVG:` con resolucion de 2048 px para preservar el detalle estructural.
- Reconstruccion de esquemas tecnicos: regenerar diagramas de arquitectura o circuitos como vectores que luego se pueden editar en Inkscape o Figma, evitando el pixelado de los bitmaps.
- Creacion de ilustraciones para documentacion tecnica: integrar el modelo en un pipeline que traduzca imagenes de referencia en SVG ligeros para manuales y guias.
- Ajuste fino por dominio: partir de los pesos BF16 limpios y entrenar LoRA especificos para estilos concretos (diagramas UML, mapas mentales, esquemas de red).
- Remezcla de adaptadores en produccion: combinar varios LoRA con escalas diferenciadas por modulo para obtener un modelo especializado sin reentrenar desde cero.
- Automatizacion de conversion masiva: usar la CLI `infer.py` en un proceso por lotes que transforme colecciones de imagenes en un corpus de SVG normalizados.
- Prototipado de herramientas de diseño asistido: usar el runtime Triton/CUDA-Graph para reducir latencia en aplicaciones interactivas de redibujado.
- Pulido posterior de salida: aprovechar el pulidor de SVG incluido para limpiar y normalizar el codigo generado antes de publicarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una comparativa visual cualitativa entre candidatos, en la que la columna 3 (`peel6jc-ema-l075`) muestra la mayor fidelidad estructural sin remezcla, sin metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 6,7 GB solo para pesos, mas memoria para activaciones, cache de KV y el runtime; con cuantizacion no disponible.
- GPU recomendadas: CUDA es necesaria para el runtime Triton/CUDA-Graph; no se especifican modelos concretos.
- GPU de consumo: no se confirma compatibilidad, pero el tamano de pesos (~6,7 GB) sugiere que puede caber en tarjetas de 16 GB o 24 GB (por ejemplo RTX 4090) si las activaciones y el contexto lo permiten.
- Opciones de despliegue: `infer.py` del propio repositorio, `transformers` con `trust_remote_code=True`, y `v5_runtime` con Triton/CUDA Graphs; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion recomendada por el autor: 2048 px (`crop_mode=False`), prompt `<image> SVG:`, `temperature=0.3`, `top_p=0.95`, `seed=17`, `max_new_tokens=6000`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedrawSVG Base V5 | 3.336.106.240 totales (activos no disponibles) | no disponible | sin benchmarks; comparativa visual cualitativa | other | Hugging Face, pesos BF16, repo de 6,7 GB |
| RedrawSVG-Peel6JC-EMA-l075 | no disponible | no disponible | recomendado por el autor como mejor checkpoint directo | other | Hugging Face (`qoqoro/RedrawSVG-Peel6JC-EMA-l075`) |
| Modelos generalistas de vision-lenguaje | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de generacion de SVG documentados en la informacion proporcionada; la unica alternativa identificada es el checkpoint recomendado por el propio autor.

## Limitaciones y advertencias

- Licencia `other`: no se especifican terminos de uso comercial; habria que consultar la licencia completa antes de usarlo en produccion.
- No hay resultados de benchmarks publicados, por lo que el rendimiento cuantitativo frente a alternativas es desconocido.
- No se informa de los idiomas soportados ni de un contexto maximo; el unico limite operativo mencionado es `max_new_tokens=6000`.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: inherente a los modelos autoregresivos de image-to-text; el SVG generado puede incluir elementos no presentes en la imagen.
- Al ser un checkpoint base sin fusionar, su rendimiento directo es inferior al del checkpoint recomendado (`RedrawSVG-Peel6JC-EMA-l075`); el uso previsto es remezcla y ajuste fino.
- Requiere ejecutar codigo personalizado (`trust_remote_code=True`) y dependencias Triton/CUDA, lo que limita entornos sin GPU NVIDIA.
- Los datos de parametros activos y cuantizacion no estan disponibles, lo que dificulta estimar requisitos de memoria en despliegues no BF16.
- El repositorio no tiene descargas ni likes en el momento consultado, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qoqoro/RedrawSVG-Base-V5
- Checkpoint recomendado: https://huggingface.co/qoqoro/RedrawSVG-Peel6JC-EMA-l075
- Comparativa visual referenciada en la model card: `assets/comparison.png` dentro del repositorio
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
