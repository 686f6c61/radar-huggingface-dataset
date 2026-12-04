# PINNeAPPle-Labs/windfarm-fno

## Resumen

`windfarm_fno` es un modelo surrogate basado en un operador neuronal de Fourier (FNO2d) desarrollado por PINNeAPPle-Labs dentro de su zoo de modelos físicos. Su función es predecir el plano de velocidad estacionario en dos dimensiones (componentes streamwise `u` y crosswind `v`) de un parque eólico a partir de la disposición de las turbinas y la velocidad del viento incidente. Sustituye una simulación CFD completa por una pasada forward de una red de 99.234 parámetros, con un coste de inferencia declarado de 0,029 segundos.

El modelo es deliberadamente compacto: anchura 16, 8 modos en cada dimensión, tres bloques FNO y una rejilla de salida de 50x50 celdas. No pretende ser una réplica de la arquitectura PI-DeepWFLO de los autores originales ni un reemplazo de CFD, sino una línea base de campo a resolución gruesa validada contra el archivo público de CFD PI-DeepWFLO (doi:10.5281/zenodo.15809637) sobre 16 disposiciones no vistas durante el entrenamiento.

Es relevante ahora porque ejemplifica una tendencia creciente: publicar modelos físicos pequeños y auditables con trazabilidad explícita de sus métricas, checks de validez de entrada y un estado de confianza declarado (en este caso REVIEW, con cobertura del 0% porque el archivo de referencia no está incluido en el repositorio). Para desarrolladores e investigadores es útil como referencia de cómo empaquetar un surrogate físico con sus salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FNO2d (Fourier Neural Operator 2D) |
| Parametros totales | 99.234 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada tabular de disposición de turbinas + velocidad) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en safetensors/`weights.pt`) |
| Idiomas soportados | no disponible (no aplica; modelo físico, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | `weights.pt` (state_dict PyTorch, `torch.load(weights_only=True)`) y safetensors |

Parámetros adicionales de arquitectura: `in_channels=2`, `out_channels=2`, `width=16`, `modes1=8`, `modes2=8`, `layers=3`, `use_grid=true`, `padding=5`. Rejilla de salida: 50x50. Rango de validez de coordenadas de turbina: píxeles [0, 399] sobre el recorte de 400x400.

## Arquitectura y entrenamiento

La arquitectura es un FNO2d de tres bloques con anchura 16 y 8 modos truncados en cada dimensión espacial, más una rejilla de coordenadas (`use_grid=true`) y padding de 5. La entrada son las coordenadas en píxeles de los rotores de las turbinas sobre un recorte de 400x400 y la velocidad incidente en m/s; la salida es el plano de velocidad en una rejilla de 50x50 celdas, con las componentes `u` y `v` en m/s. El modelo aplica normalización de entradas y desnormalización de salidas, y realiza comprobaciones de rango de validez y de física en cada consulta.

El entrenamiento se realizó sobre el archivo público de CFD PI-DeepWFLO (doi:10.5281/zenodo.15809637), con un reparto de 95 casos de entrenamiento, 16 de validación y 16 de test, identificados por sus `case_ids`. El coste de entrenamiento declarado es de 12,42 segundos, lo que confirma que se trata de un ajuste ligero sobre datos precalculados, no de un entrenamiento desde cero sobre simulación acoplada. No se documenta el número de tokens ni composición de dataset en el sentido de modelos lingüísticos, ni se menciona RLHF/DPO (no aplica). La innovación destacable es el empaquetado con checks de física y validez integrados en la librería `pinneapple`, además de la exportación a ONNX que incluye pre y post-procesado pero no los checks.

## Capacidades

- Predicción de campos de velocidad estacionarios 2D (`u_m_s`, `v_m_s`) en parques eólicos a partir de la disposición de turbinas y la velocidad incidente.
- Evaluación de disposiciones arbitrarias dentro del rango de validez (píxeles de turbina en [0, 399], régimen estacionario 2D).
- Comprobación automática de rango de validez de entradas (`model.in_range`) con aviso cuando la consulta cae fuera.
- Checks de física integrados en la inferencia (la model card los menciona sin detallar su contenido).
- Exportación a ONNX con pre y post-procesado incluidos (sin los checks).
- Validación reproducible de métricas de la model card mediante `pp.zoo.validate` y `pp.zoo.evaluate`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Exploración rápida de disposiciones de parque eólico: dado un layout candidato y una velocidad incidente, obtener en milisegundos un plano de velocidad aproximado para descartar configuraciones antes de lanzar CFD completo.
- Prototipado de pipelines de optimización de layout: usar el surrogate como función objetivo barata dentro de un bucle de optimización, reservando la simulación CFD para las mejores candidatas.
- Docencia y divulgación de operadores neuronales: el modelo es lo bastante pequeño (99.234 parámetros, 12 s de entrenamiento) para inspeccionarlo, reentrenarlo y analizarlo en un cuaderno.
- Validación de infraestructura de surrogates físicos: sirve como caso de prueba para verificar que un pipeline de despliegue (carga de pesos, normalización, checks de validez) funciona extremo a extremo.
- Benchmarking de métodos surrogate: línea base reproducible contra la que comparar FNOs más grandes o arquitecturas alternativas sobre el mismo archivo PI-DeepWFLO.
- Integración en herramientas de análisis de estelas a resolución gruesa: estimar la estela agregada de una disposición para informes preliminares, con la advertencia de que no es una afirmación de AEP (producción anual de energía).
- Demo interactiva en navegador: el Space del zoo permite evaluar entradas propias y ver los checks de física sin instalar nada.

## Benchmarks y rendimiento

Métricas declaradas en la model card, medidas por el estudio sobre 16 disposiciones no vistas (archivo Zenodo, no incluido en el repositorio):

| Metrica | Valor |
|---|---|
| u_rmse_m_s | 0,3081 |
| v_rmse_m_s | 0,2017 |
| u_r2 | 0,9882 |
| wake_u_rmse_m_s | 0,6825 |
| wake_cells_fraction | 0,1007 |
| Spearman (potencia proxy, 16 layouts) | 0,903 |
| Top-3 layouts coincidentes | 1 de 3 |

Coste declarado: 12,42 s de entrenamiento, 0,029 s de inferencia. No se han publicado comparaciones con otros surrogates en la información disponible. El propio autor advierte que la potencia downstream es un proxy y que el resultado de Spearman no constituye una afirmación de AEP.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene 99.234 parámetros y opera sobre rejillas de 50x50, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch (RTX 3060, RTX 4090, A100, H100); el cuello de botella no es el cómputo sino la latencia de carga y el pre/post-procesado.
- Cabe en CPU sin problema; también en GPUs integradas y en el navegador vía el Space del zoo.
- Opciones de despliegue: librería `pinneapple` (`pp.zoo.load`), exportación ONNX (con pre/post-procesado, sin checks), y el Space de demostración para evaluación interactiva. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,029 s por inferencia declarados; no se especifica throughput en lote.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor indica que no es la arquitectura PI-DeepWFLO de los autores originales y que no sustituye a CFD, pero no ofrece métricas de otras alternativas. Comparativa: no disponible.

## Limitaciones y advertencias

- No es la arquitectura PI-DeepWFLO de los autores originales ni un reemplazo de CFD: es una línea base de campo a resolución gruesa (rejilla 50x50).
- Los campos de referencia del archivo Zenodo (doi:10.5281/zenodo.15809637) no están incluidos en el repositorio; las métricas de la model card son valores medidos por el estudio, no recalculados por el autor del modelo.
- Estado de confianza declarado: REVIEW, con cobertura del 0% (por debajo del mínimo del 60% exigido por el zoo). Se publica pese a REVIEW por ser de la categoría experimental.
- La potencia downstream es un proxy: Spearman 0,903 sobre 16 disposiciones, pero solo 1 de 3 layouts top coincidió; no es una afirmación de AEP.
- Rango de validez restringido: píxeles de turbina en [0, 399], régimen estacionario 2D, rejilla de 50 celdas. Consultas fuera de rango generan aviso.
- No apto para inferencia alojada en el Hub (`inference: false`); requiere la librería `pinneapple` para aplicar checks y normalización.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas, visión, tool calling ni agentes.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de validación independiente de las métricas desaconseja su uso en producción sin recalcular los checks sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PINNeAPPle-Labs/windfarm-fno
- Repositorio PINNeAPPle: https://github.com/PINNeAPPle-Labs/PINNeAPPle
- Demo del zoo (Space): https://huggingface.co/spaces/PINNeAPPle-Labs/zoo-demo
- Archivo de referencia CFD PI-DeepWFLO: doi:10.5281/zenodo.15809637
