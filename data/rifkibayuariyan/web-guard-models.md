# rifkibayuariyan/web-guard-models

## Resumen

AiBouncer es un clasificador ligero de peticiones HTTP maliciosas orientado a la deteccion de ataques en aplicaciones web. Lo publica el usuario rifkibayuariyan en Hugging Face, aunque el modelo card lo vincula a la gema Ruby ai_bouncer de Chris Hasinski. El modelo se distribuye en formato ONNX y se basa en Model2Vec, una tecnica de destilacion de embeddings (en este caso desde MiniLM) que reduce drasticamente el coste de inferencia.

Su relevancia radica en el rendimiento y el tamano: unos 33 MB en disco, una latencia media de 2 ms por peticion y un uso de memoria de aproximadamente 30 MB, lo que permite ejecutar deteccion de ataques dentro del propio proceso de la aplicacion sin depender de servicios externos de WAF. Clasifica cada peticion en ocho etiquetas: `sqli`, `xss`, `path_traversal`, `command_injection`, `credential_stuffing`, `spam_bot`, `scanner` y `clean`.

El modelo esta pensado para un caso de uso muy concreto (proteccion de aplicaciones web en produccion, especialmente en entornos Ruby on Rails) y se apoya en una base de vectores precalculados de 3.053 patrones etiquetados, lo que limita su cobertura frente a ataques novedosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (destilado de MiniLM) con clasificacion sobre embeddings |
| Parametros totales | no disponible (el modelo ONNX ocupa 29 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`embedding_model.onnx`), acompanado de `vocab.json`, `vectors.bin` y `labels.json` |

## Arquitectura y entrenamiento

El modelo emplea Model2Vec, una familia de modelos de embeddings estaticos obtenidos mediante destilacion de un transformer (aqui MiniLM). La representacion resultante tiene una dimension de embedding de 256 y se sirve en ONNX para inferencia multiplataforma. La clasificacion se realiza comparando el embedding de la peticion contra una base de vectores precalculados de patrones de ataque (`vectors.bin`, 3 MB) con sus etiquetas y metadatos (`labels.json`, 94 KB). El tokenizador usa un vocabulario de unas 29.000 entradas (`vocab.json`, 552 KB).

Los datos de entrenamiento de la base vectorial proceden de cuatro fuentes: colecciones de payloads de seguridad de SecLists y fuzzdb, el dataset de ataques HTTP CSIC 2010, patrones de reglas de ModSecurity CRS y logs reales de nginx para credential stuffing, spam bots y escaneres. En total, 3.053 patrones etiquetados. No se documenta el uso de RLHF, DPO ni datos sinteticos adicionales, ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion de peticiones HTTP en ocho categorias: `sqli`, `xss`, `path_traversal`, `command_injection`, `credential_stuffing`, `spam_bot`, `scanner` y `clean`.
- Deteccion de inyeccion SQL, cross-site scripting, traversal de directorios e inyeccion de comandos del sistema operativo.
- Identificacion de intentos automatizados de login (credential stuffing), spam en formularios y comentarios, y escaneo de vulnerabilidades.
- Inferencia de muy baja latencia (2 ms de media, 3 ms en P99) y bajo consumo de memoria (aproximadamente 30 MB).
- Integracion directa con la gema Ruby ai_bouncer, con descarga automatica desde Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento; es un clasificador puro de texto.

## Casos de uso

- Proteccion en linea de endpoints de API: el modelo se invoca en el middleware de la aplicacion para clasificar cada peticion entrante antes de que llegue al controlador; sus 2 ms de latencia media permiten hacerlo en el camino critico sin degradar el rendimiento.
- WAF embebido en aplicaciones Rails: la gema ai_bouncer descarga el modelo y lo ejecuta en proceso, evitando dependencias de servicios externos y reduciendo la superficie de ataque de la infraestructura.
- Filtrado de formularios publicos y comentarios: la etiqueta `spam_bot` permite descartar envios automatizados antes de persistirlos o notificarlos.
- Deteccion de credential stuffing en el login: la etiqueta `credential_stuffing` permite bloquear o limitar intentos automatizados de inicio de sesion sin depender unicamente de rate limiting por IP.
- Monitorizacion de escaneos de vulnerabilidades: la etiqueta `scanner` ayuda a identificar reconocimiento previo a un ataque y a activar alertas tempranas.
- Clasificacion de logs historicos de nginx: dado su bajo coste, se puede ejecutar en lote sobre traficos almacenados para construir etiquetas de entrenamiento o analizar incidentes pasados.
- Entornos con recursos limitados (edge, contenedores pequenos, funciones serverless): los 33 MB de modelo y los 30 MB de memoria lo hacen viable donde un transformer completo no cabria.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 92 % o superior |
| Latencia media | 2 ms |
| Latencia P99 | 3 ms |
| Uso de memoria | aproximadamente 30 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica de calidad reportada es la precision global sobre el conjunto de evaluacion del autor, sin desglose por clase ni matriz de confusion.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo se ejecuta en CPU con unos 30 MB de memoria RAM.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta optimizado para CPU.
- Opciones de despliegue: ONNX Runtime (via la gema ai_bouncer en Ruby) y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de este tipo.
- Latencia y throughput estimados: 2 ms de media y 3 ms en P99 por peticion, segun el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AiBouncer (este modelo) | Model2Vec + ONNX | ~33 MB | ~2 ms | MIT | Hugging Face, gema ai_bouncer |
| WAF basado en reglas (ModSecurity CRS) | Motor de reglas | no aplica | variable | Apache 2.0 (CRS) | Ampliamente desplegado |
| Clasificadores basados en transformers (p. ej. MiniLM fine-tuned) | Transformer | cientos de MB | decenas de ms en CPU | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas concretas en la informacion proporcionada. La ventaja principal frente a un transformer fine-tuned es el coste de inferencia; la desventaja es la menor capacidad de generalizacion por basarse en una base de patrones precalculada.

## Limitaciones y advertencias

- El dataset de entrenamiento es pequeno (3.053 patrones), lo que limita la cobertura frente a ataques nuevos o variantes ofuscadas; el propio autor solicita contribuciones de datos reales.
- La evaluacion reportada (92 % de precision) no incluye desglose por clase ni matriz de confusion, por lo que no se conoce la tasa de falsos positivos y falsos negativos por tipo de ataque.
- Solo soporta ingles (`en`); los payloads en otros idiomas o codificaciones pueden degradar la deteccion.
- La longitud de contexto no esta documentada; al tratarse de un modelo de embeddings estaticos, no hay una ventana de contexto en el sentido de un transformer generativo.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de clasificacion erronea, especialmente en peticiones legitimas que contengan caracteres o patrones sospechosos.
- La licencia MIT permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- El modelo se publica bajo el usuario rifkibayuariyan pero el model card atribuye el desarrollo a Chris Hasinski y la gema ai_bouncer; conviene verificar la procedencia y el mantenimiento antes de usarlo en produccion.
- No se documentan sesgos conocidos ni auditorias de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/rifkibayuariyan/web-guard-models
- Repositorio de la gema ai_bouncer: https://github.com/khasinski/ai_bouncer
- Issues para contribuir datos de entrenamiento: https://github.com/khasinski/ai_bouncer/issues
