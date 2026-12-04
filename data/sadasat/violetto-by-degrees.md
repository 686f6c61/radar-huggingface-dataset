# sadasat/violetto-by-degrees

## Resumen

Violetto by Degrees es un paquete de pesos redistribuidos para un tutorial de inferencia en navegador. No se trata de un modelo nuevo ni de un fine-tuning: son los pesos de Paradigma Limite-1B-Violetto, cuantizados a Q4_K_M por mradermacher, reempaquetados por el usuario sadasat en 124 bundles comprimidos que permiten descarga progresiva por "grados" desde el navegador. El modelo subyacente es un LLM de aproximadamente 1.000 millones de parametros (el GGUF de origen pesa 669.623.744 bytes), publicado bajo licencia Apache-2.0.

El problema que resuelve este repositorio es el de servir un modelo de lenguaje en una pagina web sin obligar al visitante a descargar cientos de megabytes antes de la primera respuesta. Los bundles no son checkpoints ejecutables de forma individual: contienen rangos del GGUF original comprimidos con gzip, y el tutorial los verifica, los dispersa en una imagen de memoria inicializada a cero y ejecuta la inferencia en el dispositivo del usuario. El primer grado transfiere 221.585.128 bytes de modelo; los seis grados suman 580.349.877 bytes (sin contar el runtime del navegador).

Es relevante ahora como ejemplo practico de despliegue client-side con descarga incremental: demuestra que un modelo de 1B cuantizado a Q4_K_M puede entregarse por fases y ejecutarse en el navegador, con verificacion por SHA-256 de cada bundle. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su fecha de creacion figura como 2026-12-03.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Limite-1B-Violetto de Paradigma; el empaquetado no especifica la arquitectura interna) |
| Parametros totales | aproximadamente 1.000 millones (por el nombre Limite-1B; el GGUF de origen ocupa 669.623.744 bytes) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (cuantizacion del GGUF de origen); los bundles son rangos gzip del GGUF, no cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF de origen (Q4_K_M), reempaquetado en bundles `bank/<sha256>.bin` con rangos comprimidos en gzip; no son GGUF ni checkpoints de Transformers ejecutables por separado |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base. El repositorio es una redistribucion: los pesos originales de Paradigma Limite-1B-Violetto fueron cuantizados a Q4_K_M por mradermacher y posteriormente reempaquetados por sadasat. La model card indica explicitamente que "the packaging changed; the model was not retrained", por lo que no hay entrenamiento, RLHF ni DPO asociados a este repositorio.

La innovacion tecnica esta en el empaquetado, no en el modelo. `bank/index.json` lista 124 bundles que contienen 1.943 packs disjuntos distribuidos en seis grados de descarga. Cada bundle se nombra por el SHA-256 de sus bytes comprimidos y su tamano declarado cubre esos bytes comprimidos. El tutorial verifica el bundle antes de guardarlo, dispersa los rangos solicitados en una imagen de memoria inicializada a cero y ejecuta la inferencia en el dispositivo del visitante. Todos los packs juntos reconstruyen el GGUF de origen de 669.623.744 bytes con SHA-256 `5be5ccafe0cbf21a0e0b4067d277ea99800c33288b5112718d9a53b99ec4ea64`. El procedimiento de reconstruccion esta documentado en `tools/inspect.py` del proyecto.

## Capacidades

- Generacion de texto e inferencia local en el navegador del visitante, una vez reconstruido el GGUF a partir de los bundles.
- Descarga progresiva por grados: el primer grado (221.585.128 bytes) permite empezar antes de completar los 580.349.877 bytes totales.
- Verificacion de integridad por SHA-256 de cada bundle antes de persistirlo.
- Capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, multilingue) no disponibles en la informacion proporcionada.
- Los grados parciales se demuestran sobre preguntas concretas, no se evaluan como modelos matematicos de proposito general, segun la propia model card.

## Casos de uso

- Demo educativa de inferencia en navegador: el tutorial de Violetto by Degrees usa estos bundles para mostrar como cargar y ejecutar un LLM de 1B en el cliente sin backend de inferencia, aprovechando la descarga por fases.
- Descarga incremental en conexiones lentas: el reparto en seis grados permite que el visitante reciba primero 221.585.128 bytes y empiece a interactuar mientras se transfieren los 580.349.877 bytes restantes.
- Verificacion de integridad en distribucion de pesos: cada bundle se valida por SHA-256 antes de guardarse, lo que sirve como referencia para pipelines que distribuyen artefactos de modelo a clientes no confiables.
- Reconstruccion reproducible de un GGUF: `tools/inspect.py` documenta el procedimiento para reensamblar el archivo de 669.623.744 bytes, util para auditar la cadena de custodia entre el modelo original, la cuantizacion y el reempaquetado.
- Prototipado de aplicaciones web sin servidor de inferencia: al ejecutarse en el dispositivo del visitante, el coste de GPU se traslada al cliente, adecuado para demos publicas de bajo trafico.
- Estudio de tecnicas de empaquetado para despliegue edge: los 1.943 packs disjuntos y los seis grados sirven como caso de estudio de fragmentacion y compresion gzip de pesos de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta cifras de transferencia (221.585.128 bytes para el primer grado, 580.349.877 bytes para los seis) y el tamano del GGUF reconstruido (669.623.744 bytes), no metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el GGUF Q4_K_M de origen ocupa 669.623.744 bytes, por lo que la huella de pesos ronda los 0,67 GB y el consumo total dependera del runtime y del contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada; el caso de uso principal es inferencia en el navegador del visitante, no en GPU de servidor.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del GGUF (menos de 1 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: el tutorial del proyecto (repositorio GitHub de sadasat) para inferencia en navegador; el GGUF reconstruido podria cargarse con runtimes compatibles con GGUF, pero no se detalla en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sadasat/violetto-by-degrees | ~1B (GGUF Q4_K_M reempaquetado) | no disponible | Apache-2.0 | Bundles gzip de rangos GGUF | Hugging Face, 0 descargas |
| mradermacher/limite-1b-violetto-GGUF | ~1B | no disponible | Apache-2.0 (heredada) | GGUF Q4_K_M | Hugging Face |
| paradigma-inc/limite-1b-violetto | ~1B | no disponible | Apache-2.0 | Pesos originales | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que la informacion disponible no incluye alternativas de otros autores ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Los bundles no son ejecutables de forma individual: requieren el procedimiento de reconstruccion del tutorial para producir un GGUF valido.
- Los grados parciales se han demostrado sobre preguntas concretas y no se evaluan como modelos matematicos de proposito general, segun la model card.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o cobertura idiomatica del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-03), por lo que no hay evidencia de uso en produccion.
- La licencia Apache-2.0 se hereda del modelo original y del reempaquetado, pero conviene revisar el aviso de distribucion (`NOTICE`) para conocer las revisiones de origen y los cambios aplicados.
- Cualquier uso comercial debe atenerse a los terminos Apache-2.0 y a la atribucion exigida a Paradigma mediante su informe tecnico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sadasat/violetto-by-degrees
- Proyecto y tutorial: https://github.com/sadasant/violetto-by-degrees
- Modelo base original: https://huggingface.co/paradigma-inc/limite-1b-violetto
- Cuantizacion Q4_K_M de referencia: https://huggingface.co/mradermacher/limite-1b-violetto-GGUF/tree/aadad2620806b669ea81ac50f67749aacaed6d04
- Informe tecnico de Limite 1B - Violetto: https://doi.org/10.48550/arXiv.2611.21646
