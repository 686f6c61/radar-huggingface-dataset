# psychometrics-ai/seedling-326m-a124m-moe-seed2012-training

## Resumen

`seedling-326m-a124m-moe-seed2012-training` es el estado de entrenamiento (checkpoint reanudable) del modelo de lenguaje `seedling-326m-a124m-moe-seed2012`, desarrollado por el usuario `psychometrics-ai` dentro del proyecto Seedling, un conjunto de modelos de escala reducida orientados a experimentos de psicometria y estudio del aprendizaje de LLM. No es un modelo listo para inferencia: contiene los pesos, el estado del optimizador AdamW, la posicion del data-loader y el estado del generador aleatorio necesarios para reanudar el entrenamiento desde el paso 76.293.

El modelo base es una arquitectura MoE (mixture of experts) de tipo transformer con 326 millones de parametros totales y 124 millones activos por token, entrenada sobre un flujo de datos de tipo FineWeb-mix de 40.000 millones de tokens. Su relevancia es fundamentalmente metodologica: al publicar el estado completo de entrenamiento junto con metricas por paso, evaluaciones de validacion cada 250 pasos y resumenes de atencion, permite reproducir y auditar el proceso de entrenamiento, algo poco habitual en modelos de este tamano.

La licencia MIT y el soporte en la libreria `transformers` lo hacen facilmente reutilizable, aunque su proposito principal es la investigacion sobre dinamica de entrenamiento y no el despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 326M |
| Parametros activos | 124M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`latest.pt`, cargado con `torch.load(..., weights_only=False)`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con capas de mezcla de expertos (MoE), con 326 millones de parametros totales de los que 124 millones se activan por token. El entrenamiento se realizo sobre un flujo de datos de 40.000 millones de tokens construido a partir de `fineweb-mix` con versiones de dataset fijadas (pinned), lo que permite reconstruir exactamente el flujo original mediante el script `tokenization.py`.

El checkpoint corresponde al paso 76.293 de entrenamiento e incluye el estado completo de AdamW, la posicion del data-loader y el estado aleatorio, lo que permite una reanudacion determinista. El repositorio de entrenamiento incluye ademas el registro de hiperparametros y semillas (`run/run.json`), metricas por paso de perdida, learning rate, norma del gradiente y throughput (`run/metrics.jsonl`), evaluaciones de validacion cada 250 pasos con perdida por posicion y muestras de texto (`run/evals.jsonl`), resumenes de atencion cada 250 pasos (`run/attention/`) y verificaciones de conversion de cada checkpoint (`run/verification/`). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Razonamiento basico y modelado de lenguaje a escala reducida (326M totales, 124M activos).
- Reanudacion de entrenamiento desde el paso 76.293 con estado completo de optimizador y data-loader.
- Trazabilidad experimental: metricas por paso, evaluaciones periodicas, resumenes de atencion y verificaciones de conversion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Soporte multilingue limitado al ingles segun la metadata del repositorio.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento de MoE: el estado completo permite reanudar el entrenamiento y estudiar la evolucion de la perdida, la norma del gradiente y el throughput paso a paso usando `run/metrics.jsonl`.
- Analisis de atencion y representaciones internas: los resumenes de atencion cada 250 pasos (`run/attention/`) permiten estudiar como evolucionan los patrones de atencion a lo largo del entrenamiento.
- Reproducibilidad de experimentos: al fijar versiones de dataset y semillas (2012 para inicializacion, 1974 para datos, entrenamiento y muestreo), se puede reconstruir el flujo de 40.000 millones de tokens y replicar el run.
- Estudios psicometricos de modelos: el proyecto Seedling esta orientado a psicometria de IA, por lo que el modelo sirve como sujeto de pruebas controladas con semillas conocidas.
- Experimentos de eficiencia MoE: con 124M parametros activos sobre 326M totales, es util para medir el impacto de la esparsidad en calidad y coste computacional en modelos pequenos.
- Validacion de pipelines de conversion: el directorio `run/verification/` documenta la comprobacion de conversion de cada checkpoint, util para desarrollar y probar herramientas de serializacion de pesos.
- Base para fine-tuning academico: al ser un modelo pequeno con licencia MIT, puede adaptarse a tareas especificas de investigacion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 326M parametros totales en precision completa (fp32) serian aproximadamente 1,3 GB de pesos, y en fp16/bf16 unos 0,65 GB, sin contar el estado del optimizador que solo es necesario para reanudar entrenamiento.
- El repositorio ocupa 4,0 GB, coherente con pesos mas estado de AdamW en el checkpoint `latest.pt`.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer con 8 GB o mas de VRAM deberia poder cargar los pesos en fp16, aunque no se documenta ningun requisito oficial.
- Cabe en GPU consumer: previsiblemente si, aunque no hay datos oficiales.
- Opciones de despliegue: libreria `transformers` (pipeline `text-generation`); no se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el repositorio incluye throughput por paso en `run/metrics.jsonl`, pero no se proporcionan valores concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2012 | 326M totales / 124M activos | no disponible | MIT | Hugging Face (checkpoint de entrenamiento) |
| seedling-124m-gpt2 | 124M | no disponible | no disponible | Hugging Face (repositorio de datos compartido) |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos MoE de escala similar en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio contiene un estado de entrenamiento, no un modelo listo para inferencia; la propia model card indica que para usar el modelo debe cargarse el repositorio del modelo (`seedling-326m-a124m-moe-seed2012`).
- `latest.pt` es un archivo PyTorch que requiere `torch.load(path, weights_only=False)`, lo que implica ejecutar codigo de deserializacion no restringido; debe cargarse solo desde fuentes de confianza.
- Solo soporta ingles segun la metadata; no hay informacion sobre calidad en otros idiomas.
- No hay datos publicados de benchmarks, por lo que no puede evaluarse su calidad frente a alternativas.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo de 326M parametros entrenado con 40.000 millones de tokens es previsible una capacidad limitada de razonamiento y factualidad.
- La longitud de contexto no esta documentada.
- La licencia MIT permite uso comercial, pero el modelo esta orientado a investigacion y carece de garantias de robustez para produccion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Repositorio de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012-training
- Modelo base: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2012
- Repositorio de datos compartido: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo del modelo: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/moe/seedling-326m-a124m-moe-seed2012
