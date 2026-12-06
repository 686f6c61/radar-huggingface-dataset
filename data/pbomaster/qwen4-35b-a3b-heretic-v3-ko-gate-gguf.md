# pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF es una cuantizacion en formato GGUF del modelo pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate, un ajuste fino derivado de la familia Qwen4 con arquitectura de mezcla de expertos (MoE). Segun el nombre del modelo, cuenta con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, aunque el dato real de parametros almacenados en safetensors asciende a 56.376.690.560 (unos 56.400 millones), lo que sugiere una discrepancia entre el nombre comercial y el recuento efectivo del repositorio. El autor, pbomaster, ha aplicado la metodologia del proyecto Heretic para reducir la tendencia del modelo a rechazar peticiones.

La relevancia de esta publicacion es doble: por un lado, ofrece una variante con menor sesgo de rechazo (menos alineamiento restrictivo) orientada a investigacion; por otro, distribuye pesos cuantizados en Q4_K_M, Q5_K_M y Q8_0 (este ultimo dividido en dos fragmentos) generados con llama.cpp, lo que facilita su ejecucion en hardware de consumo mediante runtimes compatibles. El modelo esta especializado en coreano (idioma declarado: ko) y se publica bajo licencia Apache 2.0.

El repositorio tiene un tamano de 137,1 GB y, en el momento de la consulta, registra cero descargas y cero likes, lo que indica una publicacion muy reciente (creada el 6 de diciembre de 2026) y sin validacion comunitaria todavia. No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura del modelo (no se detalla en la model card) |
| Parametros totales | 56.376.690.560 segun safetensors; el nombre indica 35B |
| Parametros activos | 3B segun el nombre del modelo (A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (2 fragmentos) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de la nomenclatura del nombre (Qwen4-35B-A3B), que sugiere un transformer con mezcla de expertos de aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token. El recuento real de parametros en safetensors (56.376.690.560) no coincide con esa cifra, por lo que la configuracion exacta de expertos y capas no puede confirmarse con la informacion disponible.

El proceso de entrenamiento documentado se limita a dos intervenciones: la aplicacion de la metodologia del proyecto Heretic sobre el modelo Qwen4 KO-Gate para reducir la propension a rechazar respuestas, y la cuantizacion posterior con llama.cpp en tres niveles (Q4_K_M, Q5_K_M y Q8_0). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. Tampoco se detalla ninguna innovacion de atencion o decodificacion.

## Capacidades

- Generacion de texto conversacional en coreano, idioma principal declarado.
- Reduccion del sesgo de rechazo gracias al ajuste Heretic, orientado a contextos de investigacion.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Formato GGUF apto para inferencia local con llama.cpp y runtimes derivados.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o modo thinking: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible; solo se declara coreano.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el ajuste Heretic permite estudiar como varia la tasa de negativas del modelo frente a peticiones ambiguas, comparando con el modelo base sin modificar.
- Despliegue local en coreano: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo para tareas de generacion de texto en coreano.
- Prototipado de asistentes conversacionales: la variante Q8_0 en dos fragmentos ofrece mayor fidelidad numerica para evaluar la calidad conversacional antes de pasar a produccion.
- Evaluacion comparativa de cuantizaciones: al publicar tres niveles, el repositorio sirve para medir la perdida de calidad entre Q4_K_M, Q5_K_M y Q8_0 sobre el mismo modelo base.
- Experimentacion con llama.cpp: integracion en pipelines de investigacion que ya usan el ecosistema GGUF y requieren carga automatica de modelos multi-fragmento.
- Analisis de sesgos y seguridad: al tratarse de un modelo con rechazo reducido y licencia Apache 2.0, es util para estudiar comportamientos limite en entornos controlados de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa a partir del tamano del repositorio (137,1 GB para el conjunto de cuantizaciones), la variante Q4_K_M requeriria del orden de 20-30 GB y la Q8_0 en torno a 50-60 GB, cifras no confirmadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Viabilidad en GPU de consumo: probable para Q4_K_M en tarjetas con 24 GB o mas (por ejemplo, RTX 3090 o RTX 4090), sujeto a verificacion; Q8_0 excede la VRAM tipica de consumo.
- Opciones de despliegue: llama.cpp y runtimes compatibles con GGUF; el tag endpoints_compatible sugiere soporte de despliegue como endpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF | 56,4B (safetensors); nombre indica 35B/3B activos | no disponible | Apache 2.0 | GGUF | Ajuste Heretic, solo coreano |
| pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate (modelo base) | 56,4B (safetensors) | no disponible | Apache 2.0 | safetensors | Mismo ajuste sin cuantizar |
| Otros modelos Qwen4 de la misma familia | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta declarado unicamente para coreano; su rendimiento en castellano u otros idiomas no esta documentado.
- La reduccion del sesgo de rechazo puede aumentar la probabilidad de generar contenido inapropiado o danoso; el autor lo restringe a fines de investigacion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks que lo midan.
- Discrepancia entre el nombre (35B) y los parametros reales en safetensors (56,4B), lo que puede inducir a error en la planificacion de recursos.
- Sin descargas ni validacion comunitaria: no hay evidencia externa de calidad o estabilidad.
- Aunque la licencia es Apache 2.0, el aviso legal del autor limita la responsabilidad y orienta el uso a investigacion; conviene revisar las implicaciones antes de un uso comercial.
- El modelo base del que deriva no esta descrito en detalle, por lo que se desconoce su linaje completo y posibles restricciones heredadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate-GGUF
- Modelo base: https://huggingface.co/pbomaster/Qwen4-35B-A3B-Heretic-v3-KO-Gate
- Proyecto Heretic: no disponible en la informacion proporcionada
- llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
