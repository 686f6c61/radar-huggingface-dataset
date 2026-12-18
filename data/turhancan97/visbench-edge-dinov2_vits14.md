# turhancan97/visbench-edge-dinov2_vits14

## Resumen

`turhancan97/visbench-edge-dinov2_vits14` no es un modelo generativo, sino una cabeza de sondeo (probe head) entrenada por el usuario turhancan97 dentro del marco VisBench. Su funcion es medir que informacion sobre bordes (tarea `edge`, de bajo nivel) contienen las representaciones congeladas del backbone `dinov2_vits14`, un Vision Transformer pequeno de DINOv2 con unos 21 millones de parametros. La cabeza se ajusta sobre caracteristicas extraidas con `pooling=mean` y `feature_mode=dense_only`, y solo es valida con ese backbone y esa configuracion exacta.

El interes practico es acotado pero claro: sirve como referencia reproducible para evaluar la calidad de las features de DINOv2 ViT-S/14 en una tarea de regresion de bordes, con metricas de correlacion y error ya publicadas en la model card. El repositorio ocupa 0.0 GB, lo que indica que contiene unicamente los pesos de la cabeza y metadatos, no el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal sobre features congeladas de `dinov2_vits14` (ViT-S/14) |
| Parametros totales | No disponible (solo se indica `hidden_dim`: 512 para la cabeza) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio gestionado por la libreria `visbench`) |

## Arquitectura y entrenamiento

La cabeza es una capa lineal (`head: linear`, `hidden_dim: 512`, `activation: identity`) que se ajusta sobre features de `dinov2_vits14` extraidas con `pooling=mean` y `feature_mode=dense_only`, sin seleccion de capas (`layers: None`). El backbone permanece congelado: no se ha realizado fine-tuning sobre DINOv2, solo un sondeo de sus representaciones.

El entrenamiento se hizo con `optimizer: adamw`, `lr: 0.0005`, `weight_decay: 0.0001`, `loss: l1`, `batch_size: 8`, `epochs: 10` y `warmup_epochs: 1.5`, con estandarizacion activada (`standardize: True`) y el protocolo `visbench_edge_regression+std`. La carga de los pesos contra cualquier otro backbone o configuracion de pooling es rechazada de forma explicita por la libreria, ya que los shapes coincidirian pero los resultados serian incorrectos de forma silenciosa.

## Capacidades

- Regresion de bordes (tarea `edge`, de bajo nivel) sobre imagenes, devolviendo un valor numerico por imagen.
- Evaluacion de representaciones (probing) de DINOv2 ViT-S/14: mide cuanta informacion de bordes llevan las features congeladas.
- Integracion con la libreria VisBench mediante `visbench.hub.load_probe_from_hub`.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Analisis de representaciones de DINOv2: usar la cabeza para obtener una linea base cuantitativa de la calidad de las features de ViT-S/14 en la tarea de bordes, antes de probar backbones mayores o configuraciones de pooling alternativas.
- Seleccion de backbone para pipelines de vision en el edge: comparar la correlacion de bordes de `dinov2_vits14` frente a otros backbones candidatos usando el mismo protocolo VisBench y decidir cual desplegar.
- Validacion de configuraciones de extraccion de features: comprobar como cambia el rendimiento de bordes al variar pooling o seleccion de capas, manteniendo fija esta cabeza como referencia.
- Deteccion de imagenes con bordes mal definidos: usar la correlacion y el error de la cabeza como senal de calidad en procesos de control de imagen (por ejemplo, descartar capturas desenfocadas o con poco contraste).
- Investigacion reproducible en probing: reutilizar los hiperparametros y metricas publicados para replicar el experimento y comparar tecnicas de sondeo alternativas.
- Docencia y formacion: ejemplo minimo y autocontenido de como se ajusta una cabeza de sondeo sobre un backbone congelado con la libreria VisBench.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Metrica | Valor |
|---|---|
| `ceiling_edge_correlation` | 0.6351 |
| `ceiling_mae` | 0.4418 |
| `ceiling_rmse` | 0.7724 |
| `edge_correlation` | 0.5030 |
| `mae` | 0.4719 |
| `rmse` | 0.9117 |

No se han publicado resultados comparativos frente a otros backbones o cabezas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. La cabeza es una capa lineal pequena y el backbone `dinov2_vits14` ronda los 21 millones de parametros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el backbone ViT-S/14 en precision FP16; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con paciencia.
- Opciones de despliegue: la libreria `visbench` (carga via `load_probe_from_hub`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye cabezas de sondeo comparables ni resultados de otros backbones bajo el mismo protocolo VisBench.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vits14` y la configuracion exacta `pooling=mean` y `feature_mode=dense_only`; la libreria rechaza otras combinaciones para evitar fallos silenciosos.
- No es un modelo generativo ni un detector de bordes autonomo: requiere el backbone DINOv2 y el pipeline de VisBench.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- El rendimiento en bordes es moderado (correlacion 0.5030, MAE 0.4719), y las metricas `ceiling_*` indican el limite alcanzable con esta configuracion; no debe interpretarse como un detector de bordes de proposito general.
- El repositorio no incluye el backbone ni datos de entrenamiento, lo que limita la reproducibilidad completa sin acceso externo a VisBench y a DINOv2.
- Sin informacion sobre sesgos, pues no se trata de un modelo de lenguaje ni de un clasificador con clases semanticas.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-edge-dinov2_vits14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
