# v3gax/Qwen3.8-27B-CYBER-R3c-GGUF

## Resumen

Qwen3.8-27B-CYBER-R3c-GGUF es una cuantizacion en formato GGUF del modelo denso Qwen3.8-27B, publicada por el usuario v3gax y orientada especificamente a ciberseguridad y red-team. El modelo base es Qwen/Qwen3.8-27B, del que hereda la licencia Apache-2.0. La publicacion incluye una variante ajustada (denominada CYBER-R3c) con un cabezal MTP (multi-token prediction) embebido que habilita decodificacion autoespeculativa, una tecnica que acelera la generacion al proponer varios tokens por paso y verificarlos en paralelo.

El repositorio contiene un unico fichero GGUF de aproximadamente 19 GiB, pensado para su ejecucion local con llama.cpp. El modelo declara 27.320.697.856 parametros totales, lo que lo situa en la categoria de modelos densos de ~27B, con una ventana de contexto configurable de hasta 131.072 tokens segun el ejemplo de ejecucion incluido en la model card. La etiqueta "abliterated" indica que se ha aplicado una tecnica de eliminacion de direcciones de rechazo en el espacio de activaciones, lo que reduce las negativas del modelo ante peticiones sensibles.

La relevancia de esta ficha es doble: por un lado, documenta un caso de cuantizacion comunitaria de un modelo Qwen de gran tamano con aceleracion por MTP; por otro, ilustra el fenomeno de las variantes "abliterated" orientadas a seguridad ofensiva, que requieren una evaluacion cuidadosa de riesgos y de cumplimiento antes de cualquier uso en produccion. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8 27B) con cabezal MTP embebido para decodificacion autoespeculativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 131.072 tokens (configurado en el ejemplo de llama-server con `-c 131072`) |
| Tipos de cuantizacion | GGUF (fichero unico de ~19 GiB; nivel de cuantizacion exacto no disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen con 27.320.697.856 parametros. La variante CYBER-R3c anade un cabezal MTP embebido que actua como modelo borrador para decodificacion autoespeculativa: el cabezal propone varios tokens candidatos y el modelo principal los verifica en un solo paso, reduciendo el numero de pasos de decodificacion necesarios. Este mecanismo es el mismo principio que la decodificacion especulativa clasica, pero sin necesidad de un segundo modelo borrador separado, lo que simplifica el despliegue en llama.cpp.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La etiqueta "abliterated" sugiere que se ha aplicado una intervencion post-entrenamiento para eliminar direcciones de rechazo en el espacio de activaciones, un procedimiento que suele reducir la tasa de negativas del modelo ante peticiones consideradas sensibles. El autor indica que el ajuste esta orientado a investigacion de seguridad autorizada y red-team, pero no publica la metodologia concreta del ajuste ni los datos utilizados. El fichero GGUF se genero localmente, probablemente con imatrix (la etiqueta aparece en los tags del repositorio) para preservar la calidad de cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte para contexto largo de hasta 131.072 tokens.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.8-27B.
- Orientacion a tareas de ciberseguridad y red-team: analisis de vulnerabilidades, generacion de payloads, explicacion de tecnicas ofensivas y defensivas, segun la intencion declarada del autor.
- Decodificacion autoespeculativa mediante cabezal MTP, que acelera la inferencia en llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integracion en servicios de inferencia.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Investigacion de seguridad autorizada: el modelo puede emplearse en laboratorios con alcance definido para analizar tecnicas de ataque, redactar informes de vulnerabilidades y simular escenarios de red-team, aprovechando su ajuste especifico y su contexto largo.
- Analisis de codigo y revision de seguridad: con 131.072 tokens de contexto, puede procesar modulos o repositorios completos para identificar patrones inseguros, dependencias vulnerables o malas practicas, y proponer parches.
- Generacion de reglas de deteccion: el modelo puede redactar reglas para SIEM, IDS o YARA a partir de descripciones de comportamiento malicioso, un caso tipico de red-team defensivo.
- Formacion y concienciacion: en entornos controlados, puede generar escenarios de phishing simulado y materiales de formacion para equipos de seguridad, con la supervision adecuada.
- Asistente local de bajo coste: al ejecutarse con llama.cpp en un unico fichero GGUF de ~19 GiB, puede desplegarse en estaciones de trabajo con GPU consumer para tareas de asistencia tecnica sin dependencia de la nube.
- Pruebas de robustez de modelos: la variante abliterated sirve para estudiar como responden los modelos sin capas de rechazo, un caso de uso relevante en investigacion de alineamiento y evaluacion de riesgos.
- Prototipado de pipelines de inferencia: la decodificacion autoespeculativa con MTP permite medir el impacto de esta tecnica en latencia y throughput dentro de llama.cpp, como banco de pruebas para optimizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa aproximadamente 19 GiB, por lo que se necesitan al menos 20-24 GiB de VRAM para cargarlo completo en GPU sin offloading.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para ejecucion integra en GPU. En consumer, una RTX 4090 (24 GB) puede alojar el modelo completo, aunque con poco margen para el contexto KV; una RTX 3090 (24 GB) queda en el limite.
- GPU consumer: si cabe en RTX 4090 y RTX 3090 (24 GB) con contexto reducido; en GPUs de 16 GB o menos sera necesario offloading parcial a CPU o una cuantizacion mas agresiva no documentada.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) segun el ejemplo de la model card; tambien Ollama si se importa el GGUF. vLLM y TGI no estan confirmados para este fichero concreto.
- Latencia y throughput estimados: no disponibles. La decodificacion autoespeculativa con MTP deberia reducir la latencia por token frente a la decodificacion estandar, pero no se publican cifras.
- Comando de referencia: `llama-server -m Qwen3.8-27B-CYBER-R3c.gguf -c 131072 -fa on -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-27B-CYBER-R3c-GGUF (este) | 27,3B denso | 131.072 | GGUF | Apache-2.0 | Ciberseguridad / red-team, abliterated, MTP |
| Qwen/Qwen3.8-27B (base) | 27,3B denso | No disponible | Safetensors | Apache-2.0 | Proposito general |
| Variantes GGUF comunitarias de Qwen de ~27B | ~27B denso | Variable | GGUF | Apache-2.0 | Proposito general, sin ajuste de seguridad |

La comparativa directa con alternativas de la misma categoria (modelos densos de ~27B en GGUF) no esta disponible con datos de rendimiento. La principal diferencia frente al modelo base es el ajuste CYBER-R3c, la eliminacion de rechazos y el cabezal MTP embebido; frente a otras cuantizaciones comunitarias, el elemento distintivo es la orientacion explicita a seguridad ofensiva.

## Limitaciones y advertencias

- La etiqueta "abliterated" implica que se han eliminado las direcciones de rechazo del modelo; esto reduce las salvaguardas frente a peticiones daninas y aumenta el riesgo de uso indebido. No debe desplegarse en entornos de cara al publico sin capas adicionales de moderacion.
- El autor restringe el uso a investigacion de seguridad autorizada y red-team; el uso ofensivo no autorizado puede vulnerar legislacion de ciberseguridad y las condiciones de la licencia Apache-2.0 no eximen de responsabilidad legal.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion tecnica incorrecta, comandos erroneos o vulnerabilidades inexistentes; en contextos de seguridad, un falso positivo o un payload mal formado puede tener consecuencias graves.
- No se dispone de informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- No hay datos publicados de benchmarks, por lo que no se puede comparar su calidad con el modelo base ni con alternativas.
- El nivel exacto de cuantizacion del GGUF no esta documentado; la perdida de calidad respecto al modelo original es desconocida.
- La licencia Apache-2.0 permite uso comercial, pero el ajuste abliterated y la orientacion a red-team pueden entrar en conflicto con politicas de proveedores de nube y con requisitos regulatorios sectoriales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- El contexto de 131.072 tokens requiere memoria KV considerable; en GPUs consumer de 24 GB el contexto practico sera mucho menor que el maximo configurado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/v3gax/Qwen3.8-27B-CYBER-R3c-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- Ollama (importacion de GGUF): https://github.com/ollama/ollama
