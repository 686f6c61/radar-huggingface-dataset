# nepetai/Ivis-N1.4-1.5B-GGUF

## Resumen

Ivis-N1.4-1.5B es un modelo de lenguaje de 1.500 millones de parametros desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudi) en colaboracion con Qissat Najah. Se presenta como parte de la familia de agentes Ivis-N1.4, construida sobre una arquitectura hibrida que combina Mamba-2, Transformer con atencion GQA y un MoE disperso, y deriva del modelo base ibm-granite/granite-4.0-h-1b de IBM. Esta ficha corresponde a la publicacion en formato GGUF, concretamente la cuantizacion Q6_K, con un peso de 1,12 GB.

El modelo esta especializado en dos areas concretas: diseno web profesional (HTML5, Tailwind CSS, React, Node.js y SQL) y gestion de tiendas de comercio electronico mediante llamadas a herramientas estructuradas en JSON. Declara una ventana de contexto de 128K tokens y un enfoque de despliegue en CPU, orientado a equipos con 4-8 GB de RAM, lo que lo situa en la gama de modelos pequenos para inferencia local.

Su relevancia actual reside en la combinacion de un tamano reducido, un contexto declarado muy amplio y una orientacion explicita a flujos de agente con tool calling. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + Transformer (GQA) + MoE disperso |
| Parametros totales | 1.461.538.368 (1,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (declarado) |
| Tipos de cuantizacion | GGUF Q6_K (unica publicada en este repo) |
| Idiomas soportados | arabe, ingles, frances, espanol, aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida que integra capas Mamba-2 (modelo de espacio de estados) con capas Transformer de atencion GQA y un componente de mezcla de expertos disperso. Esta combinacion busca reducir el coste computacional en secuencias largas frente a un Transformer puro, lo que explica la pretension de alto rendimiento en CPU. El modelo base es ibm-granite/granite-4.0-h-1b, del que hereda la estructura y la licencia Apache 2.0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el proceso de ajuste fino aplicado para las tareas de diseno web y comercio electronico. Tampoco se detalla el numero de expertos del MoE ni cuantos se activan por token. Toda esta informacion figura como no disponible.

## Capacidades

- Generacion de texto conversacional en cinco idiomas: arabe, ingles, frances, espanol y aleman.
- Generacion de codigo web: HTML5, Tailwind CSS, React, Node.js y consultas SQL.
- Llamadas a herramientas estructuradas en JSON mediante etiquetas tool_call, orientadas a operaciones de comercio electronico.
- Flujos de agente con razonamiento en varios pasos, segun la etiqueta "agent" del repositorio.
- Contexto largo de hasta 128K tokens declarados, adecuado para documentos extensos o historiales de conversacion prolongados.
- Despliegue en CPU y en entornos con poca memoria, gracias a la cuantizacion Q6_K.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de plantillas web: el modelo puede producir componentes en HTML5 y Tailwind CSS a partir de una descripcion textual, lo que resulta util para prototipado rapido de interfaces en equipos pequenos.
- Integracion en React y Node.js: permite generar y revisar codigo de frontend y backend en un mismo flujo, con soporte para consultas SQL asociadas a la capa de datos.
- Gestion de tienda online mediante tool calling: el modelo emite llamadas JSON estructuradas para operaciones como consultar pedidos, actualizar inventario o modificar precios, lo que facilita la automatizacion de tareas administrativas.
- Asistente de atencion al cliente en comercio electronico: con 128K tokens de contexto declarados, puede mantener conversaciones multi-turno con historial extenso y datos del pedido en el mismo prompt.
- Despliegue en local para desarrolladores: al caber en 4-8 GB de RAM y ejecutarse con Ollama o llama.cpp, sirve como asistente de codigo en portatiles sin GPU dedicada.
- Generacion de documentacion tecnica multilingue: con soporte para arabe, ingles, frances, espanol y aleman, puede redactar guias o descripciones de producto en varios mercados.
- Automatizacion de tareas de back office: la combinacion de contexto largo y tool calling permite procesar lotes de incidencias o devoluciones y emitir acciones estructuradas sobre el sistema de gestion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica de forma estricta; el archivo Q6_K ocupa 1,12 GB y la model card indica un objetivo de 4-8 GB de RAM en CPU.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060) deberia poder alojar el modelo en Q6_K, aunque no hay datos oficiales de rendimiento.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas con 4 GB o mas, si bien el fabricante no lo confirma.
- Opciones de despliegue: Ollama (ollama run hf.co/nepetai/Ivis-N1.4-1.5B-GGUF) y llama.cpp (llama-server), ambas documentadas en la model card.
- Latencia y throughput: no disponibles. La model card afirma "alto rendimiento en CPU simples" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-1.5B (Q6_K) | 1,5B | 128K (declarado) | Apache 2.0 | GGUF | Especializado en web y e-commerce, sin benchmarks publicados |
| ibm-granite/granite-4.0-h-1b | 1B aprox. | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva; sin cuantizacion publicada en este repo |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa generalista de tamano similar; sin datos comparativos directos disponibles |
| Llama-3.2-1B-Instruct | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Contexto comparable, licencia mas restrictiva y sin especializacion en e-commerce |

No se dispone de datos de rendimiento que permitan una comparacion cuantitativa fiable entre estos modelos.

## Limitaciones y advertencias

- No hay benchmarks publicados, por lo que el rendimiento real en tareas de codigo, SQL o tool calling no esta verificado de forma independiente.
- El repositorio registra cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.
- El contexto de 128K es una cifra declarada por el autor; no se documenta la tecnica de extension de contexto ni su degradacion en secuencias largas.
- El numero de parametros activos del MoE no se especifica, lo que impide estimar con precision el coste computacional por token.
- No se detalla el proceso de entrenamiento ni los datos utilizados, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- El soporte multilingue se limita a cinco idiomas; el espanol esta incluido, pero no se aportan metricas de calidad por idioma.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base granite-4.0-h-1b antes de un uso comercial a gran escala.
- La especializacion en diseno web y comercio electronico puede reducir el rendimiento en dominios ajenos a esas tareas.
- No se documentan medidas de seguridad, filtros de contenido ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-1.5B-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843
