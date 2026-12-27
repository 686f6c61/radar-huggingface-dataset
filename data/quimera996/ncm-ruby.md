# Quimera996/ncm-ruby

## Resumen

ncm-ruby es un modelo de lenguaje experimental para código Ruby entrenado desde cero bajo el paradigma Next-Concept Modeling (NCM), descrito en el artículo arXiv 2610.14162. Lo desarrolla Quimera996 como proyecto independiente, sin afiliación con los autores del artículo, utilizando su propio framework ncm-trainer, su propio tokenizador BPE y su propio compresor VQ-VAE. Es el segundo modelo de la serie, tras ncm-tinystories, y según el autor es el primer NCM entrenado desde cero sobre código.

El modelo se distribuye en dos variantes: un generador de ventanas de 128 tokens sin prompt, y un modelo de continuación que recibe un prompt de 128 tokens y predice otros 128. El generador ronda los 90 millones de parámetros (12 capas, 12 cabezas, dimensión 768, RoPE, QK-norm y atención en bloques diagonales) y se entrenó sobre unos 2.300 millones de tokens de código Ruby, aproximadamente una cuarta parte de ellos de Rails, con un total de unos 18 millones de ventanas. El entrenamiento completo se realizó en una única RTX 5090 alquilada.

Su relevancia es puramente investigadora: explora si el paradigma NCM, que predice conceptos discretos en varios niveles en lugar de tokens, puede aplicarse a dominios estructurados como el código. Los resultados son honestos y limitados: el modelo produce código con forma de Ruby, pero no código funcional, con un pass@1 prácticamente nulo en HumanEval-rb y MBPP-rb. Es un paso intermedio de investigación, no una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer NCM (Next-Concept Modeling): generador de 12 capas, 12 cabezas, dimension 768, RoPE, QK-norm, atencion en bloques diagonales, con compresor VQ-VAE congelado de 6 capas y 12 niveles residuales |
| Parametros totales | Aproximadamente 90 millones (generador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens BPE por ventana (que se traducen en unos 641 codigos sobre 11 niveles predichos); el modelo de continuacion acepta un prompt de 128 tokens y genera 128 tokens |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en bf16; el autor reporta inferencia en bf16) |
| Idiomas soportados | No disponible a nivel de lenguaje natural; el dominio es codigo Ruby |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`generator.pt`, `tokenizer.pt`, ficheros `bpe_*.pickle`, `config.yaml`, `generation.yaml`); no se ofrece GGUF ni safetensors |

## Arquitectura y entrenamiento

ncm-ruby sigue el paradigma Next-Concept Modeling: en lugar de predecir el siguiente token BPE directamente, un compresor VQ-VAE congelado de 6 capas (dimensión 384, 12 niveles residuales con codebooks de 4.096 entradas cada uno) convierte una ventana de 128 tokens BPE en aproximadamente 641 códigos discretos distribuidos en niveles de compresión manual (1, 8, 16, ..., 128). El generador, un transformer de unos 90 millones de parámetros con 12 capas, 12 cabezas y dimensión 768, equipado con RoPE, QK-norm y atención en bloques diagonales, aprende a predecir los códigos de los 11 niveles superiores. El tokenizador BPE propio tiene 8.192 tokens y se entrenó específicamente sobre Ruby.

