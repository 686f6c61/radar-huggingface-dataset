# owntoo/owntoo-k7-101m

## Resumen

`owntoo-k7-101m` es un modelo neuronal de traduccion automatica bilingue ingles-aleman (en ambos sentidos) desarrollado por el autor independiente `owntoo`. Con 100,7 millones de parametros (85,3M en el backbone), ocupa aproximadamente 200 MB en BF16 y esta disenado para ejecutarse exclusivamente en CPU, sin necesidad de GPU. El modelo se entreno integramente en hardware de consumo local, sin clusters en la nube ni centros de datos, lo que lo convierte en un caso poco habitual dentro del ecosistema de modelos de traduccion.

El modelo aborda el problema de la traduccion EN↔DE de alta calidad en entornos con recursos limitados: despliegues en dispositivos perifericos, servidores sin GPU, aplicaciones de escritorio o pipelines de bajo coste. Frente a alternativas multilingues mucho mayores como NLLB-200-1.3B o MADLAD-400-3B, el modelo compite en calidad segun las metricas reportadas por el autor, situandose en tercera posicion global en COMET, chrF++ y BLEU sobre un conjunto de evaluacion de 10.118 lineas provenientes de WMT22, WMT23, WMT24 y NTREX-128.

Es relevante ahora porque demuestra que un modelo de 100M de parametros, entrenado con aproximadamente 4,5 millones de pares de frases y sin infraestructura cloud, puede alcanzar cotas de calidad cercanas a modelos entre 10 y 30 veces mayores en un par de idiomas concreto. La contrapartida principal es que los pesos no estan disponibles para descarga en el momento de redactar esta ficha: solo existe una demo publica en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer neuronal de traduccion (detalles no disponibles) |
| Parametros totales | 100,7M (85,3M en el backbone) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (~200 MB) y FP32 (~400 MB) documentados; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) y aleman (de), bidireccional |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no estan publicados para descarga) |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo neuronal de traduccion compacto de 100,7M de parametros totales, con 85,3M en el backbone. La model card no detalla la arquitectura interna (numero de capas, dimension del modelo, tipo de atencion ni tokenizador), por lo que estos datos deben considerarse no disponibles. El modelo es bilingue y bidireccional: traduce tanto EN→DE como DE→EN con un unico artefacto.

El entrenamiento se realizo exclusivamente en hardware de consumo local, sin cluster ni centro de datos, sobre aproximadamente 4,5 millones de pares de frases EN↔DE. No se especifica la composicion exacta del dataset, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado adicional. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card menciona dos modos de inferencia ("fast" y "quality"), lo que sugiere alguna forma de decodificacion configurable, pero sin detalles tecnicos publicados.

## Capacidades

- Traduccion bidireccional EN↔DE de frases, con calidad evaluada sobre 10.118 lineas de referencia humana de WMT22, WMT23, WMT24 y NTREX-128.
- Ejecucion en CPU sin GPU: el autor reporta 0,28-0,53 s por frase en BF16 (~49-93 tok/s) y 0,69-1,30 s en FP32 (~20-38 tok/s) usando 2 nucleos de un AMD Ryzen 7 9800X3D.
- Dos modos de inferencia: "fast" y "quality", que intercambian velocidad por calidad de traduccion.
- Modelo bilingue especializado: no soporta otros pares de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento. Es un modelo de traduccion puro.
- No se documentan capacidades multilingues mas alla de en y de.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: el modelo cabe en ~200 MB en BF16 y funciona solo con CPU, por lo que puede empaquetarse dentro de una aplicacion de escritorio o un plugin de navegador para traducir texto EN↔DE sin conexion ni dependencia de APIs externas.
- Procesamiento por lotes en servidores sin GPU: en entornos donde no hay aceleradores disponibles, el modelo puede traducir volumenes moderados de documentacion tecnica o correspondencia con un throughput de decenas de tokens por segundo por nucleo.
- Traduccion de documentacion tecnica EN→DE: con chrF++ de 58,65 en EN→DE y un 0,83% de outliers severos, es adecuado para manuales, notas de version y articulos donde se requiere consistencia terminologica y se puede revisar posteriormente.
- Pre-traduccion en flujos de localizacion: usar el modelo como primera pasada automatica y reservar la revision humana para los segmentos marcados, reduciendo coste frente a soluciones cloud por volumen de caracteres.
- Traduccion en dispositivos de borde o embebidos: al no requerir GPU y ocupar ~200 MB, puede desplegarse en mini-PC, Raspberry Pi de gama alta o contenedores ligeros para traduccion de correo, chat o interfaces de usuario.
- Traduccion de correspondencia comercial DE↔EN: con COMET de 0,8413 en DE→EN, es apto para correos, facturas y documentacion administrativa en entornos de pymes que necesiten privacidad de datos y no quieran enviar texto a servicios externos.
- Evaluacion y experimentacion academica: sirve como linea base compacta para estudiar el equilibrio entre tamano de modelo y calidad en traduccion bilingue, dado que el autor publica comparativas detalladas frente a MADLAD-400, NLLB-200 y opus-mt.

## Benchmarks y rendimiento

