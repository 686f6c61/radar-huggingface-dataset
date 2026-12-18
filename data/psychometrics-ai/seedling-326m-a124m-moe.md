# psychometrics-ai/seedling-326m-a124m-moe

## Resumen

Seedling-326m-a124m-moe es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por psychometrics-ai, publicado en Hugging Face bajo licencia MIT. Se trata de un decoder estilo Llama con 326,6 millones de parámetros totales de los cuales 124,8 millones están activos por token, lo que lo convierte en un modelo pequeno pero con una arquitectura dispersa que reduce el coste computacional por token.

El modelo forma parte de la suite Seedling, un experimento controlado de investigacion psicometrica en el que varias arquitecturas se entrenan con exactamente los mismos 20.000 millones de tokens, en el mismo orden, con el mismo tokenizador y la misma semilla aleatoria (1974). Su proposito principal no es la produccion, sino el estudio de como emergen patrones de respuesta a items de tests psicologicos durante el pretraining y como varian segun la arquitectura.

Es relevante ahora porque ofrece 11 checkpoints intermedios (desde inicializacion hasta 20B tokens) como ramas del repositorio, lo que permite analizar la evolucion del comportamiento del modelo a lo largo del entrenamiento. No es un modelo con instruction tuning ni orientado a tareas de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama con MoE (8 expertos, top-2 por token), GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 326.560.512 |
| Parametros activos | 124,8 millones |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos:

| Parametro | Valor |
|---|---|
| Capas del decoder | 12 |
| Dimension de embedding | 768 |
| Cabezas de atencion | 12 |
| Cabezas key/value | 4 |
| Tamano del repo | 15,7 GB |
| Tokens de entrenamiento | 20.000 millones |
| Pasos de entrenamiento | 76.293 (262.144 tokens por paso) |
| Semilla aleatoria | 1974 |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 12 capas con dimension de embedding 768, 12 cabezas de atencion y 4 cabezas key/value (grouped-query attention). Usa rotary position embeddings (RoPE), RMSNorm y activacion SwiGLU. La capa MoE enruta cada token a 2 de 8 expertos, de modo que 124,8 millones de los 326,6 millones de parametros estan activos por token. La longitud de contexto es de 1.024 tokens.

El entrenamiento consumio 20.000 millones de tokens mezclando FineWeb y FineWeb-Edu a partes iguales, ambos bajo licencia ODC-By 1.0. El tokenizador es un BPE a nivel de byte compartido por toda la suite Seedling, entrenado sobre OpenWebText. Se realizaron 76.293 pasos de 262.144 tokens con AdamW (weight decay 0,1; betas 0,9 y 0,95), learning rate con calentamiento lineal hasta 0,0006 en 200 pasos y decaimiento coseno hasta 0,00006. No se menciona RLHF ni DPO: es un modelo unicamente pretrained. El entrenamiento se ejecuto en una NVIDIA H100 80GB HBM3 durante 27,10 horas, con un coste estimado de 119,80 dolares.

El modelo retuvo 11 checkpoints intermedios como ramas del repositorio (0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B), ademas de una rama `best` con el checkpoint de menor perdida de validacion (paso 76.250). El estado final para continuar entrenamiento se publica en un repositorio separado.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin instruction tuning.
- Razonamiento basico y completado de secuencias: 97,0% de acierto en "siguiente en una secuencia" (3 shots) y 80,7% en gramatica BLiMP.
- Conocimiento linguistico y de sentido comun limitado: 37,6% en LAMBADA, 44,8% en HellaSwag, 68,8% en PIQA.
- Aritmetica muy limitada: 0,0% en tabla del 9 y 11,7% en matematicas graduadas escritas.
- Capacidad de analisis de evolucion durante el entrenamiento gracias a los 11 checkpoints intermedios.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Investigacion psicometrica comparada: usar los distintos checkpoints para medir cuando emergen patrones de respuesta a items psicologicos y como difieren entre arquitecturas, aprovechando que toda la suite comparte datos, tokenizador y semilla.
- Estudio de dinamica de entrenamiento: analizar la curva de perdida y el comportamiento en las ramas 0, 10M, 30M, 100M, 300M, 1B, 3B, 7B, 10B, 15B y 20B para caracterizar fases de aprendizaje.
- Experimentos de interpretabilidad a pequena escala: con 326,6M de parametros y 12 capas, el modelo es manejable para analisis de activaciones, atencion y enrutamiento de expertos en una unica GPU.
- Evaluacion de arquitecturas MoE: comparar el enrutamiento top-2 de 8 expertos frente a modelos densos de la misma suite con presupuesto de entrenamiento identico.
- Generacion de texto de dominio general en ingles como linea base: util para tareas de completado simples donde la ventana de 1.024 tokens sea suficiente.
- Reproducibilidad de benchmarks: el repositorio documenta que las peticiones guardadas de benchmark reproducen 10 de 10 puntuaciones de exactitud, lo que permite validar pipelines de evaluacion propios.
- Fine-tuning exploratorio: partir del checkpoint `20B` o de un checkpoint intermedio para estudiar transferencia a tareas concretas con presupuesto reducido.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron sobre la rama `best` (paso 76.250, 43 pasos antes de 20B). WikiText-2 (62 articulos, zero-shot): 0,907 bits per byte (menor es mejor).

