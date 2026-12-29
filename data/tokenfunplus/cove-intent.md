# TokenFunPlus/cove-intent

## Resumen
Cove Intent es un clasificador de intenciones pequeño desarrollado por TokenFunPlus que puntúa peticiones de usuario para habilidades, aplicaciones instaladas y memorias guardadas, funcionando completamente offline. No genera respuestas ni ejecuta acciones: un host externo aporta su propio catálogo y solicita al usuario que revise las acciones sugeridas antes de ejecutarlas.

Técnicamente no es un modelo neuronal profundo sino un clasificador logístico de tres cabezas independientes (skill, app, memory) implementado sobre un formato JSON propio de pesos con una sesión de 4.060 filas y 12.180 pesos que ocupa 291.740 bytes serializados. Está pensado para inferencia en dispositivo (on-device) con una implementación en Go (Go 1.26 o superior) y cubre nueve idiomas según la model card: inglés, chino, japonés, coreano, español, francés, italiano, árabe y ruso.

Su relevancia es la de un componente de enrutamiento ligero: con un footprint de menos de 300 KB, sirve como primera capa de decisión en asistentes locales o aplicaciones cuyos catálogos de acciones cambian con frecuencia, sin requerir un LLM ni conexión a red.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador logístico multi-cabeza (bias + tres clasificadores logísticos independientes en orden skill, app, memory) sobre características de palabras completas y bigramas Han solapados |
| Parametros totales | 12.180 pesos (4.060 filas) en la revision 2; 291.740 bytes serializados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el clasificador opera sobre bolsas de características de la petición, no sobre una ventana de tokens con límite documentado) |
| Tipos de cuantizacion | No disponible (los pesos están en formato JSON propio; no se documentan cuantizaciones alternativas) |
| Idiomas soportados | en, zh, ja, ko, es, fr, it, ar, ru (la cabecera de idiomas del Hub solo enumera en y zh) |
| Licencia | MIT |
| Formato de pesos | JSON propio de solo datos: `v2/model.json` junto con `v2/manifest.json` (con verificación de digest) |

## Arquitectura y entrenamiento
Cove Intent no emplea un transformer: es un modelo lineal logístico de múltiples salidas. La entrada se convierte en características binarias normalizadas mediante palabras completas y bigramas Han solapados, y cada fila de pesos contiene las ponderaciones para las tres tareas (skill, app, memory), con la clave vacía reservada como sesgo. La revision 2 introduce el identificador `cove-intent-v2` y su paquete Go correspondiente, que aporta las frases de capacidad localizadas, los temas de memoria y las comprobaciones de rechazo; los archivos de la raíz permanecen en la revision 1 para clientes con el router original.

El entrenamiento usa 10.824 ejemplos sintéticos generados a partir de semillas y plantillas redactadas manualmente, con 24 pasadas sobre las características binarias normalizadas. No se incluyeron conversaciones de usuarios ni correcciones personales. Cada nueva aplicación debe aportar sus propias señales de capacidad. La evaluación publicada por el autor cubre 266 escenarios de regresión en inglés y chino (122 de ellos conversación ordinaria) y una suite separada de nueve idiomas con 99 peticiones y 27 discusiones, rechazos y traducciones citadas en ambos modos; el propio autor advierte de que esto prueba un catálogo fijo más reglas de enrutamiento y no mide la precisión cruda del modelo ni predice su comportamiento en producción.

## Capacidades
- Clasificación de intenciones con múltiples etiquetas por petición.
- Puntuación simultánea de tres dimensiones: habilidades, aplicaciones instaladas y memorias guardadas relevantes.
- Enrutamiento hacia un catálogo externo de capacidades definido por la aplicación anfitriona.
- Comprobaciones de rechazo (saludos, discusiones, traducciones citadas) integradas en el paquete de la revision 2.
- Funcionamiento completamente offline y en dispositivo, sin necesidad de GPU ni de servicio remoto.
- Soporte multilingüe declarado en nueve idiomas (en, zh, ja, ko, es, fr, it, ar, ru), con despliegue específico en Go 1.26 o superior.
- No realiza generación de texto, ni tool calling, ni ejecución de acciones, ni razonamiento multi-paso; únicamente produce puntuaciones para que el host decida.

