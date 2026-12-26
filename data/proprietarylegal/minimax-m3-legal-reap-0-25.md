# ProprietaryLegal/minimax-m3-legal-reap-0.25

## Resumen

MiniMax-M3 Legal REAP 0.25 es un checkpoint derivado de MiniMax-M3, un modelo de mezcla de expertos (MoE) publicado por MiniMax, podado por PLI Labs (la rama de investigacion abierta de Proprietary Legal Intelligence) mediante la tecnica REAP de poda de expertos guiada por router y magnitudes de activacion. El objetivo declarado es servir de material de estudio para investigadores que trabajan en redaccion y revision juridica, no como modelo listo para produccion.

El podado elimina el 25 % de los expertos enrutados en las 57 capas dispersas del modelo (cada capa conserva entre 84 y 108 de sus 128 expertos), partiendo de un modelo base de unos 428 000 millones de parametros con unos 23 000 millones activos y quedando en aproximadamente 322 900 millones de parametros. La torre de vision y el proyector se han eliminado, por lo que el checkpoint es exclusivamente de texto y no ha sido reparado con entrenamiento posterior: la ejecucion de recuperacion se intento pero no se publico ninguna version reparada, y las comprobaciones de KL en held-out y de fidelidad nunca se completaron.

Su relevancia actual es metodologica: documenta de forma inusualmente transparente el proceso de poda (plan de corte con hash, semilla, conjunto de calibracion privado de 975 filas en 13 grupos, estado `SERIALIZED_UNVERIFIED`) y advierte explicitamente de que no existen puntuaciones de benchmarks juridicos publicadas para este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (sparse attention); 60 capas, capas densas 0-2 y 57 capas dispersas (3-59) con experto compartido y enrutamiento sigmoid top-4 |
| Parametros totales | 322 882 822 752 (aproximadamente 323B segun metadatos del Hub); el modelo original tenia unos 428B |
| Parametros activos | No disponible para el checkpoint podado; el modelo original declaraba unos 23B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; el layout de expertos separados permite cuantizacion a 4-bit NF4 con bitsandbytes (`BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4")`) y construccion de mascaras dispersas |
| Idiomas soportados | Ingles (en) |
| Licencia | MiniMax Community License (license: other) |
| Formato de pesos | Safetensors, BF16, expertos separados, 121 shards (645 832 896 384 bytes indexados, aproximadamente 601,5 GiB) |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura MoE de MiniMax-M3: 60 capas, con las capas 0 a 2 densas e intactas y las capas 3 a 59 dispersas, cada una con un experto compartido y enrutamiento sigmoid top-4. En estas 57 capas dispersas se han conservado entre 84 y 108 de los 128 expertos enrutados, con un objetivo de eliminacion del 0,25 aplicado con semilla 42 y un plan de corte documentado por hash (`6c2e2d74e5cc594f5f32d28cbcfdd31e573c995d2b807c03a95cd180a1f2f8de`). Los pesos y sesgos del router se recortaron sin renormalizar, y se retuvieron la atencion dispersa, las normalizaciones y los embeddings. Aunque la configuracion menciona prediccion multi-token (MTP), el indice no lista pesos MTP separados. La implementacion original en BF16 verifico resultados de forward identicos y enrutamiento top-k equivalente frente a expertos empaquetados; esa verificacion no dice nada sobre precision juridica.

El metodo de poda es REAP (arXiv:2510.13999): combina pesos del router con magnitudes de activacion. El estudio original encontro poca similitud entre pesos de expertos y exploro cortes en el rango 0,16-0,25 sin establecer un umbral seguro de podado. El conjunto de calibracion privado cubria 975 filas en 13 grupos por longitud y tarea (redaccion, resumenes, revision adversarial, abstención y transcripciones largas), con peso extra para redaccion y conteos minimos para proteger capas con pocas observaciones. El serializador reescribio un shard cada vez, manteniendo en memoria aproximadamente un buffer de shard mas un tensor. No hubo entrenamiento posterior de reparacion publicado; la conversion base a BF16 no tiene una revision upstream fijada.

## Capacidades

- Generacion de texto en ingles con el pipeline `text-generation`.
- Enrutamiento MoE top-4 sobre 84-108 expertos retenidos por capa dispersa, con experto compartido.
- Uso conversacional mediante la plantilla de chat incluida en el repositorio.
- Carga con `transformers` y codigo remoto (`trust_remote_code=True`), junto con el modulo `modeling_minimax_m3_vl_split.py`.
- Soporte de cuantizacion a 4-bit NF4 con bitsandbytes gracias al layout de expertos como capas lineales individuales.
- No incluye torre de vision ni proyector: sin capacidades multimodales.
- No hay evidencia publicada de tool calling, function calling, capacidades de agente o modo de razonamiento extendido para este checkpoint.
- Advertencia del autor: las comprobaciones de KL y fidelidad no se completaron y no hay puntuaciones de benchmarks juridicos.

## Casos de uso