El autor evalua sobre 10.118 lineas oficiales de 7 conjuntos estandar (WMT22, WMT23, WMT24 y NTREX-128), con 5.588 lineas EN→DE y 4.530 lineas DE→EN, usando referencias humanas oficiales.

| Metrica | owntoo-k7-101m | MADLAD-400-3B | facebook/wmt19 | NLLB-200-1.3B | opus-mt (2x74M) |
|---|---:|---:|---:|---:|---:|
| Outliers severos (COMET < 0.50, menor es mejor) | 84 (0,83%) | 45 (0,44%) | 52 (0,51%) | 102 (1,01%) | 285 (2,82%) |
| Porcentaje COMET >= 0.80 | 73,2% | 80,3% | 78,4% | 74,5% | 64,9% |
| COMET global (7 sets) | 0,8311 | 0,8475 | 0,8409 | 0,8265 | 0,7981 |
| COMET EN→DE | 0,8234 | 0,8403 | 0,8313 | 0,8169 | 0,7694 |
| COMET DE→EN | 0,8413 | 0,8572 | 0,8536 | 0,8394 | 0,8363 |
| chrF++ global | 58,72 | 60,70 | 60,27 | 57,51 | 57,28 |
| BLEU global | 34,15 | 36,68 | 36,36 | 33,62 | 32,25 |

El modelo se situa en tercera posicion global en las cuatro metricas, por detras de MADLAD-400-3B y facebook/wmt19 (ambos con 3 a 5 veces mas parametros) y por delante de NLLB-200-1.3B (13 veces mas grande) y de las variantes de Helsinki-NLP opus-mt. En velocidad, el autor reporta 49-93 tok/s en BF16 con 2 nucleos de CPU y 20-38 tok/s en FP32.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. En BF16 ocupa ~200 MB de memoria; en FP32, ~400 MB.
- GPU recomendadas: no requiere GPU. Cualquier GPU con suficiente memoria podria ejecutarlo, pero no se documenta soporte ni rendimiento en aceleradores.
- CPU: el autor mide con 2 nucleos de un AMD Ryzen 7 9800X3D; en vCPU cloud compartidas el rendimiento puede ser algo menor.
- Cabe en cualquier consumer: si, en terminos de memoria; el cuello de botella es la velocidad de CPU, no la VRAM.
- Opciones de despliegue: el autor ofrece una demo en un Space de Hugging Face con CPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: 0,28-0,53 s por frase en BF16 (~49-93 tok/s) y 0,69-1,30 s en FP32 (~20-38 tok/s) para frases tipicas de 15-20 palabras en 2 nucleos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | COMET global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| owntoo-k7-101m | 100,7M | EN↔DE | no disponible | 0,8311 | no disponible | Solo demo (pesos no descargables) |
| facebook/wmt19 | 2x271,9M | EN↔DE | no disponible | 0,8409 | no disponible en esta ficha | Pesos publicos en Hugging Face |
| NLLB-200-1.3B | 1,37B | 200 idiomas | no disponible | 0,8265 | CC-BY-NC 4.0 (no comercial) | Pesos publicos en Hugging Face |
| Helsinki-NLP/opus-mt | 2x74M | EN↔DE | no disponible | 0,7981 | no disponible en esta ficha | Pesos publicos en Hugging Face |

La comparativa se limita a los datos reportados por el autor; no se dispone de evaluacion independiente del modelo ni de especificaciones de contexto para ninguno de los comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos no disponibles: en el momento de redactar esta ficha, el autor indica que los pesos del modelo no estan disponibles para descarga; solo existe una demo publica. Esto impide su uso en produccion o su auditoria.
- Licencia no especificada: sin licencia publicada no se puede determinar si el uso comercial esta permitido, lo que es un bloqueo para cualquier despliegue empresarial.
- Solo dos idiomas: no traduce otros pares ni sirve como modelo multilingue general; para un pipeline con varios idiomas habria que combinar varios modelos o recurrir a alternativas como NLLB.
- Riesgo de alucinacion y errores de traduccion: el autor reporta un 0,83% de outliers severos (COMET < 0.50), es decir, aproximadamente 84 lineas de 10.118 con errores graves como mistraducciones, omisiones o fragmentos sin traducir. En produccion conviene revision humana o filtros automaticos.
- Sesgos: no se documenta ninguna evaluacion de sesgos de genero, dialectales o culturales en la model card.
- Longitud de contexto no documentada: se desconoce el maximo de tokens por segmento y como se comporta con documentos largos; el rendimiento reportado se basa en frases de 15-20 palabras.
- Rendimiento medido en hardware concreto: las cifras de velocidad provienen de un AMD Ryzen 7 9800X3D con 2 nucleos; en otras CPU puede variar.
- Sin soporte documentado de tool calling, agentes ni integracion con frameworks de inferencia estandar (vLLM, llama.cpp, TGI), lo que limita su adopcion en stacks existentes.
- Evaluacion realizada por el propio autor: no se han publicado resultados de benchmarks independientes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owntoo/owntoo-k7-101m
- Demo en CPU (Space): https://huggingface.co/spaces/owntoo/owntoo-translator
- README en aleman: README_DE.md (referenciado en la model card del repositorio)
- No se han encontrado papers, blogs, repositorios ni articulos adicionales en la informacion proporcionada.
