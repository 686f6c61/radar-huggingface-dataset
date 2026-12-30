# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Strata es una distribucion de pesos cuantizados del modelo base NemoChonk-Flash-422B-A24B-Preview de Mistral AI, un modelo de mezcla de expertos (MoE) con 422.000 millones de parametros totales y 24.000 millones activos orientado a generacion de texto. La publica Xylolabs como proyecto independiente de la comunidad, con pesos empaquetados especificamente para cuatro chips Tenstorrent Blackhole (configuracion P300x2, es decir, TT-QuietBox 2).

El repositorio ocupa 150,73 GB y emplea una mezcla de cuantizacion de 2 y 3 bits, con 40 bloques GDP ejecutados en BFP4 para dejar espacio a los expertos en 3 bits. El autor reporta una generacion de 17,7 tokens por segundo con un usuario y una divergencia KL media de 0,152 respecto a los pesos MXFP4 originales, lo que permite ejecutar un modelo de 422.000 millones de parametros en aceleradores de red dedicados al razonamiento en lugar de GPU convencionales.

Su relevancia actual es doble: por un lado demuestra una ruta de despliegue de modelos MoE enormes en silicio ajeno a NVIDIA, y por otro documenta con datos abiertos (KL por conjunto de evaluacion, TTFT, consumo en vatios y joules por token) el coste real de comprimir a 2-3 bits un modelo frontier de tipo Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de un transformer; no se detalla la arquitectura interna del modelo base |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) |
| Longitud de contexto | 4.224 tokens en total (prompt de hasta 2.048 tokens y respuesta); ventana efectiva limitada por el entorno tt-model |
| Tipos de cuantizacion | Mezcla de 2 y 3 bits en los pesos empaquetados (store Strata); 40 bloques GDP en BFP4; referencias frente a pesos MXFP4 originales |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como other en Hugging Face) |
| Formato de pesos | Store Strata de 150,73 GB para Tenstorrent Blackhole; paquete adicional tt-model para servir con tt-model-manager |

## Arquitectura y entrenamiento

El modelo base es un MoE con 422.000 millones de parametros totales y 24.000 millones activos, dato que apunta a un ratio de activacion cercano al 5,7 % y a un diseno del tipo sparse transformer. Esta distribucion no ha entrenado el modelo: parte de los pesos MXFP4 publicados por Mistral y los reempaqueta para el hardware Blackhole de Tenstorrent mediante su flujo tensix-bfp-gptq, dividiendo el grafo en 40 bloques GDP que se ejecutan en BFP4 y reservando el ahorro de precision para cuantizar los expertos a 3 bits.

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF, DPO u otros metodos de alineamiento del modelo base. Tampoco se documenta decodificacion especulativa en uso: la medicion de rendimiento se realizo con MTP (multi-token prediction) desactivado y con el boost de frecuencia de la CPU anfitriona apagado, para aislar el comportamiento del chip.

## Capacidades

- Generacion de texto en modo «texto solamente»: la model card descarta explicitamente cualquier otra modalidad, por lo que no hay vision, audio ni entrada multimodal.
- Razonamiento y generacion con un MoE de 422.000 millones de parametros, aunque la ventana practica se limita a prompts de 2.048 tokens y 4.224 tokens incluyendo respuesta.
- Concurrencia nula documentada: el despliegue descrito sirve a un unico usuario.
- Atencion de hasta 512 tokens de prompt y 128 tokens de respuesta en la medicion principal de TTFT y velocidad.
- Integracion con agentes de codificacion mediante la instruccion de arranque en una linea para tt-model; no se detalla soporte de tool calling ni de function calling.
- Orquestacion multi-paso y modo de razonamiento extendido: no disponible en la informacion publicada.
- Idiomas soportados: no disponible, aunque el modelo base pertenece a la familia Mistral, europa-centrica en su licenciamiento y diseno.

## Casos de uso

- Evaluacion de hardware Tenstorrent en produccion interna: la model card incluye un quickstart reproducible con `hf download`, `tt-model pull`, `tt-model serve` y `tt-model check`, de modo que un equipo puede medir TTFT, tokens por segundo y consumo en vatios reales sobre un TT-QuietBox 2 antes de comprometer despliegues.
- Investigacion sobre cuantizacion extrema en MoE: el store incluye KL por conjunto de evaluacion (WikiText, held-out y chat) medido sobre 3.060 tokens, lo que permite comparar la fidelidad de tecnicas de 2-3 bits frente a los pesos MXFP4 originales.
- Prototipado de asistentes internos de baja concurrencia: con un solo usuario y 17,7 tokens por segundo, encaja en escenarios de edicion asistida o generacion de borradores donde la latencia es asumible y el valor esta en la calidad del modelo grande.
- Pruebas de continuidad de funcionamiento en entornos de bajo presupuesto energetico: el consumo reportado de 180,1 W por chip y 10,18 J por token da una referencia concreta para dimensionar instalaciones con restricciones de energia.
- Validacion de licenciamiento en proyectos corporativos: sirve para estudiar en la practica las obligaciones de la Mistral 5 Ecosystem Open-Weight License antes de adoptar la familia Mistral 5 en un producto.
- Formacion tecnica sobre compilacion y empaquetado de grafos: el repositorio tensix-bfp-gptq y la division en 40 bloques GDP son material de estudio para ingieneria de compiladores de modelos a aceleradores no convencionales.
- Comparativas de coste en razonamiento largo con modelos mucho menores en GPU: permite contrastar el coste por token de ejecutar un 422B activando 24B frente a opciones densas desplegadas en vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Si hay metricas de fidelidad de cuantizacion y de ejecucion en chips:

