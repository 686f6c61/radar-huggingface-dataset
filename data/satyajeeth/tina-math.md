# Satyajeeth/tina-math

## Resumen

TINA-Math es un modelo de lenguaje decoder-only de 5,85 millones de parametros, desarrollado por Satyajeeth y entrenado desde cero en una unica maquina Apple Silicon usando PyTorch MPS, sin computo de pago. Su arquitectura es una GPT-2 estandar (`GPT2LMHeadModel`) con 6 capas, dimension oculta de 256, 8 cabezas de atencion, vocabulario de 4096 tokens BPE a nivel de byte y una ventana de contexto de 256 tokens.

El modelo esta especializado deliberadamente en aritmetica elemental: lee problemas matematicos cortos en formato de texto y continua con la respuesta numerica. Fuera de esa tarea se comporta como un LM diminuto entrenado desde cero, con rendimiento cercano al azar en benchmarks generales de lenguaje. Su relevancia radica en demostrar hasta donde se puede llevar un modelo de menos de 10 millones de parametros en aritmetica elemental con hardware de consumo gratuito, y en que su evaluacion se realiza con ArithMark-3.0, un benchmark disenado para separar modelos de este tamano.

La ficha se basa en la informacion publicada en la model card y en los metadatos del Hub; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only estandar (`GPT2LMHeadModel`), sin `trust_remote_code` |
| Parametros totales | 5.853.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,1 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas / oculta / cabezas | 6 / 256 / 8 |
| Vocabulario | 4096 (byte-level BPE) |
| Embeddings atados | si (tying canonico de GPT-2) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es una GPT-2 estandar sin modificaciones: 6 capas transformer, dimension oculta 256, 8 cabezas de atencion, embeddings atados y vocabulario de 4096 tokens byte-level BPE. Se carga con un `AutoModelForCausalLM.from_pretrained(...)` convencional, sin codigo personalizado.

El pretraining base se realizo desde cero, al estilo nanoGPT, sobre FineWeb-Edu y WikiText, con contexto de 256 tokens y vocabulario de 4096 tokens. La linea de entrenamiento es completamente propia: no parte de ningun modelo preentrenado de terceros. Posteriormente se hizo un ajuste fino aritmetico partiendo del checkpoint base, sobre un corpus sintetico de problemas de matematicas elementales generados a partir de plantillas (suma, resta, multiplicacion, division, dinero, medidas, tiempo, comparacion, datos, fracciones, geometria, patrones y operaciones de dos pasos) con nombres, numeros y unidades generados aleatoriamente, mezclado con texto base para preservar la capacidad linguistica. Esta release anade una segunda pasada de ajuste fino con una mezcla sintetica ponderada hacia las categorias debiles del modelo (comparacion, dos pasos, fracciones, dinero, suma), lo que elevo ArithMark-3 de 69,0% a 75,4% acc_norm mientras las categorias fuertes (geometria, multiplicacion, patrones) se mantuvieron y la perdida de texto general no cambio.

El autor indica que no se usan items de benchmark en entrenamiento: la generacion se comprueba contra el conjunto de test publico de ArithMark-3 y se descarta cualquier contexto generado que coincida exactamente con un contexto de test. El corpus sintetico completo y los generadores estan publicados en el dataset `Satyajeeth/tina-math-arithmetic-corpus`.

## Capacidades

- Generacion de texto autoregresiva con continuacion de problemas aritmeticos elementales en ingles.
- Resolucion de problemas de matematicas de primaria en formato de respuesta numerica: suma, resta, multiplicacion, division, dinero, medidas, tiempo, comparacion, datos, fracciones, geometria, patrones y operaciones de dos pasos.
- Calculo sobre valores frescos: los numeros y nombres se aleatorizan en el entrenamiento, por lo que el modelo computa en lugar de memorizar respuestas.
- Capacidad linguistica general muy limitada: comportamiento cercano al azar en benchmarks amplios de lenguaje.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso general, vision, audio ni modo de pensamiento.
- Soporte multilingue: solo ingles.

## Casos de uso

- Evaluacion de modelos sub-10M en aritmetica: el modelo sirve como referencia reproducible para medir cuanto puede rendir un LM diminuto entrenado desde cero en tareas de matematicas elementales, usando ArithMark-3 como benchmark.
- Investigacion sobre entrenamiento desde cero en hardware de consumo: permite reproducir el pipeline completo (pretraining, fine-tuning sintetico y evaluacion) en una sola maquina Apple Silicon con PyTorch MPS, sin coste de computo.
- Generacion de corpus sinteticos para aritmetica: el modelo y el dataset asociado se usan para estudiar tecnicas de generacion de datos sinteticos con plantillas y aleatorizacion de valores, y para analizar el efecto de ponderar categorias debiles en el fine-tuning.
- Ensayo de metodos de evaluacion con contexto corto: con solo 256 tokens de contexto, sirve para probar estrategias de truncado a la izquierda y manejo de continuaciones largas en harness de evaluacion como `lm-eval-harness`.
- Prototipado de pipelines de inferencia ligeros: al cargarse con transformers estandar y ocupar 0,1 GB, es util para validar integraciones de text-generation-inference o endpoints compatibles en entornos de recursos muy limitados.
- Demostracion educativa de arquitectura GPT-2: por su tamano reducido y su carga sin codigo personalizado, es adecuado para explicar el funcionamiento interno de un transformer decoder-only y su tokenizador BPE.

