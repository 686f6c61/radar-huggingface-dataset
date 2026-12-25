# patronus-studio/orca-sonar-commander

## Resumen

Orca Sonar Commander es un clasificador de texto y documentos para aleman e ingles desarrollado por patronus-studio. Su funcion es etiquetar un texto antes de que lo procese un componente mas costoso de la cadena: devuelve el tema (12 clases), el tipo de documento (11 clases), si el texto contiene un documento pegado, la superficie del contenido (codigo, salida de terminal, HTML u otro) y el formato o layout, ademas de una serie de marcadores fijos como diff, JSON, XML o CSV.

No es un transformer ni un modelo generativo: combina n-gramas de palabra y caracter con 47 caracteristicas estructurales y patrones fijos, alimentando cabezas lineales y pequenos ensembles de arboles (se citan regresion logistica y LightGBM). El artefacto completo ocupa 17 MB en un unico archivo safetensors y funciona en un nucleo de CPU, con una mediana de 9 ms por texto, sin GPU, sin embeddings y sin dependencias de transformers.

Su relevancia practica esta en el enrutado de LLM, los guardrails de agentes y la prevencion de perdida de datos (DLP): permite decidir que detector, umbral, modelo o politica aplicar a cada entrada (un contrato, una factura, un CV, un stack trace o un mensaje de chat) a coste casi nulo. El modelo se publico el 23 de diciembre de 2026 bajo licencia Apache 2.0, con 20 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal y de arboles sobre caracteristicas: n-gramas de palabra y caracter, 47 caracteristicas estructurales y patrones fijos; cabezas lineales (regresion logistica) seguidas de pequenos ensembles de arboles (LightGBM) |
| Parametros totales | No disponible (el autor indica que el artefacto pesa 17 MB en un unico archivo safetensors; no publica el recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (es un clasificador, no un modelo autoregresivo; no se especifica ventana de tokens) |
| Tipos de cuantizacion | No disponible (el modelo es de baja precision nativa en CPU; no se documentan variantes cuantizadas) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico archivo; el codigo de inferencia se distribuye como `block.py` descargable del repositorio) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de clasificacion clasico en dos etapas. La entrada se representa mediante n-gramas de palabra y de caracter, a los que se suman 47 caracteristicas estructurales del texto y un conjunto de patrones fijos que generan los marcadores. Sobre esas caracteristicas actuan cabezas lineales (regresion logistica) y, a continuacion, pequenos ensembles de arboles del tipo LightGBM, que producen etiquetas y probabilidades por tarea. El modelo es multi-etiqueta en algunas salidas (por ejemplo, `topics`) y multi-clase en otras (`form`, `surface`, `format`). No emplea atencion, embeddings densos ni GPU: el autor indica explicitamente que no necesita transformer.

El entrenamiento se realizo sobre un conjunto de 16 datasets publicos, entre ellos WildChat-1M y WildChat, OASST1 y OASST2, MultiEURLEX, LexGLUE, CUAD, German Commons, un dataset sintetico multilingue de PII financiera de Gretel AI, TEDEUTenders de PleIAs, Wikipedia, Wikinews multilingue, TLDR-17, CodeSearchNet, posts de Stack Overflow de mikex86 y WikitableQuestions de Stanford. No se documentan el numero de tokens, el reparto exacto de datos, ni si se aplicaron tecnicas de RLHF o DPO (no tendria sentido en un clasificador). El autor publica dos evaluaciones en conjuntos de test propios: uno de textos alemanes e ingleses retenidos (3.190 textos, segun el model-index) y otro de repositorios, dominios, comandos y servicios no vistos (2.661 casos).

## Capacidades

- Clasificacion de tema en 12 clases: medicina, recursos humanos, legal, finanzas, codigo fuente, operaciones tecnicas y seis categorias adicionales.
- Clasificacion de tipo de documento en 11 clases: peticion, mensaje, contrato, factura, CV, formulario, informe, codigo, datos y publicacion (el autor cita 11 clases y enumera diez nombres).
- Deteccion de documento pegado (`contains_document`) para saber si una peticion o mensaje transporta un documento adjunto.
- Clasificacion de superficie en 4 clases: codigo, salida de terminal, HTML u "otro".
- Clasificacion de layout en 5 clases: salida de herramienta, correo electronico, codigo, prosa continua y texto de chat o web.
- Extraccion de marcadores mediante reglas fijas (no aprendidas): diff, skill file, descripcion de herramienta, JSON, XML y CSV.
- Salida con etiquetas y probabilidades por tarea, apta para aplicar umbrales ajustables por politica.
- Capacidad multilingue limitada a aleman e ingles.
- No es un modelo generativo: no redacta texto ni responde preguntas, solo etiqueta.
- No evalua seguridad ni aplica politicas: proporciona etiquetas y es el usuario quien decide su significado.

## Casos de uso

