# YSYS1103/layout-matters

## Resumen

Layout Matters es un conjunto de modelos entrenados para la reconstruccion y generacion de humanos vestidos en forma de nubes de puntos a partir de una plantilla geometrica y un modelo de superficie continua. Los pesos han sido publicados por el usuario YSYS1103 y acompanan al articulo *Layout Matters: Controlled Evaluation and Continuous-Surface Training for Point-Based Clothed Humans*. El repositorio contiene cinco modelos independientes, uno por sujeto del conjunto de datos ReSynth (anna, beatrice, christine, felice y janett), con un tamano total de 0,4 GB.

Cada carpeta incluye los pesos de red (U-Nets y un MLP compartido con cabecera de incertidumbre), las caracteristicas geometricas aprendibles de 50.000 puntos de la plantilla nativa y la plantilla de humano vestido obtenida de los pasos 1 y 2 de FITE, necesaria para la inferencia. La propuesta tecnica combina entrenamiento sobre superficie continua, una perdida punto a punto y una cabecera de incertidumbre, segun se describe en el articulo.

El interes del proyecto es metodologico: propone una evaluacion controlada del efecto del layout de puntos en la reconstruccion de humanos vestidos, aislando el diseno de muestreo y comparando variantes bajo condiciones equivalentes. Su licencia restringe el uso a investigacion no comercial, por lo que no es apto para productos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Nets con MLP compartido y cabecera de incertidumbre (modelo basado en nubes de puntos, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 50.000 puntos de plantilla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | resynth-derived-research-only (solo investigacion no comercial; sujeta a los terminos del dataset ReSynth) |
| Formato de pesos | PyTorch `.pt` (`checkpoint-400.pt`, `geom-feats-400.pt`) y plantillas `.npz` |
| Tamano del repositorio | 0,4 GB (cinco modelos) |
| Entrada | 50.000 puntos de plantilla nativa con caracteristicas geometricas aprendibles |
| Checkpoint publicado | epoca 400, semilla 0 (variante CoSurf / B3 del articulo) |

## Arquitectura y entrenamiento

Los modelos emplean una arquitectura de U-Nets junto con un MLP compartido que incluye una cabecera de incertidumbre. La entrada combina coordenadas y caracteristicas geometricas aprendibles asociadas a los 50.000 puntos de la plantilla nativa. La variante publicada corresponde a CoSurf (denominada B3 en el articulo) y se entrena con superficie continua, una perdida punto a punto y la cabecera de incertidumbre, con semilla 0 y 400 epocas.

El repositorio GitHub asociado contiene el codigo de entrenamiento y evaluacion bajo licencia MIT. Los datos de entrenamiento proceden del conjunto ReSynth: cinco sujetos (`rp_anna_posed_001`, `rp_beatrice_posed_025`, `rp_christine_posed_027`, `rp_felice_posed_004`, `rp_janett_posed_025`). La model card no documenta el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO, algo que no aplica a un modelo de este tipo.

## Capacidades

- Reconstruccion y generacion de geometrias de humanos vestidos como nubes de puntos.
- Exportacion de mallas o puntos a factor de pooling 2,2 desde el script de test.
- Evaluacion integrada con las metricas CD (Chamfer Distance), NML, FID y MSE.
- Uso con la plantilla de humano vestido generada por FITE (pasos 1 y 2) como entrada auxiliar.
- Estimacion de incertidumbre por punto por medio de la cabecera del modelo.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion academica en reconstruccion de humanos vestidos: permite reproducir los experimentos del articulo Layout Matters con los checkpoints publicados y comparar el efecto del layout de puntos.
- Evaluacion controlada de metodos de avatares: el modelo sirve como linea base de superficie continua (CoSurf / B3) frente a otras variantes de muestreo.
- Generacion de avatares de investigacion para vision por computador: exportando la malla a factor de pooling 2,2 y midiendo CD y FID frente a una referencia.
- Estudio de incertidumbre geometrica: la cabecera dedicada permite analizar regiones de la superficie donde la prediccion es menos fiable.
- Generacion de datos sinteticos de humanos vestidos para prototipos: entrenando variantes sobre los cinco sujetos ReSynth disponibles.
- Reproducibilidad de pipelines FITE: la plantilla `.npz` y las caracteristicas geometricas permiten reconstruir el flujo de inferencia documentado en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el script `scripts/test.sh` imprime las metricas CD, NML, FID y MSE, pero no incluye los valores obtenidos.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 0,4 GB para cinco modelos; cada checkpoint individual con 50.000 puntos y U-Nets ligeras deberia caber en tarjetas de consumo, pero la model card no detalla el consumo.
- GPU recomendadas: no disponible. Por el tamano del proyecto es razonable asumir GPUs de consumo o de investigacion de gama media, sin datos oficiales.
- Opciones de despliegue: el proyecto proporciona scripts `download.sh`, `prepare.sh` y `test.sh` sobre el repositorio de codigo. No se documenta vLLM, llama.cpp ni Ollama (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con especificaciones verificables.

## Limitaciones y advertencias

- Licencia restringida a investigacion no comercial: los modelos se han entrenado con el dataset ReSynth y estan sujetos a sus terminos; no se permite uso comercial.
- Dependencia del dataset ReSynth: los cinco checkpoints estan atados a los sujetos de ese conjunto, por lo que no generalizan a otras personas sin reentrenar.
- Requiere la plantilla de humano vestido generada por FITE y el codigo del repositorio; no es un peso autonomo para inferencia directa.
- Riesgo de alucinacion geometrica: como modelo generativo sobre nubes de puntos puede producir superficies poco plausibles en regiones con poca cobertura de puntos.
- No dispone de documentacion sobre sesgos, idiomas ni rendimiento en conjuntos externos.
- Proyecto joven (creado en diciembre de 2026, sin descargas ni likes registrados) y sin versionado formal mas alla de la semilla 0 y la epoca 400.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YSYS1103/layout-matters
- Codigo: https://github.com/Song-of-Yuan/layout-matters
- Articulo referenciado: *Layout Matters: Controlled Evaluation and Continuous-Surface Training for Point-Based Clothed Humans* (URL no disponible)
- Dataset ReSynth: referenciado en la model card, sin URL directa (no disponible)