## Benchmarks y rendimiento

Resultados de ArithMark-3.0 (matematicas elementales de 4 opciones, azar 25%), verificados con `bencharithmark-3.py` sobre el conjunto completo de 1000 items:

| Metrica | Resultado |
|---|---|
| acc_norm (normalizada por longitud, primaria) | 75,40% |
| acc (bruta) | 76,10% |

Desglose por categoria (acc_norm): geometry_area 98,1; geometry_perimeter 97,8; multiplication 94,6; patterns 94,3; data 83,7; division 83,3; measurement 77,6; time 76,4; two_step_add_subtract 76,1; money 73,4; comparison_difference 72,9; subtraction 70,1; fractions_counting 62,0; comparison 61,4; two_step_addition 57,9; addition 56,3; two_step_subtraction 53,1. El JSON bruto esta en `evals/`.

Benchmarks de lenguaje (acc_norm), medidos sobre los conjuntos de validacion/test completos con el contexto nativo de 256 tokens y truncado a la izquierda de las continuaciones:

| Benchmark | acc_norm | Azar |
|---|---:|---:|
| HellaSwag | 27,56 | 25 |
| ARC-Easy | 31,31 | 25 |
| ARC-Challenge | 21,50 | 25 |
| PIQA | 53,26 | 50 |

El autor advierte de que los leaderboards que reevaluan entradas miden estos numeros con su propio harness, por lo que pueden variar ligeramente segun el contexto y el truncado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,1 GB y el modelo tiene 5,85M de parametros; en float32 ocupa aproximadamente 23 MB de pesos, por lo que cabe en cualquier GPU consumer, CPU o incluso en memoria de un dispositivo movil.
- GPU recomendadas: no requiere GPU dedicada; el autor lo entreno en una maquina Apple Silicon con PyTorch MPS. Cualquier RTX, A100 o H100 es sobredimensionado para este modelo.
- Cabe en GPU consumer: si, en practicamente todas, incluidas las de gama de entrada.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(...)`; el tag incluye text-generation-inference y endpoints compatibles. No se documentan instrucciones especificas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.
- Reproduccion de la evaluacion: `python bencharithmark-3.py --model <path-or-hub-id> --tokenizer <path-or-hub-id> --no-trust-remote-code --device cpu --dtype float32 --max-context 256`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas con modelos de la misma categoria. Los modelos sub-10M entrenados desde cero son poco frecuentes en el ecosistema publico, y la model card no incluye una tabla comparativa con alternativas. Los datos disponibles se limitan a los resultados propios del modelo en ArithMark-3 y en benchmarks de lenguaje general.

| Modelo | Parametros | Contexto | ArithMark-3 acc_norm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TINA-Math | 5.853.184 | 256 | 75,40% | Apache 2.0 | Hugging Face |
| Alternativas sub-10M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto muy corto: solo 256 tokens, lo que limita la longitud de los problemas y de las conversaciones.
- Especializacion estrecha: disenado para continuacion aritmetica; no es apto para generacion de texto general ni para tomar decisiones downstream.
- Rendimiento cercano al azar en benchmarks generales de lenguaje (HellaSwag 27,56; ARC-Easy 31,31; ARC-Challenge 21,50; PIQA 53,26), por lo que no debe usarse como modelo de proposito general.
- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion: como todo LM, puede generar respuestas incorrectas; el desglose por categoria muestra un rendimiento desigual (98% en geometria frente a 53-56% en suma y resta de dos pasos).
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento con datos sinteticos y FineWeb-Edu/WikiText puede heredar sesgos de esas fuentes.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat para produccion: el modelo no esta pensado para uso en produccion; es una demostracion de investigacion. Los numeros en leaderboards pueden diferir ligeramente segun el harness y el manejo del truncado a 256 tokens.
- El vocabulario de 4096 tokens hace que algunas continuaciones superen los 256 tokens, lo que obliga a truncar a la izquierda en evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Satyajeeth/tina-math
- Dataset del corpus aritmetico: https://huggingface.co/datasets/Satyajeeth/tina-math-arithmetic-corpus
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25543248
- Resultados brutos de evaluacion: carpeta `evals/` del repositorio del modelo
- Script de evaluacion ArithMark-3: `bencharithmark-3.py` (referenciado en la model card)
