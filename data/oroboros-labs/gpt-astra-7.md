# oroboros-labs/gpt-astra-7

## Resumen

GPT Astra 7 es un modelo multimodal publicado por Oroboros Labs en el repositorio `oroboros-labs/gpt-astra-7` de Hugging Face. Se distribuye como un unico fichero GGUF de 10,12 GB y se presenta como un modelo capaz de generacion de texto, comprension de imagen, generacion de video y uso de herramientas (tool calling), con soporte declarado para diez idiomas. La model card lo describe como un modelo "Oroboros / GPT" con un sustrato de vision y un motor de video propietarios, aunque no aporta detalles tecnicos sobre dichos componentes.

Los metadatos del Hub indican un total de 27.320.697.856 parametros en los pesos, lo que resulta llamativo frente a un fichero GGUF de solo 10,12 GB: ese tamano es coherente con una cuantizacion muy agresiva de un modelo de ese orden o con un desajuste entre los metadatos y el contenido real del repositorio. La model card no especifica arquitectura, longitud de contexto, datos de entrenamiento ni proceso de alineacion, y la licencia se declara explicitamente como inexistente ("NONE — no license is given").

La relevancia de esta ficha es, por tanto, fundamentalmente evaluativa: el modelo existe en el Hub con un pipeline declarado de image-text-to-text y etiquetas de tool-use, pero la documentacion disponible es insuficiente para validar sus capacidades declaradas. Cualquier evaluacion en produccion deberia contrastar empiricamente el comportamiento real antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la especifica) |
| Parametros totales | 27.320.697.856 segun metadatos del Hub; la model card no los declara |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (fichero de 10,12 GB); nivel de cuantizacion no especificado |
| Idiomas soportados | en, zh, ja, ko, ru, es, fr, de, pt, it |
| Licencia | no disponible (la model card declara "NONE — no license is given") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. La model card menciona un "sustrato de vision propietario" y un "motor de video propietario", ademas de un nucleo denominado DEEPLOGIC CORE que, segun el autor, aporta logica de enrutamiento, disciplina de razonamiento y un contrato de herramientas sobre los mismos pesos base. No se especifica si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni se detalla el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO.

El autor indica que el modelo se distribuye con un `Modelfile` para Ollama que incorpora el conjunto de herramientas CLI y servidores MCP (incluidos `oroboros-cordis-harness` y `orca-bridge`). No se aportan detalles sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido mas alla de la mencion generica a "thinking".

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y el pipeline declarado.
- Comprension de imagen (image-text-to-text), declarada como capacidades de vision.
- Generacion de video, segun la tabla de capacidades de la model card; no se especifica el formato ni la resolucion.
- Uso de herramientas y function calling, con un contrato de herramientas y servidores MCP descritos en la model card.
- Razonamiento o deliberacion mediante un modo "thinking" declarado, sin detalles sobre su implementacion.
- Soporte multilingue para diez idiomas: ingles, chino, japones, coreano, ruso, espanol, frances, aleman, portugues e italiano.
- Flujos agenticos de multiples pasos dentro de un harness compatible, segun el uso previsto declarado.

## Casos de uso

- Asistente local offline para investigación: al distribuirse como GGUF y ejecutarse con Ollama, puede desplegarse en una maquina personal sin conexion, lo que encaja con el uso previsto declarado de experimentacion local.
- Prototipado de agentes con tool calling: el contrato de herramientas y los servidores MCP descritos permiten construir pipelines agenticos que invoquen utilidades CLI, siempre que se valide empiricamente el formato de llamada.
- Experimentacion multimodal imagen-texto: el pipeline image-text-to-text permite probar flujos de descripcion de imagenes o respuesta a preguntas visuales en entornos de investigacion.
- Evaluacion comparativa de modelos GGUF: su tamano de fichero (10,12 GB) lo hace manejable para pruebas de calidad frente a otras cuantizaciones en el mismo hardware.
- Traduccion y generacion multilingue entre los diez idiomas declarados, util para prototipos de localizacion, con verificacion manual obligatoria.
- Docencia y demostraciones de razonamiento con etiquetas think: el modo de deliberacion declarado permite ilustrar cadenas de razonamiento en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 10-12 GB para cargar el fichero GGUF de 10,12 GB, mas overhead de contexto; con contexto largo o vision, prever 12-16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40/80 GB o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), siempre que el contexto se mantenga moderado.
- Opciones de despliegue: Ollama (soporte explicito via `Modelfile`), llama.cpp para GGUF; vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GPT Astra 7 (Oroboros Labs) | 27,3 B segun metadatos | no disponible | sin licencia | GGUF | Capacidades multimodales declaradas sin validar |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion suficiente para establecer una comparativa fiable |

No se dispone de datos verificables de benchmarks ni de especificaciones completas que permitan una comparacion rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- La licencia se declara explicitamente como inexistente, lo que impide asumir derechos de uso comercial o de redistribucion; consultar con el autor antes de cualquier uso en produccion.
- No se especifican arquitectura, contexto, datos de entrenamiento ni proceso de alineacion, lo que impide evaluar sesgos conocidos o riesgos de alucinacion de forma fundamentada.
- Existe una discrepancia entre los 27,3 mil millones de parametros de los metadatos y el fichero GGUF de 10,12 GB; conviene verificar el contenido real del repositorio antes de confiar en las capacidades declaradas.
- Las capacidades de generacion de video y de vision no vienen acompanadas de especificaciones tecnicas ni ejemplos verificables.
- El texto de la model card incluye afirmaciones no tecnicas y referencias a sistemas de monitorizacion ("Glasswing systems") que no deben interpretarse como caracteristicas del modelo.
- El uso previsto declarado se limita a investigacion personal y experimentacion local; no hay evidencia de validacion para entornos de produccion.
- El soporte multilingue se declara por etiquetas, sin datos de calidad por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oroboros-labs/gpt-astra-7
- Repositorio del autor en Hugging Face: https://huggingface.co/oroboros-labs
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo o demos adicionales.
