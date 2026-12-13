# ronantakizawa/ja-ncm

## Resumen

ja-NCM es una familia de modelos de lenguaje para japones construidos con Next-Concept Modeling (NCM), una arquitectura de generacion paralela por conceptos en lugar de la generacion autorregresiva token a token. El autor es ronantakizawa y el trabajo aplica al japones el metodo descrito por Kumbong et al. (2026, arXiv:2610.14162), cuyo codigo y checkpoints originales se publican bajo licencia MIT. La familia incluye un generador incondicional en japones de 316M parametros (24x1024), un fine-tune de traduccion ingles-japones, un modelo de resumen en japones (12x768) y un modelo japones-ingles (12x768).

La propuesta tecnica es relevante porque rompe el coste lineal de la decodificacion: un pasaje de 128 tokens se comprime en 12 niveles de codigos discretos mediante un tokenizer multiescala VQ-VAE, y un transformer generador predice cada nivel completo en un unico forward pass, de modo que la generacion total requiere 12 pasos independientemente de la longitud del texto. El autor compara esta aproximacion con un modelo de difusion enmascarada (MDLM) y con un modelo autorregresivo de referencia, todos entrenados desde cero con el mismo presupuesto sobre texto web japones.

Un dato critico: el repositorio no distribuye los pesos de los modelos, solo documenta la metodologia y los resultados. Con 7,3 GB de tamano de repositorio, el contenido disponible son artefactos de documentacion y evaluacion, no checkpoints utilizables. La licencia declarada es MIT y los idiomas soportados son japones e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-Concept Modeling: tokenizer multiescala VQ-VAE (12 niveles) + transformer generador por niveles |
| Parametros totales | 316M (generador incondicional 24x1024); 12x768 en los modelos de traduccion y resumen |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 128 tokens por pasaje (tokenizer); contexto global no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no distribuye pesos) |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas. La primera es un concept tokenizer basado en VQ-VAE multiescala que comprime una ventana de 128 tokens en 12 niveles de codigos discretos: el nivel 1 captura la idea general del pasaje y cada nivel posterior anade detalle fino, con una tasa de reconstruccion de tokens del 99,73% sobre el vocabulario de llm-jp-3. La segunda es un transformer generador que predice los codigos nivel a nivel, de grueso a fino, emitiendo todos los codigos de un mismo nivel de forma simultanea. El resultado es que un pasaje completo requiere 12 forward passes fijos, frente a los 128 de un modelo autorregresivo equivalente.

El entrenamiento se realizo desde cero sobre texto web japones: FineWeb-2-Edu-Japanese sample_10BT (ODC-By), con 100k pasos de 512 secuencias de 128 tokens para el generador incondicional. Los fine-tunes de traduccion y resumen parten de ese generador preentrenado; el modelo de resumen usa resumenes destilados y XL-Sum ja, y el modelo ja-en parte de un NCM ya ajustado en WMT14 De-En con el tokenizer ingles congelado. El autor entreno tambien baselines de mismo presupuesto (un MDLM del mismo tamano que el generador y un autorregresivo 12x768) para validar en japones las afirmaciones del paper original sobre calidad, velocidad y eficiencia de entrenamiento. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto incondicional en japones con decodificacion paralela por niveles.
- Traduccion ingles-japones (modelo 24x1024 ajustado desde el generador incondicional).
- Traduccion japones-ingles (modelo 12x768 con tokenizer ingles congelado).
- Resumen extractivo/abstractivo de texto japones (modelo 12x768 entrenado con XL-Sum ja).
- Generacion en un numero fijo de pasos (12) independiente de la longitud del pasaje, lo que reduce latencia frente a decodificacion autorregresiva.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues limitadas a japones e ingles.

## Casos de uso

- Traduccion ingles-japones por lotes: el modelo 24x1024 procesa cada frase en unos 18 ms en una H100 con batch 16, lo que lo hace adecuado para pipelines de localizacion de gran volumen donde la latencia por frase es el cuello de botella.
- Traduccion japones-ingles en entornos de investigacion: el modelo 12x768 permite estudiar el comportamiento de NCM en direccion inversa con el mismo esquema de evaluacion que los baselines.
- Resumen automatico de articulos y noticias en japones: el modelo 12x768 con ROUGE-1 de 34,50 sobre XL-Sum ja sirve para generar resumenes de pocas frases a 12,9 ms por resumen, util en agregadores de contenido.
- Generacion de texto japones para aumento de datos: el generador incondicional de 316M puede sintetizar pasajes de 128 tokens para ampliar corpus de entrenamiento o pruebas de robustez.
- Investigacion sobre generacion paralela: la familia incluye baselines MDLM y autorregresivo con el mismo presupuesto, lo que permite reproducir comparativas de eficiencia y calidad en japones.
- Experimentos de eficiencia energetica: al requerir 12 pasos fijos frente a 128, el modelo es un banco de pruebas para medir coste computacional de alternativas a la decodificacion autorregresiva.
- Prototipado de tokenizers multiescala: el VQ-VAE de 12 niveles con 99,73% de reconstruccion puede reutilizarse en otras tareas de compresion de texto japones.

