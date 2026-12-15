# wusmai/daoct_retinal_seg_yzjaxon-weights

## Resumen

`daoct_retinal_seg_yzjaxon-weights` es un repositorio de pesos (no un modelo de lenguaje) asociado al bundle de MONAI Model Zoo `daoct_retinal_seg_yzjaxon`, desarrollado por el autor `wusmai` en el contexto del DA-OCT Challenge. Contiene los dos checkpoints necesarios para ejecutar un sistema de segmentación de capas de retina en imágenes de tomografía de coherencia óptica (OCT): un encoder-decoder principal de estilo SAM con backbone ViT (`model.pt`, ~1,2 GB) y un modelo complementario de estilo nnU-Net basado en CNN (`model_b.pt`, ~127 MB).

El sistema combina ambos modelos mediante una tabla de pesos dependiente de la forma de la imagen, incrustada en el checkpoint principal, y produce una segmentación en 10 clases. Su relevancia radica en que respalda un resultado de validación de 0,8068 en la plataforma oficial del challenge, con reproducibilidad determinista verificada byte a byte sobre 658 imágenes de test ocultas.

La licencia es BSD 2-Clause con restricción explícita a uso de investigación. El repositorio ocupa 1,4 GB y no incluye documentación de uso completa: esta reside en el bundle de MONAI referenciado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema dual: encoder-decoder estilo SAM con ViT (model.pt) + CNN estilo nnU-Net (model_b.pt), fusionados por frame |
| Parametros totales | no disponible (tamanos de checkpoint: 1252 MB y 134 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, segmentacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD 2-Clause, uso solo de investigacion |
| Formato de pesos | PyTorch checkpoints (.pt) |
| Clases de salida | 10 clases (mapa de etiquetas en el bundle) |
| Repositorio | 1,4 GB |
| Determinismo | Inferencia determinista verificada (mascaras identicas byte a byte) |

## Arquitectura y entrenamiento

El sistema es una fusion de dos modelos de segmentacion entrenados para el DA-OCT Challenge. El componente principal (`model.pt`, 1252 MB) es un encoder-decoder de estilo SAM (Segment Anything Model) con backbone ViT; el componente secundario (`model_b.pt`, 134 MB) es una CNN de estilo nnU-Net. En inferencia se ejecutan ambos y se combinan sus predicciones por frame mediante una tabla de pesos indexada por la forma de la imagen, incrustada en el checkpoint principal. Ambos checkpoints son obligatorios en tiempo de inferencia.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste fino (RLHF, DPO u otras) ni innovaciones tecnicas adicionales. La model card solo documenta la procedencia de los pesos, sus hashes SHA-256 y los resultados de validacion. La documentacion completa, la cadena de procedencia y el mapa de las 10 clases se encuentran en el bundle de MONAI Model Zoo `daoct_retinal_seg_yzjaxon`.

## Capacidades

- Segmentacion de capas de retina en imagenes OCT en 10 clases.
- Fusion de dos modelos heterogeneos (ViT estilo SAM y CNN estilo nnU-Net) por frame.
- Inferencia determinista: la ejecucion repetida reproduce las mascaras byte a byte.
- Integracion con el ecosistema MONAI Bundle (declaracion de `large_files.yml` y ruta de consumo del zoo).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion automatizada de capas retinianas en estudios OCT: el sistema procesa cada imagen y devuelve una mascara de 10 clases, adecuado para pipelines de analisis clinico de investigacion donde se requiere segmentacion reproducible.
- Validacion de pipelines de imagen medica en entornos de investigacion: al ser determinista y reproducible byte a byte, sirve como referencia para comparar implementaciones propias de segmentacion OCT.
- Reproduccion de resultados de challenge: permite replicar la puntuacion de 0,8068 sobre el conjunto de test oculto del DA-OCT Challenge, util para auditoria de resultados publicados.
- Integracion en flujos MONAI: al estar empaquetado como bundle, puede cargarse mediante las utilidades del MONAI Model Zoo para entrenamiento, evaluacion o despliegue dentro de infraestructura ya basada en MONAI.
- Investigacion en fusion de modelos: la combinacion ViT + CNN con pesos dependientes de la forma sirve como caso de estudio para experimentos de ensamblado en segmentacion medica.
- Generacion de conjuntos de mascaras anotadas para investigacion: las predicciones pueden usarse como pseudoetiquetas en estudios de segmentacion semiautomatica, siempre dentro del marco de uso de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion oficial de plataforma (DA-OCT Challenge) | 0,8068 |
| Rerun fiel Y4 del pipeline sin modificar (658 imagenes de test ocultas) | 0,80679 |
| Concordancia del rerun via bundle-path | Mascaras identicas byte a byte (sha256, 658/658) |
| Diferencia de Dice medio por clase en rerun bundle-path | <= 4e-05 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints suman ~1,39 GB en disco, por lo que la huella en VRAM depende del tamano de entrada y del framework de ejecucion.
- GPU recomendadas: no disponible; al ser un modelo de vision con backbone ViT, se espera que requiera GPU con memoria suficiente para el encoder ViT y la CNN, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ruta de consumo del MONAI Model Zoo (bundle-path); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de segmentacion de capas retinianas en OCT ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia BSD 2-Clause con restriccion explicita a uso de investigacion: no esta autorizado el uso comercial segun la model card.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.
- Requiere ambos checkpoints (`model.pt` y `model_b.pt`) en tiempo de inferencia; usar solo uno produce resultados incompletos.
- La documentacion completa (mapa de 10 clases, procedencia, uso) no esta en este repositorio sino en el bundle de MONAI; sin el bundle la informacion de uso es insuficiente.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma, al no aplicar a un modelo de vision.
- El rendimiento solo esta validado sobre el conjunto de test del DA-OCT Challenge (658 imagenes); la generalizacion a otros dominios o equipos de OCT no esta documentada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de uso muy limitado y sin soporte comunitario documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wusmai/daoct_retinal_seg_yzjaxon-weights
- Bundle de MONAI Model Zoo `daoct_retinal_seg_yzjaxon`: no disponible como enlace directo en la informacion proporcionada (referenciado en la model card)
- DA-OCT Challenge: no disponible como enlace directo en la informacion proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