- Investigacion sobre poda de modelos MoE: comparar el efecto de REAP al 25 % sobre 57 capas dispersas frente al modelo base, midiendo divergencia en distribuciones de salida y degradacion por tarea.
- Estudio de fidelidad factual en redaccion juridica: evaluar con abogados revisando cada fuente si las respuestas fluidas pierden hechos, citan mal las fuentes o no marcan evidencia ausente, tal como pide la propia model card.
- Revision adversarial de borradores: usar el modelo como generador de objeciones o listas de comprobacion sobre contratos y escritos, siempre con verificacion manual de cada afirmacion.
- Resumenes de transcripciones largas: el conjunto de calibracion incluyo transcripciones extensas, por lo que es un escenario de evaluacion directa para detectar perdida de informacion tras el podado.
- Tareas de abstención controlada: comprobar si el modelo pide informacion adicional o declara limites cuando falta evidencia, algo especialmente relevante en contexto juridico.
- Banco de pruebas para recetas de despliegue en hardware propio: validar cargas en 4-bit NF4 con bitsandbytes, construccion de mascaras dispersas y anchuras por capa adaptadas antes de construir los expertos.
- Comparativas metodologicas reproducibles: el plan de corte con hash y la semilla permiten reproducir estudios de sensibilidad con otros umbrales dentro del rango estudiado (0,16-0,25).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay puntuaciones de benchmarks juridicos publicadas, que las comprobaciones de KL en held-out y de fidelidad nunca se completaron y que el unico chequeo realizado fue una comparacion de forward y enrutamiento top-k en BF16 frente a los expertos empaquetados originales.

## Requisitos de hardware

- Peso en BF16: aproximadamente 601,5 GiB de datos tensoriales en 121 shards; requiere tipicamente 2 o mas nodos multi-GPU o GPUs con 80 GB o mas de memoria por equipo en configuracion repartida.
- Cuantizacion 4-bit NF4 con bitsandbytes: reduce el peso a una cuarta parte, en torno a 150-160 GiB de pesos mas overhead, lo que sigue situando el despliegue en el rango de multi-GPU profesional.
- No cabe en GPUs de consumo en BF16 ni de forma practica para una sola RTX 4090; solo con esquemas de offload agresivo y aceptando latencia muy alta.
- GPU recomendadas: no hay datos especificos en la informacion disponible; por tamano, el modelo apunta a H100, A100 80 GB o equivalentes en configuraciones de varios aceleradores.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la unica ruta documentada. No hay indicios de soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada. Limitacion importante: un loader debe fijar la anchura de cada capa desde `reap_adaptive_retained_experts_by_layer` de `config.json` antes de construir los expertos; el modulo incluido usa una anchura global de 108 salvo adaptacion, y `trust_remote_code=True` por si solo no realiza ese paso. No se suministra un loader independiente.
- Dependencias: el modulo incluido depende de las clases nativas MiniMax M3 VL de Transformers v5.12.0 en adelante; el 4.52.4 de la configuracion upstream no es una instruccion de carga valida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento juridico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3 Legal REAP 0.25 | Aprox. 323B totales (aprox. 23B activos en el original) | No disponible | Sin puntuaciones publicadas; estado `SERIALIZED_UNVERIFIED` | MiniMax Community License | Hugging Face, 33 descargas |
| MiniMax-M3 (base) | Aprox. 428B totales, aprox. 23B activos | No disponible | No disponible en esta informacion | MiniMax Community License | Hugging Face, `MiniMaxAI/MiniMax-M3` |
| MiniMax-M3 VL | No disponible en esta informacion | No disponible | No disponible | No disponible | Referenciado en la documentacion de Transformers |
| Otras alternativas legales MoE de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables adicionales identificados en la informacion proporcionada.

## Limitaciones y advertencias

- El estado de serializacion es `SERIALIZED_UNVERIFIED`: el autor advierte que las respuestas fluidas pueden perder hechos, citar mal las fuentes o no senalar evidencia ausente.
- No se ha reparado con entrenamiento posterior; se intento una ejecucion de recuperacion pero no se publico ninguna version reparada.
- Las comprobaciones de KL en held-out y de fidelidad nunca se completaron.
- No existen puntuaciones de benchmarks juridicos publicadas para este checkpoint.
- El autor prohibe explicitamente el uso en produccion, para asesoramiento juridico o en presentaciones sin revision.
- Riesgo de alucinacion y de fidelidad de fuentes elevado, especialmente en documentos largos; requiere revision por abogado de cada fuente.
- Solo idioma ingles.
- Sin torre de vision ni proyector: no admite entrada de imagenes pese a provenir de una clase VL.
- Los pesos y sesgos del router se recortaron sin renormalizar, lo que puede alterar la distribucion de enrutamiento frente a un modelo reparado.
- Carga no trivial: es obligatorio adaptar la anchura por capa a partir de `reap_adaptive_retained_experts_by_layer`; sin ello se construyen expertos con anchura incorrecta.
- Restricciones de licencia: MiniMax Community License exige conservar avisos de copyright y permisos, fija usos prohibidos y obliga a atribucion destacada y notificacion unica a MiniMax para productos y servicios comerciales, o autorizacion escrita previa si los ingresos anuales superan 20 millones de dolares.
- La conversion base a BF16 no tiene revision upstream fijada, lo que afecta a la reproducibilidad exacta del linaje.
- El conjunto de calibracion es privado; solo se describe de forma generica, lo que limita la reproducibilidad del plan de poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.25
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Licencia: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.25/blob/main/LICENSE
- Paper de REAP: https://arxiv.org/abs/2510.13999
- Documentacion de REAP en GitHub: https://github.com/ProprietaryLegal/pli-labs/tree/main/reaps
- Documentacion de Transformers para MiniMax M3 VL: https://huggingface.co/docs/transformers/v5.12.0/en/model_doc/minimax_m3_vl
- Sitio de PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio de Proprietary Legal Intelligence: https://proprietarylegal.ai