## Benchmarks y rendimiento

Generacion incondicional v3: perplejidad generativa bajo llm-jp-3-1.8b a la entropia de caracteres de los datos (menor es mejor; texto real 21,3).

| Modelo | Pasos | Perplejidad generativa | Latencia (ms/secuencia, H100, batch 16) |
|---|---|---|---|
| NCM | 12 | 300 | 6,1 |
| MDLM mismo tamano | 16 | 313 | 14,9 |
| MDLM mismo tamano | 128 | 121 | no disponible |
| Autorregresivo 12x768 | no disponible | 52 | 16,9 |

Traduccion en-ja v3 (greedy):

| Test | BLEU (ja-mecab) | COMET-22 | ms/frase (H100, batch 16) |
|---|---|---|---|
| FLORES+ | 12,16 | 68,36 | 18,3 |
| NTREX | 13,60 | 67,49 | 17,8 |
| KFTT | 18,97 | 73,62 | 18,3 |
| ALT | 19,20 | 72,94 | 18,6 |

Resumen v3 sobre XL-Sum ja test (ROUGE MeCab): ROUGE-1 34,50, ROUGE-2 12,58, ROUGE-L 24,93; 12,9 ms por resumen. No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible; con 316M parametros el generador en fp16 rondaria los 0,6-0,7 GB, pero el repositorio no publica pesos ni formatos cuantizados.
- GPU recomendadas: el autor reporta mediciones en una H100 con CUDA graphs para todos los modelos; no se documentan pruebas en otras GPU.
- GPU de consumo: no confirmado; por tamano cabria en tarjetas de 8 GB o mas, pero al no haber pesos distribuidos no puede verificarse.
- Opciones de despliegue: no disponible; no consta soporte para vLLM, llama.cpp, Ollama ni TGI, y el pipeline NCM requiere el tokenizer VQ-VAE especifico.
- Latencia y throughput reportados: 6,1 ms por secuencia en generacion incondicional, 17,8-18,6 ms por frase en traduccion y 12,9 ms por resumen, todos en H100 con batch 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad generativa | Latencia (ms/sec) | Licencia | Pesos publicos |
|---|---|---|---|---|---|---|
| ja-NCM (este) | 316M / 12x768 | ventana de 128 tokens | 300 (12 pasos) | 6,1 | MIT | No |
| MDLM mismo tamano | mismo que el generador | ventana de 128 tokens | 313 (16 pasos) / 121 (128 pasos) | 14,9 | no disponible | No |
| Autorregresivo 12x768 | 12x768 | ventana de 128 tokens | 52 | 16,9 | no disponible | No |

No se dispone de comparacion con modelos japoneses de proposito general de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no distribuye pesos: no es posible ejecutar el modelo tal cual, solo reproducir la metodologia.
- La perplejidad generativa del NCM (300) es notablemente peor que la del autorregresivo de referencia (52), lo que sugiere menor calidad de texto en generacion incondicional.
- La ventana de 128 tokens por pasaje limita el contexto util; no se documenta manejo de documentos largos.
- El MDLM con 128 pasos alcanza mejor perplejidad (121) que el NCM con 12 pasos (300), de modo que la ventaja de velocidad conlleva una penalizacion de calidad.
- Cobertura linguistica restringida a japones e ingles; sin capacidades de codigo, matematicas o tool calling documentadas.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos de genero, dialecto o dominio no analizados; el entrenamiento usa una muestra de 10B tokens de texto web educativo japones.
- Licencia MIT para el codigo y la documentacion, pero los datos de entrenamiento incluyen XL-Sum ja (CC BY-NC-SA 4.0), lo que puede condicionar el uso comercial de modelos derivados.
- El modelo se presenta como trabajo de investigacion; no hay evidencia de validacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ronantakizawa/ja-ncm
- Paper de Next-Concept Modeling: https://arxiv.org/abs/2610.14162
- FineWeb-2-Edu-Japanese (dataset): no disponible enlace directo en la informacion proporcionada
- XL-Sum (dataset): no disponible enlace directo en la informacion proporcionada
- llm-jp-3 (tokenizer y modelo de evaluacion): no disponible enlace directo en la informacion proporcionada
