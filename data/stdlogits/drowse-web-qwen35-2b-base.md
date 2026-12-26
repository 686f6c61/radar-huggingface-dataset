# stdlogits/drowse-web-qwen35-2b-base

## Resumen
drowse-web-qwen35-2b-base es un artefacto de pesos preparado por stdlogits para drowse.ai, una aplicacion web de interpretabilidad que ejecuta modelos en el navegador mediante WebGPU. El modelo subyacente es Qwen/Qwen3.5-2B-Base, un modelo base de 2.000 millones de parametros de la familia Qwen 3.5, cuantizado en 4 bits por MLC LLM (formato `q4f32_1`: pesos de 4 bits con computo en float32). El repositorio incluye los pesos, el tokenizador y el paquete de geometria central con estadisticas neutras y variedades conceptuales por defecto, disenado para que drowse lea y guie el modelo a traves del residual stream durante la generacion.

La propuesta no es la de un modelo conversacional convencional, sino la de una pieza de un motor de interpretabilidad en el navegador: drowse no carga un checkpoint de Transformers, sino artefactos pensados para su engine WebGPU denominado melatonin. La ventana de contexto se limita a 2048 tokens, lo que refleja el enfoque experimental del despliegue mas que la capacidad nativa de la arquitectura base.

Su relevancia actual es reducida pero especializada: interesara a investigadores en interpretabilidad mecanicista y a desarrolladores que quieran experimentar con lectura y direccionamiento de activaciones dentro del navegador sin infraestructura de servidor. Con 5 descargas y 0 likes en el momento de la consulta, el modelo es un artefacto de nicho con licencias mixtas por componente que conviene revisar antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen/Qwen3.5-2B-Base; no se detalla en el repositorio) |
| Parametros totales | 2B (segun el modelo base Qwen/Qwen3.5-2B-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | 4 bits en pesos, computo float32 (formato `q4f32_1`, cuantizacion MLC LLM) |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componente (`mixed-artifact-licenses`; enlace a LICENSES.md) |
| Formato de pesos | Artefacto MLC LLM (libreria `mlc-llm`), no es un checkpoint de Transformers; tamano del repo 1,2 GB |
| Modelo base | Qwen/Qwen3.5-2B-Base (relacion: quantized) |
| Engine | melatonin (engine WebGPU de drowse) |
| Pipeline | text-generation (generacion de texto) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen/Qwen3.5-2B-Base, un transformer decoder-only de 2B parametros de la familia Qwen 3.5. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO o tecnicas de alineacion; en la model card solo se indica el commit exacto del modelo fuente (`b1485b2fa6dfa1287294f269f5fb618e03d52d7c`), lo que permite reproducir la fuente.

La contribucion tecnica de stdlogits no esta en el entrenamiento, sino en el artefacto de cuantizacion y en el paquete de geometria. Los pesos `q4f32_1` provienen de la cuantizacion de 4 bits de MLC LLM, que melatonin lee tal cual se publica. El paquete de geometria central (estadisticas neutras y variedades conceptuales por defecto para cada contexto) se ajusta en melatonin mediante `webui/scripts/build-hosted-whitener.mjs`, dentro del repositorio `stdlogits/drowse.ai`, y se distribuye con un manifiesto `hosted-pack-artifacts.json` con los digests de cada fichero. esto es relevante porque drowse lee este modelo en el residual stream, sin packs de lentes ni de unidades.

## Capacidades
- Generacion de texto en modo de completado puro (raw-completion), sin plantilla de chat.
- Lectura de activaciones en el residual stream por parte de drowse durante la generacion.
- Direccionamiento (steering) de la generacion mediante las variedades conceptuales del paquete de geometria central.
- Ejecucion local en el navegador sobre WebGPU mediante el engine melatonin, sin backend de servidor.
- Verificacion de integridad: la aplicacion verifica el SHA-256 de cada fichero y fija cada descarga a una revision inmutable del repositorio.
- No soporta de forma documentada tool calling, function calling, agentes, vision, audio ni modo pensamiento.
- Multilingue no documentado; los idiomas soportados figuran como no disponibles.

## Casos de uso
- Interpretabilidad mecanicista en navegador: drowse permite inspeccionar el residual stream y las variedades conceptuales mientras el modelo genera, lo que facilita experimentos de lectura de activaciones sin GPU de servidor ni entornos de desarrollo pesados.
- Direccionamiento de conceptos (steering): usar las variedades conceptuales del paquete de geometria para intervenir en el residual stream y observar como cambia la generacion, util en estudios de control de comportamiento.
- Educacion y divulgacion: el modelo cabe en un navegador y corre en WebGPU, lo que permite demostraciones de como un transformer produce texto y como se pueden leer y manipular sus representaciones internas sin instalar nada.
- Prototipado de interfaces de interpretabilidad: desarrolladores que construyan herramientas WebGPU pueden usar este repositorio como artefacto de referencia con revision fijada, digests verificables y un engine documentado (melatonin).
- Evaluacion de cuantizacion 4 bits en contexto de interpretabilidad: permite estudiar si la lectura de activaciones sobre pesos `q4f32_1` conserva las propiedades que se observan en checkpoints de mayor precision.
- Generacion de texto local y de bajo coste en el navegador: para tareas de completado cortas (hasta 2048 tokens) en entornos cliente sin backend, siempre que la licencia mixta lo permita tras revisar LICENSES.md.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El repo ocupa 1,2 GB e incluye pesos, tokenizador y paquete de geometria central.
- Hardware objetivo: cualquier dispositivo con WebGPU habilitado en el navegador (GPU integrada o dedicada compatible con WebGPU); el engine es melatonin sobre WebGPU.
- GPU recomendadas: no disponible. No se documentan requisitos concretos de A100, H100, RTX 4090 ni de GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU del cliente con soporte WebGPU, por el tamano del artefacto (1,2 GB) y la cuantizacion de 4 bits; no se especifican modelos concretos.
- Opciones de despliegue: engine melatonin (WebGPU) a traves de drowse.ai. No es un checkpoint de Transformers, por lo que no se documenta uso con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen35-2b-base | 2B | 2048 tokens | Mixta por componente | Repositorio HF para WebGPU (5 descargas) | Cuantizado 4 bits MLC LLM; artefacto para melatonin/drowse |
| Qwen/Qwen3.5-2B-Base | 2B | No disponible | No disponible | Repositorio HF publico | Modelo base de origen; checkpoint de Transformers |
| Otros modelos para interpretabilidad en navegador | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la informacion |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al derivar de Qwen 3.5 los sesgos del modelo base no se han auditado en este artefacto.
- Riesgo de alucinacion: no evaluado; al ser un modelo base de completado puro, no aplica la contención propia de un modelo alineado para chat.
- Contexto limitado a 2048 tokens, muy por debajo de lo habitual en modelos actuales.
- Sin plantilla de chat ni pipeline conversacional completo: el tag `conversational` del repositorio no implica un modelo alineado para dialogo.
- Idiomas soportados no disponibles: no se puede asegurar el comportamiento en castellano ni en otras lenguas.
- Licencia mixta por componente (`mixed-artifact-licenses`): es obligatorio revisar `LICENSES.md` antes de cualquier uso, incluido el comercial.
- Artefacto no estandar: no es un checkpoint de Transformers y esta pensado para instalarse a traves del catalogo de drowse.ai con revision inmutable y verificacion de SHA-256.
- Instalacion recomendada exclusivamente por drowse.ai; cualquier otro consumo de los pesos requiere adaptar melatonin o MLC LLM.
- Uso experimental: 5 descargas y 0 likes; no hay evidencia publica de validacion en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen35-2b-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-qwen35-2b-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base/tree/b1485b2fa6dfa1287294f269f5fb618e03d52d7c
- drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Engine melatonin: https://github.com/stdlogits/melatonin
