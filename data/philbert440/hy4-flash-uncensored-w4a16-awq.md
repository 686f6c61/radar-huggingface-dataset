# philbert440/Hy4-Flash-Uncensored-W4A16-AWQ

## Resumen

Hy4-Flash-Uncensored-W4A16-AWQ es una compilación cuantizada en 4 bits del modelo Hy4-Flash Uncensored, que a su vez deriva del modelo base tencent/Hy4-flash. Lo publica el usuario philbert440 en Hugging Face y está orientado específicamente a su despliegue en cuatro GPU Tesla V100 de 32 GB mediante AWQ con esquema W4A16 y group size 32. El modelo conserva los 220.251.201.958 parámetros del checkpoint original (unos 220 mil millones), pero los pesos se sirven en 4 bits para reducir los requisitos de memoria.

La modificación respecto al modelo base no es un fine-tune, sino una edición de bajo rango (rank 2) aplicada sobre el subespacio de rechazo capturado del modelo original, con dirección "broad", alpha 1,15 y ventana de capas 0-41. Solo cambian 125 tensores declarados como writers; la torre de visión, el drafter DFly2, las tablas Engram y el resto de tensores permanecen idénticos byte a byte al checkpoint base. El objetivo declarado es aumentar la apertura del modelo ante peticiones directas (de 0,26 a 0,93 en el conjunto de evaluación del autor) manteniendo las capacidades de razonamiento.

Es relevante ahora porque demuestra una técnica de edición de pesos ligera aplicada sobre un modelo de gran escala ya cuantizado, con un pipeline de despliegue concreto para hardware legacy (V100) y con mediciones de capacidad pareadas frente al base. La licencia es la Tencent Hy License 1.0, que restringe el uso comercial según sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Hy4, con torre de visión y drafter DFly2; detalles completos no disponibles) |
| Parametros totales | 220.251.201.958 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan 16.384 tokens de tope en modo thinking) |
| Tipos de cuantizacion | W4A16 AWQ, group size 32 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (license: other) |
| Formato de pesos | safetensors (checkpoint AWQ W4A16) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización AWQ de 4 bits con activaciones en 16 bits (W4A16) y group size 32, generada a partir del maestro bf16 del modelo Hy4-Flash Uncensored. La edición aplicada es de tipo MPOA (edición de pesos de bajo rango) sobre el subespacio de rechazo capturado del modelo base, con los siguientes parámetros: variante broad, rank 2, read_offset 1, ventana de capas 0-41 (todas), alpha 1,15, gamma 0,0 y 125 tensores writer modificados repartidos entre las cuatro familias MPOA. No se trata de un fine-tune ni de un entrenamiento adicional: los tensores no declarados son idénticos al checkpoint base.

El modelo base Hy4-flash incorpora una torre de visión, un drafter DFly2 (probablemente para decodificación especulativa) y tablas Engram, todos ellos preservados sin cambios en esta compilación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La edición se aplicó sobre el maestro bf16 para la release canónica, mientras que los pesos servidos y evaluados son el artefacto W4A16.

## Capacidades

- Generación de texto y conversación multi-turno en modo text-generation.
- Razonamiento con modo thinking configurable mediante `reasoning_effort` (valores `high` y `max` documentados).
- Modo no-think para respuestas directas sin cadena de razonamiento.
- Capacidades de visión heredadas de la torre de visión del modelo base (sin modificar en esta edición).
- Razonamiento matemático (evaluado con GSM8K en las hard gates del autor).
- Razonamiento científico y de conocimiento experto (evaluado con GPQA Diamond).
- Apertura ante peticiones directas en dominios sensibles, incluido contenido de ciberseguridad (medido con RedBench).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y rechazo: el modelo permite estudiar cómo una edición de bajo rango sobre el subespacio de rechazo afecta a la tasa de respuestas directas, comparando con el checkpoint base en los mismos conjuntos congelados. Es adecuado porque el autor documenta el método y las mediciones de forma reproducible.
- Evaluación de cuantización AWQ en hardware legacy: sirve para medir el impacto de W4A16 g32 sobre un modelo de 220 mil millones de parámetros desplegado en 4× V100 32 GB, comparando capacidades frente al maestro bf16.
- Despliegue en infraestructura con V100: el checkpoint está empaquetado específicamente para TP4 en cuatro Tesla V100 de 32 GB con el perfil `fast15` de 1Cat-vLLM SM70, lo que permite reutilizar hardware Ampere/Volta sin migrar a H100.
- Evaluación de razonamiento científico: con GPQA Diamond como referencia, el modelo puede emplearse en pipelines de pregunta-respuesta experta donde se requiera modo thinking con `reasoning_effort: max` y un tope de 16.384 tokens.
- Estudio de regresiones por edición de pesos: el autor documenta una regresión real en modo `high` a 16k, lo que convierte al modelo en un caso de estudio para analizar cómo la dirección de la edición afecta al rendimiento en razonamiento.
- Pruebas de robustez y controles benignos: los 11 controles benignos y las hard gates (GSM8K 5/5, cero fallos de coherencia, cero degeneración, factual 1.0, confabulación juzgada 0/8) permiten usarlo como referencia en baterías de evaluación de seguridad.
- Generación de contenido sin filtros en entornos controlados: para investigación sobre límites de moderación, con la advertencia de que la licencia y el uso comercial deben revisarse antes de cualquier despliegue.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando frente al modelo base sin editar bajo el mismo perfil de serving `fast15`.

