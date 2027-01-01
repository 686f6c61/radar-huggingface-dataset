# SLM-Records/SAPIO-MORPHEUS__SAPIO-GENESIS-HYB-2.9M

## Resumen

SAPIO-GENESIS-HYB-2.9M es un modelo de lenguaje base de muy pequeno tamano (2.943.584 parametros) desarrollado por Filip Majchrzak, investigador independiente, y publicado bajo el identificador SLM-Records/SAPIO-MORPHEUS__SAPIO-GENESIS-HYB-2.9M. Se trata de un modelo entrenado desde cero (from scratch) integramente en CPU, orientado a la investigacion sobre arquitecturas hibridas de estado (SSM) y recurrencia lineal.

Su propuesta tecnica central es una combinacion de capas de recurrencia lineal compleja diagonal ("espectrales") con una unica capa de atencion causal multi-cabeza, en un orden Spectral-Spectral-Attention-Spectral, sin codificacion posicional explicita. Entrena sobre texto en ingles de FineWeb-Edu con ventanas de 256 tokens, por lo que su utilidad practica es limitada: es software de investigacion, no un asistente ni un modelo de produccion.

Es relevante ahora por su enfoque de reproducibilidad y eficiencia extrema: entrenamiento completo en 16 horas de CPU, pesos exportados bit a bit desde el checkpoint final a safetensors y licencia Apache 2.0, lo que facilita auditar y replicar arquitecturas hibridas ligeras sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida SSM/atencion: 4 capas en orden Spectral-Spectral-Attention-Spectral, ancho 240 |
| Parametros totales | 2.943.584 (embeddings de entrada y salida atados y contados una vez) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en float32 safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos, tokenizer y codigo); el paper y los resultados del registro Zenodo, CC BY 4.0 |
| Formato de pesos | safetensors, con codigo de modelo propio en el repositorio (configuracion_genesis.py, modeling_genesis.py) que requiere trust_remote_code=True |

## Arquitectura y entrenamiento

La arquitectura, denominada internamente `hyb:240:SSAS:128:704:704`, tiene ancho 240 y cuatro capas: tres capas espectrales y una capa de atencion intercalada en tercera posicion. Cada capa espectral aplica pre-LayerNorm, una recurrencia lineal compleja diagonal `h_t = lambda * h_{t-1} + W x_t` con 128 modos complejos y `lambda = exp(-exp(nu) + i*theta)` aprendido, calculada como una convolucion FFT causal, seguida de un MLP con activacion seno de dimension 704 y conexiones residuales. La capa de atencion es una auto-atencion causal multi-cabeza (4 cabezas) con pre-LayerNorm y MLP GELU de 704, sin codificacion posicional: el orden se deriva de las capas espectrales. La salida usa LayerNorm final y proyeccion con la matriz de embedding transpuesta (atada).

El entrenamiento emplea FineWeb-Edu (`sample/10BT`, fichero `000_00000.parquet`), solo texto natural en ingles, con los primeros 1,2·10^9 bytes extraidos y ventanas muestreadas aleatoriamente con reemplazo, sumando 186.060.800 tokens vistos. Optimizador AdamW (beta 0,9 / 0,95, weight decay 0,01), lr pico 2·10^-3 con 200 pasos de calentamiento y decaimiento coseno hasta el 10 %, lote de 16 x 256 tokens, clipping de gradiente 1,0 y semilla 11. Se ejecutaron 45.425 pasos en 57.600 segundos de CPU (16 horas de CPU) en 2 hilos de una maquina de 4 nucleos, con una reanudacion desde checkpoint exacta a nivel de bit. No hay RLHF ni DPO, ni datos sinteticos ni de benchmarks. El tokenizer es BPE a nivel de bytes con 4.096 tokens, entrenado por el autor con los primeros 200 MB del texto de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva sobre ventanas de hasta 256 tokens.
- Modelado de lenguaje en ingles: continuacion de prefijos y puntuacion de secuencias.
- Capa unica de atencion causal multi-cabeza combinada con recurrencia lineal compleja, util como banco de pruebas de arquitecturas hibridas.
- Inferencia sin herramientas externas: no hay recuperacion, controlador ni solucionador externo en tiempo de inferencia.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modalidades adicionales.
- Multilingue: no, unicamente ingles.

## Casos de uso

