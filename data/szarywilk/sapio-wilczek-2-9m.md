# Szarywilk/SAPIO-WILCZEK-2.9M

## Resumen

SAPIO-WILCZEK-2.9M es un modelo de lenguaje de 2,9 millones de parametros entrenado desde cero por Filip Majchrzak (investigador independiente, Polonia), con arquitectura tipo Llama (LlamaForCausalLM) y licencia Apache 2.0. El modelo se entreno en una unica hebra de CPU durante 8.618 segundos (2,4 horas de CPU) sobre 28,67 millones de tokens de texto en ingles y aritmetica sintetica. El nombre "Wilczek" significa "cachorro de lobo" en polaco.

Se trata de un ejercicio de investigacion reproducible y de bajo coste: demuestra que es posible entrenar un transformer funcional con recursos minimos y publicar todos los artefactos (pesos, codigo de evaluacion, resultados crudos) con un DOI en Zenodo. Es relevante como referencia educativa para entender el pipeline completo de entrenamiento de un modelo de lenguaje, y como punto de partida para experimentos de scaling laws a escala muy reducida.

No obstante, sus capacidades practicas son muy limitadas: con 2,9M de parametros y una ventana de contexto de 256 tokens, el modelo no es apto para tareas de produccion. Su interes es academico y didactico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only): 6 capas, hidden size 192, 6 cabezas de atencion de tamano 32 con 2 cabezas key-value (GQA), MLP SiLU de tamano 448, RMSNorm (eps 1e-6), RoPE (theta 10.000), embeddings atados |
| Parametros totales | 2.927.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (el modelo se publica en float32; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

Datos adicionales del tokenizer: BPE a nivel de byte con 4.096 tokens, con un pre-tokenizer que separa cada digito en su propio token (`Digits(individual_digits=True)`). El token 198 (byte de salto de linea, `Ċ`) actua como end-of-text y padding; la configuracion tambien lo lista como `bos_token_id`, pero no se antepuso ningun token BOS ni en entrenamiento ni en evaluacion.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM con 6 capas, atencion de consulta agrupada (GQA, 6 cabezas query y 2 key-value), MLP con activacion SiLU de tamano 448, normalizacion RMSNorm y embeddings atados entre entrada y salida. Los pesos se almacenan en float32 y suman exactamente 2.927.040 parametros, coincidiendo con el total de tensores de `model.safetensors`.

El entrenamiento consistio en 7.000 pasos x 16 secuencias x 256 tokens = 28.672.000 tokens, muestreados de forma independiente y con reemplazo de tres fuentes: 40% FineWeb-Edu (primeros 60.000 documentos de `sample/10BT/000_00000.parquet`), 40% TinyStories (primeras 60.000 historias) y 20% aritmetica sintetica de `nkthebass/tinybrainbot-3m-math-data` (subconjuntos `math-story` 30%, `math-frames2` 25%, `math-expr` 20%, `math-v8` 15%, `math-neg` 10%; los paquetes `math-am*` no se usaron). Los documentos se concatenan con el token 198 entre ellos, y con probabilidad 0,5 cada ventana comienza al inicio de un documento. En la ejecucion real se midio un 19,96% de ventanas aritmeticas y un 49,85% de ventanas iniciadas al principio de documento.

La optimizacion uso AdamW (betas 0,9 y 0,95, eps 1e-8, weight decay 0,1 solo en matrices), recorte de gradiente a 1,0, warm-up lineal de 100 pasos hasta 2e-3 y decaimiento coseno hasta 2e-4 en el paso 7.000. Perdida de entropia cruzada por siguiente token, en float32, semilla 1, una sola hebra de CPU. Tiempo total: 8.618 segundos de CPU (2,4 horas). No se aplicaron tecnicas de RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Generacion de texto autoregresiva en ingles, con calidad limitada por el tamano (2,9M de parametros).
- Generacion de historias cortas y texto simple, gracias a la mezcla de TinyStories en el entrenamiento.
- Aritmetica basica y expresiones numericas sencillas, por el 20% de datos sinteticos de matemáticas.
- Razonamiento de sentido comun muy basico (evidenciado por resultados por encima del azar en PIQA, aunque modestos).
- Separacion de digitos en tokens individuales, lo que facilita el modelado de numeros.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (solo ingles).
- No tiene modo de pensamiento (thinking), vision, audio ni otras modalidades.
- No dispone de etiquetas think ni modo de razonamiento extendido.

## Casos de uso

- Investigacion educativa sobre entrenamiento desde cero: el modelo sirve como ejemplo completo y reproducible de pipeline de entrenamiento (tokenizer, dataset, hiperparametros, evaluacion) para quien quiera entender como se construye un LLM a escala minima.
- Experimentos de scaling laws a escala reducida: con 2,9M de parametros y 28,7M de tokens, es util para estudiar relaciones entre tamano, datos y perdida en regimenes de muy bajo coste.
- Validacion de infraestructura de evaluacion: el modelo se ha evaluado con lm-evaluation-harness 0.4.13, por lo que puede usarse como caso de prueba para verificar pipelines de evaluacion propios.
- Pruebas de tokenizers con separacion de digitos: su tokenizer con `Digits(individual_digits=True)` es un banco de pruebas para estudiar el efecto de la tokenizacion numerica en modelos pequenos.
- Generacion de texto de relleno en demos y prototipos: para pruebas de integracion de pipelines de `transformers` en CPU donde no se requiere calidad real.
- Benchmark de eficiencia en CPU: al entrenarse e inferirse en una sola hebra de CPU, sirve para medir latencias y throughput en entornos sin GPU.
- Estudio de tecnicas de evaluacion con ventana deslizante: el autor documenta el manejo de respuestas largas en PIQA mediante ventana deslizante de 256 tokens, util como referencia metodologica.

## Benchmarks y rendimiento

Evaluacion zero-shot con lm-evaluation-harness 0.4.13, conjuntos completos, float32, CPU, batch size 8. Todos los valores en porcentaje.

| Tarea | acc | acc_norm | ± stderr (acc_norm) |
|---|---|---|---|
| HellaSwag (validation, 10.042) | 26,58 | 27,13 | 0,44 |
| ARC-Easy (test, 2.376) | 28,11 | 30,13 | 0,94 |
| ARC-Challenge (test, 1.172) | 17,06 | 22,18 | 1,21 |
| PIQA (validation, 1.838) | 54,52 | 53,05 | 1,16 |

Nota del autor: cuatro items de validacion de PIQA tienen respuestas mas largas que los 256 tokens de contexto (8 peticiones en total); se puntuan con ventana deslizante de 256 tokens sumando log-probabilidades. Todos los resultados estan marcados como no verificados (`verified: false`) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en float32 (2,9M de parametros x 4 bytes ≈ 12 MB de pesos mas overhead de activaciones y tokenizer). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el modelo se diseno para CPU. Funciona en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin aprovecharla.
- Cabe en consumer GPU: si, en practicamente cualquier GPU y tambien en CPU.
- Opciones de despliegue: `transformers` 5.15.1 con PyTorch 2.x en CPU (probado por el autor). No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI; el tag `text-generation-inference` aparece en los metadatos del Hub, pero no hay evidencia de pruebas con esos motores.
- Latencia y throughput estimados: no disponible. El autor solo reporta el tiempo de entrenamiento (8.618 CPU-segundos en una hebra).

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia estructural, los modelos de escala similar (unos pocos millones de parametros, tipo TinyStories o modelos de juguete) no suelen publicar evaluaciones comparables en HellaSwag, ARC o PIQA, por lo que una comparativa directa no estaria respaldada por datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAPIO-WILCZEK-2.9M | 2,9M | 256 tokens | Apache 2.0 | Hugging Face + DOI Zenodo |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamano muy reducido: con 2,9M de parametros, la calidad del texto generado es baja y la generacion greedy se repite rapidamente, segun advierte el propio autor.
- Contexto de solo 256 tokens: insuficiente para la mayoria de tareas practicas; ademas, algunas respuestas de PIQA superan ese limite.
- Solo ingles: no hay soporte multilingue.
- Sin token BOS: es necesario codificar con `add_special_tokens=False`; el token 198 actua como EOS y padding.
- Riesgo elevado de alucinacion y de incoherencia factual, inherente a la escala y a la mezcla de datos (TinyStories y aritmetica sintetica).
- Sesgos desconocidos: no se han documentado analisis de sesgo; el entrenamiento con FineWeb-Edu y TinyStories puede arrastrar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es apto para produccion por su calidad.
- Resultados de benchmarks no verificados (`verified: false` en el model-index).
- Compatibilidad: requiere `transformers` 5.15.1 o superior para reconocer `TokenizersBackend`; en versiones anteriores hay que cargar el tokenizer manualmente con `PreTrainedTokenizerFast`.
- No se documentan cuantizaciones ni soporte verificado en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Szarywilk/SAPIO-WILCZEK-2.9M
- DOI Zenodo (codigo de evaluacion, resultados crudos y release check): https://doi.org/10.5281/zenodo.25561166
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset tinybrainbot-3m-math-data: https://huggingface.co/datasets/nkthebass/tinybrainbot-3m-math-data
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset PIQA: https://huggingface.co/datasets/baber/piqa