- Enrutado de LLM en produccion: antes de invocar un modelo caro, el cliente llama a Orca para obtener tema y tipo de documento y despues dirige la peticion al modelo o al adaptador adecuado (por ejemplo, un modelo legal para contratos y uno de codigo para stack traces), reduciendo coste y latencia.
- Guardrails de agentes: en cada paso de un agente, el clasificador determina si la salida de una herramienta es codigo, terminal, HTML o texto plano, y activa las comprobaciones correspondientes (analisis estatico para codigo, saneado para HTML, bloqueo de secretos para terminal).
- Prevencion de perdida de datos (DLP): la salida `contains_document` y el tipo de documento permiten marcar automaticamente peticiones que incluyen contratos, facturas o CV antes de que salgan hacia un servicio externo.
- RAG segmentado: al ingerir documentos, la clasificacion de tipo de documento y de layout decide el troceado y el parser (tablas, JSON, prosa, correo electronico) sin invocar un modelo de lenguaje en cada fichero.
- Moderation y triaje de soporte: clasificar mensajes de chat por tema (recursos humanos, legal, finanzas, operaciones) a 9 ms por texto en una CPU permite etiquetar colas de tickets completas y enrutarlas al equipo correcto.
- Clasificacion en el borde (edge): al no requerir GPU ni red, puede ejecutarse dentro de un navegador o en un dispositivo embebido para filtrar peticiones antes de enviarlas a un LLM remoto, cumpliendo requisitos de soberania de datos.
- Monitorizacion de pipelines: clasificar salidas de herramientas y respuestas intermedias para detectar desviaciones (por ejemplo, HTML inesperado en un flujo de facturacion) y disparar alertas.
- Enriquecimiento de conjuntos de datos: etiquetar corpus en aleman e ingles con topicos y formatos a bajo coste para construir filtros o conjuntos de entrenamiento downstream.

## Benchmarks y rendimiento

Resultados declarados por el autor en su model-index (no verificados de forma independiente, `verified: false`):

| Tarea | Conjunto de test | Metrica | Valor |
|---|---|---|---|
| Clasificacion de tema y documento | Textos alemanes e ingleses retenidos (3.190), `patronus-orca-sonar-test` | Precision del tema principal (12 clases) | 0,829 |
| Clasificacion de tema y documento | Textos alemanes e ingleses retenidos (3.190), `patronus-orca-sonar-test` | Precision del tipo de documento (11 clases) | 0,936 |
| Clasificacion de tema y documento | Textos alemanes e ingleses retenidos (3.190), `patronus-orca-sonar-test` | F1 de `contains_document` | 0,821 |
| Codigo, terminal, HTML o texto | Repositorios, dominios, comandos y servicios no vistos (2.661), `patronus-orca-sonar-surface` | Precision de superficie (4 clases) | 0,944 |

Rendimiento de inferencia segun el autor: 17 MB en un unico archivo safetensors y una mediana de 9 ms por texto en un nucleo de CPU. No se publican datos de throughput por lote ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM: 0 GB. El modelo corre en CPU; no requiere GPU.
- Memoria del sistema: el artefacto pesa 17 MB, por lo que el pico de memoria es de decenas de MB, no disponible el dato exacto.
- GPU recomendadas: ninguna. No es necesario A100, H100 ni RTX; el autor indica explicitamente que no usa GPU.
- Cabe en GPU de consumo: irrelevante, funciona en cualquier CPU de un nucleo.
- Opciones de despliegue: inferencia directa en Python cargando `block.py` del repositorio y el archivo safetensors con `numpy` (>=2.0), `safetensors` (>=0.4) y `huggingface_hub` (>=1.3). No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo autoregresivo.
- Latencia y throughput: mediana de 9 ms por texto en un nucleo de CPU (dato del autor). No se publican cifras de throughput agregado.

## Comparativa con modelos similares

No se han publicado comparaciones con clasificadores alternativos en la informacion disponible. Como referencia estructural, frente a un clasificador basado en transformer (por ejemplo, un modelo BERT multilingue ajustado para clasificacion) este modelo evita GPU, embeddings y tokenizacion de transformer a cambio de un ambito de idiomas limitado a aleman e ingles y de tareas cerradas y discretas; frente a soluciones de enrutado por reglas o expresiones regulares, incorpora modelos lineales y de arboles entrenados sobre 16 conjuntos de datos. No hay datos numericos que permitan una comparativa cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Ambito linguistico restringido a aleman e ingles; otros idiomas no estan soportados aunque el autor mencione capacidades multilingues en las etiquetas.
- No juzga la seguridad del texto ni aplica politicas: devuelve etiquetas y probabilidades, y el usuario asume la definicion de politicas y umbrales.
- Es un clasificador con tareas y clases cerradas; no puede responder preguntas, resumir ni generar texto.
- Los resultados de benchmarks son autodeclarados y no verificados (`verified: false`) sobre conjuntos de test propios; no hay evaluacion externa independiente.
- Riesgo de error en las fronteras entre clases contiguas, especialmente en el tema principal (0,829 de precision), y en la deteccion de documentos pegados (F1 de 0,821).
- El codigo de inferencia se distribuye como archivo Python descargado del repositorio; en produccion conviene fijar una revision explicita, como recomienda el propio autor.
- No se documenta la composicion demografica de los datos de entrenamiento ni sesgos conocidos; los datasets publicos empleados (Wikipedia, WildChat, OASST) pueden sesgar las distribuciones hacia determinados dominios y registros.
- El modelo ocupa 17 MB y el repositorio se declara con tamano 0,0 GB; conviene verificar que los artefactos estan presentes antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/patronus-studio/orca-sonar-commander
- Script de inferencia (`block.py`): https://huggingface.co/patronus-studio/orca-sonar-commander/blob/main/block.py
- Ejemplo de inicio rapido: https://huggingface.co/patronus-studio/orca-sonar-commander/blob/main/examples/quickstart.py
- Banner del modelo: https://huggingface.co/patronus-studio/orca-sonar-commander/resolve/main/assets/orca-sonar-commander-banner.png