- Investigacion de arquitecturas SSM hibridas: el modelo sirve como referencia reproducible para medir el efecto de sustituir capas de atencion por recurrencias lineales complejas diagonales, dado que el paper documenta la configuracion exacta y el checkpoint final.
- Reproduccion de experimentos en CPU: con 16 horas de CPU y sin GPU, es viable repetir el entrenamiento completo desde cero con el mismo dataset y receta para validar resultados de forma independiente.
- Evaluacion de pipelines de lm-eval: al declarar resultados zero-shot en HellaSwag, ARC-Easy, ARC-Challenge y PIQA, sirve para validar la correccion de una instalacion experimental de lm-eval 0.4.13 y transformers 5.15.1.
- Pruebas de integracion de codigo personalizado en transformers: el repositorio incluye configuration_genesis.py y modeling_genesis.py (77 lineas de PyTorch) y requiere trust_remote_code=True, lo que lo convierte en un caso controlado para probar flujos de carga de modelos con codigo remoto.
- Docencia sobre tokenizacion BPE y entrenamiento desde cero: el modelo y su tokenizer de 4.096 tokens permiten ilustrar el ciclo completo de tokenizacion, entrenamiento con AdamW y exportacion bit a bit a safetensors.
- Validacion de infraestructura de inferencia ligera: al caber en memoria y CPU con float32, sirve para comprobar configuraciones de servidores de pruebas sin consumo de VRAM y con requisito de use_cache=False.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, zero-shot):

| Dataset | Metrica | Valor |
|---|---|---|
| HellaSwag (validacion, 10.042 items) | acc | 26,77 |
| HellaSwag (validacion, 10.042 items) | acc_norm | 27,01 |
| ARC-Easy (test, 2.376 items) | acc | 30,68 |
| ARC-Easy (test, 2.376 items) | acc_norm | 31,99 |
| ARC-Challenge (test, 1.172 items) | acc | 17,75 |
| ARC-Challenge (test, 1.172 items) | acc_norm | 22,10 |
| PIQA (validacion, 1.838 items) | acc | 54,73 |
| PIQA (validacion, 1.838 items) | acc_norm | 53,43 |

No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones directas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 2,94 M de parametros en float32 el peso ocupa del orden de 12 MB, por lo que cabe en RAM de CPU.
- GPU recomendadas: no se requieren GPU; el entrenamiento y la evaluacion documentados se ejecutaron integramente en CPU (2 hilos de un equipo de 4 nucleos).
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque no aporta ventaja frente a CPU por el tamano.
- Opciones de despliegue: transformers 5.15.1 con torch 2.16.0 (CPU), tokenizers 0.22.2 y safetensors 0.8.0, cargando con trust_remote_code=True. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el modelo exige use_cache=False en generate.
- Latencia y throughput estimados: no disponible. El autor solo reporta el coste de entrenamiento (57.600 CPU-segundos, 16 horas de CPU).
- Nota de entorno probado: Python 3.13, torch 2.16.0 CPU, transformers 5.15.1, tokenizers 0.22.2, safetensors 0.8.0; para evaluacion, lm-eval 0.4.13, datasets 5.2.0 y accelerate 1.16.0. Otras versiones no fueron probadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| SAPIO-GENESIS-HYB-2.9M | 2,94 M | 256 tokens | Hibrida SSM espectral + 1 capa de atencion | Apache 2.0 | HellaSwag acc 26,77; PIQA acc 54,73 | Hugging Face, con codigo propio y trust_remote_code |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (SLM de menos de 10 M de parametros con arquitectura hibrida SSM/atencion) con datos verificables; por tanto, la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor indica que es un modelo base muy pequeno, con escaso conocimiento factual, sin ajuste por instrucciones y con salidas no fiables.
- Riesgo alto de alucinacion: con 2,94 M de parametros y 186 millones de tokens vistos, la generacion es mayoritariamente incoherente fuera de patrones locales.
- Sesgos: entrenado solo con FineWeb-Edu en ingles, hereda los sesgos de ese corpus; no se documenta ninguna mitigacion.
- Cobertura linguistica: unicamente ingles; no soporta castellano ni otros idiomas.
- Restriccion de contexto: 256 tokens, insuficiente para tareas que requieran memoria a medio plazo; el modelo no admite attention_mask y exige padear por la derecha.
- Restriccion de inferencia: generate requiere use_cache=False; no se recomienda pasar skip_special_tokens=True, segun la model card.
- Licencia: Apache 2.0 para pesos, tokenizer y codigo, lo que permite uso comercial; el paper, tablas y resultados del registro Zenodo quedan bajo CC BY 4.0. Los datos de entrenamiento (FineWeb-Edu) estan bajo ODC-By 1.0.
- Seguridad de ejecucion: la carga requiere trust_remote_code=True; conviene revisar configuration_genesis.py y modeling_genesis.py antes de ejecutarlos.
- Precision numerica: las capas espectrales usan convolucion FFT en complex64, por lo que los resultados pueden variar ligeramente segun la plataforma.
- Reproducibilidad: el autor indica que los pesos son el checkpoint final (paso 45.425) exportado sin modificaciones y que cada tensor es identico a nivel de bit al checkpoint de entrenamiento; el commit id evaluado figura en el paper y en el registro Zenodo.
- Actividad nula en el Hub: 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/SAPIO-MORPHEUS__SAPIO-GENESIS-HYB-2.9M
- Paper (Zenodo), DOI: https://doi.org/10.5281/zenodo.25460717
- ORCID del autor: https://orcid.org/0009-0007-3475-8900
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Benchmark HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Benchmark ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Benchmark PIQA: https://huggingface.co/datasets/baber/piqa
