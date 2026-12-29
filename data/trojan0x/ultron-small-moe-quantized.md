# trojan0x/ultron-small-moe-quantized

## Resumen

Ultron Small MoE Quantized es la versión cuantizada del modelo experimental Ultron Small MoE, desarrollado por el usuario trojan0x. Se trata de un modelo de lenguaje de tipo mixtura de expertos (MoE) con mecanismo de cómputo recurrente o adaptativo (loops), entrenado sobre el corpus FineWeb-Edu y orientado exclusivamente a la predicción del siguiente token, sin ajuste por instrucciones ni modo chat.

Su relevancia radica en que ofrece pesos cuantizados a INT8 e INT4 en un formato SafeTensors personalizado de apenas 0,2 GB de repositorio, lo que facilita la descarga y el despliegue en entornos con recursos limitados. La cuantización es de solo peso (weight-only), con grupos de 32 valores y escalas FP16, sin calibración ni entrenamiento adicional.

El modelo es de carácter experimental y no es compatible con los cargadores estándar de Transformers ni con GGUF; requiere el cargador PyTorch incluido en el repositorio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con cómputo recurrente por pasos (loops) y halting adaptativo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-2 de 8 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (grupos de 32, rango -127..127) e INT4 (grupos de 32, rango -7..7, dos valores por byte), escalas FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | SafeTensors con esquema personalizado (sin soporte GGUF ni AutoModel) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con ocho expertos y selección top-2, combinada con un mecanismo de cómputo recurrente en el que las capas recurrentes pueden ejecutarse hasta 12 pasos (loops) con una cabeza de halting adaptativo que decide cuándo detener el cálculo por posición. La salida final se pondera de forma adaptativa. Los routers, la cabeza de halting, las normalizaciones y los parámetros pequeños se mantienen en precisión original (FP32), mientras que las matrices lineales grandes y la matriz de embeddings (con pesos atados entrada/salida) se cuantizan.

El entrenamiento se realizó sobre el conjunto de datos HuggingFaceFW/fineweb-edu. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. El modelo base es trojan0x/ultron-small-moe, y esta versión cuantizada no añade calibración ni reentrenamiento.

## Capacidades

- Predicción del siguiente token (modelo de lenguaje base, sin ajuste por instrucciones).
- Generación de texto en inglés mediante decodificación greedy.
- Cómputo adaptativo por pasos con halting variable según la posición.
- Razonamiento multi-paso implícito a través de los loops recurrentes (hasta 12 pasos configurables).
- No soporta tool calling ni function calling.
- No dispone de modo chat ni de capacidades de visión o audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación sobre arquitecturas MoE recurrentes: el modelo permite estudiar el comportamiento de routers, entropía de enrutamiento y halting adaptativo en un modelo pequeño y de código abierto, con métricas de entropía ya publicadas por el autor.
- Experimentación con cuantización weight-only: sirve como banco de pruebas para evaluar el impacto de INT8 e INT4 en perplejidad (incrementos de +0,037% y +0,457% en WikiText respectivamente) sin necesidad de grandes recursos.
- Evaluación de despliegue en CPU: el cargador PyTorch incluido funciona por defecto en CPU, lo que permite probar inferencia en máquinas sin GPU con un modelo de 112,6 MB (INT8) o 59,8 MB (INT4).
- Benchmarking de latencia en GPU: con tiempos medidos en A100-SXM4-80GB (276,3 ms por forward pass en INT8 expandido), es útil para comparar estrategias de expansión frente a desempaquetado bajo demanda.
- Educación y prototipado: al ser un modelo pequeño con licencia Apache 2.0, puede usarse en entornos docentes para ilustrar el funcionamiento interno de un MoE con enrutamiento top-2 y cómputo recurrente.
- Estudio de entropía predictiva y de enrutamiento: el repositorio incluye entropy.csv con mediciones sobre 12 límites de loops y dos corpus, útil para análisis de incertidumbre y convergencia de estados recurrentes.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a perplejidad en WikiText y FineWeb-Edu, con cuatro secuencias de 512 tokens en una NVIDIA A100-SXM4-80GB:

| Pesos | Tamano (MB) | WikiText PPL | FineWeb PPL | Expandido (ms) | Bajo demanda (ms) |
|---|---:|---:|---:|---:|---:|
| Original FP32 | 422,3 | 578,16 | 128,18 | 276,8 | — |
| INT8 | 112,6 | 578,37 | 128,19 | 276,3 | 377,5 |
| INT4 | 59,8 | 580,80 | 129,90 | 276,5 | 532,7 |

Incremento de perplejidad respecto al original (intervalos bootstrap del 95%):

| Pesos | WikiText | FineWeb |
|---|---:|---:|
| INT8 | +0,037% [0,023; 0,050] | +0,008% [-0,002; 0,017] |
| INT4 | +0,457% [0,300; 0,611] | +1,341% [1,200; 1,484] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modo expandido reconstruye los pesos en FP32 en memoria (el original FP32 ocupa 422,3 MB), por lo que se requiere al menos esa cantidad más buffers de inferencia.
- GPU recomendadas: el autor reporta mediciones en NVIDIA A100-SXM4-80GB; no se especifican otras GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible, aunque el tamaño reducido sugiere que cabría en GPU de consumo con suficiente VRAM.
- Opciones de despliegue: cargador PyTorch personalizado incluido (ultron_quant.py), con soporte de CPU por defecto y --device cuda. No es compatible con vLLM, llama.cpp, Ollama, TGI ni AutoModel de Transformers.
- Latencia y throughput: 276,3 ms por forward pass en INT8 expandido y 377,5 ms en modo bajo demanda, medidos en A100-SXM4-80GB con cuatro secuencias de 512 tokens. La generación usa decodificación greedy sin KV cache.
- La principal ventaja de la cuantización es el tamaño de descarga; la inferencia expandida consume memoria FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ultron Small MoE Quantized (INT8) | no disponible | no disponible | Apache 2.0 | SafeTensors personalizado | Hugging Face |
| Ultron Small MoE (original FP32) | no disponible | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin ajuste por instrucciones ni modo chat; no debe usarse como asistente conversacional.
- Solo soporta inglés.
- Riesgo de alucinación inherente a un modelo de lenguaje sin alineación.
- La licencia Apache 2.0 permite uso comercial, pero el carácter experimental y la falta de benchmarks estándar desaconsejan su uso en producción sin evaluación previa.
- Requiere el cargador PyTorch incluido; no funciona con Transformers AutoModel ni GGUF.
- La generación usa decodificación greedy sin KV cache, lo que limita el rendimiento en secuencias largas.
- El modo bajo demanda es más lento que la expansión a FP32 (377,5 ms frente a 276,3 ms en INT8).
- La cuantización INT4 introduce un mayor coste de calidad (+0,457% en WikiText y +1,341% en FineWeb).
- El solapamiento del corpus de evaluación con el de entrenamiento es desconocido, por lo que las métricas de perplejidad deben interpretarse con cautela.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud máxima de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trojan0x/ultron-small-moe-quantized
- Modelo base: https://huggingface.co/trojan0x/ultron-small-moe
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Resultados detallados: results.json (en el repositorio del modelo)
- Mediciones de entropía: entropy.csv (en el repositorio del modelo)
- Gráfica de pasos: passes.png (en el repositorio del modelo)
