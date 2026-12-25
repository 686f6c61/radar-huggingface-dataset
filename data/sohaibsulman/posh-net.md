# sohaibsulman/posh-net

## Resumen

PoSh-Net es una red neuronal convolucional orientada a la segmentacion de lesiones de retinopatia diabetica (DR) con representaciones especificas por tamano, desarrollada por el autor de GitHub Sohaibsul. El modelo se publica como pesos de PyTorch (`.pt`) que acompanan al repositorio de codigo `https://github.com/Sohaibsul/posh-net`, donde se incluyen scripts de entrenamiento, evaluacion y el codigo fuente del articulo. No es un modelo de lenguaje: es un modelo de vision por computador para imagen medica oftalmologica.

El repositorio de Hugging Face contiene unicamente pesos (sin estados de optimizador ni scheduler) organizados por dataset (IDRiD y DDR), por semilla y por receta de entrenamiento, ademas de variantes de ablacion (control sin torres, PBR-Net con solo torre de puntos, variante MA) y reproducciones de DDFU-Net. El tamano del repositorio es de 11,0 GB, lo que refleja el gran numero de checkpoints incluidos mas que el tamano de una sola instancia del modelo.

La relevancia actual reside en la segmentacion precisa de lesiones de DR de distinto tamano (microaneurismas, hemorragias, exudados), un problema con fuerte desbalance de escala donde las representaciones "point and shape" propuestas buscan mejorar la deteccion de lesiones pequenas sin sacrificar las grandes. La licencia es "other" con "all rights reserved", lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) con torres de representacion de punto y forma ("point and shape"); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | other ("all rights reserved" segun la model card) |
| Formato de pesos | PyTorch `.pt` (checkpoints cargables con `torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento

PoSh-Net es una CNN disenada para segmentacion de lesiones de retinopatia diabetica con representaciones sensibles al tamano de la lesion. La model card menciona explicitamente dos componentes: una "point tower" (torre de puntos) y una componente de forma ("shape"), y el repositorio incluye variantes de ablacion que aisan estos componentes: `control` (sin torres) y `pbr`/PBR-Net (solo torre de puntos). Esto sugiere que la contribucion principal es anadir ramas especializadas que capturen informacion puntual (lesiones pequenas) y de forma (lesiones mayores) sobre una red base de segmentacion. La arquitectura exacta (backbone, numero de capas, resolucion de entrada) no esta documentada en la informacion disponible.

El entrenamiento se realiza sobre dos conjuntos publicos de retinopatia diabetica: IDRiD (con split oficial y validacion cruzada de 5 folds) y DDR. Se entrenan multiples semillas (s0, s1, s2) y, en IDRiD, dos recetas de entrenamiento distintas (`posh` y `posh_alt`) que se promedian en los resultados reportados. Tambien se incluye una variante `posh_ma` para DDR y reproducciones de DDFU-Net con distintas configuraciones (`main`, `fix128`, `dbl128`) como linea base comparativa. No se dispone de datos sobre numero de imagenes, epocas, funcion de perdida ni tecnicas de aumento.

## Capacidades

- Segmentacion de lesiones de retinopatia diabetica en imagenes de fondo de ojo.
- Representaciones especificas por tamano de lesion mediante torres de punto y de forma.
- Evaluacion sobre los conjuntos IDRiD y DDR, con protocolos de split oficial y validacion cruzada de 5 folds.
- Capacidad de servir como linea base reproducible: el repositorio incluye reproducciones de DDFU-Net para comparacion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta vision generalista ni descripcion de imagenes: su salida es una mascara de segmentacion.

## Casos de uso

- Segmentacion automatica de microaneurismas y hemorragias en cribado de retinopatia diabetica: el modelo genera mascaras de lesion sobre imagenes de fondo de ojo, lo que permite cuantificar carga lesional y apoyar la clasificacion de gravedad en programas de cribado poblacional.
- Investigacion en segmentacion de lesiones de distinto tamano: las variantes de ablacion (control, PBR-Net, PoSh-Net) permiten aislar la contribucion de cada torre en un estudio controlado.
- Reproduccion de resultados academicos: los checkpoints por semilla y por receta permiten replicar exactamente las metricas reportadas en el articulo asociado.
- Comparacion de metodos: las reproducciones de DDFU-Net incluidas sirven como linea base para nuevos metodos de segmentacion sobre IDRiD y DDR.
- Validacion externa: los modelos entrenados con validacion cruzada de IDRiD (`idrid_cv/posh_f*.pt`) se usan tambien para evaluar sobre conjuntos externos, lo que facilita estudios de generalizacion.
- Desarrollo de pipelines de analisis oftalmologico: los pesos pueden integrarse en un flujo de procesamiento por lotes de imagenes retinales para generar mapas de lesion que alimenten un modelo posterior de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo enumera los archivos de pesos y su proposito; las metricas del articulo no se incluyen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (11,0 GB) corresponde al conjunto de todos los checkpoints, no a una sola instancia; el peso de un checkpoint individual no se documenta.
- GPU recomendadas: no disponibles. Al ser una CNN de segmentacion en PyTorch, es previsible que pueda ejecutarse en GPU de consumo, pero no hay datos que lo confirmen.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` con `weights_only=False`) usando los scripts del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datasets | Licencia | Disponibilidad |
|---|---|---|---|---|
| PoSh-Net | CNN de segmentacion de lesiones DR | IDRiD, DDR | other (all rights reserved) | Pesos en Hugging Face, codigo en GitHub |
| PBR-Net (variante incluida) | CNN con solo torre de puntos | IDRiD | other (all rights reserved) | Incluida en el mismo repositorio |
| DDFU-Net (reproduccion incluida) | CNN de segmentacion de lesiones DR | IDRiD, DDR | other (all rights reserved) | Reproduccion incluida en el mismo repositorio |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con otros modelos de segmentacion de retinopatia diabetica.

## Limitaciones y advertencias

- Licencia "other" con "all rights reserved": no se concede uso comercial ni redistribucion sin autorizacion expresa del autor.
- Modelo de investigacion: la model card lo describe como "research weights", sin garantias de robustez clinica ni validacion regulatoria.
- Sin datos de sesgo: no se documenta la composicion demografica de IDRiD ni DDR ni el comportamiento del modelo en subgrupos.
- Riesgo de sobreajuste a los conjuntos de entrenamiento: no hay informacion sobre generalizacion fuera de IDRiD y DDR mas alla de la mencion a "external sets" en los checkpoints de validacion cruzada.
- Arquitectura y numero de parametros no documentados: dificulta estimar requisitos de hardware y coste de inferencia.
- No es un modelo de lenguaje: no debe esperarse soporte de texto, tool calling ni agentes.
- Los checkpoints requieren `weights_only=False` al cargar con PyTorch, lo que implica confiar en el origen de los archivos.
- El repositorio incluye un gran numero de checkpoints (11,0 GB), lo que puede complicar la seleccion del modelo adecuado sin consultar el `MANIFEST.tsv` y el repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/sohaibsulman/posh-net
- Repositorio de codigo, entrenamiento, evaluacion y fuente del articulo: https://github.com/Sohaibsul/posh-net
- Manifiesto de archivos (mencionado en la model card): `MANIFEST.tsv` dentro del repositorio de Hugging Face
- Articulo: no disponible como enlace directo en la informacion proporcionada (la model card indica que el codigo fuente del paper esta en el repositorio de GitHub)
