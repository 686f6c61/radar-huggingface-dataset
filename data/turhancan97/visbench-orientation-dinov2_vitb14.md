# turhancan97/visbench-orientation-dinov2_vitb14

## Resumen

`turhancan97/visbench-orientation-dinov2_vitb14` es una cabeza de sondeo (probe head) entrenada por el usuario de Hugging Face `turhancan97` dentro del marco VisBench. No es un modelo generativo ni un backbone de visión: es un modulo lineal pequeno que se ajusta sobre caracteristicas congeladas de `dinov2_vitb14` para medir cuanta informacion de orientacion contienen esas representaciones. La tarea concreta es regresion de orientacion a partir del tensor de estructura, clasificada como `low_level` dentro del catalogo de tareas de VisBench.

Su relevancia es metodologica mas que aplicada. En lugar de ofrecer un modelo de produccion, sirve como instrumento de evaluacion reproducible: permite comparar que representaciones de un backbone preservan informacion geometrica de bajo nivel, con protocolo y metricas estandarizadas. El repositorio ocupa 0.0 GB, lo que confirma que solo contiene los pesos de la cabeza y no el backbone completo.

El uso esta estrictamente acoplado a `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`. La propia model card advierte de que cargar los pesos contra otro backbone o con otro pooling se rechaza, porque el fallo seria silencioso: las formas coincidirian y el resultado seria plausible pero incorrecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cabeza de sondeo lineal sobre backbone congelado `dinov2_vitb14` (ViT-B/14 de DINOv2) |
| Parametros totales | no disponible (solo se indica `hidden_dim: 512` para la cabeza; el backbone no se distribuye en este repo) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen segun backbone, clave de backbone `dinov2/dinov2_vitb14/224/7764ea0f912e`, 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (cargado mediante `visbench.hub.load_probe_from_hub`; el repo ocupa 0.0 GB) |

Metadatos adicionales declarados en la model card:

| Campo | Valor |
|---|---|
| Backbone | `dinov2_vitb14` |
| Backbone key | `dinov2/dinov2_vitb14/224/7764ea0f912e` |
| Tarea | `orientation` (`low_level`) |
| Pooling | `mean` |
| Modo de caracteristicas | `dense_only` |
| Capas | `None` |
| Libreria | `visbench` |
| Tags | `visbench`, `probing`, `orientation` |

## Arquitectura y entrenamiento

La cabeza es un modulo lineal con dimension oculta de 512 (`head: linear`, `hidden_dim: 512`) que opera sobre caracteristicas de `dinov2_vitb14` extraidas con pooling de media y en modo `dense_only`, sin seleccion de capas (`layers: None`). Sobre esas caracteristicas se aplica normalizacion L2 (`activation: l2_normalize`) y estandarizacion (`standardize: True`).

El ajuste se realizo durante 10 epocas con `adamw`, tasa de aprendizaje 0.0005, `weight_decay` 0.0001, `batch_size` 8 y 1.5 epocas de warmup. La funcion de perdida es `coherence_weighted_angular`, dentro del protocolo `visbench_structure_tensor_orientation_regression+std`. No se menciona el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un problema de regresion geometrica, no se describe ningun ajuste por preferencias.

## Capacidades

- Regresion de orientacion sobre imagenes: predice un angulo de orientacion a partir de la representacion de la imagen, evaluado con metricas angulares.
- Analisis de caracteristicas de un backbone congelado: cuantifica cuanta informacion de orientacion transportan las representaciones de `dinov2_vitb14`.
- Evaluacion estandarizada: el protocolo y las metricas siguen la especificacion de VisBench, lo que permite comparaciones entre cabezas y backbones.
- Verificacion de compatibilidad en carga: rechaza pesos cargados contra un backbone o un pooling distintos de los usados en el ajuste.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento. No hay vision generativa ni salida de audio.

## Casos de uso

