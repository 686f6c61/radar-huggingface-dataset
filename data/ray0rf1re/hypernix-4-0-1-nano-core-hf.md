# ray0rf1re/hyperNix.4.0.1-nano-core-hf

## Resumen

hyperNix.4.0.1-nano-core-hf es la copia en formato Transformers de hyperNix.4.0.1-nano-core, un modelo de lenguage muy pequeno de 3,48 millones de parametros desarrollado por el usuario ray0rf1re y entrenado desde cero con el framework propio HyperNix (arquitectura HyperNix0xV3). Surge como continuacion del modelo base ray0rf1re/hyperNix.4-nano-core mediante preentrenamiento continuado sobre unos 1.460 millones de tokens adicionales, con un presupuesto de contexto de 1.664 tokens por ejemplo y 212.992 tokens por paso.

El modelo esta orientado a generacion de texto conversacional en ingles y es un experimento de investigacion: su propia model card advierte de que produce hechos erroneos, codigo roto y aritmetica incorrecta, y que no ha recibido ajuste de seguridad. Su relevancia es limitada fuera del ambito academico o de prototipado, pero resulta interesante como ejemplo reproducible de entrenamiento desde cero en una unica GPU consumer (GTX 1080 de 8 GB) con logs de TensorBoard publicados.

La distribucion se realiza con la libreria hypernix 0.73.3 y requiere `trust_remote_code=True` al cargarse como modelo Transformers. La licencia MITNC-1.0 es source-available pero no aprobada por la OSI, e incluye exclusiones explicitas para Anthropic y sus afiliados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer, codigo personalizado) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.664 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0, source-available, no OSI) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura HyperNix0xV3 implementada en el framework HyperNix 0.73.3, con pesos en safetensors y codigo personalizado (`custom_code`). Se trata de un modelo denso de 3,48 millones de parametros entrenado en precision fp32 sobre una NVIDIA GeForce GTX 1080 de 8 GB, con un Intel Core i7-7700 y 32 GB de RAM, usando PyTorch 2.14.1 con CUDA 12.6. El optimizador es PressureCookerV7 balanced con momento en fp32 y un LR pico de 0,0002, durante 6.855 pasos y 64,5 horas de entrenamiento (2,69 dias).

La fase de preentrenamiento continuado consumio 1.460.060.160 tokens en streaming repartidos entre wikimedia/wikipedia (510.057.600 tokens), openbmb/UltraData-Math (450.000.512), nvidia/Nemotron-Math-v2 (300.000.896) y QuixiAI/open-instruct-uncensored (200.001.152); Abirate/english_quotes tenia un presupuesto de 10 millones pero se consumieron 0 tokens. El modelo base previo se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. La perdida de validacion bajo de 3,603 a 2,817 durante esta etapa. No se documenta RLHF, DPO ni ninguna innovacion tecnica de decodificacion o atencion.

## Capacidades

- Generacion de texto autoregresiva en ingles con decodificacion por muestreo (temperature 0,7 en los ejemplos publicados).
- Formato conversacional basico, con plantilla de chat minima o no documentada.
- Exposicion como pipeline `text-generation` en Transformers (con `trust_remote_code=True`).
- Generacion de codigo y matematicas solo de forma muy limitada y con errores frecuentes, segun los propios ejemplos del autor.
- No dispone de tool calling, function calling, modo agente, vision, audio, thinking mode ni capacidades multilingues.
- Registro de entrenamiento con TensorBoard en la carpeta `runs/` del repositorio.

## Casos de uso

