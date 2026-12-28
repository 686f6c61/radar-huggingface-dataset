# scrollprize/fiber_winding_distance_classifier

## Resumen

`fiber_winding_distance_classifier` es un clasificador ligero, publicado por el proyecto Scroll Prize, que predice cuántas vueltas de papiro (windings) hay entre dos fibras de papiro rastreadas en un cruce. Se trata de un modelo de cabeceras MLP entrenadas sobre características extraídas de un backbone de embeddings de volumen (`g256_compassrope_qknorm_step_781000`), no de un modelo generativo. El modelo resuelve un problema concreto del pipeline de desenrollado virtual de volúmenes: estimar la distancia entre fibras para resolver la geometría cosida del rollo.

Es relevante porque forma parte de la cadena de herramientas abiertas de Scroll Prize (`villa`), y permite convertir cruces de fibras anotados en etiquetas de distancia (0, 1, 2, 3 o «4 o más») con una precisión retenida de entre el 88,3 % y el 91,6 % según la cabecera y el tipo de cruce. El modelo está orientado a cruces perpendiculares y paralelos en los que las fibras vertical y horizontal se cruzan o pertenecen a la misma familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP por cabecera sobre características agrupadas (pooled) de un embedding congelado de CT (backbone `scrollprize/g256_compassrope_qknorm_step_781000`), nivel de volumen 2 |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación, no de lenguaje) |
| Tipos de cuantización | No disponible (pesos `heads.pt`; sin cuantizaciones publicadas) |
| Idiomas soportados | No aplica (tarea de visión/volumen 3D) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`heads.pt` por carpeta y cabecera) más `report.json` por carpeta |

## Arquitectura y entrenamiento

El repositorio se organiza en dos carpetas, `perpendicular/` (fibra horizontal cruzando otra vertical, con cabeceras `hv` y `vh`) y `parallel/` (dos fibras de la misma familia, con cabeceras `h` y `v`). Cada carpeta contiene `heads.pt` con los pesos, las clases, la ventana de pooling y los pools, además de `report.json` con el informe de test retenido. Cada cabecera es un MLP que toma características agrupadas desde un embedding congelado del escaneo CT a lo largo de las dos fibras y de la línea que las une; el backbone de características es `scrollprize/g256_compassrope_qknorm_step_781000`, calculado con `dinovol_2.eval.embed_volume` a nivel 2 de volumen.

Los datos de entrenamiento proceden de cruces de fibras de PHerc0332 y PHercParis4 con vueltas (windings) ya resueltas. La evaluación se realizó sobre 1.000 cruces por clase y cabecera, midiendo exactitud global y recall por clase (clases 0, 1, 2, 3 y «4 o más»). No se detallan en la información disponible el número de pasos de entrenamiento, la función de pérdida, el tamaño de los datos de validación ni si hubo etapas de ajuste posteriores más allá del entrenamiento de las cabeceras.

## Capacidades

- Clasificación de cruces de fibras en cinco clases discretas de distancia de vueltas: 0, 1, 2, 3 y «4 o más».
- Distinción de orientación del cruce: cabeceras `hv`/`vh` para cruces perpendiculares y `h`/`v` para cruces paralelos.
- Extracción de características a partir de embeddings de volumen CT (dos fibras y la línea que las une) mediante `dinovol_2`.
- Compatibilidad con ejecución en GPU (`--device cuda:0`) y agrupación acelerada en GPU (`--gpu-pooling`).
- Generación de predicciones en formato NumPy (`--out *.npz`) para su uso en pipelines de desenrollado.
- Integración con las herramientas de anotación de cruces de `vesuvius.neural_tracing.fiber_trace_3d` (`fiber_winding_labels --order sign`).
- No soporta tool calling, agentes, generación de texto ni capacidades multimodales de lenguaje; el alcance es estrictamente de clasificación sobre volúmenes CT.

## Casos de uso

