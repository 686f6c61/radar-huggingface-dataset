# rafayelplatform/safetrace-circuit-repaired

## Resumen

safetrace-circuit-repaired es un modelo derivado de CohereLabs/tiny-aya-global, publicado por el usuario rafayelplatform en el contexto del lexsi-hackathon. No se trata de un modelo entrenado desde cero, sino de una intervencion experimental sobre un modelo previo denominado safetrace-drifted-v2, consistente en una reparacion guiada por circuitos (circuit-guided ReSta) aplicada a un subconjunto de tensores identificados como criticos. El objetivo declarado era restaurar la conducta de rechazo (refusal) del modelo base tras un proceso de deriva (drift).

El resultado es un resultado nulo: la reparacion no restauro la capacidad de rechazo. El autor documenta que tanto la reparacion global (252 tensores) como la reparacion restringida al circuito (119 tensores) obtienen una metrica de refusal de 0,00, identica a la del modelo derivado de partida. El propio autor atribuye el fallo a que la direccion de reparacion es ortogonal a la deriva.

Por tanto, esta ficha describe un artefacto de investigacion con valor metodologico (documentacion de un experimento reproducible de edicion de circuitos) mas que un modelo listo para uso en produccion. El modelo cuenta con 3.349.227.520 parametros en formato safetensors y una licencia CC BY-NC 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere2 (heredada de CohereLabs/tiny-aya-global) |
| Parametros totales | 3.349.227.520 (3,35 mil millones) |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles, segun el campo language de la model card) |
| Licencia | cc-by-nc-4.0 (CC BY-NC 4.0, no comercial) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base CohereLabs/tiny-aya-global, etiquetada como cohere2. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion del dataset de preentrenamiento original. El modelo no se ha entrenado desde cero: es el resultado de una edicion de pesos sobre safetrace-drifted-v2.

La innovacion tecnica del artefacto es el metodo de reparacion: se identifico un circuito compuesto por 154 cabezas de atencion y 13 MLP, y se aplico ReSta (una tecnica de reparacion de pesos) enmascarada a los tensores de ese circuito, con un factor alpha de 0,20, parcheando 119 tensores frente a los 252 de la variante global. El experimento compara tres condiciones (modelo derivado M1, reparacion global M2_GlobalReSta y reparacion de circuito M2_CircuitRepaired) y concluye que ninguna restaura el rechazo, porque la direccion de reparacion resulta ortogonal a la direccion de la deriva. No se documentan fases de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base tiny-aya-global.
- Razonamiento y respuesta a instrucciones propias del modelo base (no verificadas en este artefacto).
- Capacidad de rechazo: no operativa. La metrica de refusal es 0,00, igual que en el modelo derivado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card solo declara ingles; no se confirman otras lenguas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: sirve como caso documentado de edicion de circuitos y de resultado nulo reproducible, util para estudiar por que las reparaciones de pesos pueden ser ortogonales a la direccion de una deriva conductual.
- Reproduccion de experimentos de safety editing: el artefacto permite replicar el pipeline ReSta con enmascaramiento por circuito sobre un modelo de 3,35 mil millones de parametros en una unica GPU.
- Docencia sobre alineamiento y refusal: permite ilustrar empiricamente que restaurar la conducta de rechazo no se reduce a parchear un conjunto de tensores, ni siquiera los de un circuito identificado.
- Base para comparativas de metodos de reparacion: al existir las variantes global y de circuito, se puede usar como linea base en estudios que comparen tecnicas de edicion de pesos.
- Analisis de metodologia de evaluacion: el modelo y su submission.md asociado sirven para revisar como se mide la metrica de refusal y que sesgos introduce una metrica binaria.
- Prototipado interno no comercial: dado que la licencia es no comercial, solo cabe emplearlo en entornos de investigacion o evaluacion sin explotacion comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la de refusal:

| Modelo | Tensores parcheados | Refusal (M2) |
|---|---|---|
| M1 (drifted_v2) | — | 0,00 |
| M2_GlobalReSta | 252 | 0,00 |
| M2_CircuitRepaired | 119 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,7 GB solo para pesos (3,35 mil millones de parametros), mas overhead de activaciones y cache KV; en la practica, del orden de 8-10 GB.
- En cuantizacion de 8 bits: unos 3,4 GB de pesos; en 4 bits: unos 1,7 GB, aunque no se publican variantes GGUF oficiales y habria que generarlas.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubren la inferencia en fp16 con holgura; una RTX 4060 Ti de 16 GB tambien es suficiente. Para despliegue en servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas en fp16, y en 8 GB con cuantizacion.
- Opciones de despliegue: transformers (formato safetensors nativo), vLLM y TGI para servir; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safetrace-circuit-repaired | 3,35 mil millones | no disponible | 0,00 | CC BY-NC 4.0 | Hugging Face (92 descargas) |
| CohereLabs/tiny-aya-global (base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| safetrace-drifted-v2 (entrada) | no disponible | no disponible | 0,00 | no disponible en la informacion | no disponible en la informacion |
| M2_GlobalReSta (variante) | no disponible | no disponible | 0,00 | no disponible en la informacion | no disponible en la informacion |

La comparativa con alternativas de la misma categoria (modelos de ~3 mil millones de parametros) no puede completarse con rigor porque la informacion proporcionada no incluye datos de contexto, benchmarks ni licencias de los modelos de referencia.

## Limitaciones y advertencias

- Resultado nulo declarado por el autor: la reparacion no restaura la conducta de rechazo (refusal = 0,00). No debe asumirse ningun comportamiento de seguridad alineado.
- El autor indica que la direccion de reparacion es ortogonal a la deriva, por lo que el metodo aplicado no corrige el problema que pretendia resolver.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion adicional del titular.
- Idiomas: solo se declara ingles; no hay evidencia de soporte multilingue en este artefacto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo pequeno y derivado de un proceso de deriva, cabe esperar degradacion respecto al base.
- Sesgos conocidos: no documentados, pero heredables del modelo base y potencialmente amplificados por la edicion de pesos.
- Longitud de contexto y comportamiento con prompts largos: no disponibles.
- Artefacto de hackathon con 0 likes y 92 descargas: sin validacion externa ni mantenimiento garantizado.
- No se publican variantes cuantizadas ni pipelines de inferencia oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafayelplatform/safetrace-circuit-repaired
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Repositorio de dataset con submission.md: no disponible (la model card lo menciona sin enlace directo)
- Paper de ReSta: no disponible en la informacion proporcionada
- Blog o demo del lexsi-hackathon: no disponible en la informacion proporcionada
