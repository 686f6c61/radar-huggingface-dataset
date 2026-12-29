# rubenfb23/parametro-golfo-baseline

## Resumen

`parametro-golfo-baseline` es un modelo de generacion de texto basado en GPT denso con 97.638.912 parametros, desarrollado por `rubenfb23` como parte del proyecto abierto Parámetro golfo, orientado a comparar arquitecturas de lenguaje en igualdad de condiciones sobre lenguas ibericas. Cubre castellano, catalan, gallego y euskera, y se distribuye bajo licencia Apache-2.0 en formato GPT-NeoX compatible con `transformers`.

El modelo es un baseline de investigacion, no un asistente alineado: no sigue instrucciones, no tiene modo chat ni entrenamiento con RLHF o DPO. Su relevancia radica en ser la referencia reproducible (semilla fija 101, datos publicos, codigo abierto) contra la que medir variantes arquitectonicas en el mismo presupuesto de computo de 500 millones de tokens.

Con una ventana de contexto de solo 1.000 tokens, 12 capas, ancho 768 y MLP de 3.072, esta pensado para analisis de modelos pequenos y experimentos controlados de scaling, no para despliegues de produccion con requisitos conversacionales o de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT denso (formato GPT-NeoX en transformers), 12 capas, ancho 768, 12 cabezas, MLP 3.072, RoPE, GELU, Pre-LayerNorm, embeddings compartidos |
| Parametros totales | 97.638.912 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF no publicadas oficialmente) |
| Idiomas soportados | Castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 (pesos); datos: ODC-BY (FineWeb-2) y CC BY-SA 4.0 (FineWiki) |
| Formato de pesos | safetensors (repo de 2,0 GB, con checkpoints parciales `ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa en la disposicion GPT-NeoX: 12 capas, dimension de modelo 768, 12 cabezas de atencion, capa feed-forward de 3.072, embeddings de entrada y salida compartidos, normalizacion Pre-LayerNorm con GELU y embeddings posicionales rotatorios (RoPE). El contexto maximo es de 1.000 tokens. El tokenizador no anade tokens especiales y emplea `<eos>` (id 1) como delimitador de documento, por lo que las evaluaciones y generaciones usan `prefix_token_id=1`.

El entrenamiento utilizo las primeras 500.000 filas de `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`), equivalentes a 499.968.000 tokens y 2,93 x 10^17 FLOPs, con una unica semilla (101) y sin alineamiento posterior (sin RLHF, DPO ni SFT). Los datos provienen de FineWeb-2 (ODC-BY) y FineWiki (CC BY-SA 4.0). El repositorio incluye cortes de entrenamiento al 10, 25, 50, 75 y 100 % del computo para trazar curvas de aprendizaje. El codigo de entrenamiento esta en la carpeta `baseline/` del repositorio GitHub del proyecto.

## Capacidades

- Generacion de texto autoregresiva en castellano, catalan, gallego y euskera (modelo base, no afinado para instrucciones).
- Continuacion de texto y modelado de lenguaje: asignacion de probabilidad y perplejidad/BPB sobre documentos en las cuatro lenguas.
- Evaluacion de conocimiento linguistico superficial en tareas de opcion multiple (COPA) mediante `lm-eval`.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo base sin alineamiento.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas a las cuatro lenguas ibericas del dataset; rendimiento decreciente en euskera respecto al castellano segun las metricas publicadas.

## Casos de uso

- Investigacion de scaling laws: el paquete incluye checkpoints al 10, 25, 50, 75 y 100 % del computo, lo que permite medir la curva de BPB frente a tokens vistos y ajustar leyes de escalado en modelos de ~100 M de parametros.
- Comparativa de arquitecturas: sirve como referencia fija (semilla 101, mismos datos y presupuesto de 2,93 x 10^17 FLOPs) para evaluar variantes MoE, SSM o hibridas en las mismas condiciones.
- Estudio de tokenizacion y cobertura linguistica: util para analizar BPB por lengua (castellano, catalan, gallego, euskera) con el examen v1.2 del proyecto y detectar desequilibrios de asignacion de tokens.
- Prototipado de pipelines de modelado de lenguaje: integrable en `transformers` y en text-generation-inference para pruebas de generacion y scoring en entornos de investigacion con contextos cortos (menos de 1.000 tokens).
- Generacion de completados en corpus ibericos: util para tareas de aumento de datos o analisis de fluidez en textos cortos en las cuatro lenguas, siempre con revision humana debido a la falta de alineamiento.
- Docencia y experimentacion didactica: por su tamano (97,6 M de parametros, repo de 2 GB) y su codigo abierto, es adecuado para reproducir un entrenamiento completo de un LLM pequeno en laboratorios academicos.
- Evaluacion de sesgos y toxicidad en modelos base: al no estar alineado, permite estudiar la distribucion cruda de datos web en lenguas minorizadas antes de aplicar filtros o RLHF.

## Benchmarks y rendimiento

BPB en el examen v1.2 (menor es mejor), con `prefix_token_id=1`, lm-eval 0.4.13 y transformers 4.57.6. Ponderado: 0,4 ES + 0,2 CA + 0,2 GL + 0,2 EU.

| Tokens vistos | ES | CA | GL | EU | Ponderado |
|---:|:---:|:---:|:---:|:---:|:---:|
| 50 M | 1,6533 | 1,8592 | 1,9561 | 2,1495 | 1,8543 |
| 125 M | 1,2605 | 1,4199 | 1,4866 | 1,6364 | 1,4128 |
| 250 M | 1,1342 | 1,2703 | 1,3304 | 1,4559 | 1,2650 |
| 375 M | 1,0736 | 1,2014 | 1,2596 | 1,3797 | 1,1976 |
| 500 M | 1,0491 | 1,1735 | 1,2297 | 1,3424 | 1,1688 |

COPA en zero-shot: 52,8 % en castellano, 53,8 % en catalan y 49,2 % en euskera, valores cercanos al azar (50 %) y coherentes con un modelo base de 97,6 M de parametros entrenado solo con 500 M de tokens.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,39 GB solo de pesos (97,6 M x 4 bytes); con activaciones y cache KV para 1.000 tokens, el consumo practico se mantiene por debajo de 1 GB.
- fp16/bf16: unos 0,2 GB de pesos; cuantizacion a 8 bits o 4 bits no esta publicada oficialmente, pero reduciria el peso a ~0,1 GB.
- Cabe en cualquier GPU consumer (GTX 1060 6 GB, RTX 3050, RTX 4090) y en CPU sin problemas; tambien en Apple Silicon.
- Opciones de despliegue: `transformers` (via `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` presente) y endpoints compatibles; no hay ficheros GGUF oficiales para llama.cpp/Ollama, aunque la arquitectura GPT-NeoX es convertible.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y contexto (1.000 tokens) se espera generacion en tiempo real incluso en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|
| parametro-golfo-baseline | 97,6 M | 1.000 | es, ca, gl, eu | Apache-2.0 | BPB ponderado 1,1688; COPA 49-54 % |
| GPT-2 small | 124 M | 1.024 | en (multilingue residual) | MIT | Referencia clasica de tamano similar; sin cobertura especifica de lenguas ibericas |
| GPT-Neo 125M | 125 M | 2.048 | en | MIT | Arquitectura GPT-NeoX similar; sin entrenamiento en ca/gl/eu |
| Otros modelos ibericos pequenos (p. ej. MarIA, ALIA) | desde ~100 M hasta miles de M | variable | es y cooficiales | variable | No disponibles datos comparables en la informacion proporcionada |

La comparativa con modelos especificos de lenguas cooficiales no se puede cerrar con numeros porque no hay resultados publicados en la informacion disponible; la ventaja diferencial de este baseline es la evaluacion conjunta y reproducible en las cuatro lenguas con el mismo presupuesto de computo.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones, no mantiene formato de chat y no es apto para uso directo como asistente.
- Riesgo alto de alucinacion y de generar contenido falso, sesgado u ofensivo: el autor advierte explicitamente de ello al entrenarse con texto web sin filtrado posterior.
- Puede reproducir datos personales presentes en los datos de entrenamiento (FineWeb-2 y FineWiki).
- Contexto muy limitado (1.000 tokens): no admite documentos largos, conversaciones multi-turno extensas ni recuperacion aumentada con pasajes largos.
- Rendimiento desigual por lengua: el BPB en euskera (1,3424) es notablemente peor que en castellano (1,0491), y COPA en euskera esta en el nivel del azar.
- Los pesos son Apache-2.0, pero los datos de entrenamiento conservan sus licencias (ODC-BY para FineWeb-2 y CC BY-SA 4.0 para FineWiki), lo que hay que considerar en redistribuciones derivadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa ni reportes de la comunidad.
- No hay cuantizaciones oficiales publicadas (GGUF, AWQ, GPTQ) ni mediciones de latencia/throughput.
- El tokenizador no anade tokens especiales y requiere iniciar las secuencias con `<eos>` (id 1) para un comportamiento coherente con el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubenfb23/parametro-golfo-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Repositorio del proyecto (codigo y carpeta `baseline/`): https://github.com/cervanteslabs/parametro-golfo
- Carpeta del baseline: https://github.com/cervanteslabs/parametro-golfo/tree/main/baseline
- Revision del dataset usada: `afaac338583a34e7437504a26f2bfb12f7424285`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
