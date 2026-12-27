# stealth-model/crouton-alpha

## Resumen

Crouton Alpha es el nombre en clave de una version temprana de Muse Ember, el modelo mas pequeno de la familia Muse desarrollada por Meta. Aparecio el 3 de noviembre de 2026 de forma anonima y gratuita en OpenRouter y OpenCode, sin identificacion del desarrollador, y el 10 de noviembre de 2026 Meta confirmo que se trataba de una version previa de Muse Ember, publicado oficialmente el dia anterior. La ficha de Hugging Face que nos ocupa es una reproduccion mantenida por Stealth Models con fines de documentacion e investigacion, no un repositorio de pesos.

El modelo destaca por combinar razonamiento multimodal (texto, imagenes, audio, video y ficheros) con una ventana de contexto de 1.048.576 tokens, soporte de llamadas a herramientas y seis niveles de razonamiento. Segun las pruebas de Stealth Models, alcanzo unos 175 tokens por segundo y una puntuacion global de 45,5 en su benchmark StealthMark 1.10.3. Su relevancia actual radica en que fue el primer exponente publico de la familia Muse de Meta y en que su identificacion fue un ejercicio de atribucion de modelos anonimos en produccion.

Es importante senalar que Muse Ember es un modelo cerrado: Meta conserva los pesos y comercializa el acceso mediante API de pago, por lo que la ficha no ofrece ficheros GGUF ni safetensors descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformador multimodal, segun las capacidades declaradas; detalles no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | No disponibles (modelo cerrado, sin pesos publicados) |
| Idiomas soportados | No disponibles |
| Licencia | CC BY 4.0 (ficha y contenido de Stealth Models; los pesos del modelo original no se distribuyen) |
| Formato de pesos | No disponible (modelo cerrado; acceso unicamente via API) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna, el numero de parametros, la composicion del dataset de entrenamiento ni las tecnicas de alineacion (RLHF, DPO) empleadas. La informacion disponible indica que el modelo procesa entradas de texto, imagenes, audio, video y ficheros, que soporta llamadas a herramientas y que estructura su razonamiento en seis niveles configurables, un rasgo que comparte con el resto de la familia Muse de Meta.

El modelo se ofrecio inicialmente en acceso gratuito a traves de OpenRouter y OpenCode y posteriormente se comercializo como Muse Ember mediante API de pago. Segun Stealth Models, Muse Ember 1.1 tiene un precio de 0,07 dolares por millon de tokens de entrada y 0,35 dolares por millon de tokens de salida. No hay datos publicados sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto con razonamiento en seis niveles configurables.
- Procesamiento multimodal de entrada: texto, imagenes, audio, video y ficheros.
- Ventana de contexto de 1.048.576 tokens, adecuada para documentos o conversaciones muy extensas.
- Soporte de llamadas a herramientas (tool calls).
- Resolucion de tareas multi-paso, evidenciada por su resultado en el puzle Latch de StealthMark, donde supero 4 de los 5 niveles.
- Capacidad destacada en composicion de escenas visuales completas (puntuacion de 60,7 en la tarea Beach de StealthMark).
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar libros tecnicos, expedientes o bases de codigo completas en una sola peticion sin fragmentacion.
- Asistentes multimodales: al aceptar texto, imagenes, audio y video como entrada, el modelo puede atender consultas sobre capturas de pantalla, grabaciones o ficheros adjuntos en un mismo flujo conversacional.
- Agentes con herramientas: el soporte de tool calls lo hace apto para orquestar funciones externas en pipelines de automatizacion, con razonamiento multi-paso entre invocaciones.
- Analisis de video para revision de contenido: la combinacion de entrada de video y razonamiento de seis niveles permite clasificar o resumir material audiovisual en procesos de moderacion o catalogacion.
- Composicion y evaluacion de escenas visuales: su puntuacion de 60,7 en Beach de StealthMark lo situa como candidato para tareas de descripcion y generacion de escenas complejas.
- Prototipado de aplicaciones mediante API: al ser un modelo cerrado con precios conocidos (0,07 dolares de entrada y 0,35 dolares de salida por millon de tokens en Muse Ember 1.1), puede integrarse en productos con coste predecible.
- Investigacion sobre atribucion de modelos: el historial de Crouton Alpha documentado por Stealth Models sirve como caso de estudio para identificar modelos anonimos desplegados en plataformas de terceros.

