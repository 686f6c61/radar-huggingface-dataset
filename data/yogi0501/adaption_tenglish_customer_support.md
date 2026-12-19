# yogi0501/adaption_tenglish_customer_support

## Resumen

`adaption_tenglish_customer_support` es un adaptador LoRA (PEFT) publicado por el usuario yogi0501 sobre el modelo base `Qwen/Qwen3.6-27B`. Se trata de un ajuste fino supervisado (SFT) orientado a atención al cliente en tenglish (una variante mixta de telugu e inglés), generado con la herramienta AutoScientist de Adaption Labs. El adaptador modifica las proyecciones de atención y de la MLP del modelo base mediante LoRA con rango 64 y alpha 128.

El repositorio contiene únicamente los pesos del adaptador (1,3 GB en safetensors), no un modelo completo: para usarlo es imprescindible descargar el modelo base Qwen3.6-27B y fusionar o cargar el adaptador con la librería PEFT. El entrenamiento se realizó sobre 19.592 filas de datos conversacionales adaptados, con predominio del dominio corporativo-empresarial (43 %) y financiero personal (12 %).

Su relevancia es limitada y experimental: no tiene descargas ni valoraciones, la evaluación publicada muestra una tasa de victoria del 37 % frente al modelo base en el dominio general (es decir, el adaptador rinde por debajo del base en ese conjunto), y la licencia figura como "other" sin detalle de términos. Debe tratarse como un artefacto de investigación o prueba de concepto, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (modelo base Qwen/Qwen3.6-27B) |
| Parametros totales | No disponible (el adaptador ocupa 1,3 GB en safetensors; el modelo base tiene 27B) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (no se especifica en la model card) |
| Tipos de cuantizacion | No disponible; el adaptador se guarda en FP32 sin cuantizar |
| Idiomas soportados | Ingles (segun metadatos); el dataset se orienta a tenglish, pero el campo language solo declara en |
| Licencia | other (sin terminos detallados) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, tensores FP32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.6-27B`, un transformer decoder-only de 27.000 millones de parametros. El ajuste es un LoRA con rango 64, alpha 128, dropout 0 y modulos entrenables `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se hizo en precisión mixta BF16 con pesos maestros FP32, que son los que se exportan. Hiperparametros: 3 epocas, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1, `train_on_inputs` desactivado, batch size "max" y 5 evaluaciones intermedias.

Los datos de entrenamiento son 19.592 filas en formato chat con la siguiente distribucion por dominio: corporate-business 43 %, personal-finance 12 %, technology 10 %, language 9 %, code 7 %, how-to 5 %, writing-editing-communication 5 %, culture 2 %, medical 2 %, science 2 % y academic-education 2 %. No se documenta el numero de tokens totales, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el metodo declarado es exclusivamente SFT. La innovacion tecnica destacable es el uso del pipeline AutoScientist de Adaption Labs para automatizar la adaptacion de datos y el ajuste.

## Capacidades

- Generacion de texto conversacional en el dominio de atencion al cliente, heredada del modelo base Qwen3.6-27B.
- Razonamiento, codigo y matematicas: capacidades propias del modelo base, no verificadas especificamente tras el ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado; depende del modelo base.
- Capacidades multilingues: el campo language declara solo ingles; el dataset se orienta a tenglish (telugu-ingles), pero no hay evaluacion multilingue publicada.
- Modo de pensamiento (etiquetas think): no documentado para este adaptador; depende del modelo base.
- Vision y audio: no disponibles en este adaptador.

## Casos de uso

