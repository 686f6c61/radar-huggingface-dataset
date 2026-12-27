# yyrgzn/Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt

## Resumen

Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt es un checkpoint publicado por el usuario yyrgzn en Hugging Face el 27 de diciembre de 2026. El nombre sugiere un modelo de arquitectura Mixture-of-Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos (patron "35BA3B", habitual en modelos tipo A3B), sobre una base denominada Agent-Venus con una variante "LiberShift" y cuantizacion MXFP8 (formato de 8 bits con escala compartida por bloque, definido en el estandar OCP Microscaling Formats). El sufijo "Basalt" seria la denominacion de la edicion publicada.

La model card no incluye documentacion tecnica: se limita a la declaracion de licencia Apache 2.0. No se han publicado tipos de arquitectura detallados, longitud de contexto, idiomas, datos de entrenamiento, benchmarks ni instrucciones de uso. Esto limita la evaluacion a lo que se puede inferir del nombre del repositorio, por lo que los datos de arquitectura, contexto y rendimiento deben tratarse como no disponibles hasta que el autor publique una ficha tecnica.

Su relevancia actual es acotada: se trata de un artefacto recien creado, con cero descargas y cero likes en el momento de la consulta, y sin contenido estructurado mas alla de la licencia. Para equipos que evalúen modelos candidatos, conviene tratarlo como un experimento sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible; el nombre sugiere Mixture-of-Experts (35B totales / 3B activos) |
| Parametros totales | no disponible; el nombre sugiere ~35.000 millones |
| Parametros activos | no disponible; el nombre sugiere ~3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (formato de 8 bits microscaling por bloques) segun el nombre; no disponible en detalle |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible; previsiblemente safetensors, pero no confirmado en la model card |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la model card facilitada. El identificador del repositorio apunta a un transformer disperso de tipo Mixture-of-Experts con dos cifras de parametros (35B totales y 3B activos), pero no hay confirmacion explicita, ni descripcion de capas, atencion, expertos, tokens de entrenamiento, composicion del corpus ni fases de ajuste (SFT, RLHF o DPO).

El segmento "MXFP8" indica que los pesos se distribuyen en un formato de 8 bits con escalado microscaling por bloque, propio de hardware de centro de datos reciente. "LiberShift" y "Basalt" no tienen documentacion asociada, por lo que no se puede determinar si corresponden a tecnicas de entrenamiento, a variantes de ajuste o simplemente a nomenclatura del autor. Tampoco consta si el modelo incorpora etiquetas think, decodificacion especulativa ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto: no disponible en detalle; se asume por el tipo de modelo, pero no hay confirmacion en la ficha.
- Razonamiento y cadenas de pensamiento: no disponible; el prefijo "Agent" podria indicar soporte de agentes, aunque no hay documentacion.
- Tool calling y function calling: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o razonamiento extendido: no disponible.
- Compatibilidad con frameworks de inferencia: no disponible.

No hay viñetas adicionales porque la model card no enumera capacidades.

## Casos de uso

- Experimentacion en inferencia eficiente: si el modelo es realmente un MoE de 35B con 3B activos, resultaria adecuado para pruebas de despliegue con cuantizacion MXFP8 en GPU de centro de datos, evaluando el coste por token frente a modelos densos de tamano equivalente.
- Evaluacion comparativa de checkpoints de terceros: permitiria medir, con benchmarks propios, si la cuantizacion MXFP8 degrada la calidad frente a pesos en bf16 o fp8.
- Investigacion sobre formatos microscaling: como ejemplar practico de MXFP8 aplicado a un modelo MoE relativamente grande, util para validar compiladores y kernels (por ejemplo, en motores de inferencia que implementen el formato).
- Pruebas de pipelines de agentes: el nombre "Agent" sugiere uso en tareas de agentes; sin embargo, ante la falta de datos sobre tool calling no conviene desplegarlo en produccion.
- Reproduccion de experimentos de ajuste: si el autor publica el proceso de LiberShift, serviria como referencia para estudios de post-entrenamiento.
- Base para fine-tuning interno: con licencia Apache 2.0, podria ser punto de partida para ajustes propios, siempre que supere una evaluacion interna previa de calidad.

En todos los casos, el uso en produccion queda condicionado a una verificacion independiente, dado que no existen benchmarks ni documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud. Como orientacion basada en el nombre, un modelo MoE de ~35B en MXFP8 ocuparia del orden de 35 a 40 GB de pesos, mas memoria para activaciones y cache KV; la cifra concreta no puede confirmarse.
- GPU recomendadas: no disponibles. Para un modelo de ese tamano en 8 bits haria falta, en principio, una GPU con 48 GB o mas (A6000, L40S, A100 80GB, H100), aunque el numero activo bajo (~3B) reduciria el coste de computo por token.
- Cabe en GPU de consumo?: probablemente no en 24 GB si los 35B se cargan completos en memoria; con cargas dinamicas de expertos y cuantizacion adicional cabria en 24-48 GB, pero no hay datos confirmados.
- Opciones de despliegue: no disponible. MXFP8 no esta ampliamente soportado por llama.cpp ni Ollama; seria necesario consultar el soporte del motor de inferencia elegido (vLLM, TGI u otros) para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no indica un modelo base identificable, y no hay datos de rendimiento que permitan comparar con alternativas como Qwen3-30B-A3B o similares de arquitectura MoE de 30B a 35B.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre entrenamiento, datos, sesgos ni evaluacion. Cualquier uso en produccion es desaconsejado sin validacion previa.
- Cero descargas y cero likes en el momento de la consulta: no existe evidencia de validacion comunitaria.
- La cuantizacion MXFP8 puede degradar ligeramente la calidad frente a pesos de mayor precision; no se ha publicado ninguna medicion de esta perdida.
- No se conocen sesgos ni riesgos de alucinacion especificos porque no hay informes.
- Se desconoce el soporte multilingue; no puede asumirse un buen rendimiento en castellano.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas. Sin embargo, la ausencia de documentacion sobre el origen de los datos impide verificar el cumplimiento de derechos de terceros.
- El formato MXFP8 puede no ser compatible con toolchains de inferencia comunes, lo que obligaria a conversion previa.
- El nombre del modelo (Agent-Venus, LiberShift, Basalt) no tiene trazabilidad publica: no hay papers ni repos enlazados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyrgzn/Agent-Venus-35BA3B-LiberShift-MXFP8-Basalt
