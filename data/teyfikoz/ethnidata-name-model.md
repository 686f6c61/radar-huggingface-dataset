# teyfikoz/ethnidata-name-model

## Resumen

EthniData Name Origin Model v1.0.0 es un clasificador de origen etnico-geografico de nombres propios desarrollado por el usuario teyfikoz bajo el paraguas del proyecto EthniData. El modelo toma un nombre como cadena de texto y devuelve una prediccion entre 20 paises de origen posibles (TUR, FRA, DEU, GBR, USA, IND, CHN, SAU, ESP, RUS, ITA, JPN, BRA, MEX, EGY, IRN, NGA, KOR, ARG, POL), junto con una puntuacion de confianza y un top-5 de alternativas.

Tecnicamente es un modelo neuronal muy compacto basado en una CNN a nivel de caracter: una capa de embedding de dimension 32 sobre un vocabulario de 40 caracteres, tres capas convolucionales 1D, un pooling global maximo y una capa densa de salida con 20 clases. No es un modelo generativo ni un LLM: es un clasificador discriminativo ligero, exportado en formato ONNX y empaquetado con la libreria propia `ethnidata`.

Su relevancia practica esta en el nicho: enriquecimiento de datos de clientes, deduplicacion de registros, segmentacion demografica o preprocesado para sistemas de atencion al cliente. Al ser un modelo de 0.0 GB en el repositorio y con licencia MIT, es trivial de desplegar en entornos con recursos minimos, aunque su validacion publica es practicamente inexistente (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN a nivel de caracter (Embedding → Conv1D x3 → GlobalMaxPool → Dense) |
| Parametros totales | no disponible (modelo muy compacto, orden de decenas de miles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de nombre corto, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (exportado a ONNX; cuantizacion ONNX posible pero no documentada) |
| Idiomas soportados | multilingue (declarado); cubre nombres de 20 origenes nacionales |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Dimension del embedding | 32 |
| Vocabulario de caracteres | 40 |
| Numero de clases | 20 paises |
| Libreria de inferencia | `ethnidata` (loader propio sobre ONNX) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de caracteres de tipo text-classification clasica: cada nombre se tokeniza a nivel de caracter, se proyecta a un embedding de 32 dimensiones, pasa por tres capas convolucionales 1D (con pooling global maximo al final) y termina en una capa densa con 20 unidades, una por pais. Este diseno captura patrones ortograficos locales (sufijos, prefijos, combinaciones de letras) que correlacionan con origenes linguisticos, sin necesidad de tokenizacion subword ni de atencion.

No se dispone de informacion sobre el dataset de entrenamiento (numero de nombres, composicion por pais, fuentes), sobre si se aplico regularizacion, data augmentation o calibracion de confianza, ni sobre el proceso de validacion. Tampoco se documenta el numero de parametros exactos ni el regimen de entrenamiento. La model card se limita a describir la topologia y la lista de paises. No hay indicios de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de este tipo.

## Capacidades

- Clasificacion de nombres propios en 20 categorias de pais de origen.
- Salida con pais predicho, confianza numerica y top-5 de alternativas.
- Procesamiento a nivel de caracter, lo que le permite manejar nombres fuera de vocabulario sin tokenizacion subword.
- Inferencia via ONNX, compatible con runtimes ONNX estandar (onnxruntime, etc.).
- Multilingue en el sentido de que acepta nombres de origenes diversos, no de que genere texto en varios idiomas.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades conversacionales.

## Casos de uso

- Enriquecimiento de CRM: dado un listado de nombres de clientes, inferir el pais de origen probable para segmentacion cultural o adaptacion de comunicaciones, aprovechando la salida top-5 para casos ambiguos.
- Deduplicacion de registros: usar la prediccion de origen como senal auxiliar para decidir si dos variantes ortograficas de un nombre (por ejemplo, transliteraciones) corresponden a la misma persona.
- Preprocesado para moderacion o personalizacion: clasificar nombres antes de aplicar reglas de negocio dependientes de region, con un modelo de coste computacional minimo.
- Analisis demografico agregado: estimar la distribucion de origenes en un conjunto de datos anonimizado a partir de nombres, con las cautelas eticas correspondientes.
- Filtrado en pipelines de datos: descartar o etiquetar registros con nombres atipicos antes de procesos de matching mas costosos.
- Prototipado rapido en entornos edge: al ser ONNX y de tamano minimo, puede ejecutarse en dispositivos con recursos muy limitados o dentro de funciones serverless.
- Investigacion linguistica: explorar la correlacion entre ortografia de nombres y origen geografico como paso previo a estudios mas formales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, F1 ni matrices de confusion por pais, ni comparaciones con clasificadores alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable; el modelo cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU con onnxruntime. Cualquier GPU (incluso integrada) es suficiente.
- Cabe en GPU consumer: si, en todas; tambien en Raspberry Pi y dispositivos edge.
- Opciones de despliegue: onnxruntime (Python, C++, JS), libreria `ethnidata` del autor, o conversion a otros runtimes ONNX. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un LLM.
- Latencia y throughput estimados: no disponibles en la documentacion; por el tamano del modelo, se espera latencia de milisegundos por nombre en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EthniData Name Origin Model v1.0.0 | CNN de caracteres | 20 paises | ONNX | MIT | Hugging Face |
| name-nationality clasificadores genericos (p. ej. basados en fastText) | Bolsa de n-gramas | variable | binario | variable | variable |
| LLMs con prompting zero-shot | Generativo | abierto | safetensors/GGUF | variable | amplia |

No se dispone de datos publicos de rendimiento para establecer una comparacion cuantitativa con alternativas. Cualquier LLM moderno con prompting zero-shot puede realizar esta tarea, pero con mayor coste computacional y sin garantias de calibracion; el valor de este modelo esta en su ligereza y en su salida estructurada (top-5 con confianza).

## Limitaciones y advertencias

- Ausencia total de validacion publica: 0 descargas y 0 likes, sin metricas ni dataset documentado; no se recomienda su uso en produccion sin una evaluacion propia.
- Riesgo elevado de sesgo: la clasificacion de origen a partir de nombres es intrinsecamente ambigua (nombres compartidos entre paises, migraciones, transliteraciones) y puede producir asignaciones incorrectas con alta confianza.
- Riesgo de uso discriminatorio: la inferencia de origen etnico a partir de nombres puede vulnerar normativas de proteccion de datos (RGPD) si se usa para decisiones sobre personas; requiere base legal y evaluacion de impacto.
- Cobertura limitada a 20 paises: nombres de origenes no listados se forzaran a una de las 20 clases, generando falsos positivos.
- Sin informacion sobre el vocabulario de 40 caracteres: es probable que no cubra alfabetos no latinos o caracteres especiales, degradando la prediccion en nombres de ciertos origenes.
- Confianza no calibrada segun la documentacion disponible; el valor 0.84 del ejemplo no debe interpretarse como probabilidad calibrada.
- Licencia MIT permite uso comercial, pero la responsabilidad legal del uso discriminatorio recae en el integrador.
- Modelo obsoleto por diseno para tareas generativas: no debe confundirse con un LLM; no responde a prompts ni mantiene conversaciones.

## Enlaces

- Hugging Face: https://huggingface.co/teyfikoz/ethnidata-name-model
- Repositorio del autor en Hugging Face: https://huggingface.co/teyfikoz
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
