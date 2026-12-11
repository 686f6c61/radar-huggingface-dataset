# Prannesshkva/Phantom-Falcon-40B

## Resumen

Phantom-Falcon-40B es un ajuste fino (fine-tune) del modelo Falcon-40B de TII UAE, publicado por el usuario Prannesshkva en Hugging Face. Segun las etiquetas de la model card, el modelo incorpora componentes propios del autor denominados AEL (ael-pro-40b) e ISOM (isom-r2), orientados a contexto largo, memoria acotada y razonamiento deliberativo. Se distribuye con pesos en safetensors y pytorch, requiere código personalizado (custom_code) para su carga y esta restringido por acceso condicional (gated) en la plataforma.

El modelo parte de la arquitectura Falcon-40B, un transformer decoder-only de 40.000 millones de parametros con atencion multi-query y ventana de contexto original de 2.048 tokens. El repositorio ocupa 167,5 GB y declara 41.835.970.560 parametros reales en safetensors, ligeramente por encima de los 40B nominales del modelo base. Esta pensado para generacion de texto en ingles.

La relevancia de esta ficha es limitada pero informativa: se trata de un modelo con cero descargas, tres likes y sin resultados de benchmarks publicados en la informacion disponible. La licencia CC-BY-NC-ND-4.0 prohibe el uso comercial y las obras derivadas, lo que restringe severamente su aplicabilidad en produccion. Cualquier evaluacion practica debe hacerse con cautela y verificando la model card completa en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Falcon-40B) con componentes propios AEL e ISOM segun etiquetas |
| Parametros totales | 41.835.970.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible con precision; las etiquetas indican "long-context" pero no se especifica el numero de tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors y pytorch; no se listan GGUF ni AWQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-NC-ND-4.0 |
| Formato de pesos | safetensors, pytorch; requiere custom_code |

## Arquitectura y entrenamiento

La arquitectura base es la de Falcon-40B: un transformer decoder-only con 60 capas, atencion multi-query (MQA) y normalizacion en paralelo, entrenado originalmente por TII UAE sobre aproximadamente 1 billon de tokens de RefinedWeb. Sobre esta base, el autor declara haber aplicado un ajuste fino con modificaciones etiquetadas como AEL (ael-pro-40b) e ISOM (isom-r2), que segun los tags apuntan a contexto largo, memoria acotada y razonamiento deliberativo. No se dispone de informacion sobre el numero de tokens de ajuste, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT.

El modelo requiere código personalizado para cargarse, lo que implica que la implementacion de los componentes AEL/ISOM no es estandar y depende de scripts incluidos en el repositorio. No hay documentacion publica en la informacion proporcionada sobre innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o modos de pensamiento explicitos. La etiqueta "deliberative-reasoning" sugiere un modo de razonamiento extendido, pero no se detalla su funcionamiento ni si emplea etiquetas think.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Falcon-40B.
- Razonamiento deliberativo segun la etiqueta "deliberative-reasoning"; sin documentacion sobre el mecanismo exacto.
- Procesamiento de contexto largo segun la etiqueta "long-context"; sin cifra concreta de ventana.
- Memoria acotada ("bounded-memory") como caracteristica declarada, presumiblemente para gestionar contextos extensos con coste controlado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la etiqueta de razonamiento deliberativo es la unica indicacion.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion academica con variantes de Falcon-40B: el modelo permite estudiar modificaciones de contexto largo y memoria acotada sobre una base conocida, util en entornos de investigacion que acepten la licencia no comercial.
- Analisis de documentos largos en ingles: si la ventana de contexto extendida funciona segun lo declarado, podria procesar informes o articulos extensos en una sola pasada, aunque la ausencia de cifras concretas obliga a validarlo empiricamente.
- Prototipado de razonamiento deliberativo: para equipos que quieran comparar estrategias de razonamiento extendido frente a Falcon-40B estandar en tareas de logica o matematicas.
- Generacion de texto creativo en ingles: el modelo base tiene buena fluidez; el ajuste podria conservarla, aunque no hay evaluaciones que lo confirmen.
- Investigacion sobre eficiencia de memoria en inferencia: la etiqueta "bounded-memory" sugiere un interes en reducir el coste de KV cache en contextos largos, relevante para estudiar tecnicas de gestion de memoria.
- Base para experimentos de alineacion: al ser un fine-tune sobre Falcon-40B, sirve como punto de partida para estudiar como afectan ajustes posteriores al comportamiento del modelo, siempre dentro del marco no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 84 GB solo para pesos, mas KV cache y overhead; en la practica requiere 90-100 GB o mas.
- VRAM estimada en cuantizacion 8 bits: alrededor de 42-45 GB; en 4 bits, alrededor de 21-25 GB, aunque no se distribuyen pesos cuantizados oficiales y habria que generarlos.
- GPU recomendadas: A100 80GB (una o dos segun precision), H100 80GB, o configuraciones multi-GPU con 2x A6000 48GB en cuantizacion.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP16; en cuantizacion 4 bits podria intentarse en una RTX 4090 o RTX 3090 con 24 GB, con rendimiento limitado y sin garantias por el custom_code.
- Opciones de despliegue: al requerir custom_code, la carga con vLLM, TGI o llama.cpp no esta garantizada; seria necesario revisar los scripts del repositorio. Transformers con trust_remote_code es la via mas probable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phantom-Falcon-40B | 41,8B | No disponible (etiqueta long-context) | CC-BY-NC-ND-4.0 | Gated, 0 descargas | Fine-tune con custom_code, sin benchmarks |
| tiiuae/falcon-40b | 40B | 2.048 tokens | Apache 2.0 | Publico, ampliamente usado | Base del anterior, con benchmarks publicos |
| tiiuae/falcon-180B | 180B | 2.048 tokens | Falcon-180B TII License | Publico | Version mayor de la familia, mayor coste de inferencia |
| Llama-3.1-70B | 70B | 128.000 tokens | Llama 3.1 Community License | Gated, muy extendido | Alternativa de contexto largo con ecosistema maduro |

## Limitaciones y advertencias

- Licencia CC-BY-NC-ND-4.0: prohibe explicitamente el uso comercial y la creacion de obras derivadas; no es apta para produccion empresarial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Cero descargas y solo tres likes: no hay evidencia de validacion por parte de la comunidad.
- Ausencia total de benchmarks: no se puede verificar el rendimiento declarado en contexto largo, memoria acotada o razonamiento deliberativo.
- Requiere custom_code: la carga no es estandar y depende de scripts del autor, con riesgo de incompatibilidades o comportamiento no auditado.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinacion: inherente a los modelos de 40B sin evaluaciones publicadas; sin datos de alineacion no se puede estimar su magnitud.
- Sesgos: no documentados; el modelo base Falcon-40B presenta sesgos conocidos de los corpus web, y el ajuste no indica mitigacion alguna.
- Contexto: aunque se anuncia contexto largo, no se especifica la ventana real ni si el ajuste preserva la calidad en secuencias extensas.
- Sin garantias de soporte ni mantenimiento: el repositorio no indica actividad reciente mas alla de la actualizacion de octubre de 2026.

## Enlaces

- Hugging Face: https://huggingface.co/Prannesshkva/Phantom-Falcon-40B
- Modelo base: https://huggingface.co/tiiuae/falcon-40b
