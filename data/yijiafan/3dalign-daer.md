# YijiaFan/3DAlign-DAER

## Resumen

3DAlign-DAER es un modelo de alineacion multimodal texto-nube de puntos presentado en el articulo *3DAlign-DAER: Dynamic Attention Policy and Efficient Retrieval Strategy for Fine-grained 3D-Text Alignment at Scale* (AAAI 2026, arXiv:2511.13211). Lo desarrolla YijiaFan y el equipo firmante del paper (Zhang, Cai, Yang, Wang y Wang), y el repositorio de Hugging Face publica los pesos del checkpoint final junto con un re-ranker multimodal (ERS) para recuperacion a escala de un millon de objetos.

El modelo resuelve el problema de la recuperacion texto-a-3D y la clasificacion zero-shot de formas 3D: dados un texto y una nube de puntos, produce representaciones alineadas en un espacio comun para ordenar o clasificar candidatos. Se construye a partir de Uni3D-g (torre de nubes de puntos, 40 bloques) y de la torre de texto congelada OpenCLIP EVA02-E-14-plus (`laion2b_s9b_b144k`), con solo una fraccion de parametros entrenable (top 8 bloques, normas, proyeccion y los modulos DAP/HAF).

Su relevancia actual radica en que el checkpoint publicado demuestra alineacion fina a escala masiva: evalua recuperacion sobre una galeria de 1M objetos con 5.000 consultas textuales, con top-1 de 53,2 % en Objaverse-LVIS zero-shot y 87,5 % en ModelNet40. El repositorio ocupa 1,0 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre de nubes de puntos Uni3D-g (40 bloques, top 8 entrenables) + torre de texto congelada OpenCLIP EVA02-E-14-plus; pooling por atencion dinamica (DAP) y modulo HAF |
| Parametros totales | No disponible (el checkpoint publica solo tensores entrenables: top 8 bloques, normas y proyeccion de Uni3D-g, modulos DAP, HAF y logit scale; las partes congeladas se reconstruyen desde Uni3D-g y EVA02-E-14-plus) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 segun el entrenamiento; el checkpoint no documenta esquemas de cuantizacion) |
| Idiomas soportados | No disponible (las leyendas de entrenamiento provienen de Cap3D; el idioma de las consultas no se especifica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`daer.ckpt` con `state_dict` y `hyper_parameters`, sin estado del optimizador; `ers_reranker.pt` para el re-ranker) |

## Arquitectura y entrenamiento

El modelo combina una torre 3D Uni3D-g de 40 bloques con una torre de texto congelada OpenCLIP EVA02-E-14-plus (`laion2b_s9b_b144k`). Durante el ajuste se entrenan los 8 bloques superiores de la torre 3D, las normas y la proyeccion, mas los componentes especificos del metodo: DAP (*dynamic attention pooling*) con queries, keys, gate y calibracion de politica, el modulo HAF y la escala de logits. El re-ranker ERS (`ers_reranker.pt`) se usa para la recuperacion a 1M objetos con K = 200 y una funcion de fusion `rr - 10 (cos - s1) + 100 s1`, con un offset de hubness `lse56 x 0.8`.

El entrenamiento parte de Uni3D-g y usa batch efectivo de 1.024 pares forma-leyenda, AdamW y bf16, en tres fases: (1) 1.500 pasos con InfoNCE + 0,5 HAF + 1,0 destilacion de caracteristicas sobre los top 8 bloques; (1b) 300 pasos para el gate de DAP; y (2) 1.000 pasos de calibracion de DAP mediante una politica de atencion MCTS (busqueda cada 10 pasos, presupuesto 100, recompensa hibrida con alfa 0,5). Los datos de entrenamiento y de las galerias de evaluacion provienen de Cap3D (`tiange/Cap3D`, ODC-By), dejando fuera los objetos de test de Objaverse-LVIS, las formas de test de Text2Shape y las 5.000 consultas del benchmark de recuperacion a 1M.

## Capacidades