## Benchmarks y rendimiento

Resultados de StealthMark 1.10.3 obtenidos por Stealth Models sobre la version temprana (Crouton Alpha), no sobre el Muse Ember publicado:

| Tarea | Puntuacion |
|---|---|
| Global | 45,5 |
| General Intelligence | 41,5 |
| Visual Intelligence | 53,5 |
| Beach | 60,7 |
| Selfie | 60,0 |
| Latch | 59,5 |
| Raccoon | 57,9 |
| Ground Truth | 50,5 |
| Mona Lisa | 44,9 |
| Newton's Mirror | 35,2 |
| Last Hour | 34,0 |
| Foresight | 32,3 |
| Stitchlight | No probada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La velocidad medida en las pruebas de Stealth Models fue de aproximadamente 175 tokens por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo es cerrado y solo se ofrece como API, por lo que no existen pesos que cargar en local.
- GPU recomendadas: no aplicable; el calculo se ejecuta en la infraestructura de Meta.
- Cabida en GPU de consumo: no aplicable.
- Opciones de despliegue: unicamente acceso via API de Muse Ember. No hay soporte en vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: aproximadamente 175 tokens por segundo segun las mediciones de Stealth Models durante el periodo de acceso gratuito (3 a 9 de noviembre de 2026).

## Comparativa con modelos similares

| Modelo | Desarrollador | Contexto | Modalidades de entrada | Acceso | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| Crouton Alpha (Muse Ember temprano) | Meta | 1.048.576 tokens | Texto, imagen, audio, video, ficheros | API de pago (Muse Ember) | Cerrado; ficha CC BY 4.0 | StealthMark 45,5 |
| Muse Ember 1.1 (Tinsel Alpha) | Meta | No disponible en la informacion | No disponible | API de pago (0,07 / 0,35 USD por millon de tokens) | Cerrado | No disponible |
| Muse Wonder | Meta | No disponible en la informacion | No disponible | API de pago | Cerrado | No disponible; Stealth Models lo describe como un Muse mas grande |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cerrado: Meta no publica los pesos, por lo que no es posible auditar el modelo, ejecutarlo en local ni fine-tunearlo.
- Resultados experimentales: las puntuaciones de StealthMark corresponden a una version temprana de Muse Ember y no al modelo comercial publicado; pueden no reflejar el comportamiento actual.
- Tarea Stitchlight sin probar en StealthMark, de modo que la cobertura de evaluacion es parcial.
- Restriccion geografica historica: durante su fase anonima, las peticiones desde Europa fueron rechazadas en OpenRouter y OpenCode. Muse Ember 1.1 ya responde desde Europa, pero conviene verificarlo en cada despliegue.
- Idiomas soportados no documentados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no hay informacion publicada sobre tasas de alucinacion ni sobre sesgos conocidos del modelo.
- Fin del acceso gratuito: el acceso libre a Crouton Alpha termino el 9 de noviembre de 2026 y el modelo fue retirado de OpenRouter; cualquier uso actual pasa por la API de pago de Muse Ember.
- La licencia CC BY 4.0 de la ficha aplica al contenido de Stealth Models, no a los pesos ni al modelo de Meta.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/stealth-model/crouton-alpha
- Guia de Crouton Alpha en Stealth Models: https://stealthmodels.com/crouton-alpha
- Identidad y respuestas de Meta: https://stealthmodels.com/crouton-alpha?hf_crouton#identity
- Acceso y precios: https://stealthmodels.com/crouton-alpha?hf_crouton#access
- Resultados de benchmark: https://stealthmodels.com/benchmarks/models/crouton-alpha
- Comparativa con Muse Wonder: https://stealthmodels.com/compare/crouton-alpha-vs-muse-wonder
- Comparativa con Tinsel Alpha (Muse Ember 1.1): https://stealthmodels.com/compare/crouton-alpha-vs-tinsel-alpha
- StealthMark: https://stealthmark.ai/
- Jugar contra Crouton Alpha: https://stealthmark.ai/models/crouton-alpha
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
