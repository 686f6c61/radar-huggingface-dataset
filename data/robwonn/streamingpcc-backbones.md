# RobWonn/StreamingPCC-Backbones

## Resumen

StreamingPCC-Backbones es un repositorio de checkpoints en PyTorch que agrupa 11 backbones de completado de nubes de puntos 3D (AdaPoinTr, PoinTr, PointAttN, SeedFormer, GeoFormer, SVDFormer, SymmCompletion, ODGNet, SnowflakeNet, CRA-PCN y PCN) ajustados sobre el dataset OrbitScan. Lo publica RobWonn como material oficial del trabajo CommitStream, aceptado en AAAI 2027 (arXiv:2612.32415), que introduce un operador de compromiso sin entrenamiento que retiene predicciones fiables a lo largo de fotogramas de un flujo de nubes de puntos parciales.

El problema que aborda es la inestabilidad de los modelos de point cloud completion cuando la entrada llega como secuencia: geometrias ya reconstruidas en un fotograma desaparecen en el siguiente. CommitStream no anade parametros al backbone; actua como post-procesado sobre las predicciones, y los checkpoints publicados sirven para reproducir los experimentos del benchmark con los 11 backbones evaluados.

El repositorio ocupa 1.2 GB en total y contiene 11 ficheros `.pth` (state dictionaries de PyTorch) de entre 12.8 MiB y 222.3 MiB cada uno. No es un modelo generativo de texto ni un LLM: es un conjunto de pesos de vision 3D para investigacion en completado de nubes de puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples backbones de point cloud completion (AdaPoinTr, PoinTr, PointAttN, SeedFormer, GeoFormer, SVDFormer, SymmCompletion, ODGNet, SnowflakeNet, CRA-PCN, PCN); CommitStream es un operador sin parametros adicionales |
| Parametros totales | No disponible (varia por backbone; el tamaños de checkpoint oscila entre 12.8 MiB y 222.3 MiB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; opera sobre secuencias de fotogramas de nubes de puntos (evaluacion con hasta 40 fotogramas en el ejemplo publicado) |
| Tipos de cuantizacion | No disponible (ficheros `.pth` en precision nativa de PyTorch) |
| Idiomas soportados | No aplica (modelo de vision 3D) |
| Licencia | No disponible |
| Formato de pesos | PyTorch state dictionary (`.pth`) |
| Dataset de entrenamiento | RobWonn/StreamingPCC-OrbitScan |
| Numero de checkpoints | 11 (1.09 GiB en total) |
| Tamaño del repositorio | 1.2 GB |

Detalle por checkpoint (epoch y tamaños publicados por el autor):

| Backbone | Model key | Epoch | MiB |
|---|---|---:|---:|
| AdaPoinTr | `adapointr` | 4 | 129.2 |
| CRA-PCN | `crapcn` | 3 | 28.9 |
| GeoFormer | `geoformer` | 4 | 222.3 |
| ODGNet | `odgnet` | 3 | 43.8 |
| PCN | `pcn` | 4 | 26.2 |
| PointAttN | `pointattn` | 4 | 139.9 |
| PoinTr | `pointr` | 4 | 167.4 |
| SeedFormer | `seedformer` | 4 | 12.8 |
| SnowflakeNet | `snowflake` | 3 | 73.8 |
| SVDFormer | `svdformer` | 4 | 221.8 |
| SymmCompletion | `symm` | 4 | 50.8 |

## Arquitectura y entrenamiento

StreamingPCC-Backbones no define una arquitectura nueva: agrupa versiones ajustadas de 11 redes de point cloud completion preexistentes, cada una con su propio diseno (encoders tipo transformer, decoders de generacion de puntos, modulos de simetria, etc.). El checkpoint incluye el state dictionary limpio, sin el wrapper de entrenamiento: el autor indica que se verificaron todas las claves, dtypes, formas y valores frente a los originales, y publica un `manifest.json` con los digests de origen y exportacion.

Los pesos se entrenan sobre el dataset OrbitScan (RobWonn/StreamingPCC-OrbitScan), que el propio proyecto define para evaluacion de completado en streaming. Ocho backbones usan la epoca 4; SnowflakeNet, CRA-PCN y ODGNet usan la epoca 3 porque su perdida de entrenamiento se volvio no finita en la cuarta epoca. CommitStream, la contribucion del articulo, es un operador de compromiso sin entrenamiento que se aplica sobre las predicciones del backbone en cada fotograma y conserva la geometria fiable entre fotogramas, sin anadir parametros ni requerir reentrenamiento.

## Capacidades

- Completado de nubes de puntos 3D parciales en escenarios de streaming (secuencias de fotogramas).
- Retencion de geometria fiable entre fotogramas mediante CommitStream, reduciendo la perdida de puntos ya reconstruidos ("take-back").
- Evaluacion reproducible sobre 9,294 scans de validacion y test de OrbitScan y sobre 4,663 scans limpios de test.
- Compatibilidad con 11 backbones distintos bajo el mismo protocolo de evaluacion.
- Ejecucion en GPU con PyTorch/CUDA mediante scripts de descarga y evaluacion incluidos (`commitstream.download`, `run_all.py`).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multimodales fuera del dominio 3D.

## Casos de uso

- Telerreconstruccion 3D en robotica: al integrar una secuencia de nubes de puntos parciales de un sensor RGB-D o LiDAR, CommitStream evita que partes ya reconstruidas (por ejemplo, la pata de una mesa) desaparezcan entre fotogramas; el ejemplo publicado muestra que la retencion en la pata pasa de 384 a 532 de 533 puntos de referencia a 3 cm en el fotograma 40.
- Escaneo movil de interiores: un operador captura secuencias de superficies desde angulos sucesivos; el completado en streaming permite acumular geometria sin exigir un registro perfecto entre fotogramas.
- Benchmarking academico de point cloud completion: los 11 checkpoints permiten reproducir el protocolo del articulo y comparar metodos de forma homogenea con las mismas metricas (Held, Take-back, CD).
- Investigacion en operadores de compromiso: punto de partida para evaluar variantes de CommitStream sobre backbones concretos sin reentrenar los pesos base.
- Inspeccion y control de calidad industrial: secuencias de escaneo de piezas permiten reconstruir la forma completa y mantener coherencia temporal entre capturas.
- Conduccion autonoma y mapeo: completar mapas parciales de entorno a partir de lecturas sucesivas de LiDAR, manteniendo consistencia entre fotogramas antes de fusionar con un mapa global.

## Benchmarks y rendimiento

El autor publica un resultado comparativo con AdaPoinTr sobre 4,663 scans limpios de test, con las mismas predicciones base en ambos casos:

| AdaPoinTr | Held ↑ | Take-back ↓ | CD ↓ |
|---|---:|---:|---:|
| Native | 5.82% | 1.73% | 7.27 |
| + CommitStream | 42.56% | 0.11% | 7.16 |

Held mide la geometria correcta retenida durante cinco fotogramas; Take-back mide la perdida de puntos soportados entre fotogramas; CD es la distancia Chamfer final multiplicada por 1,000. El artículo y la pagina de resultados incluyen la comparacion extendida con los 13 backbones evaluados (11 publicados mas dos baselines zero-shot, P2C y Simba).

## Requisitos de hardware

- No se publican requisitos especificos de VRAM en la informacion disponible. Los checkpoints son pequenos (12.8 a 222.3 MiB) y corresponden a redes de point cloud completion de escala reducida; en la practica suelen requerir pocos GB de VRAM, aunque el dato exacto no esta documentado.
- Se requiere GPU CUDA; el articulo y la guia de instalacion enlazan a una configuracion de CUDA y AdaPoinTr, lo que indica que la evaluacion se realiza en GPU.
- Baselines zero-shot (P2C, Simba) se toman de pesos oficiales externos y no se redistribuyen en este repositorio.
- No se proporcionan datos de latencia ni throughput.
- El despliegue no usa servicios de inferencia LLM (vLLM, Ollama, TGI, llama.cpp); se ejecuta mediante scripts de PyTorch (`python run_all.py --models <clave> ...`).
- Para descargar todos los checkpoints: `python -m commitstream.download --weights all` (1.09 GiB). Para un subconjunto de prueba: `python -m commitstream.download --split smoke --weights adapointr`.

## Comparativa con modelos similares

No se dispone de una comparativa cuantitativa detallada frente a todos los backbones en la informacion proporcionada; la pagina de resultados del proyecto lista 13 backbones evaluados (los 11 publicados mas P2C y Simba zero-shot). A modo de resumen estructural:

| Metodo | Tipo | Publicado en este repo | Licencia | Disponibilidad |
|---|---|---|---|---|
| CommitStream + backbones | Operador sin parametros sobre backbones 3D | Si (11 checkpoints) | No disponible | Hugging Face + GitHub |
| P2C (zero-shot baseline) | Baseline zero-shot | No (pesos oficiales externos) | No disponible | Enlace en BACKBONES.md |
| Simba (zero-shot baseline) | Baseline zero-shot | No (pesos oficiales externos) | No disponible | Enlace en BACKBONES.md |

## Limitaciones y advertencias

- Licencia no declarada en la model card ni en los metadatos: no es posible asumir uso comercial sin consultar al autor.
- No hay informacion sobre sesgos; el modelo opera sobre nubes de puntos sinteticas o capturadas en OrbitScan, y su generalizacion fuera de ese dominio no esta documentada.
- Riesgo de alucinacion de geometria: el completado de nubes de puntos puede inventar superficies plausibles en zonas no observadas; CommitStream mitiga la perdida de puntos ya soportados, pero no garantiza correccion de geometria inferida.
- Tres checkpoints (SnowflakeNet, CRA-PCN, ODGNet) usan la epoca 3 por inestabilidad de la perdida en la cuarta epoca; su rendimiento puede no ser el optimo del backbone.
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes, y no tiene comportamiento multilingue.
- Requiere entorno CUDA y dependencias del proyecto StreamingPCC; no esta empaquetado como libreria de inferencia estandar.
- Las metricas publicadas se refieren a un protocolo y conjunto de test especificos (4,663 scans limpios); no deben extrapolarse sin revalidar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RobWonn/StreamingPCC-Backbones
- Dataset OrbitScan: https://huggingface.co/datasets/RobWonn/StreamingPCC-OrbitScan
- Articulo arXiv: https://arxiv.org/abs/2612.32415
- Pagina del proyecto: https://robwonn.github.io/StreamingPCC/
- Resultados: https://robwonn.github.io/StreamingPCC/#results
- Ejemplos: https://robwonn.github.io/StreamingPCC/#examples
- Codigo: https://github.com/RobWonn/StreamingPCC
- Protocolo de evaluacion: https://github.com/RobWonn/StreamingPCC#protocol
- Medidas archivadas: https://github.com/RobWonn/StreamingPCC/releases/tag/tables-v1
- Manifiesto de checkpoints: https://huggingface.co/RobWonn/StreamingPCC-Backbones/blob/main/manifest.json
