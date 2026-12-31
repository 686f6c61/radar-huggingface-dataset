# Nishanthax/Audora-FromScratch

## Resumen

Audora FromScratch (Hinglish, 1.8M) es un modelo de generacion de texto de 1,87 millones de parametros entrenado integramente desde cero por el autor Nishanthax (Audora, India). No es un fine-tune: incluye tokenizador BPE propio de 8.192 merges, corpus propio de 5.021 filas (815.470 caracteres, 307.901 tokens) y pesos inicializados aleatoriamente, todo entrenado en una Tesla T4 gratuita de Colab en 256,3 segundos.

El modelo esta disenado para continuar texto en hinglish (hindi escrito en alfabeto latino) y en devanagari, manteniendo el alfabeto de la entrada: roman hinglish entra, roman hinglish sale; devanagari entra, devanagari sale. Su relevancia es fundamentalmente educativa y de reproducibilidad: el repositorio incluye el codigo exacto de entrenamiento, el tokenizador y los logs, de modo que cualquier desarrollador puede replicar el pipeline completo en una GPU gratuita en unos cuatro minutos.

Por su escala (1,87M de parametros, contexto de 256 tokens), no compite con modelos de proposito general; sirve como base de experimentacion para pipelines from-scratch, tokenizacion BPE en idiomas indios y despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 4 capas, 4 cabezas, n_embd 128 |
| Parametros totales | 1.872.640 (1,87M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (block size) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `model.pt`; al ser 1,87M cabe en FP32 sin problema) |
| Idiomas soportados | hindi (devanagari) e ingles; hinglish en alfabeto latino |
| Licencia | MIT |
| Formato de pesos | `model.pt` (state dict de PyTorch + config + losses); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

Transformer decoder-only tipo GPT con 4 capas, 4 cabezas de atencion, dimension de embedding de 128, longitud de bloque de 256 tokens y dropout de 0,1. El tokenizador es un BPE propio de 8.192 merges entrenado sobre el corpus del autor. La inicializacion es aleatoria: no se parte de ningun checkpoint externo.

El entrenamiento consistio en 3.000 pasos con lotes de 16 secuencias de 256 tokens (24.576.000 tokens vistos, segun la model card: 3.000 x 16 x 256 x 2), tasa de aprendizaje cosine desde 1e-3, sobre una Tesla T4 de Colab. El tiempo total fue de 256,3 s con un throughput de 95.888 tokens/s y una perdida final de entrenamiento de 1,9183. No se menciona RLHF, DPO ni ajuste por instrucciones; el objetivo es modelado de lenguaje autorregresivo puro. Los ficheros `train.py`, `config.json`, `log.csv` y `loss_curve.png` permiten reproducir la ejecucion completa.

## Capacidades

- Generacion de texto autorregresiva por continuacion: dada una linea inicial, produce las siguientes.
- Coherencia de alfabeto: mantiene roman hinglish si la entrada es roman hinglish y devanagari si la entrada es devanagari.
- Produccion de lineas cortas de hinglish con la ortografia, orden de palabras y terminaciones de frase del corpus de entrenamiento.
- Ejecucion en CPU en milisegundos por linea, sin descargas adicionales.
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue limitada a hindi, ingles y su mezcla hinglish; no hay evidencia de soporte para otras lenguas.

## Casos de uso

- Educacion y docencia en NLP: el repositorio permite ensenar el ciclo completo de entrenamiento (tokenizador BPE propio, inicializacion aleatoria, bucle de entrenamiento) ejecutandolo en una GPU gratuita en minutos.
- Generacion de datos sinteticos de relleno en hinglish: continuar lineas cortas del estilo del corpus para aumentar datasets de texto informal en roman hinglish con fines de prueba.
- Prototipado de tokenizadores para idiomas indios: el `tokenizer.json` de 8.192 merges sirve como referencia para evaluar decisiones de vocabulario en mezclas hindú-ingles.
- Pruebas unitarias de pipelines de inferencia: al pesar 1,87M de parametros y correr en CPU, es util como modelo de juguete para validar integraciones, carga de checkpoints y `generate()` sin consumir GPU.
- Experimentos de reproducibilidad y benchmarking de hardware: con throughput medido (95.888 tokens/s en T4) y logs detallados, sirve para comparar frameworks de inferencia en cargas minimas.
- Generacion de lineas de ejemplo para interfases de demostracion en hindi/hinglish, siempre que se acepte el caracter restringido y de baja coherencia de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: perdida final de 1,9183, 24.576.000 tokens vistos, throughput de 95.888 tokens/s y tiempo de reloj de 256,3 s en una Tesla T4.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,02 GB en FP32 (1,87M de parametros), por lo que cabe en cualquier dispositivo, incluida CPU.
- GPU recomendadas: ninguna en particular; el autor lo entreno en una Tesla T4 de Colab gratuita y la inferencia puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPUs sin aceleracion.
- Opciones de despliegue: PyTorch nativo cargando `model.pt` con la clase `GPT` de `model.py` y el `tokenizer.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card indica milisegundos por linea en CPU y 95.888 tokens/s durante el entrenamiento en T4; no hay mediciones de latencia de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audora FromScratch (1.8M) | 1,87M | 256 | hi, en, hinglish | MIT | Hugging Face, weights `model.pt` |
| Audora FromScratch-20M | 20M (segun el autor) | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |
| Voltron 64M | 64M (segun el autor) | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos hermanos de la familia Audora en la informacion proporcionada, por lo que la comparativa se limita a escala y disponibilidad. No se identifican modelos alternativos comparables de 1-2M de parametros para hinglish en la informacion disponible.

## Limitaciones y advertencias

- Escala minima: con 1,87M de parametros y una perdida final de 1,9183, la coherencia semantica es muy limitada y las salidas pueden derivar rapidamente hacia texto sin sentido; el ejemplo en devanagari de la model card muestra ya una mezcla incongruente de temas.
- Sesgos: el modelo refleja exclusivamente el corpus de 5.021 filas escritas por el autor, sin filtrado documentado; puede reproducir sesgos presentes en esas filas.
- Riesgo de alucinacion: alto en terminos practicos, ya que el modelo no tiene conocimiento factual verificable y solo imita patrones de superficie del corpus.
- Contexto muy corto (256 tokens) e inexistencia de tool calling, agentes o modo thinking.
- Idiomas: solo hindi, ingles y hinglish; no hay soporte multilingue fuera de ese par.
- Licencia MIT para pesos, tokenizador y codigo: permite uso comercial, renombrado y redistribucion sin restricciones documentadas.
- Para produccion: no es adecuado como asistente conversacional general; debe usarse como base de laboratorio, ejercicio de entrenamiento o pieza de pruebas de infraestructura.

## Enlaces

- Hugging Face: https://huggingface.co/Nishanthax/Audora-FromScratch
- Audora FromScratch-20M: https://huggingface.co/Nishanthax/Audora-FromScratch-20M
- Voltron 64M: https://huggingface.co/Nishanthax/voltron-64m
- Audora Hinglish: https://huggingface.co/Nishanthax/Audora