- Auditoria de representaciones en investigacion: cargar la cabeza con `load_probe_from_hub` sobre `dinov2_vitb14` y medir el error angular para documentar que informacion geometrica de bajo nivel esta disponible en las caracteristicas congeladas.
- Comparativa de backbones en un pipeline de analisis de imagen: usar esta cabeza como referencia fija y contrastar sus metricas con cabezas equivalentes ajustadas sobre otros backbones o con otros esquemas de pooling.
- Control de calidad de extractores de caracteristicas: detectar regresiones al cambiar pooling o modo de caracteristicas, ya que la carga se rechaza explicitamente cuando la configuracion no coincide.
- Reproducibilidad de experimentos: replicar el ajuste con los hiperparametros publicados (`epochs: 10`, `lr: 0.0005`, `batch_size: 8`, `loss: coherence_weighted_angular`) para validar resultados en un entorno propio.
- Docencia y formacion en sondeo lineal: ejemplo minimo y bien documentado de una cabeza lineal con estandarizacion y normalizacion L2 sobre caracteristicas preextraidas.
- Baseline en tareas de orientacion geometrica: punto de partida cuantificado (error de orientacion de 23.1510 y RMSE de 34.1136) antes de entrenar un cabezal especifico para un dominio concreto.

## Benchmarks y rendimiento

Metricas publicadas en la model card. Se distingue entre las metricas de la cabeza (`d1`, `d2`, `median`, `orientation_error`, `rmse`) y las de techo (`ceiling_*`), que el autor reporta como referencia.

| Metrica | Valor | Metrica de techo | Valor |
|---|---|---|---|
| `d1` | 0.4878 | `ceiling_d1` | 0.7321 |
| `d2` | 0.6533 | `ceiling_d2` | 0.8652 |
| `median` | 12.5251 | `ceiling_median` | 4.7792 |
| `orientation_error` | 23.1510 | `ceiling_orientation_error` | 11.0211 |
| `rmse` | 34.1136 | `ceiling_rmse` | 19.7928 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo de la cabeza ocupa 0.0 GB; la memoria real la determina el backbone `dinov2_vitb14`, cuyos pesos no se distribuyen en este repositorio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser un ViT-B/14 con entrada de 224 px, el perfil de memoria es el de cualquier ViT-B/14; el autor no publica cifras.
- Cabe en GPU de consumo: no disponible como dato del autor. No se declara requisito minimo de GPU.
- Opciones de despliegue: carga mediante la libreria `visbench`, con `visbench.get_backbone("dinov2_vitb14")` y `visbench.hub.load_probe_from_hub(...)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; no son aplicables a una cabeza de regresion sobre un modelo de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto o entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `turhancan97/visbench-orientation-dinov2_vitb14` | cabeza de sondeo lineal | `dinov2_vitb14` congelado | 224 px (entrada del backbone) | `orientation_error` 23.1510; `rmse` 34.1136; `median` 12.5251 | no disponible | Hugging Face, libreria `visbench` |
| Cabezas VisBench sobre otros backbones | cabeza de sondeo | otros backbones compatibles con VisBench | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| `dinov2_vitb14` sin cabeza | backbone de vision | ViT-B/14 | 224 px | no aplica (no produce salida de orientacion) | no disponible | Hugging Face (modelo de DINOv2) |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado a `dinov2_vitb14` con `pooling=mean` y `feature_mode=dense_only`. Cualquier otra combinacion se rechaza en la carga.
- Riesgo de fallo silencioso si se fuerza la carga con configuracion distinta: el autor advierte de que las formas coincidirian y la salida seria plausible pero erronea.
- Sesgos conocidos: no se documentan en la model card; al derivarse de `dinov2_vitb14`, los sesgos del backbone son heredados, sin analisis publicado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de sobreinterpretacion de una metrica de regresion aislada como medida general de calidad del backbone.
- Dominio de la tarea limitado a orientacion (`low_level`); no cubre otras tareas de percepcion.
- Los valores publicados corresponden a un unico protocolo de evaluacion; la diferencia entre metricas de cabeza y techo (por ejemplo, `rmse` 34.1136 frente a `ceiling_rmse` 19.7928) indica un margen amplio de mejora y sugiere que la cabeza no agota la informacion presente en las caracteristicas.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial.
- Repositorio sin descargas ni likes en el momento de la consulta y sin pipeline declarado; soporte y mantenimiento no garantizados.
- Datos de entrenamiento, idioma y requisitos de hardware ausentes: cualquier plan de produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turhancan97/visbench-orientation-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