- Resolución del grafo de fibras en el pipeline de desenrollado: usar las predicciones de distancia en `winding` para fijar las restricciones de vueltas entre fibras y resolver la geometría del rollo.
- Etiquetado automático de cruces en nuevos volúmenes de escaneo: ejecutar las cabeceras sobre listados de cruces generados con `fiber_winding_labels` para obtener etiquetas de distancia sin revisión manual.
- Segmentación de rollos carbonizados: aplicar el clasificador a cruces ya trazados de PHerc0332, PHercParis4 y escaneos análogos para acelerar el análisis de la topología del papiro.
- Validación de trazas manuales: comparar las distancias predichas frente a las distancias conocidas en cruces de referencia para detectar errores en el trazado de fibras.
- Integración en pipelines de investigación con GPU: procesar lotes de cruces en caché (`<cache>`) mediante `infer_crossings`, aprovechando `--gpu-pooling` para reducir el coste de extracción de características.
- Benchmarking de representaciones de volumen: usar las cabeceras como sonda (probe) para comparar la calidad de embeddings de distintos backbones en la tarea de distancia entre fibras.
- Reentrenamiento o ajuste fino de cabeceras: reutilizar la estructura `heads.pt` y el formato `report.json` para evaluar nuevas cabeceras sobre los mismos cruces de referencia.

## Benchmarks y rendimiento

Exactitud en test retenido (1.000 cruces por clase y cabecera) y recall por clase 0, 1, 2, 3, 4+:

| Cabecera | Exactitud | Recall clase 0 | Recall clase 1 | Recall clase 2 | Recall clase 3 | Recall clase 4+ |
|---|---|---|---|---|---|---|
| perpendicular `hv` | 91,6 % | 96,2 % | 94,1 % | 90,4 % | 87,3 % | 90,0 % |
| perpendicular `vh` | 88,3 % | 97,7 % | 92,3 % | 87,8 % | 82,0 % | 81,5 % |
| parallel `h` | 88,8 % | 98,5 % | 94,1 % | 89,5 % | 81,0 % | 81,0 % |
| parallel `v` | 91,6 % | 98,5 % | 93,8 % | 92,0 % | 85,8 % | 88,2 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible a nivel de memoria del modelo; el coste real depende del backbone de embeddings de volumen CT y del tamaño de los volúmenes, no de las cabeceras MLP.
- GPU recomendadas: la documentación muestra ejecución en CUDA (`--device cuda:0`); no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Inferencia en GPU de consumo: no confirmado en la información disponible; el coste de memoria lo determina la extracción de embeddings de volumen, no el clasificador.
- Opciones de despliegue: script de inferencia propio `dinovol_2.winding.infer_crossings` (compatible con `--gpu-pooling` y caché local); descarga mediante `hf download scrollprize/fiber_winding_distance_classifier`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables de clasificación de distancias de vueltas entre fibras ni referencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; conviene verificar las condiciones de uso comercial antes de integrar el modelo en productos.
- Entrenado únicamente con cruces de PHerc0332 y PHercParis4 con vueltas resueltas; el rendimiento en otros rollos o en volúmenes CT con características distintas no está garantizado.
- La precisión cae en las clases superiores: el recall de las clases 3 y «4 o más» oscila entre el 81,0 % y el 90,0 %, por lo que los cruces densos pueden etiquetarse erróneamente como clases inferiores.
- No predicción del número exacto por encima de 3: la clase «4 o más» agrupa todas las distancias mayores, lo que limita su uso cuando se necesita resolver la distancia exacta.
- Dependencia fuerte del backbone de embeddings (`g256_compassrope_qknorm_step_781000`) y de las herramientas `dinovol_2` y `vesuvius`; cambios de versión o de nivel de volumen pueden alterar los resultados.
- Es un componente de un pipeline experimental de desenrollado; los errores de clasificación se propagan al grafo de vueltas y pueden invalidar la reconstrucción.
- No aplica a tareas de lenguaje, generación de texto ni a datos no volumétricos.

## Enlaces

- Hugging Face: https://huggingface.co/scrollprize/fiber_winding_distance_classifier
- Backbone de embeddings: https://huggingface.co/scrollprize/g256_compassrope_qknorm_step_781000
- Repositorio villa (Scroll Prize): https://github.com/ScrollPrize/villa
- Documentación del pipeline: `vesuvius/docs/wgraph-unwrap-pipeline.md` (dentro del repositorio villa)