- Recuperacion texto-a-3D (text-to-3D retrieval): ordena nubes de puntos segun su coincidencia con una descripcion textual.
- Extraccion de caracteristicas (`feature-extraction`) para nubes de puntos y texto alineadas en un espacio comun.
- Clasificacion zero-shot de formas 3D sobre conjuntos como Objaverse-LVIS, ModelNet40 y ScanObjectNN.
- Recuperacion a gran escala: diseno especifico para galerias de hasta 1M objetos con el re-ranker ERS.
- Few-shot linear probing: resultados reportados con 1 y 16 ejemplos por clase en Objaverse-LVIS.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda de activos 3D por descripcion: un catalogo de modelos CAD o de assets de videojuegos se indexa con el encoder de nubes de puntos y las consultas de texto se resuelven con el mismo modelo, usando el re-ranker ERS cuando el catalogo es grande.
- Clasificacion automatica de escaneos: etiquetado zero-shot de nubes de puntos de escaneres de objetos (ScanObjectNN marca 64,0 % top-1) sin reentrenamiento por categoria.
- Organizacion de bibliotecas 3D: agrupacion y etiquetado de miles de mallas por descripcion textual para pipelines de curaduria de datasets.
- Recuperacion en repositorios de Objaverse a escala de millones de objetos: las metricas R@1/R@5/R@10 sobre 1M galeria convierten al modelo en candidato para motores de busqueda 3D.
- Anotacion asistida de datasets de nubes de puntos: el modelo propone etiquetas para nuevas formas y un revisor humano las confirma, con coste reducido frente a etiquetado manual.
- Integracion en motores de recomendacion de contenido 3D: representaciones alineadas texto-forma para emparejar descripciones de producto con modelos 3D en comercio electronico o realidad aumentada.

## Benchmarks y rendimiento

| Benchmark | Metrica | 3DAlign-DAER |
|---|---|---|
| Objaverse-LVIS (zero-shot) | top-1 (%) | 53,2 |
| ModelNet40 (zero-shot) | top-1 (%) | 87,5 |
| ScanObjectNN (zero-shot) | top-1 (%) | 64,0 |
| Text2Shape shape-to-text | RR@1 (%) | 23,93 |
| Text2Shape text-to-shape | RR@1 (%) | 12,53 |
| Galeria de 1M objetos, 5.000 consultas de texto, con ERS | R@1 / R@5 / R@10 (%) | 9,28 / 19,94 / 25,86 |
| Objaverse-LVIS linear probe few-shot 1 / 16 shots | top-1 (%) | 40,5 / 62,3 |

Los resultados proceden del propio checkpoint y del codigo de evaluacion del repositorio `waltstephen/3DAlign-DAER`; no se han publicado en la informacion disponible comparativas numericas frente a modelos alternativos.

## Requisitos de hardware

- El repositorio pesa 1,0 GB, pero incluye solo los tensores entrenables; para inferencia hay que descargar ademas Uni3D-g (`BAAI/Uni3D`, variante `uni3d-g`) y el text tower OpenCLIP EVA02-E-14-plus (`laion2b_s9b_b144k`), por lo que el requisito real de memoria es mayor que el del checkpoint.
- No se especifica VRAM estimada para inferencia ni GPU recomendadas.
- No se documenta si cabe en GPU de consumo; por la reconstruccion de las partes congeladas (torre 3D con 42 bloques y text tower EVA02-E-14-plus) es previsible que requiera GPU de gama alta, pero no hay dato publicado.
- Opciones de despliegue: el repositorio ofrece scripts bash (`scripts/setup_env.sh`, `scripts/eval_all.sh`) sobre PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible tablas comparativas de 3DAlign-DAER frente a modelos alternativos. El modelo se construye sobre Uni3D-g (`BAAI/Uni3D`, licencia MIT) y una torre de texto OpenCLIP EVA02-E-14-plus; no se dispone de metricas de esas alternativas bajo el mismo protocolo de evaluacion en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de recuperacion a 1M objetos son bajos en terminos absolutos (R@1 = 9,28 %), por lo que el caso de uso a gran escala exige el re-ranker ERS y seguir esperando tasas de acierto top-1 limitadas.
- El checkpoint no es autocontenido: sin reconstruir Uni3D-g y EVA02-E-14-plus desde sus pesos originales el modelo no carga; el pipeline de despliegue depende de `scripts/setup_env.sh`.
- La torre de texto es congelada y entrenada sobre `laion2b_s9b_b144k`; las consultas en idiomas distintos del ingles no estan validadas y los idiomas soportados no se documentan.
- Los datos de entrenamiento provienen de Cap3D (leyendas generadas o curadas sobre Objaverse); es esperable sesgo de dominio hacia modelos sinteticos de Objaverse y peor generalizacion en escaneos reales (ScanObjectNN 64,0 % top-1).
- No se documenta evaluacion de sesgos, robustez ante ruido en nubes de puntos ni latencia en produccion.
- La licencia MIT permite uso comercial, pero el texto y los datos de Cap3D (ODC-By) tienen su propia licencia que debe respetarse al redistribuir o entrenar.
- Al ser un modelo de recuperacion y clasificacion, no genera texto ni justifica respuestas: los aciertos se miden por ranking, no por explicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/YijiaFan/3DAlign-DAER
- Paper (arXiv): https://arxiv.org/abs/2511.13211
- Repositorio de codigo: https://github.com/waltstephen/3DAlign-DAER
- Uni3D-g (pesos base): https://huggingface.co/BAAI/Uni3D
- Dataset Cap3D: https://huggingface.co/datasets/tiange/Cap3D
