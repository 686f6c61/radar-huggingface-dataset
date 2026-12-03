# ultronstudio/SOVA

## Resumen

SOVA (Semantic Offline Verification Architecture) es un clasificador de texto multilingue para deteccion de fraude e ingenieria social, desarrollado por ultronstudio (Petr Vurm, Republica Checa). No es un modelo fundacional ni un LLM generativo: es un derivado fine-tuneado del encoder `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, orientado a clasificacion de riesgo con 24 cabezas de salida sigmoides. Su propuesta de valor es funcionar en modo offline-first, con exportaciones ONNX FP32 e INT8 de entre 26 y 37 MB, lo que permite despliegue en entornos sin conectividad y con recursos muy limitados.

El modelo se distribuye en dos variantes experimentales (6L y 12L) con cuantizacion QInt8, entrenadas sobre 213.597 ejemplos sinteticos y redactados, predominantemente en checo. La relevancia actual reside en su enfoque de empaquetado reproducible (pesos, tokenizer, calibracion, benchmarks y registros de integridad SHA-256), aunque su estado es explicitamente experimental y sin aprobacion para uso en produccion o bloqueo autonomo.

Es importante subrayar que las metricas publicadas (F1 de hasta 92,86%) proceden de un conjunto de validacion de desarrollo de 931 ejemplos reutilizado para seleccion de modelo, no de un test independiente ni de datos reales. La cobertura real en eslovaco e ingles no esta establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM, derivado de paraphrase-multilingual-MiniLM-L12-v2) con 24 cabezas de clasificacion sigmoides |
| Parametros totales | no disponible (variantes de 6 y 12 capas; tamano de artefacto 26,64 MB y 37,46 MB en QInt8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QInt8 full per-channel (6L), QInt8 reduced per-tensor (12L); exportaciones ONNX FP32 e INT8 |
| Idiomas soportados | checo (cs), eslovaco (sk), ingles (en); entrenamiento predominantemente en checo |
| Licencia | Apache-2.0 (contribuciones originales); encoder y tokenizer conservan sus licencias de terceros |
| Formato de pesos | ONNX (FP32 e INT8), con tokenizer y ajustes de calibracion separados |

## Arquitectura y entrenamiento

SOVA parte de un encoder transformer MiniLM multilingue de 12 capas y lo adapta a una tarea de clasificacion multi-etiqueta mediante 24 cabezas sigmoides independientes, en lugar de una unica capa softmax. Esta eleccion permite que cada cabeza represente una senal de riesgo distinta (por ejemplo, indicios de ingenieria social, urgencia, suplantacion), lo que encaja con la deteccion de fraude como problema multi-faceta. El modelo se distribuye como grafo ONNX con calibracion INT8 por canal o por tensor, lo que reduce el artefacto a decenas de megabytes y habilita inferencia en CPU.

El entrenamiento utilizo 213.597 ejemplos sinteticos y redactados manualmente, con predominio del checo. No se documenta en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo). La validacion se realizo sobre 931 ejemplos (400 fraudulentos, 531 legitimos) reutilizados para seleccion de modelo, lo que introduce sesgo de seleccion en las metricas reportadas. El autor advierte que debe usarse la politica de inferencia revisada de SOVA y no un pipeline generico de Transformers.

## Capacidades

- Clasificacion de riesgo de fraude y ingenieria social en texto, con 24 senales de salida sigmoides.
- Deteccion multilingue en checo, eslovaco e ingles (rendimiento independiente solo establecido en checo).
- Inferencia offline-first sobre ONNX, sin dependencia de servicios externos.
- Ejecucion en CPU con cuantizacion INT8, adecuada para dispositivos con recursos limitados.
- Emision de decisiones tipo SDK (warning / no warning) segun la politica de inferencia revisada.
- Verificacion de integridad mediante registros SHA-256 incluidos en el paquete.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de mensajes entrantes en plataformas de mensajeria: el modelo clasifica cada mensaje como potencialmente fraudulento y activa una advertencia al usuario, funcionando en el dispositivo sin enviar texto a la nube gracias a su tamano de 26-37 MB en ONNX.
- Aviso en clientes de correo corporativo: integrado como paso previo al analisis del servidor, marca correos de phishing o ingenieria social en checo antes de que el usuario interactue, con latencia de CPU muy baja.
- Proteccion de usuarios mayores en aplicaciones bancarias: el SDK puede evaluar SMS o notificaciones sospechosas y mostrar una advertencia contextual, delegando la decision final al usuario.
- Analisis de registros de soporte tecnico: clasificacion por lotes de transcripciones de chat para identificar patrones de ingenieria social y alimentar paneles de fraude internos.
- Herramientas de formacion en ciberseguridad: generacion de ejercicios de concienciacion donde el modelo etiqueta ejemplos de estafa y permite comparar la decision del usuario con la del clasificador.
- Investigacion academica sobre deteccion multilingue de fraude: uso como baseline reproducible con pesos ONNX, calibracion y metricas documentadas para comparar contra otros clasificadores.
- Moderacion en comunidades online checas: pre-filtrado de publicaciones sospechosas de estafa antes de la revision humana, reduciendo la carga de moderadores.

## Benchmarks y rendimiento

| Modelo | Cuantizacion | Tamano | Precision | Recall | F1 | FPR |
|---|---|---:|---:|---:|---:|---:|
| SOVA-6L-Experimental | QInt8 full per-channel | 26,64 MB | 98,51% | 82,75% | 89,95% | 0,94% |
| SOVA-12L-Experimental | QInt8 reduced per-tensor | 37,46 MB | 98,60% | 87,75% | 92,86% | 0,94% |

Los resultados corresponden al mismo conjunto de validacion de desarrollo de 931 ejemplos (400 estafa, 531 legitimos) reutilizado para seleccion de modelo. El autor indica explicitamente que no son resultados de test independiente ni estimaciones de rendimiento en el mundo real.

## Requisitos de hardware

- VRAM: practicamente nula; el modelo corre en CPU. En GPU, el artefacto ONNX ocupa menos de 40 MB, por lo que cabe en cualquier GPU con mas de 1 GB de memoria.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) puede ejecutarlo, pero el beneficio frente a CPU es marginal por el tamano del grafo.
- Consumer GPU: si, en todas; tambien en Raspberry Pi y moviles mediante ONNX Runtime.
- Despliegue: ONNX Runtime (recomendado por el autor), con la politica de inferencia revisada de SOVA; no usar pipelines genericos de Transformers. Compatible con servidores de inferencia ONNX y despliegue embebido.
- Latencia y throughput: no disponible en la informacion proporcionada; por el tamano (26-37 MB, encoder MiniLM) se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOVA (6L/12L) | Clasificador de fraude ONNX | no disponible (26-37 MB QInt8) | no disponible | Apache-2.0 | Hugging Face, experimental |
| paraphrase-multilingual-MiniLM-L12-v2 | Encoder de embeddings | ~118 M | 128 tokens | Apache-2.0 | Hugging Face, estable |
| Modelos de deteccion de phishing basados en BERT | Clasificadores fine-tuneados | ~110 M | 512 tokens | variable | Hugging Face, variable |

La comparacion directa con clasificadores de fraude especializados no esta disponible en la informacion proporcionada; SOVA se distingue por su empaquetado ONNX offline y su enfoque multi-cabeza, pero carece de evaluacion independiente frente a alternativas.

## Limitaciones y advertencias

- Modelo explicitamente experimental: el autor no aprueba uso en produccion ni bloqueo autonomo.
- Metricas procedentes de un conjunto de validacion reutilizado para seleccion de modelo; no son test independiente ni estimacion real.
- Entrenamiento predominantemente en checo; cobertura real en eslovaco e ingles no establecida.
- Dataset mayoritariamente sintetico: riesgo de sesgo hacia los patrones generados y baja generalizacion a estafas reales nuevas.
- Una salida incierta o sin advertencia no prueba que el contenido sea seguro.
- Debe usarse la politica de inferencia revisada de SOVA, no un pipeline generico de Transformers.
- El encoder y tokenizer base conservan licencias de terceros; revisar antes de redistribuir.
- Sin datos publicados sobre sesgos demograficos, robustez adversarial ni latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ultronstudio/SOVA
- Variante 6L: https://huggingface.co/ultronstudio/SOVA/tree/SOVA-6L-Experimental
- Variante 12L: https://huggingface.co/ultronstudio/SOVA/tree/SOVA-12L-Experimental
- Autor: https://petrvurm.cz
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
