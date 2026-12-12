# Thox-ai/thox-pro-14b

## Resumen

thox-pro-14b es una configuración y distribución del modelo Ministral-3-14B-Instruct-2512 de Mistral AI, publicada por Thox-ai bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero ni de un fine-tuning: THOX declara explícitamente que no ha entrenado estos pesos y que su aportación se limita a la configuración de despliegue, la capa de clustering MeshStack y la documentación. Los pesos de la distribución de Ollama son, según la model card, idénticos byte a byte a los de la distribución oficial del proveedor upstream.

El modelo está orientado a trabajo documental y de imagen en un solo dispositivo, con entrada de texto e imagen para documentos, gráficos, diagramas y figuras, y con toda la inferencia ejecutada en local. Se distribuye principalmente como build ejecutable en Ollama, con cuantización Q4_K_M en formato GGUF y un tamaño de descarga de 9,1 GB, lo que lo sitúa en el rango de equipos de consumo con suficiente memoria.

La relevancia actual del proyecto es limitada y conviene contextualizarla: el repositorio de Hugging Face contiene únicamente la model card y una imagen, sin pesos publicados (tamaño del repo de 0,0 GB), y no hay métricas de rendimiento, latencia ni throughput verificadas por THOX. La propia model card incluye una corrección pública en la que retira cifras de benchmarks y afirmaciones de cumplimiento (HIPAA, SOC 2) que no estaban respaldadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (herencia de Ministral-3 14B; detalles no disponibles) |
| Parametros totales | 14B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256.000 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) en la distribucion Ollama; no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (build de Ollama); el repo de Hugging Face no contiene pesos |

## Arquitectura y entrenamiento

THOX no aporta información sobre la arquitectura interna más allá de su condición de modelo multimodal de 14B parámetros con entrada de texto e imagen, heredada de Ministral-3-14B-Instruct-2512 de Mistral AI. La model card no detalla si se trata de un transformer denso, el esquema de atención, el encoder visual ni la composición del dataset de entrenamiento. Tampoco se documentan fases de RLHF, DPO u otras etapas de alineación, ni innovaciones técnicas específicas de decodificación o atención.

Lo que sí se especifica con claridad es el alcance del trabajo de THOX: configuración de runtime, capa de clustering MeshStack (tecnología de comunicación dispositivo a dispositivo basada en conectores magnéticos MagStack) y documentación. Los pesos no han sido modificados por THOX y permanecen sujetos a los términos de licencia del proveedor upstream. No hay información disponible sobre el número de tokens de entrenamiento ni sobre la composición del corpus.

## Capacidades

- Generación de texto e interpretación de imágenes en un mismo pipeline (image-text-to-text), con soporte de hasta 5 imágenes por petición y resolución de hasta 4K.
- Comprensión de documentos en formatos JPEG, PNG, TIFF, DICOM y PDF, orientada a revisión de expedientes y material visual profesional.
- Interpretación de gráficos, dashboards y figuras científicas.
- Inferencia completamente local: los datos de imagen se procesan en el dispositivo y no se suben a servidores externos, según declara el autor.
- Despliegue mediante Ollama con un único comando (`ollama run Thox-ai/thox-pro-14b`).
- Orquestación distribuida entre dispositivos mediante MeshStack, disponible como componente separado de esta descarga.
- Soporte de tool calling, function calling, modo de razonamiento multi-paso o capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.

## Casos de uso

