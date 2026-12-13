# sl-hapy/Salist-Pocket-2B-litert-lm

## Resumen

Salist-Pocket-2B-litert-lm es un modelo publicado en Hugging Face por el usuario sl-hapy bajo el identificador `sl-hapy/Salist-Pocket-2B-litert-lm`. Por el nombre se deduce que se trata de un modelo de aproximadamente 2.000 millones de parametros, empaquetado en formato LiteRT-LM, el runtime de Google para ejecutar modelos de lenguaje en dispositivos (edge y movil). El sufijo "Pocket" refuerza esa orientacion a inferencia local en hardware de baja potencia.

La model card publicada es practicamente vacia: solo incluye la declaracion de licencia (Polyform Strict License 1.0.0, referenciada como "other") y no aporta informacion sobre arquitectura, datos de entrenamiento, contexto, idiomas ni capacidades. El repositorio no registra descargas ni interacciones en el momento de la consulta, y fue creado y actualizado el mismo dia (13 de diciembre de 2026), lo que sugiere una publicacion reciente y sin validacion comunitaria.

Por tanto, esta ficha se basa en inferencias a partir del nombre y del formato de despliegue, y marca explicitamente como "no disponible" todo aquello que el autor no ha documentado. Es relevante para desarrolladores interesados en modelos pequenos ejecutables en dispositivo, pero debe tratarse con cautela hasta que exista documentacion tecnica verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (por el nombre, se infiere un transformer de ~2B; sin confirmar) |
| Parametros totales | ~2B (inferido del nombre; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el formato LiteRT-LM suele implicar pesos cuantizados, pero el autor no lo especifica) |
| Idiomas soportados | no disponible |
| Licencia | Polyform Strict License 1.0.0 |
| Formato de pesos | LiteRT-LM (inferido del sufijo del repositorio; no confirmado en la model card) |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre del repositorio sugiere un modelo denso de aproximadamente 2.000 millones de parametros convertido al formato LiteRT-LM para inferencia en dispositivo, pero se trata de una deduccion a partir de la nomenclatura, no de un dato documentado por el autor.

Tampoco se detalla ninguna innovacion tecnica (atencion lineal, decodificacion especulativa, mezcla de expertos, modos de razonamiento, etc.). Cualquier afirmacion al respecto seria especulativa y no debe tomarse como base para decisiones de ingenieria.

## Capacidades

- Generacion de texto: presumiblemente soportada por tratarse de un modelo de lenguaje, aunque no hay documentacion que lo confirme.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el autor no declara idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Prototipado en dispositivo: el formato LiteRT-LM esta pensado para ejecutar modelos en moviles y hardware embebido; un modelo de ~2B encaja en ese escenario para asistentes locales sin conexion, siempre que se valide su calidad real.
- Asistentes de texto offline en aplicaciones Android: integracion mediante el runtime LiteRT-LM para tareas de generacion corta (autocompletado, resumen de notas) sin enviar datos a la nube.
- Clasificacion y etiquetado de texto en el borde: uso como modelo pequeno para tareas supervisadas con prompts acotados, reduciendo coste de infraestructura.
- Filtrado y moderacion local de contenido: despliegue en dispositivo para prefiltrar texto antes de enviarlo a un modelo mayor en servidor.
- Educacion y demos de IA en el borde: experimentacion con inferencia local en talleres y pruebas de concepto, dado el tamano manejable del modelo.
- Evaluacion comparativa de runtimes: util como banco de pruebas para medir latencia y consumo de LiteRT-LM frente a otras alternativas de despliegue en dispositivo.

En todos los casos, la idoneidad es hipotetica: sin benchmarks ni model card tecnica, es imprescindible una evaluacion propia antes de llevarlo a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo de ~2B, una estimacion orientativa en FP16 seria de unos 4-5 GB, y en cuantizaciones de 4 bits de aproximadamente 1,5-2 GB, pero son calculos genericos no confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar funcionamiento en GPUs de consumo como RTX 3060/4060 en adelante, pero no hay validacion publicada.
- Compatibilidad con GPU de consumo: probable por el tamano, no confirmada.
- Opciones de despliegue: el repositorio apunta a LiteRT-LM como runtime principal. El soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado y dependeria de que existan conversiones de pesos, que no se han publicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Salist-Pocket-2B-litert-lm | ~2B (inferido) | no disponible | Polyform Strict 1.0.0 | LiteRT-LM (inferido) | Sin documentacion tecnica ni benchmarks |
| Gemma 2 2B | 2,6B | 8K | Gemma Terms | safetensors, GGUF | Modelo de Google con model card completa y amplio ecosistema |
| Qwen2.5 1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Buen soporte multilingue y de codigo, benchmarks publicados |
| Phi-3-mini | 3,8B | 4K-128K | MIT | safetensors, GGUF | Enfocado a razonamiento y codigo, amplia adopcion |

La comparacion es estructural: los tres modelos de referencia cuentan con documentacion, benchmarks y comunidad, mientras que Salist-Pocket-2B-litert-lm carece de todos esos elementos en el momento de la consulta.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no se puede verificar arquitectura, contexto, idiomas ni calidad.
- Sin benchmarks ni evaluaciones publicadas: el rendimiento real es desconocido.
- Licencia Polyform Strict 1.0.0: es una licencia restrictiva que limita el uso comercial y la redistribucion; conviene revisar el texto completo antes de cualquier uso en produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y no cuantificado en este caso por falta de evaluaciones.
- Sesgos: desconocidos, al no documentarse los datos de entrenamiento.
- Soporte de idiomas incierto: no se declara ningun idioma, por lo que el rendimiento en castellano no esta garantizado.
- Ecosistema limitado: sin conversiones a GGUF ni integracion conocida en frameworks habituales, el despliegue queda ligado a LiteRT-LM.
- Repositorio sin actividad: cero descargas y cero likes en la fecha de consulta, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B-litert-lm
- Licencia Polyform Strict 1.0.0: https://polyformproject.org/licenses/strict/1.0.0/
- Documentacion de LiteRT-LM (runtime de Google): https://ai.google.dev/edge/litert