## Casos de uso
- Enrutamiento de intents en asistentes móviles locales: el modelo puntúa la petición del usuario contra el catálogo de habilidades y apps del dispositivo y devuelve las candidatas para que el host solicite confirmación. Es adecuado porque ocupa menos de 300 KB y no requiere conectividad.
- Selección de memorias relevantes: en un asistente con memoria persistente, la cabeza de memoria puntúa qué recuerdos guardados son pertinentes a la petición, de modo que el host recupere solo los necesarios antes de invocar un LLM de mayor tamaño.
- Prefiltrado previo a un LLM: en pipelines donde solo una fracción de peticiones requiere un modelo generativo, Cove Intent actúa como primera capa que descarta conversación trivial y conversaciones de cotilleo antes de gastar cómputo en un modelo grande.
- Aplicaciones con catálogos dinámicos: al entrenarse a partir de señales de capacidad, cada nueva app añade sus propias frases y reentrena el clasificador mediante el código de entrenamiento en Go del repositorio, sin reentrenar una red neuronal.
- Clasificación en dispositivos con restricciones severas de memoria: al serializarse en ~292 KB y evaluarse con un paquete Go sin dependencias de runtime de ML, es viable en routers, móviles de gama baja o entornos embebidos.
- Control de requisitos de privacidad: al no incluir conversaciones reales en el entrenamiento y ejecutarse offline, encaja en productos donde las peticiones no pueden salir del dispositivo; el host debe verificar el digest del manifiesto antes de cargar los pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de evaluación aportados por el autor son de regresión funcional: 266 escenarios en inglés y chino (incluidos 122 de conversación ordinaria) y una suite de nueve idiomas con 99 peticiones y 27 casos de discusión, rechazo y traducción citada en ambos modos. El propio autor indica que estas cifras no constituyen una medida de precisión del modelo ni una predicción de rendimiento en el mundo real.

## Requisitos de hardware
- VRAM estimada: no aplica GPU; el modelo son 292 KB de JSON cargados en memoria principal, con un requisito de RAM despreciable.
- GPU recomendadas: no aplica; la inferencia es CPU pura mediante el paquete Go.
- Cabe en cualquier dispositivo consumer o embebido, incluidos routers y móviles de gama baja.
- Opciones de despliegue: el repositorio Go `tokenfunplus/cove-intent` (Go 1.26 o superior) mediante `go run ./cmd/cove-intent -model /path/to/model.json '...'`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste por inferencia es el de una suma ponderada sobre características de bigramas y palabras.

## Comparativa con modelos similares
| Modelo | Enfoque | Parametros | Contexto | Multilenguaje | Licencia | Notas |
|---|---|---|---|---|---|---|
| Cove Intent (TokenFunPlus) | Logístico multi-cabeza, JSON propio | 12.180 pesos (~292 KB) | No disponible | 9 idiomas declarados | MIT | Enrutamiento offline en Go, sin generación |
| Alternativas de clasificación de intenciones basadas en transformers | Encoder tipo BERT/RoBERTa pequeño | Decenas o cientos de millones | 512 tokens típicos | Habitualmente multilingüe | Variable | Requieren runtime de ML y más memoria; no disponibles en la información proporcionada |
| Clasificadores tipo fastText | Bolsa de n-gramas + softmax lineal | Cientos de miles a millones | No aplica | Multilingüe por entrenamiento | MIT/BSD | Comparables en concepto; no disponible en la información proporcionada |
| Modelos de enrutamiento basados en LLM | Instrucción + generación estructurada | Desde miles de millones | Variable | Amplio | Variable | Mayor coste y latencia; no disponible en la información proporcionada |

No se dispone de datos cuantitativos de modelos alternativos en la información proporcionada para una comparación de rendimiento.

## Limitaciones y advertencias
- Solo clasifica: no genera respuestas, no invoca herramientas y no ejecuta acciones. Cualquier acción sugerida debe revisarla el usuario; el autor advierte explícitamente de que nunca debe interpretarse una puntuación como permiso para compartir o ejecutar.
- Los datos de evaluación proceden de un catálogo fijo y de reglas de enrutamiento, no de la precisión cruda del modelo; no predicen rendimiento en producción.
- Las peticiones ambiguas y el vocabulario no visto pueden pasar sin detectarse.
- No se incluyeron conversaciones reales ni correcciones personales en el entrenamiento, por lo que los sesgos reales de uso no están cubiertos; cualquier nueva aplicación debe aportar sus propias señales de capacidad.
- El formato de pesos es JSON propio y requiere la implementación Go del autor; no hay pesos en safetensors, GGUF ni formatos estándar.
- La cabecera de idiomas del Hub solo declara en y zh mientras la model card declara nueve idiomas; conviene verificar cobertura empírica por idioma antes de desplegar.
- El repositorio raíz sigue en la revision 1 mientras la revision 2 usa `cove-intent-v2`; hay que emparejar la versión del paquete Go con la de los archivos `model.json` y `manifest.json`.
- Licencia MIT: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia, sin garantías.

## Enlaces
- Hugging Face: https://huggingface.co/TokenFunPlus/cove-intent
- Implementación y entrenamiento en Go: https://github.com/tokenfunplus/cove-intent
- No se han encontrado paper, blog ni demo adicionales en la información proporcionada.
