# useworkloom/wrkl-redact-tall

## Resumen

`useworkloom/wrkl-redact-tall` es un modelo de clasificacion de tokens orientado a la deteccion y redaccion de informacion personal identificable (PII) en cargas JSON y trazas de depuracion. Lo desarrolla Workloom Labs (useworkloom.com) como parte de la linea Workloom Guard, que incluye las variantes espresso, tall, grande y venti, y se publica bajo licencia Apache-2.0.

Se construye sobre el encoder jhu-clsp/ettin-encoder-150m (ModernBERT), con 149.621.013 parametros y un limite practico de 512 tokens por ventana. Su propuesta diferencial no es solo clasificar entidades PII, sino hacerlo de forma "JSON-safe": identificar valores sensibles sin alterar claves de esquema, literales de codigo ni direcciones internas como 127.0.0.1, de modo que la salida siga siendo un documento JSON valido.

Es relevante para equipos que necesitan redactar datos antes de enviarlos a un LLM o a un servicio de terceros, con inferencia en CPU. El modelo se distribuye con pesos safetensors y variantes ONNX, incluida una cuantizacion INT8 de 349,3 MB con latencias medidas de 40,82 ms (64 tokens) y 308,64 ms (512 tokens) en cuatro hilos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), base jhu-clsp/ettin-encoder-150m |
| Parametros totales | 149.621.013 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 512 tokens por ventana en los ejemplos de inferencia; 900 tokens con split y stride=64 en pruebas del autor |
| Tipos de cuantizacion | FP32, INT8 ONNX (int8_selective_wqkv_wi) |
| Idiomas soportados | Ingles y multilingue (segun metadatos; no se detallan idiomas concretos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 149,6 millones de parametros con cabeza de token-classification (esquema BIO), heredado de jhu-clsp/ettin-encoder-150m. Trabaja sobre ventanas de hasta 512 tokens y se evalua con la agregacion simple de `pipeline`. La cuantizacion INT8 selective_wqkv_wi reduce el artefacto ONNX a 349,3 MB manteniendo un 99,99% de acuerdo binario de tokens PII y un 99,95% de acuerdo exacto de etiquetas BIO respecto a FP32 sobre 100 documentos de estres.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o ajuste supervisado de etiquetas. Si se conoce la evaluacion: la ejecucion con el arnes piimb v0.3.0 sobre 150.022 frases, con puntuaciones autoinformatadas, y la existencia de un conjunto de estres propio (wrkl-guard-stress, 660 documentos y 580 documentos fuera de dominio) publicado en GitHub bajo Apache-2.0. Entre las innovaciones destaca el diseño JSON-safe, que evita etiquetar claves de esquema y valores no sensibles en JSON anidado.

## Capacidades

- Deteccion y redaccion de PII en texto plano: identidades, correos electronicos, telefonos, secretos de API y direcciones locales.
- Token classification con etiquetado BIO y agregacion de entidades.
- Preservacion de la estructura JSON: en pruebas del autor, 3/3 documentos anidados siguieron siendo JSON valido, con 7/7 claves de esquema y 127.0.0.1 preservadas.
- Redaccion reversible mediante boveda (vault), con restauracion exacta en 4/4 cadenas de la prueba de humo.
- Manejo de offsets con Unicode, emojis y RTL: 13/13 en las pruebas del autor.
- Robustez ante segmentacion por ventanas en frontera de 900 tokens con stride=64: 6/6.
- Baja tasa de falsos positivos en documentos limpios: 0,0% de CleanFP en JSON y stacktraces limpios, y 8,3% a nivel de documento en 120 trampas adversarias sin PII.
- Clasificacion de entidades con entrenamiento en ingles y declaracion multilingue; las metricas por idioma (AI4Privacy-Multi 85,18% F1, MAPA EUR-Lex 45,15% F1) sugieren una calidad sensiblemente inferior en textos regionales europeos.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni vision: es exclusivamente un clasificador de tokens.

## Casos de uso

- Saneado previo a llamadas a LLM: interceptar el prompt del usuario y redactar identidades, correos y numeros de identificacion antes de enviarlo a un proveedor externo o a un modelo alojado fuera de la red corporativa, aprovechando el modo JSON-safe para no romper payloads estructurados.
- Redaccion de registros y trazas de depuracion: procesar lineas de log y stacktraces enviadas a sistemas de observabilidad, donde el modelo mantiene intactas las claves de identificacion de esquema y las direcciones locales (127.0.0.1) segun las pruebas de estres del autor.
- Enmascarado de datos en pipelines de entrenamiento: anonimizar conversaciones o documentos antes de almacenarlos en un data lake o de usarlos para ajuste, con la opcion de restaurar los valores originales mediante la boveda reversible.
- Puerta de entrada de bajo coste en arquitecturas edge o gateway: con 349,3 MB de ONNX INT8 y 40,82 ms p50 para 64 tokens en CPU de cuatro hilos, es viable ejecutarlo en un sidecar por peticion sin GPU dedicada.
- Preprocesado de configuraciones y manifiestos: revisar archivos JSON de Kubernetes o configuraciones de despliegue en busca de credenciales, con 100% de F1 en JSON de K8s en la suite fuera de dominio del autor.
- Filtro de disponible en integraciones de correo o soporte: detectar correos, telefonos y datos de cliente en plantillas y mensajes entrantes antes de derivarlos a un canal analitico, combinando el modelo con reglas regex para identificadores nacionales estrictos.

## Benchmarks y rendimiento

Las puntuaciones de PIIMB son autoinformatadas mediante el CLI piimb v0.3.0 sobre 150.022 frases (pendientes de revision de leaderboard publico, segun el autor).

| Evaluacion | Metrica | Valor |
|---|---|---|
| PIIMB (promedio) | Avg F1 | 79,35% |
| PIIMB (principal) | F2 | 77,70% |
| PIIMB - Nemotron-PII | F1 | 95,51% |
| PIIMB - AI4Privacy-EN | F1 | 93,14% |
| PIIMB - Gretel | F1 | 93,04% |
| PIIMB - AI4Privacy-Multi | F1 | 85,18% |
| PIIMB - Privy | F1 | 64,06% |
| PIIMB - MAPA EUR-Lex | F1 | 45,15% |
| Suite de estres propia (660 docs) | Char F1 | 97,55% |
| Suite de estres propia (660 docs) | Precisión / recall | 95,3% / 99,9% |
| Suite de estres propia (660 docs) | JSON survival | 100,0% |
| Suite de estres propia (660 docs) | CleanFP en JSON/stacktraces limpios | 0,0% |
| Suite adversarial (N=120 trampas sin PII) | CleanFP a nivel de documento | 8,3% |
| Suite fuera de dominio (580 docs) | Char F1 | 96,17% |
| Suite fuera de dominio (580 docs) | K8s JSON F1 | 100,0% |

Latencia y paridad en CPU (AMD EPYC 7763, 4 hilos, onnxruntime, CPUExecutionProvider):

| Entrada | p50 | p95 | Notas |
|---|---|---|---|
| 64 tokens | 40,82 ms | 42,11 ms | ONNX INT8 |
| 256 tokens | 150,17 ms | 164,51 ms | ONNX INT8 |
| 512 tokens | 308,64 ms | 316,04 ms | ONNX INT8 |
| Paridad FP32 INT8 | 99,99% acuerdo binario PII | 99,95% etiquetas BIO exactas | 100 documentos de estres |

Las pruebas de humo de integracion del autor muestran: 12/12 identificadores y telefonos detectados, 4/4 secretos de API, 1/4 en handles de pago regionales sin TLD (user@bank) y 3/4 en recall de cadenas con placeholder no etiquetado. Estos son pequeños tests de ingenieria, no evidencia estadistica.

## Requisitos de hardware

- VRAM estimada: el modelo no necesita GPU; en CPU se ejecuta con ONNX INT8 (349,3 MB en disco, sobre 1,0 GB de repositorio completo con los demas pesos). Precisión FP32 requiere aproximadamente 0,6 GB de memoria de trabajo para 150M parametros, mas activaciones.
- GPU recomendadas: cualquier GPU consumer moderna sirve con margen amplio (RTX 3090, RTX 4090), y tambien aceleradores de datacenter (A100, H100) si se comparte con otros servicios; para un despliegue de bajo volumen, CPU es la opcion mas eficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB de VRAM o mas, incluido hardware integrado.
- Opciones de despliegue: transformers pipeline de token-classification, onnxruntime con CPUExecutionProvider (es la ruta medida por el autor), exportacion a GGUF para llama.cpp u Ollama si se requiere, y despliegue via vLLM o TGI en modo encoder para lotes grandes (no validado en la informacion disponible).
- Latencia y throughput estimados: p50 de 40,82 ms por ventana de 64 tokens y 308,64 ms por ventana de 512 tokens en 4 hilos de AMD EPYC 7763; el throughput escala aproximadamente linealmente con el numero de hilos y no se han publicado cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Resultado PIIMB (F2 / Avg) | Disponibilidad |
|---|---|---|---|---|---|
| useworkloom/wrkl-redact-tall | 149,6M | 512 tokens | Apache-2.0 | 77,70% / 79,35% (auto-reportado) | Hub de Hugging Face |
| Nemotron-PII | No disponible | No disponible | No disponible | No disponible (95,51% F1 en el subconjunto Nemotron-PII segun la evaluacion del autor) | No disponible |
| AI4Privacy-EN | No disponible | No disponible | No disponible | No disponible (93,14% F1 en su subconjunto) | No disponible |
| Gretel PII | No disponible | No disponible | No disponible | No disponible (93,04% F1 en su subconjunto) | No disponible |
| Privy | No disponible | No disponible | No disponible | No disponible (64,06% F1 en su subconjunto) | No disponible |

No se han publicado comparativas de parametros, contexto o licencia de los modelos competidores en la informacion disponible; las cifras F1 de la tabla corresponden a los subconjuntos de PIIMB evaluados por el autor del propio modelo, no a comparaciones frente a frente con el mismo conjunto.

## Limitaciones y advertencias

- Las puntuaciones de PIIMB son autoinformatadas y estan pendientes de revision del leaderboard publico; las suites de estres (wrkl-guard-stress) estan creadas por el propio autor, lo que introduce un sesgo de seleccion en los resultados.
- Rendimiento notablemente inferior en identificadores regionales: 45,15% F1 en MAPA EUR-Lex y 64,06% en Privy, y solo 1/4 en handles de pago sin TLD (user@bank). El autor recomienda complementarlo con reglas regex para identificadores nacionales estrictos.
- Ventana practica de 512 tokens: los documentos largos requieren segmentacion por ventanas con solapamiento (stride=64); el comportamiento fuera de esa configuracion no esta documentado.
- Riesgo de alucinacion bajo: al no ser un modelo generativo no inventa texto, pero puede producir falsos positivos en tokens ambiguos (8,3% de CleanFP a nivel de documento en 120 trampas adversarias) o falsos negativos en entidades no vistas.
- Restriccion de licencia: Apache-2.0 permite uso comercial, modificacion y distribucion, pero no incluye garantia ni patentes; conviene verificar atribucion del modelo base jhu-clsp/ettin-encoder-150m, tambien Apache-2.0 segun los metadatos.
- El modelo es solo de clasificacion de tokens: no genera redacciones, no valida la salida JSON completa y no sustituye un proceso de anonimizacion auditado; en produccion el autor recomienda una lista de permitidos con hash sha256 y reglas adicionales.
- El repositorio tiene 1,0 GB mientras que el ONNX INT8 es de 349,3 MB; hay que descargar solo el artefacto necesario mediante hf_hub_download.
- No hay metricas de sesgo demografico publicadas ni datos sobre el idioma espanol, por lo que no se puede garantizar calidad en texto en castellano mas alla de la declaracion generica multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/useworkloom/wrkl-redact-tall
- Modelo base jhu-clsp/ettin-encoder-150m: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Web de Workloom Labs: https://useworkloom.com
- Portal wrkl.dev: https://wrkl.dev
- Suite de estres abierta wrkl-guard-stress: https://github.com/useworkloom/wrkl-guard-stress
- Arnes PIIMB v0.3.0: no se proporciona URL en la informacion disponible
- Paper: no disponible
