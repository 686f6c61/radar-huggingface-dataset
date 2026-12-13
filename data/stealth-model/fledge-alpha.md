# stealth-model/fledge-alpha

## Resumen

Fledge Alpha es un modelo de generacion de texto multimodal publicado por Stealth Models bajo el identificador `stealth-model/fledge-alpha`. Se presenta como un modelo con capacidad de razonamiento, entrada de imagenes, soporte de tool calling y una ventana de contexto declarada de 1.048.576 tokens. La model card lo describe en el marco de la iniciativa StealthMark, un sistema de evaluacion propio del autor, y lo situa como un modelo "no revelado" cuyo desarrollador real es desconocido.

La relevancia de esta ficha es limitada y debe leerse con cautela: el repositorio de Hugging Face tiene un tamano de 0,0 GB, cero descargas y cero likes, y la propia model card indica que el acceso "ha finalizado" y que la retirada se confirmo el 11 de octubre de 2026. Es decir, no hay pesos publicados en el momento de redactar esta ficha, y el modelo no es descargable ni ejecutable a partir del repositorio.

El dato mas singular de la model card es la hipotesis del autor de que Fledge Alpha no es un modelo unico sino un "router" que enruta peticiones hacia modelos de respaldo muy rapidos. Como evidencia cita que una misma peticion conto 7.536 tokens de entrada dos veces y luego 6.499. Esta afirmacion es una interpretacion del autor, no un hecho verificado, y debe tratarse como tal. No se dispone de informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card sugiere, sin confirmar, un esquema de enrutado o "router" hacia modelos de respaldo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio de 0,0 GB; sin pesos publicados) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La model card no detalla si se trata de un transformer denso, un modelo de mezcla de expertos, una arquitectura hibrida o un sistema de enrutado. La unica indicacion tecnica es la hipotesis del autor, expuesta en la seccion "router hypothesis" de su web, de que Fledge Alpha actua como un router que delega en modelos de respaldo muy rapidos; esta hipotesis se apoya en inconsistencias observadas en el recuento de tokens de una misma peticion (7.536, 7.536 y 6.499 tokens).

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta seccion debe considerarse no disponible.

## Capacidades

- Generacion de texto: el pipeline declarado en Hugging Face es `text-generation`.
- Entrada multimodal: la model card indica entrada de texto e imagen.
- Razonamiento: etiquetado como `reasoning`; la model card menciona tres ajustes de razonamiento en la vista previa.
- Tool calling: la model card indica soporte de llamadas a herramientas ("Tool calls: Yes").
- Contexto largo: ventana declarada de 1.048.576 tokens, adecuada en teoria para documentos extensos.
- Multilingue: no disponible; no se listan idiomas soportados.
- Modo thinking: no se confirma el uso de etiquetas think; solo se mencionan ajustes de razonamiento sin detalle tecnico.

## Casos de uso

- Analisis de documentos muy extensos: con una ventana declarada de 1M de tokens, el modelo podria procesar contratos, expedientes o bases de codigo completas en una sola peticion, aunque la falta de pesos publicados impide verificarlo hoy.
- Procesamiento de documentos escaneados con imagen: al aceptar entrada de imagen, podria extraer y razonar sobre contenido de capturas, diagramas o paginas digitalizadas combinadas con texto.
- Asistentes con tool calling: la model card declara soporte de llamadas a herramientas, lo que permitiria integrarlo en flujos que consultan APIs, bases de datos o servicios externos.
- Razonamiento multi-paso asistido: los tres ajustes de razonamiento mencionados permitirian adaptar el esfuerzo de computo segun la complejidad de la tarea, en escenarios de analisis o planificacion.
- Evaluacion comparativa de modelos: util como referencia en estudios de evaluacion tipo StealthMark, donde se miden dimensiones como inteligencia general o visual.
- Prototipado de agentes con contexto largo: para experimentar con pipelines de agentes que mantienen historiales extensos y necesitan alternar texto, imagen y herramientas.
- Nota: ninguno de estos casos es verificable en la practica, ya que el acceso al modelo ha finalizado y no hay pesos disponibles en el repositorio.

## Benchmarks y rendimiento

Los unicos resultados disponibles provienen de StealthMark 1.8.10, el sistema de evaluacion del propio autor, y no son comparables con benchmarks estandar como MMLU, HumanEval o GSM8K.

| Prueba StealthMark | Resultado |
|---|---|
| Puntuacion global | 35,8 |
| Inteligencia general | 27,1 |
| Inteligencia visual | 45,2 |
| Raccoon | 63,4 |
| Selfie | 61,1 |
| Beach | 43,4 |
| Ground Truth | 36,8 |
| Mona Lisa | 28,3 |
| Newton's Mirror | 16,4 |
| Foresight | no probado |
| Latch | no probado |

La model card indica ademas una velocidad de unos 63 tokens por segundo en las pruebas del autor. No se han publicado resultados en benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no haber pesos publicados ni numero de parametros, no es posible estimarla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio no contiene pesos ni instrucciones de ejecucion.
- Latencia y throughput: la model card cita unos 63 tokens por segundo en las pruebas del autor, sin especificar hardware ni configuracion.

## Comparativa con modelos similares

No disponible. No se dispone de datos de parametros, contexto efectivo ni rendimiento en benchmarks estandar que permitan una comparacion rigurosa con alternativas de la misma categoria. La unica referencia cuantitativa es el sistema StealthMark del propio autor, que no ofrece comparaciones publicas con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de pesos: el repositorio tiene 0,0 GB y el acceso ha finalizado; el modelo no es descargable ni utilizable.
- Desarrollador desconocido: la model card indica "Developer: unknown" y "Revealed: not yet", lo que impide atribuir el modelo a una organizacion verificable.
- Hipotesis no confirmada: la afirmacion de que el modelo es un router se basa en observaciones del autor sobre el recuento de tokens, no en documentacion tecnica.
- Falta de datos de entrenamiento: sin informacion sobre dataset, sesgos o proceso de alineacion, no es posible evaluar riesgos de sesgo o alucinacion.
- Idiomas no especificados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Benchmarks no estandarizados: los resultados StealthMark son propiedad del autor y no permiten comparacion con el ecosistema habitual.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero al no haber pesos disponibles su aplicacion practica es nula.
- Fechas futuras: la model card contiene fechas de 2026, lo que anade incertidumbre sobre la trazabilidad y autenticidad de la informacion.

## Enlaces

- Hugging Face: https://huggingface.co/stealth-model/fledge-alpha
- Sitio del autor: https://stealthmodels.com/
- Evidencia de la hipotesis del router: https://stealthmodels.com/fledge-alpha#router-hypothesis
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Imagen social: https://stealthmodels.com/fledge-alpha/assets/social-card.png