- Atencion al cliente en tenglish: el adaptador se entreno especificamente sobre conversaciones de soporte en tenglish, por lo que puede gestionar respuestas multi-turno en ese registro linguistico siempre que se cargue sobre Qwen3.6-27B.
- Clasificacion y enrutado de tickets: el dominio corporativo-empresarial domina el dataset (43 %), lo que permite usar el adaptador para categorizar consultas o generar respuestas plantilla en un flujo de soporte.
- Asistencia en consultas financieras personales: el 12 % del dataset cubre personal-finance, util para prototipos de chatbot que respondan dudas basicas de productos financieros.
- Generacion de respuestas de soporte tecnico: el 10 % de technology y el 7 % de code permiten prototipar respuestas a incidencias tecnicas o preguntas sobre software.
- Investigacion sobre adaptacion de datos sinteticos: el artefacto sirve como ejemplo reproducible del pipeline AutoScientist con hiperparametros documentados (LoRA r=64, alpha=128, 3 epocas).
- Evaluacion comparativa de adaptadores LoRA: al incluir una tasa de victoria del 37 % frente al base, es util como caso de estudio de ajuste fino que degrada el rendimiento general.
- Prototipado de asistentes conversacionales bilingues telugu-ingles: aunque el campo language solo declara en, el dataset de tenglish sugiere uso experimental en ese registro, con validacion manual obligatoria.

## Benchmarks y rendimiento

La model card solo publica una metrica de evaluacion: tasa de victoria frente al modelo base en un conjunto de test held-out dentro de la distribucion y en un conjunto especifico de dominio.

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| general | 37 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Una tasa de victoria del 37 % implica que el adaptador pierde frente al modelo base en el 63 % restante de las comparaciones en el dominio general, lo que sugiere un ajuste excesivamente especializado o un posible olvido catastrofico.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 1,3 GB en FP32, pero requiere cargar el modelo base Qwen3.6-27B. En BF16 el base necesita aproximadamente 54 GB de VRAM; en cuantizacion 4 bits, alrededor de 15-16 GB; en 8 bits, unos 28-30 GB. Estas cifras son estimaciones basadas en el tamano del base, no datos publicados en la model card.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; A100 40 GB o L40S 48 GB con cuantizacion 8 bits; RTX 4090 24 GB solo con cuantizacion 4 bits del modelo base.
- Cabe en GPU consumer: si, en RTX 4090 24 GB o RTX 3090 24 GB con cuantizacion 4 bits del base; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) es ajustado y requiere cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (metodo documentado en la model card, con `merge_and_unload()` para fusionar el adaptador), vLLM con soporte LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona y convierte el modelo base a GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_tenglish_customer_support (LoRA sobre Qwen3.6-27B) | 27B base + adaptador LoRA r=64 | No disponible | 37 % win rate vs. base en general | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (modelo base) | 27B | No disponible en la informacion proporcionada | Referencia base | No disponible en la informacion proporcionada | Hugging Face |
| Adaptadores LoRA de dominio publicos sobre Qwen (genericos) | Variable | Depende del base | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria (adaptadores LoRA de atencion al cliente); la comparativa queda limitada al modelo base.

## Limitaciones y advertencias

- Tasa de victoria del 37 % frente al modelo base en el dominio general: el adaptador empeora el rendimiento general respecto al base, lo que indica sobreajuste al dominio de entrenamiento.
- Sesgos conocidos: no documentados; el dataset tiene un fuerte sesgo hacia corporate-business (43 %) y personal-finance (12 %), lo que puede sesgar las respuestas hacia esos dominios.
- Riesgo de alucinacion: no evaluado; heredado del modelo base y potencialmente agravado por el ajuste SFT con datos adaptados.
- Limitaciones de contexto e idioma: el campo language solo declara ingles; el uso en tenglish es inferido del nombre del dataset y no esta validado. La longitud de contexto no se documenta.
- Restricciones de licencia: licencia "other" sin terminos publicados en la model card; antes de cualquier uso comercial hay que consultar los terminos del modelo base Qwen3.6-27B y del repositorio.
- Caveat para produccion: 0 descargas y 0 likes, sin pipeline declarado, sin evaluacion multilingue ni de seguridad; no debe desplegarse en produccion sin validacion propia.
- Dependencia obligatoria del modelo base Qwen/Qwen3.6-27B: el adaptador no es autonomo y no puede ejecutarse sin el.
- El adaptador se guarda en FP32 (1,3 GB), lo que incrementa el uso de memoria frente a adaptadores cuantizados.

## Enlaces

- Hugging Face: https://huggingface.co/yogi0501/adaption_tenglish_customer_support
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Adaption Labs (AutoScientist): https://adaptionlabs.ai