El entrenamiento se realizó sobre unos 18,0 millones de ventanas que suman aproximadamente 2.300 millones de tokens de código Ruby, con alrededor de una cuarta parte procedente de Rails; el dataset no está publicado. El generador se entrenó durante 15.000 actualizaciones (la cross-entropy validada con EMA bajaba de 2,2173 en 10.000 pasos a 2,0200 en 15.000, y seguía descendiendo). El modelo de continuación se obtuvo con 10.000 actualizaciones adicionales a partir del generador de 15.000, añadiendo un prompt de 128 tokens antes de cada ventana (la mitad de las veces recortado a entre 16 y 127 tokens). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de código con forma de Ruby: el generador produce ventanas de 128 tokens BPE con sintaxis y estructura reconocibles (definiciones de métodos, llamadas a `spec.add_dependency`, etc.).
- Continuación condicionada por prompt: el modelo de continuación acepta un fragmento de Ruby de hasta 128 tokens y genera una continuación; la cross-entropy en ventanas retenidas baja de 2,11 a 1,60 y la precisión de token en decodificación voraz sube del 0,7 % al 4,5 % al condicionar con el prompt.
- Generación de muestras con control de temperatura y top-p: la configuración recomendada por el autor es temperatura 0,8 y top-p 0,9.
- No dispone de soporte de tool calling ni de function calling.
- No dispone de modo agente ni de razonamiento multi-paso.
- No tiene capacidades multilingües: el dominio es exclusivamente código Ruby.
- No tiene visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre paradigmas de modelado discreto: ncm-ruby sirve como banco de pruebas reproducible para estudiar si NCM escala a dominios estructurados como código, comparando su cross-entropy validada con la de modelos autorregresivos de tamaño similar.
- Estudio de compresores VQ-VAE para código: el repositorio incluye el compresor (`tokenizer.pt`) y los ficheros BPE, lo que permite analizar cómo se comportan los niveles de compresión (1, 8, 16, ..., 128) sobre Ruby y Rails.
- Replicación de experimentos de entrenamiento: el código de ncm-trainer permite reproducir el pipeline completo (tokenización, compresión, entrenamiento del generador y del modelo de continuación) en una sola GPU consumer.
- Evaluación de métricas de calidad de código generado: los ficheros `eval/` incluyen resultados de pass@k, todas las completaciones de benchmark y 1.000 muestras del generador, útiles para calibrar métricas como perplejidad de juez, distinct 4-grams y palabras duplicadas.
- Docencia y divulgación sobre modelos de lenguaje: al ser un modelo pequeño (90 M de parámetros) con pesos abiertos y licencia Apache-2.0, permite ilustrar el flujo completo de entrenamiento, compresión y evaluación sin infraestructura grande.
- Generación de plantillas sintácticas de Ruby de baja exigencia: útil para prototipos de autocompletado o generación de esqueletos de código que luego se revisan manualmente, siempre que se asuma que la lógica generada no es fiable.
- Base para experimentación con validación sintáctica entre ventanas: el propio autor plantea probar si una comprobación de sintaxis entre ventanas mejora la generación, lo que convierte este modelo en punto de partida para ese tipo de líneas de investigación.

## Benchmarks y rendimiento

Perplejidad de generación (Gen. PPL, menor es mejor). Juez: Ternary Bonsai 2.5 27B con `llama-perplexity` de llama.cpp, contexto 512, 1.000 muestras frente a 1.000 ventanas retenidas de Ruby real de 128 tokens cada una.

| Muestras | Actualizaciones del generador | Muestreo | Gen. PPL | Distinct 4-grams | Palabra duplicada |
|---|---|---|---|---|---|
| Ruby real retenido | - | - | 7,12 +- 0,09 | 0,939 | 1 |
| Generador | 10.000 | temp 1,0, top-p off | 53,1 +- 0,8 | no disponible | no disponible |
| Generador | 15.000 | temp 1,0, top-p off | 48,9 +- 0,8 | 0,982 | 115 |
| Generador | 15.000 | temp 0,9, top-p 0,9 | 27,6 +- 0,4 | 0,967 | 127 |
| Generador (recomendado) | 15.000 | temp 0,8, top-p 0,9 | 19,8 +- 0,3 | 0,952 | 154 |
| Generador | 15.000 | temp 0,7, top-p 0,9 | 15,1 +- 0,2 | 0,926 | 183 |

Segundo juez a 10.000 pasos (Qwen4-35B-A3B, IQ4_XS): Ruby real 5,55; muestras 43,1. La brecha relativa es similar (unas 7,5-7,8 veces). No existe una release oficial de Ruby comparable ni los resultados son comparables con los de TinyStories por cambiar el dato y el juez.

Cross-entropy validada (EMA) del generador: 2,2173 (10.000), 2,1679 (11.000), 2,1242 (12.000), 2,0847 (13.000), 2,0503 (14.000), 2,0200 (15.000).

Continuación con ventanas retenidas:

| Modelo | Cross-entropy de continuación | Precisión de token voraz |
|---|---|---|
| Generador de 15.000, prompt ignorado | 2,11 | 0,7 % |
| Continuation | 1,60 | 4,5 % |

MultiPL-E Ruby, 20 muestras por problema, completaciones cortadas en los tokens de parada de MultiPL-E:

| Benchmark | Muestreo | pass@1 | pass@10 | Problemas resueltos |
|---|---|---|---|---|
| HumanEval-rb, 161 problemas | temp 0,2 | 0,0 % | 0,0 % | 0 |
| HumanEval-rb | temp 0,8, top-p 0,95 | 0,06 % | 0,62 % | 2 |
| MBPP-rb, 397 problemas | temp 0,2 | 0,01 % | 0,13 % | 1 |
| MBPP-rb | temp 0,8, top-p 0,95 | 0,01 % | 0,13 % | 1 |

Aproximadamente el 85 % de los programas generados no parsea.

## Requisitos de hardware

- VRAM estimada: el generador tiene unos 90 millones de parámetros; en bf16 los pesos ocupan alrededor de 180 MB, y la inferencia en ventanas de 128 tokens exige muy poca memoria adicional. El compresor VQ-VAE de 6 capas y 384 de dimensión añade una huella también reducida. En total, el modelo cabe holgadamente en cualquier GPU consumer con 6-8 GB de VRAM.
- GPU recomendadas: el autor reporta que el entrenamiento se hizo en una RTX 5090 alquilada. Para inferencia, una RTX 4070 es suficiente: el README indica 1.000 muestras de 128 tokens en 32 segundos en bf16, unos 4.000 tokens por segundo.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en equipos con poca VRAM dedicando la carga a CPU.
- Opciones de despliegue: no hay integración con vLLM, llama.cpp, Ollama ni TGI documentada. El autor especifica que la generación se hace con ncm-trainer (`uv run ncm-train generate ...` y `uv run ncm-train continue ...`) y advierte de que el `generate.py` upstream no está probado con estos ficheros.
- Latencia y throughput: aproximadamente 4.000 tokens por segundo en una RTX 4070 en bf16 para el generador. No se reportan latencias para el modelo de continuación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en Ruby | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ncm-ruby | ~90 M | 128 tokens por ventana | 0,0-0,06 % en HumanEval-rb; 0,01 % en MBPP-rb | Apache-2.0 | Hugging Face (Quimera996/ncm-ruby) |
| CodeGemma 2B | 2.000 M | no disponible en la informacion | no disponible | Gemma Terms of Use | Hugging Face |
| StarCoder2 3B | 3.000 M | no disponible en la informacion | no disponible | BigCode OpenRAIL-M | Hugging Face |
| DeepSeek-Coder 1.3B | 1.300 M | no disponible en la informacion | no disponible | DeepSeek License | Hugging Face |

No se dispone de resultados de benchmarks de Ruby para los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento cuantitativa no está disponible. Las diferencias claras son de escala (ncm-ruby es unas 14 a 33 veces más pequeño), de paradigma (NCM frente a autorregresivo) y de madurez (ncm-ruby no genera código funcional y no ofrece integraciones con vLLM, llama.cpp ni Ollama).

## Limitaciones y advertencias

- El modelo no genera código Ruby funcional: el pass@1 en HumanEval-rb y MBPP-rb está por debajo del 0,1 % y alrededor del 85 % de los programas no parsea.
- Es un proyecto de investigación en fase temprana: el propio autor califica los resultados como "un paso de investigación, buenos y malos" y el modelo como un experimento, no una herramienta lista para producción.
- Aparición frecuente de palabras duplicadas (154 de 1.000 muestras a la configuración recomendada) y comillas rotas; a temperaturas más bajas (0,7) la perplejidad baja pero el distinct 4-grams cae por debajo del código real (0,926 frente a 0,939).
- El dataset de entrenamiento no está publicado, lo que limita la reproducibilidad completa y la auditoría sobre los datos.
- El dominio es exclusivamente Ruby (y parcialmente Rails); no cubre otros lenguajes ni lenguaje natural.
- La arquitectura NCM requiere el compresor VQ-VAE y el tokenizador propios; no es compatible con los pipelines estándar de llama.cpp, vLLM o TGI, y la generación debe hacerse con ncm-trainer.
- Licencia Apache-2.0: permite uso comercial y modificación, sin restricciones adicionales conocidas.
- El artículo de referencia (arXiv 2610.14162) describe el paradigma NCM, pero el modelo no está afiliado a sus autores; las cifras reportadas son del proyecto independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Quimera996/ncm-ruby
- Modelo anterior de la serie (ncm-tinystories): https://huggingface.co/Quimera996/ncm-tinystories
- Repositorio del framework de entrenamiento: https://github.com/Quimera996/ncm-trainer
- Artículo de referencia sobre Next-Concept Modeling: https://arxiv.org/abs/2610.14162
