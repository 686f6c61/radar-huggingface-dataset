# stealth-model/crouton-alpha

## Resumen

Crouton Alpha es el nombre en clave de un modelo que estuvo disponible de forma anonima en OpenRouter y OpenCode entre el 3 y el 9 de noviembre de 2026. Segun la investigacion publicada por Stealth Models, el 10 de noviembre de 2026 Meta confirmo que Crouton Alpha era una version temprana de Muse Ember, el modelo mas pequeno de su nueva familia de modelos Muse. Por tanto, no se trata de un modelo abierto: Meta lo sirve exclusivamente como API de pago y no publica pesos.

La relevancia de la ficha es principalmente documental. El repositorio de Hugging Face no contiene pesos (tamano de 0.0 GB) y funciona como archivo del caso de identificacion publicado por Stealth Models, con los resultados de su benchmark propietario StealthMark 1.8.10. Las capacidades descritas (contexto de 1.048.576 tokens, entrada multimodal de texto, imagenes, audio, video y ficheros, y tool calling) corresponden al modelo servido por API, no a artefactos descargables.

No se dispone de informacion publica sobre arquitectura, numero de parametros, composicion del dataset de entrenamiento ni proceso de alineacion. Cualquier evaluacion en produccion debe hacerse contra la API de Muse Ember, no contra este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible (modelo cerrado, sin pesos publicados) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 (aplica al contenido del repositorio, no a los pesos) |
| Formato de pesos | no disponible (sin pesos; acceso solo por API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna. La model card menciona seis niveles de razonamiento configurables, un rasgo que Stealth Models uso como pista para atribuir el modelo a la familia Muse de Meta, pero no se detalla si se implementa mediante modos de pensamiento, presupuestos de tokens o variantes de decodificacion. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como atencion lineal o decodificacion especulativa.

Lo unico verificable es el comportamiento observado por terceros: una ventana de contexto de 1.048.576 tokens, entrada multimodal (texto, imagenes, audio, video y ficheros) y soporte de tool calls. La velocidad medida por Stealth Models en sus pruebas fue de aproximadamente 175 tokens por segundo.

## Capacidades

- Generacion de texto y razonamiento con seis niveles de razonamiento seleccionables.
- Procesamiento de entrada multimodal: imagenes, audio, video y ficheros, ademas de texto.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos y conversaciones muy largas.
- Soporte de tool calling / function calling.
- Composicion de escenas visuales complejas, segun los resultados del benchmark StealthMark (60,7 en la prueba Beach).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos, expedientes completos o bases de codigo de gran tamano en una sola llamada, evitando pipelines de troceado y recuperacion.
- Revision de video y audio: al aceptar video y audio como entrada, es utilizable para transcripcion con analisis posterior, control de calidad de material audiovisual o generacion de resumenes de reuniones grabadas.
- Asistentes con tool calling: el soporte de function calling permite integrarlo en agentes que consultan APIs, bases de datos o sistemas internos en varios pasos.
- Generacion y revision de codigo asistida: puede combinarse con herramientas de ejecucion y pruebas dentro de pipelines de CI/CD, aunque la latencia y el coste de API deben validarse antes de adoptarlo.
- Atencion al cliente automatizada: la ventana larga permite mantener historial completo de conversaciones multi-turno y documentacion de producto en el mismo contexto.
- Analisis de imagenes y documentos escaneados: la entrada de imagenes y ficheros facilita tareas de extraccion de datos y descripcion de contenido visual, area en la que el benchmark StealthMark le otorga su mejor puntuacion relativa (Visual Intelligence 56,0).
- Prototipado de agentes multimodales: util para equipos que necesitan evaluar rapido un modelo con audio, video y tool use antes de comprometerse con un proveedor.

## Benchmarks y rendimiento

Resultados publicados por Stealth Models con su benchmark StealthMark 1.8.10 para la version temprana probada como Crouton Alpha (no para el Muse Ember liberado):

| Metrica | Puntuacion |
|---|---|
| StealthMark global | 48,0 |
| General Intelligence | 43,5 |
| Visual Intelligence | 56,0 |
| Beach | 60,7 |
| Selfie | 60,0 |
| Latch | 59,5 |
| Raccoon | 57,9 |
| Ground Truth | 50,5 |
| Mona Lisa | 44,9 |
| Newton's Mirror | 35,2 |
| Foresight | 32,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La velocidad medida fue de aproximadamente 175 tokens por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos publicados.
- GPU recomendadas: no aplica; el modelo solo se sirve como API de Meta.
- Ejecucion en GPU de consumo: no es posible, no hay artefactos descargables ni cuantizaciones.
- Opciones de despliegue: ninguna local (vLLM, llama.cpp, Ollama o TGI no son aplicables). El unico acceso es la API de Muse Ember.
- Latencia y throughput: aproximadamente 175 tokens por segundo segun las pruebas de Stealth Models; la latencia de red dependera del proveedor.
- Coste de API: 0,10 USD por millon de tokens de entrada y 0,50 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Desarrollador | Contexto | Acceso | Licencia | Notas |
|---|---|---|---|---|---|
| Crouton Alpha / Muse Ember | Meta | 1.048.576 tokens | API de pago | cerrado | Version temprana identificada el 10 de nov de 2026 |
| Muse Wonder | Meta | no disponible | API | cerrado | Modelo mayor de la misma familia, segun la comparativa de Stealth Models |
| Tinsel Alpha | Meta (atribuido) | no disponible | API | cerrado | Identificado como Muse Ember 1.1 |

No se dispone de datos de rendimiento comparables con modelos de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cerrado: no hay pesos, por lo que no es posible auditoria, ajuste fino ni despliegue local.
- El repositorio de Hugging Face no contiene artefactos del modelo; la licencia cc-by-4.0 cubre el contenido documental, no el uso del modelo.
- Los benchmarks disponibles provienen de un unico evaluador (Stealth Models) y de una version temprana, no del Muse Ember liberado; no son directamente extrapolables.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no especificados.
- El acceso gratuito ceso el 9 de noviembre de 2026; el uso en produccion implica coste por token y dependencia de un proveedor unico.
- Las puntuaciones mas bajas del benchmark (Foresight 32,3 y Newton's Mirror 35,2) sugieren debilidad en tareas de prediccion y razonamiento fisico, aunque la naturaleza exacta de estas pruebas no se detalla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stealth-model/crouton-alpha
- Pagina del caso en Stealth Models: https://stealthmodels.com/crouton-alpha
- Resultados de benchmark: https://stealthmodels.com/benchmarks/models/crouton-alpha
- Comparativa con Muse Wonder: https://stealthmodels.com/compare/crouton-alpha-vs-muse-wonder
- Comparativa con Tinsel Alpha: https://stealthmodels.com/compare/crouton-alpha-vs-tinsel-alpha
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