| Metrica | Valor |
|---|---|
| Tamano del store | 150,73 GB |
| Velocidad de generacion | 17,7 tok/s (un usuario, MTP off); 15,5 tok/s tras 4.096 tokens |
| Divergencia KL, WikiText | 0,2041 |
| Divergencia KL, held-out | 0,1516 |
| Divergencia KL, chat | 0,0998 |
| Divergencia KL media | 0,1518 |
| Coincidencia Top-1 | 85,3 % |
| TTFT (prompt 512, respuesta 128) | 2,35 s |
| Velocidad de prompt | 217,8 tok/s |
| Potencia | 180,1 W por chip |
| Energia por token | 10,18 J/token |
| Memoria por chip | 31,31 GiB |

Las divergencias KL se midieron frente a los pesos MXFP4 originales sobre 3.060 tokens en los propios chips; Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware

- Hardware objetivo: cuatro chips Tenstorrent Blackhole en configuracion P300x2, es decir, un sistema TT-QuietBox 2. No esta soportado en GPU NVIDIA, AMD ni en consumer.
- Memoria por chip: 31,31 GiB durante la inferencia medida, compatible con los 32 GiB de un Blackhole.
- Taman del store en disco: 150,73 GB de pesos empaquetados, mas el paquete tt-model descargado aparte.
- No cabe en ninguna GPU de consumo: ni siquiera el minimo de 150 GB de los archivos entra en una RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo sin un reparto muy agresivo.
- Opciones de despliegue: tt-model-manager (`tt-model pull`, `tt-model serve`); no hay pesos GGUF, safetensors estandar ni integracion documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 2,35 s de TTFT para 512 tokens de prompt y 128 de respuesta, 217,8 tok/s de procesamiento de prompt, 17,7 tok/s de generacion y 15,5 tok/s despues de 4.096 tokens.
- Energia: 180,1 W por chip y 10,18 J por token en el escenario medido.
- Restricciones operativas: un solo usuario, MTP desactivado y boost de CPU anfitriona desactivado durante las mediciones.

## Comparativa con modelos similares

No hay datos comparativos suficientes en la informacion proporcionada; los modelos de referencia se listan con los unicos datos disponibles.

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NemoChonk-Flash-422B-A24B-Preview-Strata | 422B | 24B | 4.224 tokens (en tt-model) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, requiere TT-QuietBox 2 |
| Mistral AI NemoChonk-Flash-422B-A24B-Preview (base) | 422B | 24B | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, pesos MXFP4 de referencia |
| NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model | 422B | 24B | 4.224 tokens | Mistral 5 Ecosystem Open-Weight License | Paquete de despliegue tt-model, Hugging Face |

Respecto al base, la diferencia medible es de fidelidad: divergencia KL media de 0,1518 y 85,3 % de coincidencia Top-1 frente a los pesos MXFP4, con un store de 150,73 GB que cabe en cuatro chips Blackhole.

## Limitaciones y advertencias

- Solo texto: no hay vision, audio ni multimodalidad en esta distribucion.
- Contexto muy reducido para su categoria: 2.048 tokens de prompt y 4.224 en total, lo que descarta casos de uso con documentos largos o RAG extenso.
- Un solo usuario: no hay servidor de inferencia batcheado probado ni garantias de concurrencia.
- La cuantizacion a 2-3 bits introduce degradacion medible: 0,1518 de KL media y solo 85,3 % de coincidencia Top-1 respecto al original MXFP4; en tareas sensibles a tokens exactos (codigo, cifras, identificadores) conviene validar con evaluaciones propias.
- Riesgo de alucinacion: es un modelo base de generacion de texto sin datos publicados de alineamiento en esta ficha; no hay mediciones de seguridad.
- Idiomas no especificados, por lo que el comportamiento fuera de los idiomas mayoritarios de Mistral es desconocido.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige un acuerdo separado con Mistral para operar el modelo como servicio (Model-as-a-Service) y para empresas con mas de 1.000 millones de dolares de ingresos en 12 meses. Requiere ademas atribucion segun NOTICE.
- Dependencia total de hardware Tenstorrent: no hay rutas alternativas de ejecucion documentadas; el repositorio de 150 GB no es portable a GPU estandar.
- Proyecto comunitario: el autor declara no estar afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de esa empresa.
- Estado de vista previa (Preview): con 29 descargas y 0 likes, no hay evidencia comunitaria de estabilidad a largo plazo.
- Las mediciones de rendimiento son de un unico escenario (prompt 512, respuesta 128, un usuario) y no extrapolables sin pruebas propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Paquete de despliegue tt-model: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-strata/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata/blob/main/LICENSE
- Nota de atribucion: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata/blob/main/NOTICE
- Metodologia de benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata/blob/main/BENCHMARKS.md
- Grafica de divergencia KL: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata/blob/main/accuracy-by-size.png