- Revisión de expedientes con contenido visual: el modelo acepta hasta 5 imágenes por consulta y formatos como PDF, TIFF y DICOM, lo que permite procesar documentación escaneada y material clínico o técnico sin salir del dispositivo.
- Interpretación de gráficos y dashboards: útil para extraer tendencias y descripciones de figuras en informes financieros o paneles operativos, con la ventaja de que los datos no se transmiten a terceros.
- Análisis de figuras científicas: lectura de gráficas y diagramas en artículos o informes técnicos como apoyo a la revisión por parte de un especialista.
- Cribado preliminar en entornos profesionales regulados: la model card lo plantea como soporte de screening previo, siempre con verificación por un profesional licenciado y sin valor de diagnóstico, opinión legal o asesoramiento financiero.
- Despliegue en entornos con requisitos de soberanía del dato: al ejecutarse en local vía Ollama, encaja en organizaciones que no pueden enviar documentos a APIs en la nube.
- Prototipado y evaluación de pipelines multimodales: al estar disponible como build de Ollama con cuantización Q4_K_M de 9,1 GB, permite montar pruebas de concepto en un portátil o estación de trabajo sin infraestructura dedicada.
- Documentación técnica interna: descripción y resumen de diagramas de arquitectura o esquemas de sistemas a partir de capturas e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una corrección explícita en la que retira cifras aproximadas de MMMU, ChartQA, DocVQA y MathVista que figuraban en versiones anteriores, al no tratarse de mediciones ejecutadas por THOX. Tampoco se declaran cifras de throughput, latencia, concurrencia, disponibilidad ni ahorro de costes para esta versión.

## Requisitos de hardware

- VRAM estimada: el build publicado ocupa 9,1 GB en cuantización Q4_K_M, por lo que se necesita al menos ese espacio de memoria, más overhead de contexto; no se documentan requisitos oficiales.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no confirmada oficialmente; el tamaño de 9,1 GB sugiere que podría ejecutarse en tarjetas con 12 GB o más de VRAM, pero es una estimación no verificada por el autor.
- Opciones de despliegue: Ollama es la vía soportada (`ollama pull` y `ollama run`). No se documenta soporte para vLLM, llama.cpp directo, TGI u otros runtimes.
- Orquestación multi-dispositivo: MeshStack, disponible como componente separado de esta descarga.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-pro-14b | 14B | 256.000 tokens | Texto e imagen | Apache 2.0 | Build en Ollama; repo HF solo con model card |
| Ministral-3-14B-Instruct-2512 (upstream) | 14B | 256.000 tokens (según esta card) | Texto e imagen | Según términos de Mistral AI | Distribución oficial del proveedor |
| Otros modelos de 14B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo upstream: thox-pro-14b no introduce cambios en los pesos, de modo que su rendimiento en tareas de inferencia debería ser equivalente al de Ministral-3-14B-Instruct-2512 en igual cuantización y runtime. La diferencia se limita al empaquetado, la configuración y la documentación. No se dispone de datos para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado por THOX: los pesos son los del upstream y cualquier mérito o limitación de rendimiento corresponde a Ministral-3-14B-Instruct-2512.
- El repositorio de Hugging Face no contiene pesos (0,0 GB); solo la model card y una imagen. El modelo ejecutable está únicamente en Ollama.
- Sin benchmarks verificados: la model card retira las cifras publicadas anteriormente y declara que la evaluación independiente de THOX está pendiente.
- Sin certificaciones de cumplimiento: THOX niega explícitamente cualquier certificación HIPAA o SOC 2 para este modelo, pese a que versiones previas de la card las presentaban como propiedades del producto.
- Idioma: solo inglés declarado, lo que limita su uso en entornos en castellano sin evaluación adicional.
- Riesgo de alucinación: no cuantificado por el autor; al tratarse de un modelo de 14B orientado a documentos, los errores de lectura de gráficos o cifras requieren verificación humana.
- Uso profesional restringido: los resultados no constituyen diagnóstico, opinión legal ni asesoramiento financiero y requieren verificación por un profesional licenciado.
- Licencia: Apache 2.0 para el empaquetado, pero los pesos se rigen por los términos del proveedor upstream recogidos en la card; conviene revisarlos antes de un uso comercial.
- Trazabilidad: el proyecto incluye afirmaciones sobre patentes en preparación y una familia de hardware propia; no hay evidencia independiente publicada sobre el rendimiento del ecosistema MeshStack.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-pro-14b
- Build ejecutable en Ollama: https://ollama.com/Thox-ai/thox-pro-14b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Sitio del ecosistema THOX: https://thox.ai
