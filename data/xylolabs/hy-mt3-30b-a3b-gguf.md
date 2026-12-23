# Xylolabs/Hy-MT3-30B-A3B-GGUF

## Resumen

Hy-MT3-30B-A3B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica Hy-MT3-30B-A3B, desarrollado originalmente por Tencent y empaquetado para llama.cpp por Xylolabs. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 30.064.725.888 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi la nomenclatura "30B-A3B"), disenado especificamente para tareas de traduccion multilingue en un amplio conjunto de idiomas, incluyendo espanol, ingles, chino, arabe, hindi y decenas de lenguas de menor recursos.

El modelo resuelve el problema de la traduccion automatica de alta calidad en un numero muy elevado de pares de idiomas con un coste computacional reducido gracias a su naturaleza MoE: aunque el checkpoint completo ocupa decenas de gigabytes, solo se activa una fraccion de los expertos en cada paso de inferencia. Esta version GGUF, publicada bajo licencia Apache 2.0 y con cuantizaciones desde Q2_K hasta Q8_0, permite ejecutar el modelo en GPU de consumo, Apple Silicon (Metal) o CPU mediante llama.cpp, con tamanos de archivo que van de 12,10 GB (Q2_K) a 29,50 GB (Q8_0).

Su relevancia actual radica en que ofrece una alternativa abierta y desplegable localmente para pipelines de traduccion profesional en mas de 90 idiomas, con metricas de calidad publicadas por cuantizacion (chrF++ en torno a 43-44 y divergencia KL frente al modelo original), lo que facilita decisiones informadas sobre el equilibrio entre precision y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, segun tags del modelo base |
| Parametros totales | 30.064.725.888 |
| Parametros activos | ~3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Mas de 90 idiomas, entre ellos zh, en, es, fr, de, it, pt, ru, ar, hi, ja, ko, vi, th, tr, nl, pl, uk, ca, eu, gl y muchos mas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con sidecar imatrix |

## Arquitectura y entrenamiento

El modelo base, tencent/Hy-MT3-30B-A3B, emplea una arquitectura Mixture of Experts con 30.064.725.888 parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. Esta version concreta es una cuantizacion GGUF generada por Xylolabs para su ejecucion con llama.cpp en CUDA, Metal o CPU, e incluye un archivo sidecar imatrix (240,99 MB) empleado para calibrar las cuantizaciones de baja precision.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador unicamente documenta el proceso de cuantizacion, las metricas de fidelidad frente al modelo original (KL en WikiText-2, Chat y held-out, y chrF++) y las instrucciones de ejecucion con llama.cpp, incluyendo el token EOS de fin de turno (120025) y el uso del flag --jinja para plantillas de chat.

## Capacidades

- Traduccion automatica multilingue en mas de 90 idiomas, con especial cobertura de lenguas asiaticas, europeas y de bajos recursos.
- Generacion de texto conversacional (tag "conversational").
- Ejecucion local mediante llama.cpp en CUDA, Metal y CPU.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Modo de traduccion directa con instrucciones en prompt (por ejemplo, "Translate the following text into Korean...").
- Soporte de cuantizacion con imatrix para preservar calidad en precisiones bajas.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Traduccion de documentacion tecnica a multiples idiomas: el modelo puede traducir simultaneamente a decenas de idiomas con una sola instancia, reduciendo la infraestructura necesaria frente a desplegar un modelo por par de idiomas.
- Localizacion de productos y sitios web: con soporte para mas de 90 idiomas, incluidos espanol, catalan, euskera y gallego, es adecuado para equipos de localizacion que necesitan cobertura amplia sin depender de APIs externas.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, permite traducir contenido sensible (legal, medico, interno) sin enviar datos a servicios en la nube.
- Atencion al cliente multilingue: el tag "conversational" y el soporte de plantillas de chat con --jinja permiten integrarlo en flujos conversacionales para responder en el idioma del usuario.
- Procesamiento por lotes de corpus multilingues: la cuantizacion Q4_K_M (18,98 GB) ofrece un equilibrio razonable entre calidad (chrF++ 43,81) y requisitos de memoria para traducir grandes volumenes en GPU de consumo.
- Despliegue en Apple Silicon o CPU: las cuantizaciones Q3_K_M (15,33 GB) y Q2_K (12,10 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, aunque con mayor divergencia KL respecto al original.
- Traduccion de contenido de comunidades y redes: la cobertura de idiomas como yue (cantonés), ceb (cebuano), war (waray) o ckb (kurdo sorani) lo hace util para plataformas con audiencias diversas.

## Benchmarks y rendimiento

Metricas de fidelidad y calidad publicadas por el cuantizador para cada archivo GGUF:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | chrF++ |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 29,50 GB | 0,042717 | 0,030018 | 0,066924 | 43,83 |
| Xylolabs Q6_K | 25,11 GB | 0,043942 | 0,032400 | 0,068222 | 44,00 |
| Xylolabs Q5_K_M | 21,96 GB | 0,048884 | 0,035770 | 0,099190 | 43,71 |
| Xylolabs Q4_K_M | 18,98 GB | 0,064053 | 0,044697 | 0,105201 | 43,81 |
| Xylolabs Q4_K_S | 17,25 GB | 0,074510 | 0,045868 | 0,111486 | 43,77 |
| Xylolabs IQ4_XS | 16,91 GB | 0,081084 | 0,048743 | 0,122981 | 43,80 |
| Xylolabs Q3_K_M | 15,33 GB | 0,130692 | 0,076324 | 0,168438 | 43,83 |
| Xylolabs Q2_K | 12,10 GB | 0,302520 | 0,177591 | 0,344441 | 43,33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET, etc.) ni comparativas frente a otros modelos de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,10 GB (Q2_K) y 29,50 GB (Q8_0) solo para los pesos; anadir margen para KV cache segun contexto (el ejemplo usa -c 8192).
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, suficiente para Q4_K_M y hasta Q5_K_M con contexto moderado), RTX 3090.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB, Q3_K_M o IQ4_XS con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-server, llama-completion), con soporte CUDA, Metal y CPU; requiere la version 5a09582d80600fb5b0a8966e870061bddc8a3732 o posterior.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Sidecar imatrix: Hy-MT3-30B-A3B.imatrix (240,99 MB).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de traduccion (parametros, contexto, rendimiento, licencia o disponibilidad). El unico modelo relacionado documentado es el modelo base tencent/Hy-MT3-30B-A3B, del que esta version es una cuantizacion GGUF.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la model card; en tareas de traduccion puede producir omisiones o adiciones, especialmente en cuantizaciones bajas (Q2_K muestra KL de 0,3025, muy superior a Q8_0).
- La calidad cae de forma notable por debajo de Q4_K_M: Q3_K_M y Q2_K incrementan la divergencia KL respecto al original.
- Longitud de contexto maxima no documentada; el ejemplo de ejecucion usa 8192 tokens.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los archivos LICENSE.txt y NOTICE del repositorio.
- Requiere una version concreta o posterior de llama.cpp y el flag --jinja para el correcto funcionamiento de la plantilla de chat.
- El token EOS de fin de turno es 120025; configuraciones incorrectas pueden truncar respuestas.
- El repositorio ocupa 157,4 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-30B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-30b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio del cuantizador (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