| Tarea | Shots | Items | Exactitud |
|---|---:|---:|---:|
| Tabla del 9 | 3 | 12 | 0,0% |
| Matematicas graduadas, escritas | 3 | 60 | 11,7% |
| Matematicas graduadas, eleccion | 3 | 60 | 38,3% |
| Siguiente en una secuencia | 3 | 33 | 97,0% |
| Siguiente primo | 3 | 21 | 14,3% |
| Gramatica (BLiMP) | 0 | 3.350 | 80,7% |
| Ultima palabra (LAMBADA) | 0 | 500 | 37,6% |
| Final de historia (HellaSwag) | 0 | 500 | 44,8% |
| Sentido fisico (PIQA) | 0 | 500 | 68,8% |
| Ciencia (ARC-Easy) | 0 | 500 | 53,6% |

Metadatos de validacion del checkpoint final (paso 76.293): perdida de validacion 2,995 y perplejidad 19,978. El mejor checkpoint (paso 76.250) obtuvo perdida 2,994 y perplejidad 19,975. BLiMP cubre 50 pares de frases por subtest en 67 subtests; LAMBADA, HellaSwag, PIQA y ARC-Easy usan los primeros 500 items; HellaSwag cubre solo ActivityNet y tanto HellaSwag como PIQA usan exactitud normalizada por longitud. La model card incluye una figura comparativa con seis modelos abiertos (dos tamanos de GPT-2, SmolLM2 y Pythia) en WikiText-2 y nueve pruebas de exactitud, pero los valores numericos de esa comparativa no se detallan en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 326,6M de parametros en float32 serian aproximadamente 1,3 GB de pesos, y en float16/bfloat16 unos 0,65 GB, mas memoria de activaciones y cache KV para 1.024 tokens.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM deberia ser suficiente; el entrenamiento se realizo en una NVIDIA H100 80GB HBM3, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (verificado con Transformers 5.12.0 en CPU con `AutoModelForCausalLM` y `AutoTokenizer` y remote code desactivado), text-generation-inference (etiqueta presente en el Hub) y endpoints compatibles. No se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La model card indica una comparativa grafica con dos tamanos de GPT-2, SmolLM2 y Pythia, pero no proporciona los valores numericos de esos modelos en el texto disponible. Los datos comparativos cuantitativos no estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| seedling-326m-a124m-moe | 326,6M totales / 124,8M activos | 1.024 | MIT | Hugging Face |
| GPT-2 (dos tamanos) | no disponible | no disponible | no disponible | no disponible |
| SmolLM2 (dos tamanos) | no disponible | no disponible | no disponible | no disponible |
| Pythia (dos tamanos) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo exclusivamente pretrained, sin instruction tuning; puede generar texto inexacto o sesgado.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para tareas que requieran documentos largos o conversaciones extensas.
- Solo soporta ingles.
- Rendimiento muy bajo en aritmetica (0,0% en tabla del 9; 11,7% en matematicas escritas) y en conocimiento factual (37,6% en LAMBADA), lo que lo descarta para tareas de razonamiento o QA.
- Los resultados no establecen que el modelo tenga rasgos psicologicos humanos y no ha sido validado para evaluar personas; su uso previsto es la investigacion.
- Cada arquitectura de la suite tiene una unica semilla de entrenamiento, por lo que no se puede cuantificar la variacion entre semillas.
- No dispone de tool calling, agentes, vision ni audio.
- El tamano del repositorio (15,7 GB) es grande en relacion con los pesos del modelo debido a la inclusion de 11 checkpoints en ramas.
- Licencia MIT permite uso comercial, pero las limitaciones tecnicas hacen que no sea apto para produccion sin fine-tuning especifico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe
- Repositorio de estado de entrenamiento: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-training
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- OpenWebText: http://Skylion007.github.io/OpenWebTextCorpus
- Paper referenciado (arxiv:2406.17557): https://arxiv.org/abs/2406.17557
- Sitio del autor: https://psychometrics.ai
