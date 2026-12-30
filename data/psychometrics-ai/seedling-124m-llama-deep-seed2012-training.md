# psychometrics-ai/seedling-124m-llama-deep-seed2012-training

## Resumen

seedling-124m-llama-deep-seed2012-training es un repositorio de estado de entrenamiento (checkpoint de reanudacion) del modelo de lenguaje seedling-124m-llama-deep-seed2012, desarrollado por psychometrics-ai dentro de una familia de modelos denominada Seedling. No es un modelo listo para inferencia en sentido estricto, sino un paquete que permite continuar el entrenamiento desde el paso 76.293, con pesos, estado del optimizador AdamW, posicion del cargador de datos y estado del generador aleatorio.

El modelo pertenece a la categoria de transformers decoder-only de tipo Llama con aproximadamente 124 millones de parametros, entrenado sobre un flujo de datos de 40.000 millones de tokens derivado de FineWeb-mix. Su relevancia reside en el enfoque de investigacion: el proyecto documenta de forma exhaustiva la dinamica del entrenamiento (perdida, tasa de aprendizaje, norma del gradiente, rendimiento, evaluaciones de validacion y resumenes de atencion cada 250 pasos), lo que lo convierte en un recurso util para estudiar el aprendizaje de LLMs.

Cada checkpoint se verifico mediante un proceso de conversion documentado, y la configuracion incluye semillas explicitas (init-seed 2012, data-seed 1974, train-seed 1974, sample-seed 1974). Los idiomas soportados se limitan al ingles y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (no disponible: configuracion exacta de capas y cabezas) |
| Parametros totales | 124 millones (aprox., segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch (`latest.pt`, requiere `torch.load(path, weights_only=False)`); los pesos de inferencia del modelo base en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura corresponde a una variante "llama-deep" de tipo transformer decoder-only. No se especifica en la informacion disponible el numero de capas, dimensiones ni atencion exacta. El entrenamiento se realizo sobre 40.000 millones de tokens construidos con el script `tokenization.py` a partir de FineWeb-mix con versiones de dataset fijadas (pinned dataset versions), garantizando reproducibilidad del flujo de datos. El optimizador es AdamW y se entrenaron 76.293 pasos, con evaluaciones de perdida de validacion cada 250 pasos.

Una innovacion relevante del proyecto es la instrumentacion exhaustiva: se registra en `metrics.jsonl` la perdida de entrenamiento, la tasa de aprendizaje, la norma del gradiente y el throughput por paso; en `evals.jsonl` la perdida de validacion por posicion con muestras de texto; y en `run/attention/` resumenes de atencion cada 250 pasos. No se indica en la informacion disponible si hubo RLHF, DPO o cualquier fase de ajuste posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles, condicionada por el entrenamiento sobre datos de tipo FineWeb.
- Capacidad de reanudacion exacta del entrenamiento: pesos, estado de AdamW, posicion del data loader y RNG.
- Registro de metricas y evaluaciones para analisis de trayectoria de aprendizaje.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni otras modalidades.
- Capacidades multilingues limitadas al ingles, segun el campo `language: en`.

## Casos de uso

- Investigacion academica sobre psicometria de LLMs: el estado de entrenamiento y las metricas por paso permiten analizar como emergen las capacidades a lo largo del tiempo.
- Reproducibilidad de experimentos: con semillas explicitas y versiones fijadas de dataset se puede reconstruir exactamente el entrenamiento.
- Extension del preentrenamiento: reanudar desde el paso 76.293 para continuar con mas tokens, ajustar la tasa de aprendizaje o cambiar la mezcla de datos.
- Estudio de la atencion: los resumenes de atencion cada 250 pasos permiten analizar patrones de atencion a lo largo del entrenamiento.
- Comparativa de arquitecturas: la familia Seedling incluye modelos gpt2 y llama-deep, lo que permite comparar arquitecturas con datos y semillas comunes.
- Ensenanza de ingenieria de ML: los scripts de tokenizacion y entrenamiento documentan un flujo completo de preentrenamiento reproducible.

- Analisis de robustez a semillas: al mantener data-seed y train-seed constantes (1974) mientras se varia init-seed (2012), el proyecto facilita estudiar sensibilidad a la inicializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio de estado de entrenamiento es de 1,5 GB; la inferencia del modelo de 124M en precision completa requiere aproximadamente 0,5 GB de pesos mas activaciones, pero no se confirma en la ficha.
- GPU recomendadas: no disponible. Un modelo de 124M es apto para GPU de consumo como RTX 3060 o 4090, pero el autor no publica estimaciones.
- Cabe en GPU consumer: previsiblemente si, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria indicada en el repositorio); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-124m-llama-deep-seed2012 | 124M (aprox.) | no disponible | MIT | Hugging Face (modelo base y este estado de entrenamiento) |
| seedling-124m-gpt2-training | 124M (aprox.) | no disponible | MIT (comun al proyecto) | Hugging Face |
| GPT-2 124M (referencia) | 124M | 1.024 tokens | MIT | Hugging Face |

La comparativa con modelos externos no esta documentada en la informacion proporcionada; las alternativas de la misma categoria (modelos de 124M tipo Llama o GPT-2) resultan comparables por tamano, pero no hay datos de rendimiento disponibles.

## Limitaciones y advertencias

- Repositorio de estado de entrenamiento: `latest.pt` es un checkpoint de reanudacion, no el modelo para inferencia. Para usar el modelo hay que cargar el repositorio base.
- Requiere `torch.load(path, weights_only=False)`; el archivo puede contener objetos Python y no es seguro cargarlo de fuentes no confiables. Solo debe usarse con confianza en el origen.
- La informacion disponible no documenta la longitud de contexto, lo que es critico para aplicaciones de prompt largo.
- Solo ingles; no hay constancia de capacidades multilingues.
- Al ser un modelo de 124M entrenado en datos web (FineWeb), es previsible un riesgo alto de alucinacion y sesgos, aunque no hay evaluaciones publicadas.
- No hay benchmarks publicados que permitan validar el rendimiento en tareas reales.
- Sin documentacion de soporte de tool calling ni trabajo en produccion; el objetivo declarado es la investigacion psicometrica del entrenamiento.
- La licencia MIT permite uso comercial, pero no hay datos para evaluar si el modelo es apto para produccion.

## Enlaces

- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012-training
- Repositorio del modelo base: https://huggingface.co/psychometrics-ai/seedling-124m-llama-deep-seed2012
- Repositorio de datos compartidos: https://huggingface.co/psychometrics-ai/seedling-124m-gpt2-training
- Codigo del proyecto: https://github.com/mistr3ated/ai-psychometrics/tree/main/part2-how-llms-learn/seedling/llama-deep/seedling-124m-llama-deep-seed2012
