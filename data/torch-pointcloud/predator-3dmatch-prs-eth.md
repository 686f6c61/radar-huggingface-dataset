# torch-pointcloud/predator.3dmatch.prs-eth

## Resumen

predator.3dmatch.prs-eth es un modelo de registro (registration) de nubes de puntos 3D basado en PREDATOR, la arquitectura presentada en el articulo "PREDATOR: Registration of 3D Point Clouds with Low Overlap" (CVPR 2021) de Huang, Gojcic, Usvyatsov, Wieser y Schindler. El checkpoint ha sido convertido por la organizacion torch-pointcloud a partir del repositorio de referencia prs-eth/OverlapPredator y se distribuye empaquetado para la libreria PyTorch PointCloud (torch-pointcloud).

El modelo estima la transformacion rigida relativa entre dos fragmentos de nube de puntos con solapamiento parcial o bajo, combinando atencion de solapamiento (overlap attention) y descripcion de correspondencias puntuales. Cuenta con 7.425.394 parametros (7,4 M), entrada de un canal y descriptores de 1024 dimensiones, lo que lo situa en la categoria de modelos ligeros para tareas geometricas 3D.

Es relevante para desarrolladores e investigadores porque ofrece un checkpoint listo para inference con licencia MIT, pesos en formato safetensors y metricas publicadas en el benchmark 3DMatch, incluyendo resultados especificos en el subconjunto 3DLoMatch de bajo solapamiento, donde los emparejamientos geometricos son mas dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PREDATOR (red neuronal para registro de nubes de puntos con atencion de solapamiento y descriptores puntuales) |
| Parametros totales | 7.425.394 (7,4 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo geometrico; procesa pares de nubes de puntos con un numero de puntos configurable) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PREDATOR es una arquitectura especifica para registro de nubes de puntos con bajo solapamiento. Se sustituyen las convoluciones y capas de pooling habituales en redes de puntos por mecanismos de atencion que modelan de forma explicita la informacion de solapamiento entre dos fragmentos: una rama de atencion de solapamiento (overlap attention) opera sobre los puntos de ambos fragmentos para estimar que regiones se corresponden, y una rama de descriptores puntuales produce representaciones de 1024 dimensiones por punto. El checkpoint declara una entrada de 1 canal y fue entrenado sobre el dataset 3DMatch, el benchmark estandar de registro de fragmentos RGB-D.

No se dispone en la informacion proporcionada del numero exacto de tokens o muestras de entrenamiento, de la composicion detallada del dataset ni de si se aplico RLHF u optimizacion preferencial (no aplicable en este dominio). La informacion tecnica disponible remite al articulo original (arXiv:2011.13005), a la conversion desde prs-eth/OverlapPredator y al paquete torch-pointcloud, que expone el modelo mediante `tp.create_model("predator.3dmatch.prs-eth", pretrained=True)` y una funcion `decode` que devuelve la transformacion (B, 4, 4) y las correspondencias.

## Capacidades

- Registro de pares de nubes de puntos 3D: estima la transformacion rigida (matriz 4x4) que alinea un fragmento fuente con un fragmento de referencia.
- Manejo de solapamiento parcial y bajo solapamiento, con metricas publicadas en 3DLoMatch ademas de 3DMatch.
- Generacion de correspondencias puntuales a partir de descriptores de 1024 dimensiones.
- Atencion de solapamiento para ponderar puntos de ambos fragmentos segun la probabilidad de correspondencia.
- Procesamiento de entradas con un numero de puntos configurable (el ejemplo de la model card usa 8192 puntos por fragmento).
- No es un modelo de texto, vision general ni de lenguaje: no hay soporte de tool calling, agentes, multilingue ni capacidades conversacionales.

## Casos de uso

