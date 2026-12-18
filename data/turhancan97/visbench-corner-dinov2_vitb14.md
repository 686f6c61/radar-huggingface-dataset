# turhancan97/visbench-corner-dinov2_vitb14

## Resumen

`turhancan97/visbench-corner-dinov2_vitb14` no es un modelo generativo ni un backbone de vision, sino una cabeza de sondeo (probe head) entrenada por el usuario turhancan97 dentro del framework VisBench. Su funcion es medir que informacion sobre la tarea `corner` (deteccion de esquinas, clasificada como tarea de bajo nivel) esta contenida en las caracteristicas congeladas del backbone DINOv2 ViT-B/14. Es decir, no se usa para predecir en produccion, sino como instrumento de analisis de representaciones.

El modulo se ajusta sobre features extraidas con `pooling=mean` y `feature_mode=dense_only` del backbone `dinov2_vitb14`, y solo funciona con ese backbone concreto: el cargador rechaza cualquier otra combinacion porque una cabeza entrenada con un pooling distinto produciria formas correctas pero numeros erroneos de forma silenciosa. El repositorio tiene un tamano de 0.0 GB, lo que es coherente con una cabeza lineal pequena (hidden_dim de 512) y no con un modelo completo.

Su relevancia es metodologica: permite reproducir y auditar mediciones de "ceiling" de representaciones visuales con una configuracion de entrenamiento documentada (protocolo `visbench_shi_tomasi_regression+std`, 10 epocas, optimizador AdamW, perdida L1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de sondeo lineal (linear probe) sobre features congeladas de DINOv2 ViT-B/14 |
| Parametros totales | No disponible (cabeza lineal con hidden_dim 512; el backbone no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 224 px segun la clave del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0.0 GB; se carga via `visbench.hub.load_probe_from_hub`) |

## Arquitectura y entrenamiento

La pieza entrenada es una cabeza lineal (`head: linear`) con `hidden_dim: 512` y activacion identidad, ajustada sobre caracteristicas densas de DINOv2 ViT-B/14 con pooling por media. El entrenamiento uso el protocolo `visbench_shi_tomasi_regression+std`, con estandarizacion activada (`standardize: True`), perdida L1, optimizador AdamW, learning rate 0.0005, weight decay 0.0001, batch size 8, 10 epocas y 1.5 epocas de warmup.

El backbone se mantiene congelado y no forma parte de los pesos publicados. La clave de backbone registrada es `dinov2/dinov2_vitb14/224/7764ea0f912e`, con `layers: None` (se usa la salida completa, sin seleccion de capas intermedias). La innovacion relevante no es arquitectonica sino de protocolo: VisBench fija pooling, modo de feature y backbone para que las comparativas entre cabezas sean homogeneas, y valida en carga que la configuracion coincide.

## Capacidades

- Regresion de la tarea `corner` (deteccion de esquinas) a partir de features de DINOv2 ViT-B/14.
- Medicion de "ceiling" de representaciones: cuantifica cuanto de la tarea es linealmente decodificable desde las features congeladas.
- Integracion con el ecosistema VisBench mediante `visbench.get_backbone` y `load_probe_from_hub`.
- Validacion estricta de compatibilidad backbone/pooling/modo de feature en el momento de la carga.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la lectura de features visuales del backbone.

## Casos de uso

- Auditoria de representaciones de DINOv2: cargar la cabeza con `load_probe_from_hub` sobre el backbone `dinov2_vitb14` para obtener la metrica `corner_correlation` y compararla con el `ceiling_corner_correlation` publicado (0.8316), evaluando cuanto margen queda por explotar.
- Reproduccion de experimentos de probing: reentrenar la cabeza con la configuracion documentada (L1, AdamW, lr 0.0005, 10 epocas) y verificar que se alcanzan los valores reportados de MAE (0.4103) y RMSE (0.6607).
- Comparativa entre backbones de vision: usar esta cabeza como referencia fija de la tarea `corner` y contrastar con cabezas equivalentes sobre otros backbones para decidir que extractor conserva mejor la informacion de esquinas.
- Seleccion de pooling y modo de feature: servir como punto de control para demostrar por que cambiar de `mean` a otro pooling invalida la comparacion, dado que el cargador rechaza configuraciones no coincidentes.
- Docencia e investigacion en interpretabilidad: ejemplo minimo y reproducible de sonda lineal sobre features congeladas, con todos los hiperparametros explicitados.
- Control de calidad de pipelines de evaluacion: detectar errores silenciosos de configuracion (pooling o feature mode incorrectos) que de otro modo producirian metricas plausibles pero falsas.

## Benchmarks y rendimiento

Metricas reportadas por el autor en la model card:

| Metrica | Valor |
|---|---|
| `ceiling_corner_correlation` | 0.8316 |
| `ceiling_mae` | 0.2849 |
| `ceiling_rmse` | 0.4940 |
| `corner_correlation` | 0.6861 |
| `mae` | 0.4103 |
| `rmse` | 0.6607 |

No se han publicado resultados comparativos frente a otros modelos o backbones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 0.0 GB y la cabeza es lineal, por lo que el coste dominante es el backbone DINOv2 ViT-B/14 (aproximadamente 86 millones de parametros), que se ejecuta comodamente en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el backbone en precision completa; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para la cabeza.
- Cabe en GPU consumer: si, incluidas GPUs de gama media, ya que el unico componente pesado es el ViT-B/14 congelado.
- Opciones de despliegue: carga mediante la libreria `visbench` (`visbench.hub.load_probe_from_hub`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modulo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada cabezas de sondeo equivalentes de otros autores ni datos comparativos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo funciona con el backbone `dinov2_vitb14` y con `pooling=mean` y `feature_mode=dense_only`; cualquier otra combinacion se rechaza en carga o, si se forzara, produciria resultados incorrectos de forma silenciosa.
- No es un modelo desplegable para prediccion en produccion: es una sonda de evaluacion, no un detector de esquinas entrenado para uso final.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- No se especifican sesgos, dominios de entrenamiento ni composicion del dataset del protocolo `visbench_shi_tomasi_regression+std`.
- Riesgo de alucinacion no aplica (no genera texto), pero si existe riesgo de interpretacion erronea de las metricas si se comparan cabezas con pooling o backbone distintos.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-08-07, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- No hay informacion sobre cuantizacion, formatos de pesos alternativos ni requisitos de version de la libreria `visbench`.

## Enlaces

- Hugging Face: https://huggingface.co/turhancan97/visbench-corner-dinov2_vitb14
- Repositorio VisBench: https://github.com/turhancan97/VisBench
