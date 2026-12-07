# ziouf/Qwen4-35B-A3B-Custom-Loom

## Resumen

Qwen4-35B-A3B-Custom-Loom es un modelo publicado en Hugging Face por el usuario ziouf bajo licencia MIT. El nombre sugiere una variante afinada o personalizada de la familia Qwen, con una arquitectura de mezcla de expertos (MoE) de aproximadamente 35 000 millones de parametros totales y unos 3000 millones de parametros activos por token, segun la convencion de nomenclatura "A3B". El sufijo "Custom-Loom" apunta a un ajuste o configuracion propia del autor, aunque la model card no aporta detalles al respecto.

La informacion disponible es muy limitada: la model card publica unicamente la licencia MIT y la region de publicacion (US), sin descripcion tecnica, sin datos de entrenamiento, sin especificaciones de contexto y sin resultados de benchmarks. El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el 7 de diciembre de 2026.

Por tanto, esta ficha se limita a lo que puede inferirse de forma razonable a partir del identificador del modelo y de las convenciones habituales de la familia Qwen, marcando explicitamente como "no disponible" cualquier dato que no este confirmado en la informacion proporcionada. Se recomienda precaucion antes de usar el modelo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere transformer con mezcla de expertos) |
| Parametros totales | aproximadamente 35 000 millones (inferido del nombre, no confirmado) |
| Parametros activos | aproximadamente 3000 millones (inferido del sufijo "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento, el volumen de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El identificador "35B-A3B" es consistente con una arquitectura de mezcla de expertos en la que solo una fraccion de los parametros se activa por token, pero este dato no esta confirmado en la model card.

El sufijo "Custom-Loom" sugiere un ajuste o una configuracion personalizada por parte del autor, pero no se especifica que tecnica se empleo (fine-tuning supervisado, LoRA, merge de pesos u otra). Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse presumiblemente de un modelo de lenguaje, aunque no esta documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dado que la model card no documenta capacidades concretas, los siguientes casos son escenarios hipoteticos que requeririan validacion previa con el modelo real:

- Prototipado de asistentes conversacionales: un modelo MoE de ~35B con ~3B activos podria ofrecer un equilibrio entre calidad y coste de inferencia para chatbots multi-turno, siempre que se confirme su ventana de contexto.
- Generacion de codigo asistida: si el modelo hereda las capacidades de la familia Qwen, podria integrarse en editores o pipelines de CI/CD, pero no hay evidencia publicada que lo respalde.
- Procesamiento por lotes de documentos: la activacion reducida de parametros podria abaratar el coste por token en tareas de resumen o extraccion de informacion a gran escala.
- Experimentacion academica: al estar bajo licencia MIT, es apto para investigacion y comparativas internas sin restricciones comerciales.
- Despliegue en infraestructura propia: la naturaleza MoE podria permitir servir el modelo con menor coste computacional que un modelo denso equivalente, sujeto a verificacion.
- Fine-tuning especifico de dominio: la licencia permisiva facilita adaptaciones a sectores como legal, sanitario o financiero, previa evaluacion de sesgos y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~35B parametros en precision de 16 bits requeriria del orden de 70 GB de VRAM solo para los pesos, y en cuantizacion de 4 bits alrededor de 18-20 GB, aunque estas cifras no estan confirmadas para este modelo.
- GPU recomendadas: no disponible. Por tamano, cabria esperar A100 80 GB, H100 o configuraciones multi-GPU para precision completa.
- GPU de consumo: posible en GPUs con 24 GB o mas (RTX 3090, RTX 4090) si se dispone de cuantizacion de 4 bits, sin confirmacion oficial.
- Opciones de despliegue: no disponible (vLLM, llama.cpp, Ollama o TGI serian candidatos habituales, pero no se documenta compatibilidad).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Custom-Loom | ~35B totales / ~3B activos (inferido) | no disponible | MIT | Hugging Face |
| Qwen2.5-32B | 32B densos | 128K (referencia de la familia Qwen) | Apache 2.0 (segun version) | Hugging Face |
| Mixtral 8x7B | ~47B totales / ~13B activos | 32K | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa fiable con estas alternativas. La comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card descriptiva, lo que impide conocer el entrenamiento, los datos o las capacidades reales.
- Cero descargas y cero likes: no existe evidencia de uso o validacion por parte de la comunidad.
- Riesgo de alucinacion: no evaluado ni documentado.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el modelo.
- Procedencia incierta: al tratarse de una publicacion de un usuario individual, conviene verificar la integridad de los pesos y su origen antes de usarlos en produccion.
- Fecha de creacion inusualmente futura en los metadatos (2026), lo que puede indicar un error de publicacion o un repositorio de prueba.

## Enlaces

- Hugging Face: https://huggingface.co/ziouf/Qwen4-35B-A3B-Custom-Loom
