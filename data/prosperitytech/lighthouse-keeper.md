# Prosperitytech/lighthouse-keeper

## Resumen

Lighthouse Keeper 0.3 es un clasificador de texto disenado para moderacion de contenido y proteccion infantil, desarrollado por Prosperity Tech. Forma parte de Lighthouse, una aplicacion de seguridad infantil para el mercado nigeriano, y su funcion es analizar mensajes cortos en el movil de un menor y puntuar el riesgo en 13 categorias distintas. Su rasgo diferencial es que se ejecuta integramente en el dispositivo, sin conexion a internet, de modo que el contenido sensible nunca abandona el telefono.

Tecnicamente es un encoder transformer compacto de 4 capas y 256 dimensiones ocultas, con 8,3 millones de parametros y un vocabulario SentencePiece propio de 20.000 piezas. Acepta entradas de hasta 256 word pieces y se distribuye en formato ONNX, con una version int8 de 8,5 MB y una fp32 de 33 MB. Esta escala permite inferencia en menos de 1 ms por mensaje en la CPU de un portatil, lo que lo hace viable en telefonos Android de gama baja.

El modelo esta entrenado especificamente para el contexto nigeriano: entiende ingles nigeriano, pidgin, yoruba, hausa e igbo, incluyendo mezcla de idiomas, jerga juvenil, ausencia de marcas tonales y errores tipograficos. La version 0.3 corrige falsos positivos detectados en versiones anteriores mediante reetiquetado con un modelo maestro y anade ejemplos cotidianos para reducir el ruido en la clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer, 4 capas, 256 dimensiones |
| Parametros totales | 8,3 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 word pieces (entradas mas largas se truncan) |
| Tipos de cuantizacion | int8 (8,5 MB, version distribuida) y fp32 (33 MB) |
| Idiomas soportados | en, pcm (pidgin), yo (yoruba), ha (hausa), ig (igbo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (keeper.onnx, keeper-fp32.onnx) + vocabulario SentencePiece (keeper.spm) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 4 capas con anchura 256 y un vocabulario SentencePiece propio de 20.000 piezas. La cabeza de clasificacion produce 13 filas de 4 valores (una por categoria de riesgo, cuatro niveles: none, low, review, high) que suman 1 por categoria. El orden de categorias y los nombres de nivel se definen en `config.json`.

El entrenamiento se basa en destilacion desde un modelo maestro grande, `gpt-oss-safeguard-20b`, que puntua cada mensaje de 0 a 3 contra hojas de reglas por categoria, derivadas de guias publicas de seguridad infantil e investigacion sobre discurso de odio en Nigeria. El conjunto de datos inicial combinaba unos 300.000 mensajes de datasets publicos con aproximadamente 100.000 generados por `gpt-oss-120b` en ingles nigeriano y pidgin. Para mejorar el rendimiento en yoruba, hausa e igbo se generaron 68.000 mensajes adicionales con AfriqueQwen 9B, cada uno con su traduccion al ingles, y el maestro puntuo la version inglesa. Las etiquetas humanas de AfriHate tienen prioridad sobre las del maestro. El conjunto de la version 0.1 rondaba los 460.000 mensajes; el de 0.2, unos 565.000.

La version 0.2 corrigio un fallo de etiquetado (se leia el primer digito de la respuesta del maestro, lo que marcaba como riesgosos mensajes con numeros como "3-0" o "3pm") y anadio unas 104.000 conversaciones cotidianas (alertas bancarias, codigos OTP, avisos escolares, banter de futbol) mas 8.000 mensajes cortos de autolesion, trastornos alimentarios y violencia. La version 0.3 ejecuto 0.2 sobre unas 545.000 textos ordinarios, detecto unos 31.000 falsos positivos, los reetiqueto con el maestro y anadio alrededor de 34.000 ejemplos nuevos centrados en los temas con mas errores (deporte, salud, biologia escolar, cocina, paginas de login, SMS y avisos bancarios).

## Capacidades

- Clasificacion multietiqueta de riesgo en 13 categorias: bullying, trastornos alimentarios, apuestas, contenido grafico, grooming, discurso de odio, amenazas a la privacidad, estafas, autolesion, sextorsion, contenido sexual, consumo de sustancias y violencia.
- Puntuacion graduada por niveles (none, low, review, high) con probabilidades calibradas que suman 1 por categoria.
- Comprension de texto multilingue y code-switching en ingles nigeriano, pidgin, yoruba, hausa e igbo, incluyendo jerga, ausencia de tonos y erratas.
- Procesamiento de mensajes cortos de chat (hasta tres lineas o 256 word pieces).
- Inferencia en dispositivo sin conexion, compatible con ONNX Runtime.
- No soporta tool calling, function calling, agentes ni generacion de texto: es exclusivamente un clasificador.
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Moderacion en aplicaciones de mensajeria infantil: integrado en el cliente movil, puntua cada mensaje entrante y genera una alerta solo cuando la probabilidad de riesgo supera el umbral configurado (0,8 en la app Lighthouse), sin enviar contenido a servidores externos.
- Deteccion de grooming y sextorsion: identifica patrones como un desconocido pidiendo secreto y fotos, y prioriza la categoria mas grave en caso de empate (una amenaza de compartir desnudos se clasifica como sextorsion, no como bullying).
- Filtrado de ciberacoso en comunidades escolares: permite a colegios desplegar un filtro local en dispositivos compartidos que detecta insultos e intimidacion entre companeros, con nivel "low" para incidencias leves y "review" para casos que requieren atencion adulta.
- Proteccion frente a estafas y apuestas: detecta mensajes que empujan a menores hacia aplicaciones de apuestas o esquemas fraudulentos, util en paises donde el acceso a estos servicios es frecuente via SMS.
- Moderacion de contenido en plataformas locales nigerianas: clasificacion previa de comentarios y mensajes en pidgin, yoruba, hausa e igbo para reducir carga de revision humana, con la ventaja de funcionar en entornos de conectividad limitada.
- Investigacion y monitorizacion de seguridad infantil: permite a equipos de investigacion procesar grandes volumenes de texto en local y agregar estadisticas de riesgo por categoria sin exponer datos personales.
- Filtrado en dispositivos de bajo coste: al ocupar 8,5 MB en int8 y ejecutarse en menos de 1 ms por mensaje en CPU, es viable en telefonos Android economicos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta latencia (menos de 1 ms por mensaje en CPU de portatil) y tamanos de artefacto, sin metricas de precision, recall o F1 sobre conjuntos de evaluacion publicos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- Memoria: el artefacto int8 ocupa 8,5 MB y el fp32 33 MB, mas 0,6 MB del vocabulario; la huella en RAM es inferior a 100 MB en la practica.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de despliegue masivo, una GPU no aporta ventaja significativa frente a CPU por el tamano del modelo.
- Compatibilidad con GPU de consumo: si, aunque innecesaria; funciona en cualquier dispositivo Android de gama baja.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`), con tokenizacion via `sentencepiece`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: menos de 1 ms por mensaje en CPU de portatil segun la model card; el throughput depende del numero de hilos y del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Lighthouse Keeper 0.3 | 8,3 M | 256 word pieces | en, pcm, yo, ha, ig | Apache 2.0 | ONNX | Moderacion infantil en dispositivo, 13 categorias |
| gpt-oss-safeguard-20b | 20 B (aprox.) | no disponible | multilingue | no disponible en la informacion | no disponible | Modelo maestro de seguridad usado para destilacion |
| AfriqueQwen 9B | 9 B | no disponible | 50 idiomas africanos | no disponible en la informacion | no disponible | Modelo generativo multilingue africano, usado para generar datos |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Keeper con alternativas de moderacion de contenido de tamano similar.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede mantener conversaciones ni explicar sus decisiones.
- Entrada limitada a 256 word pieces; los mensajes mas largos se truncan, lo que puede perder contexto en conversaciones extensas.
- Entrenado especificamente para el contexto nigeriano; su rendimiento fuera de ese ambito linguistico y cultural no esta documentado.
- Riesgo de falsos positivos y negativos: versiones anteriores marcaban como riesgosas alertas bancarias, avisos de eventos y recordatorios de boda, problema mitigado en 0.2 y 0.3 pero no necesariamente eliminado.
- La calibracion de umbrales (0,8 en la app Lighthouse) es una decision de producto; otros despliegues deben ajustar sus propios cortes.
- Depende de la calidad de las etiquetas del maestro (`gpt-oss-safeguard-20b`) y de los datos generados sinteticamente, lo que puede introducir sesgos del modelo profesor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y no debe usarse como unico mecanismo de proteccion infantil.
- No se han publicado evaluaciones independientes de sesgo, robustez adversarial ni tasas de error por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prosperitytech/lighthouse-keeper
- Modelo maestro de seguridad: https://huggingface.co/openai/gpt-oss-safeguard-20b
- Modelo generativo multilingue africano: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1
