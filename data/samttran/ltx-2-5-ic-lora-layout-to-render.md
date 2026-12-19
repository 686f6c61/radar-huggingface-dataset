# samttran/ltx-2.5-ic-lora-layout-to-render

## Resumen

`samttran/ltx-2.5-ic-lora-layout-to-render` es un adaptador LoRA de tipo IC-LoRA (in-context LoRA) para el modelo de generacion de video Lightricks LTX-2.5, en su variante de 22.000 millones de parametros. Lo publica el usuario samttran y consiste en una copia sin modificar del archivo `ltx-2.5-22b-ic-lora-layout-to-render-1.0.safetensors` procedente del repositorio oficial `Lightricks/LTX-2.5-22b-IC-LoRA-Layout-To-Render` (commit 892901ee494ccc0b19b0928c68c12c230fa3a06b, sha256 77567d81d71b4df558d622dffc0ec218ba1e22c69b2932f6fa12f34772697eae).

El adaptador resuelve una tarea concreta de video-to-video: convertir una animacion de viewport 3D (un render gris de arcilla o un playblast de bloques) en un plano terminado que conserva la camara, el movimiento y la colocacion de la escena original, con la apariencia de un primer fotograma que fija la direccion de arte. Es relevante porque permite a estudios y artistas tecnicos reutilizar previsualizaciones de layout ya existentes y obtener renders con acabado sin repetir el trabajo de animacion.

El repositorio esta empaquetado para la libreria MLX (Apple Silicon), con un tamano de 1,3 GB, y se distribuye bajo la LTX-2.x Community License Agreement. La ficha tecnica del modelo base LTX-2.5 no esta incluida en la informacion disponible, por lo que varios parametros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (IC-LoRA) sobre el modelo base Lightricks/LTX-2.5; arquitectura del base no disponible |
| Parametros totales | Adaptador LoRA: no disponible; modelo base referido como 22B en el nombre del archivo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ecosistema MLX permite cuantizacion, pero no se detalla en la model card) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement (license: other) |
| Formato de pesos | safetensors (`ltx-2.5-22b-ic-lora-layout-to-render-1.0.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo IC-LoRA pensado para inyectar condicionamiento de layout en el modelo de difusion de video LTX-2.5 en su variante de 22B. La model card no describe la arquitectura interna del modelo base (tipo de backbone, mecanismo de atencion, compresion temporal o espacial) ni detalla el proceso de entrenamiento del adaptador: no se indica numero de tokens, composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de alineamiento.

La innovacion tecnica destacable es el propio enfoque IC-LoRA: el adaptador condiciona la generacion al layout de una animacion 3D (render de arcilla o playblast), de modo que el video resultante respeta camara, movimiento y colocacion mientras adopta el aspecto de un plano acabado. El archivo se distribuye en formato MLX para ejecucion en Apple Silicon y esta fijado por commit y hash sha256, lo que facilita la reproducibilidad y la verificacion de integridad.

## Capacidades

- Generacion de video a partir de video (video-to-video) con condicionamiento de layout.
- Conversion de animaciones de viewport 3D (render gris de arcilla o playblast de bloques) en planos con acabado visual.
- Preservacion de camara, movimiento y colocacion de la escena de entrada.
- Establecimiento de direccion de arte a partir del primer fotograma.
- Ejecucion en Apple Silicon mediante la libreria MLX.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; la unica modalidad documentada es video.

## Casos de uso

- Previsualizacion a render final en produccion de animacion: el adaptador toma el playblast de layout que ya genera el departamento de animacion y produce un plano con acabado, evitando rehacer la animacion para obtener una version presentable al cliente.
- Revisiones de direccion de arte con clientes: a partir de un render de arcilla se obtiene un primer fotograma que fija la estetica del plano, util para validar paleta, iluminacion y materiales antes de pasar a produccion completa.
- Prototipado rapido de secuencias en publicidad: permite convertir animaciones de viewport en piezas visualmente coherentes para pitching sin un pipeline de render completo.
- Generacion de videos de demostracion para videojuegos: los playblasts de cinemáticas en motor pueden transformarse en planos con acabado para trailers o material promocional.
- Automatizacion en herramientas de escritorio: la model card indica que esta copia es la que descarga Idea Maker AI Desktop para su herramienta LTX-2.5 con el comando `make --layout`, junto a `samttran/ltx-2.5-mlx-q8-distilled`, lo que permite integrar el flujo en un pipeline local en macOS.
- Educacion y formacion en animacion 3D: comparar el layout original con el render generado ayuda a explicar composicion, movimiento de camara y direccion de arte de forma visual.
- Iteracion de layout en preproduccion: al conservar camara y colocacion, el equipo puede probar variantes de aspecto sobre el mismo movimiento sin volver a animar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible en la model card. El adaptador ocupa 1,3 GB en disco, pero requiere cargar el modelo base LTX-2.5 (referido como 22B) para la inferencia, cuyo consumo no se especifica.
- GPU recomendadas: no disponible. El repositorio esta etiquetado como `mlx`, orientado a Apple Silicon (chips de la serie M con memoria unificada); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: no disponible; depende del modelo base y de la cuantizacion empleada, datos no incluidos en la informacion proporcionada.
- Opciones de despliegue: libreria MLX (formato nativo del repositorio); Idea Maker AI Desktop como cliente que descarga esta copia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada. La unica referencia comparable documentada es el repositorio upstream del que procede este archivo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samttran/ltx-2.5-ic-lora-layout-to-render | LoRA sobre base 22B (adaptador: no disponible) | No disponible | No disponible | LTX-2 Community License | Hugging Face (MLX) |
| Lightricks/LTX-2.5-22b-IC-LoRA-Layout-To-Render | LoRA sobre base 22B (adaptador: no disponible) | No disponible | No disponible | LTX-2 Community License | Hugging Face (upstream) |
| samttran/ltx-2.5-mlx-q8-distilled | No disponible | No disponible | No disponible | No disponible | Hugging Face (MLX, citado como complemento) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al tratarse de generacion de video, existe riesgo de artefactos visuales o de desviaciones respecto al layout de entrada, aunque la model card no cuantifica este extremo.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: se rige por la LTX-2.x Community License Agreement, con restricciones de uso aceptable y la obligacion de que las entidades con ingresos anuales de 10 millones de USD o mas obtengan una licencia comercial de Lightricks.
- El adaptador no es autonomo: necesita el modelo base Lightricks/LTX-2.5 para funcionar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 18 de diciembre de 2026; es una copia de terceros, por lo que conviene verificar el hash sha256 frente al upstream antes de usarlo en produccion.
- Empaquetado exclusivamente para MLX; no se ofrecen pesos en otros formatos en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samttran/ltx-2.5-ic-lora-layout-to-render
- Repositorio upstream del adaptador: https://huggingface.co/Lightricks/LTX-2.5-22b-IC-LoRA-Layout-To-Render
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Repositorio complementario citado: https://huggingface.co/samttran/ltx-2.5-mlx-q8-distilled
- Licencia LTX-2.x Community License Agreement: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