- Prototipado de pipelines de generacion de texto en entornos de investigacion: sirve para validar infraestructura de carga con `hypernix.wrap.from_pretrained` y la integracion con Transformers en un modelo de menos de 4 millones de parametros que cabe en cualquier GPU.
- Estudio academico de entrenamiento desde cero: los logs de TensorBoard y la curva de perdida publicada (de 3,603 a 2,817 en validacion) permiten reproducir y analizar el efecto de mezclas de datos matematicos y de instrucciones en modelos muy pequenos.
- Pruebas de bajo coste de decodificacion y muestreo: al ser un modelo de 3,48 M de parametros, resulta adecuado para experimentar con temperaturas, longitudes de generacion y latencias en entornos de desarrollo locales.
- Educacion en arquitecturas de transformers: el codigo HyperNix0xV3 y los scripts de entrenamiento publicados permiten ilustrar el ciclo completo de preentrenamiento con un presupuesto de computo minimo (una GTX 1080).
- Pruebas de seguridad y evaluacion de sesgos en modelos no alineados: sirve como caso de estudio de las salidas de un modelo sin ajuste de seguridad entrenado parcialmente con un dataset de instrucciones sin censura.
- Validacion de licencias y cumplimiento: modelo de prueba para evaluar flujos de revision de licencias source-available con clausulas de exclusion (MITNC-1.0) en organizaciones que gestionan modelos propietarios.
- No es adecuado para atencion al cliente, generacion de codigo en produccion, analisis factual ni matematicas, dado que el propio autor documenta errores sistematicos en esos dominios.

## Benchmarks y rendimiento

La model card indica explicitamente: "Benchmarks have not finished yet." No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado que los pesos ocupan unos 13,9 MB (3.481.172 parametros x 4 bytes) mas las activaciones y el activador; el requisito real dependera del contexto y del framework.
- GPU recomendadas: cualquier GPU consumer o integrada con al menos 1 GB de VRAM; el propio entrenamiento se realizo en una GTX 1080 de 8 GB.
- Cabe ampliamente en GPU consumer: GTX 1080, RTX 3060, RTX 4090, e incluso CPU con suficiente RAM.
- Opciones de despliegue: libreria hypernix 0.73.3 (metodo recomendado, `hypernix.wrap`), Transformers con `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; para 3,48 M de parametros se espera una generacion muy rapida en cualquier GPU moderna, pero no hay medidas publicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada mas alla del modelo base ray0rf1re/hyperNix.4-nano-core, del que este es una continuacion.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hyperNix.4.0.1-nano-core | 3.481.172 | 1.664 tokens | MITNC-1.0 | Este modelo; preentrenamiento continuado |
| hyperNix.4-nano-core | no disponible | no disponible | no disponible | Modelo base, entrenado con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1 |

No disponible para otros modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo de investigacion muy pequeno: el autor advierte de hechos erroneos, codigo roto y aritmetica deficiente. Los ejemplos publicados muestran repeticiones y errores evidentes (p. ej. respuestas sin sentido a "What is 12 + 30?").
- Sin ajuste de seguridad: puede generar contenido inapropiado o sesgado; no debe exponerse directamente a usuarios finales.
- Solo ingles; no hay soporte multilingue.
- Contexto de entrenamiento limitado a 1.664 tokens, lo que restringe tareas que requieran memoria larga.
- Licencia MITNC-1.0: no es una licencia open source aprobada por la OSI, es source-available, y excluye explicitamente a Anthropic, PBC y afiliados. Ademas reserva derechos de text-and-data-mining contra esas partes. Revisar el archivo LICENSE antes de cualquier uso comercial.
- Los datasets de entrenamiento conservan sus propias licencias y no quedan relicenciados por MITNC-1.0.
- Requiere codigo personalizado (`custom_code`) para cargarse: revisar el codigo antes de ejecutarlo.
- Riesgo alto de alucinacion y de generacion incoherente en produccion; no se recomienda su uso fuera de educacion, investigacion o prototipado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano-core-hf
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Copia original (referencia en la model card): ray0rf1re/hyperNix.4.0.1-nano-core
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset openbmb/UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset nvidia/Nemotron-Math-v2: https://huggingface.co/datasets/nvidia/Nemotron-Math-v2
- Dataset QuixiAI/open-instruct-uncensored: https://huggingface.co/datasets/QuixiAI/open-instruct-uncensored
- Dataset Abirate/english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
