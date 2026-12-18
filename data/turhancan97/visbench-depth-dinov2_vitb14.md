# turhancan97/visbench-depth-dinov2_vitb14

## Resumen

`turhancan97/visbench-depth-dinov2_vitb14` no es un modelo generativo ni un backbone de vision, sino una **cabeza de sondeo (probe head) lineal** entrenada por el usuario `turhancan97` sobre caracteristicas congeladas de `dinov2_vitb14` para medir la informacion de profundidad que contienen esas representaciones. Forma parte del framework VisBench, una herramienta de evaluacion que ajusta modulos pequenos sobre backbones congelados para cuantificar que propiedades visuales (en este caso, profundidad) estan codificadas en sus features.

El modulo se entrena con `pooling=mean` y `feature_mode=dense_only`, y solo es valido contra el backbone exacto `dinov2_vitb14` (clave `dinov2/dinov2_vitb14/224/7764ea0f912e`). El repositorio tiene un tamano de 0.0 GB, lo que refleja que se trata de un head de muy pocos parametros (una capa lineal con `hidden_dim=512`), no de un modelo completo.

Su relevancia es metodologica: permite reproducir y auditar afirmaciones sobre capacidades emergentes de representaciones visuales auto-supervisadas, con metricas de profundidad estandar (`abs_rel`, `rmse`, `d1`/`d2`/`d3`) y una configuracion de entrenamiento completamente documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal sobre features congeladas de `dinov2_vitb14` (ViT-B/14, 224 px) |
| Parametros totales | No disponible (head lineal con `hidden_dim=512`; el backbone no se incluye) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la informacion proporcionada (cargable via `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

El modulo es una cabeza lineal (`head: linear`, `hidden_dim: 512`) que se ajusta sobre features extraidas de `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`, sin seleccion de capas (`layers: None`). El objetivo es prediccion de profundidad de rango medio (`task: depth`, `mid_level`), discretizada en `n_bins: 256` con rango `min_depth: 0.001` y `max_depth: 10.0`.

El entrenamiento se realizo con `optimizer: adamw`, `lr: 0.0005`, `weight_decay: 0.0001`, `batch_size: 8`, `epochs: 10` y `warmup_epochs: 1.5`. El protocolo es `probe3d+std`, con `standardize: True` y `scale_invariant: False`. No se menciona el numero de tokens ni el dataset de imagenes empleado, ni si hubo tecnicas de regularizacion adicionales.

Una innovacion destacable en el diseno del hub es la **validacion estricta de compatibilidad**: cargar los pesos contra un backbone distinto (o con otro pooling o feature mode) se rechaza explicitamente, porque de lo contrario el fallo seria silencioso (mismas formas, prediccion plausible pero erronea).

## Capacidades

- Prediccion de mapas de profundidad a partir de features densas de `dinov2_vitb14`.
- Evaluacion cuantitativa de la informacion de profundidad contenida en un backbone visual congelado.
- Reproduccion exacta del experimento: todos los hiperparametros y la clave del backbone estan documentados.
- Integracion con el ecosistema VisBench mediante `load_probe_from_hub`.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, vision generativa ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- **Auditoria de representaciones visuales**: cargar el probe con `load_probe_from_hub` y evaluar `abs_rel`, `rmse` y `d1`/`d2`/`d3` sobre un conjunto de validacion para verificar si `dinov2_vitb14` codifica profundidad util en tareas de rango medio.
- **Comparativa entre backbones**: replicar el mismo protocolo (`probe3d+std`, `pooling=mean`, `dense_only`) sobre otros backbones y contrastar metricas con este probe como referencia.
- **Baseline en investigacion de vision**: usar los valores reportados (`abs_rel=0.1412`, `d1=0.8098`) como punto de partida para experimentos de sondeo de propiedades 3D.
- **Validacion de pipelines de extraccion de features**: comprobar que el pipeline produce features compatibles (pooling y feature mode correctos) antes de lanzar experimentos costosos, gracias al rechazo explicito de configuraciones incorrectas.
- **Documentacion reproducible de experimentos**: el repo actua como artefacto reproducible con todos los hiperparametros registrados, util para revisiones por pares o replicaciones.
- **Sondeo de profundidad en entornos academicos**: escenario de bajo coste computacional (head lineal sobre features congeladas) para laboratorios sin GPUs grandes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `abs_rel` | 0.1412 |
| `d1` | 0.8098 |
| `d2` | 0.9756 |
| `d3` | 0.9960 |
| `rmse` | 0.5087 |

No se han publicado resultados comparativos frente a otros probes o backbones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un head lineal sobre features congeladas, el coste dominante es la extraccion de features con `dinov2_vitb14` (ViT-B/14, ~86M parametros), que cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con suficiente VRAM para `dinov2_vitb14` a 224 px (por ejemplo, RTX 3060/4090, A100, H100); el head en si es trivial.
- Cabe en GPU consumer: si, siempre que se ejecute el backbone ViT-B/14.
- Opciones de despliegue: carga via `visbench.hub.load_probe_from_hub` con el backbone `dinov2_vitb14`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un probe de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado probes comparables de otros backbones ni resultados de referencia en la informacion suministrada.

## Limitaciones y advertencias

- Solo funciona con el backbone exacto `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`; cualquier otra configuracion se rechaza o produce resultados invalidos.
- No es un modelo autonomo: requiere descargar y ejecutar `dinov2_vitb14` para inferencia.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se documenta el dataset de entrenamiento ni el conjunto de evaluacion, lo que limita la interpretacion de las metricas.
- Riesgo de sobreinterpretacion: las metricas de profundidad reflejan la combinacion backbone + protocolo de sondeo, no una capacidad generativa del modulo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.
- No apto para tareas de generacion, razonamiento, codigo o dialogo.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-depth-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
- Backbone de referencia: `dinov2_vitb14` (clave `dinov2/dinov2_vitb14/224/7764ea0f912e`)
