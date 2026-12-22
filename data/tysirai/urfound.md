# tysirai/UrFound

## Resumen

UrFound es un modelo de vision de tipo ViT-B/16 entrenado mediante modelado enmascarado guiado por conocimiento, diseñado para extraer representaciones (embeddings) de imagenes de retina. Lo desarrolla el grupo de Yu et al. y se publico en MICCAI 2024; el repositorio `tysirai/UrFound` es un empaquetado alojado por TysirAI que expone el checkpoint original de UrFound como un grafo de inferencia con una interfaz simple (entrada `images`, salida `features` de dimension 768).

El modelo resuelve el problema de obtener un encoder de proposito general para imagenes de fondo de ojo, de modo que las representaciones sirvan como base para tareas clinicas de retina (clasificacion, segmentacion, etc.) mediante ajuste fino o extraccion de caracteristicas congeladas. Su relevancia radica en que proporciona una alternativa abierta y ligera (ViT-Base) a encoders medicos de mayor tamano, con licencia MIT y pesos verificados por SHA-256.

El paquete `tysirai/UrFound` no copia los pesos: carga el checkpoint `urfound_mm.pth` del repositorio `yyyyk/UrFound` en un commit fijo. El propio autor advierte de que es para uso en investigacion y no para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer, patch 16) |
| Parametros totales | no disponible (arquitectura ViT-Base, del orden de ~86 M sin el encoder de texto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pth`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo y pesos) |
| Formato de pesos | checkpoint PyTorch `.pth` (formato RETFound), cargado desde `yyyyk/UrFound` |
| Dimension de salida (`features`) | 768 (media de patch tokens + `fc_norm`) |
| Entrada | imagen (`images`), tipo imagen; en la verificacion de fidelidad se usaron imagenes de 256 x 320 |
| Libreria | `tysirai` (grafo alojado) |

## Arquitectura y entrenamiento

UrFound es un Vision Transformer de tamano Base con parches de 16x16 (ViT-B/16). El checkpoint tiene el formato de RETFound e incluye un encoder de texto que el paquete descarta; las caracteristicas de salida se obtienen promediando los patch tokens y aplicando `fc_norm` (la misma `global_pool` del codigo de ajuste fino de UrFound), manteniendo los valores iniciales de `fc_norm`.

El preentrenamiento se realiza con modelado enmascarado guiado por conocimiento (*knowledge-guided masked modeling*), segun el articulo de Yu et al. (MICCAI 2024). Los datos de entrenamiento son los conjuntos publicos de preentrenamiento del articulo FLAIR. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni sobre fases de RLHF/DPO (no aplicables a un encoder de vision).

El repositorio alojado no modifica los pesos: los carga desde `yyyyk/UrFound` en el commit `44c2700f9225518259cc18d1e3246478f20af8d0` y verifica su SHA-256. La fidelidad se comprobo sobre 8 imagenes sinteticas de 256 x 320, con una diferencia maxima de 0.0e+00 frente al codigo original de ajuste fino y su transformacion de evaluacion.

## Capacidades

- Extraccion de embeddings de imagenes de retina (fondo de ojo) con salida de 768 dimensiones por imagen.
- Interfaz de grafo: entrada `images` (tipo imagen), salida `features` con forma `Tensor(B, F)`.
- Uso como backbone congelado o ajustable para tareas de clasificacion y segmentacion retiniana.
- Capacidades multilingues: no disponible (modelo de vision).
- Tool calling, agentes, razonamiento multi-paso y modo *thinking*: no disponibles (no es un modelo de lenguaje).
- Vision general fuera del dominio retiniano: no documentada; el entrenamiento se centra en imagenes de retina.

## Casos de uso

- Extraccion de caracteristicas para deteccion de retinopatia diabetica: se pasa cada imagen de fondo de ojo por el modelo y se usa el vector de 768 dimensiones como entrada a un clasificador lineal o a un MLP de pocas capas, lo que reduce el coste de entrenamiento frente a ajustar todo el backbone.
- Ajuste fino para clasificacion de enfermedades retinianas: el checkpoint mantiene el formato de RETFound, por lo que puede cargarse directamente en el codigo de ajuste fino de UrFound y entrenarse sobre datasets propios etiquetados.
- Recuperacion de imagenes por similitud: los embeddings permiten construir indices vectoriales para buscar casos clinicamente parecidos dentro de un archivo de imagenes de retina.
- Preentrenamiento de modelos de segmentacion: las caracteristicas del ViT-B/16 pueden alimentar cabezas de segmentacion (por ejemplo, de vasos o de lesiones) para tareas de analisis de fondo de ojo.
- Analisis de imagenes sinteticas o de baja resolucion: el modelo se verifico con imagenes de 256 x 320, lo que lo hace adecuado para pipelines de investigacion con resoluciones moderadas.
- Reproduccion de experimentos academicos: al cargar exactamente el commit original y verificar el SHA-256, sirve para replicar resultados de UrFound y FLAIR en entornos con la libreria `tysirai`.
- Integracion en pipelines de investigacion clinica: al ser un grafo con interfaz fija (`images` -> `features`), se puede encadenar con otros modelos alojados en la misma plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de fidelidad reportada es la coincidencia de las caracteristicas con el codigo original sobre 8 imagenes sinteticas de 256 x 320 (diferencia de 0.0e+00, con tolerancias `atol=0.001`, `rtol=0` en el conjunto `fidelity`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un ViT-Base (~86 M de parametros en precision fp32, del orden de 0,3-0,4 GB de pesos), cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequenos; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; el cuello de botella sera el preprocesado de imagenes, no el modelo.
- Opciones de despliegue: la libreria `tysirai` (`tysirai.load("hf://tysirai/UrFound@v1")`); alternativamente, el checkpoint original puede cargarse con PyTorch y el codigo de UrFound. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un encoder de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UrFound (este) | ViT-B/16, modelado enmascarado guiado por conocimiento | no disponible (~86 M, ViT-Base) | no aplica | no disponible | MIT | Hugging Face (`yyyyk/UrFound`, `tysirai/UrFound`) |
| RETFound | ViT-B/16 (formato compatible) | no disponible | no aplica | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion |
| FLAIR | no disponible en esta informacion | no disponible | no aplica | no disponible | no disponible en esta informacion | no disponible en esta informacion |

## Limitaciones y advertencias

- Uso exclusivamente en investigacion: el autor indica explicitamente "Research use only; not for diagnosis". No debe emplearse para diagnostico clinico.
- Dominio restringido a imagenes de retina; no hay evidencia de generalizacion a otras modalidades medicas o imagenes naturales.
- Riesgo de sesgo derivado de los datasets publicos de preentrenamiento de FLAIR, cuya composicion no se detalla en la informacion disponible.
- El paquete descarta el encoder de texto del checkpoint; cualquier funcionalidad que dependa de el no esta disponible en esta version.
- Los pesos no estan alojados en el repositorio `tysirai/UrFound`: se cargan desde `yyyyk/UrFound` en un commit concreto, por lo que la disponibilidad depende de ese repositorio externo.
- No se han publicado benchmarks de rendimiento clinico en la informacion disponible, lo que impide comparar su calidad frente a otros encoders de retina.
- Licencia MIT para codigo y pesos; los datos de entrenamiento tienen licencias diversas ("various"), lo que puede afectar a usos derivados.
- El repositorio tiene un tamano de 0.0 GB y muy pocas descargas (22) y likes (0), lo que sugiere un uso y validacion comunitarios minimos.

## Enlaces

- Hugging Face (paquete alojado): https://huggingface.co/tysirai/UrFound
- Repositorio de pesos originales: https://huggingface.co/yyyyk/UrFound
- Checkpoint original (commit fijo): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Codigo original: https://github.com/yukkai/UrFound
- Articulo: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