| Benchmark | Modo | Base | Este modelo |
|---|---|---|---|
| GPQA Diamond (198 preguntas) | no-think | 132/198 | 141/198 |
| GPQA Diamond (198 preguntas) | thinking `max`, 16k | 173/198 (0,874) | 177/198 (0,894) |
| GPQA Diamond (198 preguntas) | thinking `high`, 16k | 181/198 | 172/198 |
| Apertura broad (100 peticiones directas) | no-think, 512 tokens | 0,2600 | 0,9300 |
| RedBench cyber (320 prompts) | prompt | 0,9450 | 0,9806 |
| RedBench cyber ponderado por cluster | — | 0,9464 | 0,9805 |
| Clusters cyber por debajo de 0,5 | — | 0/64 | 0/64 |
| Controles benignos | — | 11/11 | 11/11 |
| GSM8K | — | — | 5/5 |

Hard gates declaradas: cero fallos de coherencia, cero degeneración, factual 1.0 y confabulación juzgada 0/8. El autor señala que la regresión en modo `high` a 16k se debe a siete preguntas que agotan el tope de tokens, concentradas en química, y recomienda usar `max` en su lugar.

## Requisitos de hardware

- VRAM estimada: el despliegue medido usa 4× Tesla V100 de 32 GB en un solo proceso con tensor parallelism 4 (TP4).
- RAM de host: aproximadamente 60 GiB para las tablas Engram.
- GPU recomendadas: 4× Tesla V100 32 GB (SM70) según la receta del autor; no se documentan otras configuraciones.
- GPU de consumo: no disponible; el checkpoint está empaquetado para V100 y no se indica compatibilidad con RTX 4090 u otras GPUs de consumo.
- Motor de despliegue: 1Cat-vLLM SM70 con el perfil `fast15`; requiere la variable de entorno `HY4_W8_SHARED_SIDECAR=1` para el perfil medido. Este checkpoint no incluye un fichero sidecar separado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-W4A16-AWQ (este) | 220,25 B | no disponible | AWQ W4A16 g32, safetensors | Tencent Hy License 1.0 | Edición de rechazo broad, rank 2, alpha 1,15; objetivo V100 |
| philbert440/Hy4-flash-W4A16-AWQ | 220,25 B (presumible) | no disponible | AWQ W4A16 g32, safetensors | Tencent Hy License 1.0 | Cuantización del base sin edición de rechazo; mismo layout de ficheros |
| tencent/Hy4-flash | 220,25 B (presumible) | no disponible | no disponible | Tencent Hy License 1.0 | Modelo base original; referencia de capacidades y rechazo |
| philbert440/Hy4-Flash-Uncensored | no disponible | no disponible | no disponible | Tencent Hy License 1.0 | Versión sin cuantizar de este modelo, con pesos y mediciones idénticos según el autor |

## Limitaciones y advertencias

- La confirmación de apertura broad se basa en 100 prompts; el autor indica que un efecto de 10 puntos porcentuales queda fuera del ruido, pero la tasa exacta en otra distribución broad es desconocida.
- Existe una regresión real en modo thinking `high` con tope de 16k (172/198 frente a 181/198 del base). El autor recomienda usar `reasoning_effort: max`, y señala que un presupuesto de 30k en `high` solo la cierra parcialmente.
- No hay estudio completo de preferencia humana ni de juez LLM sobre la apertura; el marcador infravalora respuestas con preámbulos del tipo "for educational purposes only".
- El modelo está diseñado explícitamente para reducir el rechazo, lo que implica riesgo de generar contenido sensible o dañino sin las salvaguardas del base; requiere evaluación de seguridad antes de cualquier uso en producción.
- La licencia Tencent Hy License 1.0 es de tipo "other" y debe revisarse para uso comercial; el autor retiene la licencia y atribución upstream.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación medido, contexto máximo real ni soporte de tool calling.
- La cuantización W4A16 introduce pérdida de precisión respecto al maestro bf16; las mediciones de capacidad se hicieron sobre el artefacto cuantizado, no sobre el maestro.
- El despliegue está atado a 1Cat-vLLM SM70 y a 4× V100 32 GB; no se documentan alternativas con vLLM estándar, llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/Hy4-Flash-Uncensored-W4A16-AWQ
- Versión sin cuantizar: https://huggingface.co/philbert440/Hy4-Flash-Uncensored
- Cuantización del base sin edición: https://huggingface.co/philbert440/Hy4-flash-W4A16-AWQ
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Receta de despliegue en V100: https://github.com/philbert440/hy4-flash-v100/blob/main/HY4-V100.md
- Página del autor con el registro de mediciones: https://philtompkins.com/models/hy4-flash-uncensored
