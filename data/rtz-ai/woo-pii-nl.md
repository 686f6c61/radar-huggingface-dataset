# rtz-ai/woo-pii-nl

## Resumen

woo-pii-nl es un modelo de deteccion de datos personales (PII) especializado en documentos del gobierno neerlandes publicados bajo la Wet open overheid (Woo), la ley de transparencia administrativa de los Paises Bajos. Lo desarrolla el autor independiente rtz-ai como un fine-tune de fastino/gliner2-privacy-filter-PII-multi, un extractor de entidades de la familia GLiNER2 con 307 millones de parametros en el checkpoint. Su funcion es proponer que fragmentos de texto deben tacharse (lakken) antes de publicar un documento oficial.

El modelo resuelve un problema concreto: la redaccion manual de PII en expedientes Woo es lenta y propensa a errores, y los filtros genericos multilingues fallan con nombres neerlandeses de origenes diversos y con formatos administrativos especificos (numeros BSN, IBAN, matriculas, numeros de expediente). woo-pii-nl se entrena sobre texto sintetico con formas documentales propias de la Woo y declara un F1 de 0,963 en coincidencia exacta de spans sobre su propio benchmark WooBench-NL.

Es relevante por su enfoque de despliegue: funciona en CPU convencional, sin GPU, y esta pensado explicitamente como sistema de apoyo a la decision, no como automatismo. La model card insiste en que el modelo solo propone y que la decision final corresponde siempre a una persona del organismo publico. La licencia Apache 2.0 facilita su integracion en administraciones y proveedores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de entidades zero-shot basado en encoder, libreria gliner2) |
| Parametros totales | 307.098.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el benchmark trocea textos en fragmentos de 1.200 caracteres |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; el autor entrena e infiere en fp32) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de fastino/gliner2-privacy-filter-PII-multi, un extractor de entidades de la familia GLiNER2 que combina un encoder transformer con una cabeza de clasificacion de spans configurable por etiquetas en tiempo de inferencia. woo-pii-nl conserva esa arquitectura y se especializa mediante fine-tune en ocho etiquetas: person, address, email, phone_number, national_id_number (BSN), iban, license_plate y case_number.

El entrenamiento uso 6.000 pasajes sinteticos con 58.000 spans, generados a partir de 120 plantillas en 18 formas documentales de la Woo (hilos de correo, besluiten, memorandos, actas, exportaciones de chat, quejas, dictamenes, informes de cumplimiento, objeciones, propuestas municipales, entre otras). Los nombres cubren origenes neerlandes, turco, marroqui, surinames y polaco. Se entreno una sola epoca con batch 8, learning rate de 1e-5 para el encoder y 5e-4 para la cabeza, warmup del 10 %, semilla 20261212 y fp32, durante 2,1 horas en CPU de servidor sin GPU. Las plantillas y listas de nombres son disjuntas respecto al benchmark. El autor documenta una trampa tecnica relevante: al fine-tunear GLiNER2 hay que proporcionar cada mencion con sus offsets de caracteres, porque una cadena plana se empareja sin distinguir mayusculas en todas sus apariciones (el primer intento con cadenas planas obtuvo F1 0,902 frente a 0,963 con offsets).

## Capacidades

- Deteccion de spans de PII en texto neerlandes con coincidencia exacta de limites.
- Ocho etiquetas configurables: persona, direccion, correo electronico, telefono, BSN, IBAN, matricula de vehiculo y numero de expediente.
- Extraccion zero-shot guiada por etiquetas: la lista de etiquetas se pasa en tiempo de inferencia a `extract_entities`.
- Devuelve spans con offsets (`include_spans=True`) y umbral de confianza ajustable.
- Ejecucion en CPU sin GPU, con throughput suficiente para procesar el benchmark completo (400 pasajes, 4.670 spans) en unos 3 minutos en CPU de servidor.
- Capacidad multilingue limitada al neerlandes, aunque robusta ante nombres de origenes turco, marroqui, surinames y polaco.
- No dispone de generacion de texto, razonamiento general, codigo ni tool calling; es exclusivamente un modelo de token-classification.

## Casos de uso

- Redaccion asistida en expedientes Woo: el modelo propone los spans de PII de un documento antes de su publicacion y un funcionario revisa y decide que se tacha y con que fundamento legal, tal como exige la ley.
- Preprocesado de flujos de publicacion activa (openbaarheid): integrado en el pipeline de un portal de transparencia, marca automaticamente candidatos a tachar en cada documento entrante.
- Deteccion de identificadores administrativos: BSN, IBAN, matriculas y numeros de expediente se detectan con recall declarado de 1,00, 1,00, 0,99 y 0,98 respectivamente, lo que permite un primer filtrado fiable de datos sensibles estructurados.
- Auditoria de documentos ya publicados: procesar lotes historicos para localizar PII que se escapo en publicaciones anteriores y priorizar su retirada o correccion.
- Triaje en atencion ciudadana: clasificar correos y formularios entrantes para separar los que contienen datos personales y requieren tratamiento especial antes de su tramitacion.
- Prototipado y evaluacion interna de sistemas de anonimizacion: al correr en CPU, permite montar un baseline reproducible en un portatil o servidor modesto y medir sobre documentos propios antes de invertir en infraestructura.
- Investigacion sobre PII en neerlandes: servir de punto de partida para fine-tunes en dominios administrativos concretos, con datos y script de entrenamiento publicados en el repo.