- Reconstruccion 3D de escenas interiores: el modelo alinea fragmentos RGB-D capturados desde posiciones distintas, siendo adecuado en escenarios donde las vistas tienen poco solapamiento, donde el checkpoint reporta RR de 59,35 en 3DLoMatch.
- Registro de escaneos LIDAR o de profundidad en robotica: permite emparejar dos nubes parciales para localizar un robot respecto a un mapa previo o fusionar observaciones sucesivas.
- SLAM y odometria visual/geometrica: puede integrarse como modulo de registro entre keyframes, aprovechando su tamano reducido (7,4 M de parametros) para ejecucion en tiempo real en hardware modesto.
- Fotogrametria y digitalizacion de patrimonio: alineacion de capturas parciales de objetos o edificios donde el solapamiento entre vistas es limitado.
- Benchmark y reproduccion academica: el checkpoint sirve para reproducir resultados de PREDATOR sobre 3DMatch y 3DLoMatch sin reentrenar desde el codigo original.
- Aumento de datos y pipelines de vision 3D: registro automatico de pares sinteticos o simulados, como en el ejemplo de la model card, para validar integraciones antes de pasar a escaneos reales.
- Inspeccion industrial y metrologia: alineacion de escaneos de piezas tomados desde angulos distintos para comparar con una referencia CAD, aunque no se documenta precision metrologica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (sin verificacion externa, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| RR | 3DMatch | 89,23 |
| FMR | 3DMatch | 96,46 |
| IR | 3DMatch | 58,05 |
| RR | 3DLoMatch | 59,35 |
| FMR | 3DLoMatch | 78,81 |
| IR | 3DLoMatch | 26,73 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se proporcionan datos de VRAM ni de GPU recomendadas en la informacion disponible.
- Por tamano (7,4 M de parametros, del orden de pocas decenas de MB en pesos safetensors), el modelo cabe con holgura en GPU de consumo; sin embargo, la memoria real depende en gran medida del numero de puntos de entrada (el ejemplo usa 8192 por fragmento) y de las representaciones intermedias, no solo de los pesos.
- Requiere `pyg-lib` con una compilacion alineada con la version de PyTorch y CUDA instaladas, segun la guia de instalacion de torch-pointcloud.
- Opciones de despliegue documentadas: libreria torch-pointcloud sobre PyTorch; no se mencionan formatos GGUF, vLLM, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Resultados | Disponibilidad |
|---|---|---|---|---|---|
| predator.3dmatch.prs-eth | 7,4 M | pares de nubes de puntos (num. de puntos configurable) | MIT | 3DMatch RR 89,23; 3DLoMatch RR 59,35 | Hugging Face (torch-pointcloud) |
| PREDATOR original (prs-eth/OverlapPredator) | no disponible en la informacion | pares de nubes de puntos | MIT | no disponible en la informacion | GitHub |
| Otros modelos de registro 3DMatch | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La entrada del modelo esta restringida a nubes de puntos; no procesa texto, imagenes generales ni audio.
- Los resultados de 3DLoMatch son notablemente inferiores a los de 3DMatch (RR 59,35 frente a 89,23; IR 26,73 frente a 58,05), por lo que el bajo solapamiento sigue siendo un escenario dificil.
- Las metricas declaradas estan marcadas como no verificadas (`verified: false`) en el model-index.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de modelos generativos, pero al tratarse de un registro geometrico puede producir transformaciones erroneas en pares con poco solapamiento o con geometria repetitiva.
- No se dispone de informacion sobre el idioma ni sobre dependencias de datos para uso comercial; la licencia MIT permite uso comercial siempre que se conserven los avisos de copyright, sin perjuicio de las condiciones del dataset original 3DMatch.
- La instalacion requiere resolver `pyg-lib` con la compilacion correcta de PyTorch y CUDA, lo que puede complicar el despliegue en entornos de produccion.
- El ejemplo de la model card usa nubes sinteticas (extent [2, 2, 0.04] y 8192 puntos); no consta de forma explicita la escala de entrada exigida para datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/predator.3dmatch.prs-eth
- Articulo PREDATOR: https://arxiv.org/abs/2011.13005
- Repositorio original: https://github.com/prs-eth/OverlapPredator
- Libreria PyTorch PointCloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentacion e instalacion: https://pytorch-pointcloud.org/latest/installation/