## Benchmarks y rendimiento

Resultados declarados por el autor en WooBench-NL (400 pasajes, 4.670 spans, coincidencia exacta de spans):

| Sistema | Precision | Recall | F1 | F1 overlap | Nombres encontrados (exacto) |
|---|---|---|---|---|---|
| Modelo base + reglas de checksum/patron (mejor baseline abierto) | 0,917 | 0,797 | 0,853 | 0,893 | 74 % |
| woo-pii-nl | 0,964 | 0,961 | 0,963 | 0,984 | 95 % |

Recall de nombres de persona por origen (exacto):

| Sistema | Neerlandes | Marroqui | Polaco | Surinames | Turco |
|---|---|---|---|---|---|
| Modelo base | 0,73 | 0,72 | 0,76 | 0,79 | 0,70 |
| woo-pii-nl | 0,94 | 0,94 | 0,95 | 0,96 | 0,96 |

Recall por etiqueta: nombres 0,95, direcciones 0,97, telefono 0,99, correo 1,00, BSN 1,00, IBAN 1,00, matriculas 0,99, numeros de expediente 0,98. Anadir las reglas de checksum/patron sobre el modelo bajo el F1 exacto ligeramente (0,963 a 0,960). El autor advierte que entrenamiento y test comparten generador y estilos de escritura, aunque no plantillas, nombres ni frases de ocho palabras (0 solapamientos comprobados), por lo que en documentos reales (escaneos, errores OCR, tablas, otras formulaciones) cabe esperar puntuaciones inferiores.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; con 307 millones de parametros en fp32 ocupa en torno a 1,2 GB de pesos y puede ejecutarse en RAM de CPU.
- GPU recomendadas: no necesarias; cualquier GPU con al menos 2 GB de memoria podria alojarlo, pero el autor lo disena para CPU.
- Cabe en CPU consumer y en cualquier portatil moderno; el benchmark completo (400 pasajes) tarda unos 3 minutos en CPU de servidor.
- Opciones de despliegue: libreria gliner2 (`GLiNER2.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma desagregada; el dato agregado es de aproximadamente 3 minutos para 400 pasajes en CPU de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en WooBench-NL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| woo-pii-nl | 307 M | no disponible | 0,963 | Apache 2.0 | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi (base) + reglas | no disponible | no disponible | 0,853 | no disponible | Hugging Face |
| fastino/gliner2-privacy-filter-PII-multi (base, sin reglas) | no disponible | no disponible | no disponible (recall de nombres 0,70-0,79) | no disponible | Hugging Face |

No se dispone de datos de otros detectores de PII en neerlandes evaluados sobre WooBench-NL en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados provienen de texto sintetico escrito por el mismo autor con el mismo tipo de generador que el entrenamiento; en documentos reales con OCR, tablas u otras formulaciones el rendimiento sera inferior. Hay que medir sobre documentos propios antes de confiar en el modelo.
- El modelo propone; no decide. La responsabilidad legal de que se tacha y con que fundamento recae en el organismo publico, documento a documento y elemento a elemento.
- No hay etiqueta para cargos publicos (wethouder, burgemeester, raadslid): el modelo propone esos nombres como cualquier otro (242 de 300 en el benchmark), y una persona debe retirarlos de la propuesta si la practica Woo los deja visibles.
- Errores conocidos: dos nombres en una misma linea de firma separados por espacios pueden unirse en un solo span; los buzones genericos (kcc@...), el numero municipal 14 0318 y los nombres de calle sin numero de portal pueden no detectarse correctamente.
- Limitado al neerlandes; no cubre otros idiomas ni variantes belgas de forma declarada.
- Riesgo de falso negativo en torno al 4-5 % de los nombres de persona segun el benchmark, lo que exige revision humana obligatoria en cualquier flujo de publicacion.
- Sesgos: el entrenamiento sintetico puede no representar la distribucion real de nombres ni de formatos documentales de todos los municipios.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no se documentan garantias ni soporte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rtz-ai/woo-pii-nl
- Dataset de benchmark: https://huggingface.co/datasets/rtz-ai/woobench-nl
- Articulo del autor sobre benchmark y baselines: https://ridahelwani.com/writing/woo-redaction-open-models-names-leak/
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
