# OrneryD/SAGA

## Resumen

SÁGA (Source-Aware Graph Assistant) es un clasificador de intenciones en inglés de 18 clases desarrollado por OrneryD dentro del proyecto NornicDB, en su versión 0.2. No es un modelo generativo: es un clasificador lineal disperso entrenado desde cero con MLX sobre Apple Metal que aprende a seleccionar qué lectura hay que hacer sobre un grafo de conocimiento (estado actual, historial, fuente de una afirmación, registro completo, etc.). El plugin Heimdall de Hug-Mun resuelve nombres, comprueba permisos del llamante y devuelve valores e identificadores de fuente desde NornicDB.

Su relevancia no reside en el rendimiento bruto, sino en el enfoque de despliegue: se distribuye como JSON con pesos cuantizados (int8 en `router-8.json` y ternario en `router-2.json`) y se ejecuta dentro del proceso anfitrión sin servidor de modelo, sin Python, sin GGUF y sin llama.cpp en inferencia. Es un modelo experimental, con 0 descargas y 0 likes en Hugging Face, pensado para un contrato de grafo concreto y no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador lineal disperso (bag-of-features: palabras, pares de palabras adyacentes y fragmentos de 3 y 4 caracteres); sin capas de atención ni KV cache |
| Parametros totales | 3.584 filas de pesos, cada una con una escala en coma flotante y enteros con signo; número total de parámetros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Límite de entrada de 1.024 bytes por petición; no hay ventana de contexto en el sentido habitual |
| Tipos de cuantizacion | int8 (`router-8.json`) y ternario (`router-2.json`), ambos almacenados como bytes con signo con aritmética de CPU |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | JSON con enteros con signo y escalas en coma flotante; no se usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal de 18 clases sobre características léxicas: palabras individuales, pares de palabras vecinas y fragmentos de tres y cuatro caracteres. Cada característica activa aporta un vector de 18 puntuaciones de clase. El entrenamiento se hizo con Adam a batch completo durante 360 pasos, tasa de aprendizaje de 0,04, pasadas de forward con cuantización consciente y estimador de gradiente straight-through. El sufijo "2" de `router-2.json` indica alfabeto ternario, no un fichero empaquetado a dos bits.

Los datos de entrenamiento consisten en 672 prompts base y 360 variaciones generadas que enseñan operaciones con marcadores de posición para fechas y entidades. Los ejemplos contrastan estado actual, fuente, registro completo e historial. No se usaron registros de grafo, respuestas BEAM, informes policiales ni alias de evaluación para ajustar los pesos; se reutilizó el currículo de intenciones desarrollado para un selector anterior basado en Qwen, aunque esta versión no contiene pesos de Qwen. El modelo está acoplado al contrato de grafo experimental de Hug-Mun, donde un escritor suministra alias, claves de entidad, intervalos de validez semiabiertos, enlaces de línea temporal, rutas TRACK guiadas y referencias de evidencia.

## Capacidades

- Clasificación de intención en 18 clases para operaciones de lectura sobre grafo: estado actual, historial, fuente de una afirmación, registro completo y consultas fechadas.
- Selección de la lectura adecuada del grafo a partir de una pregunta en inglés.
- Integración con el plugin Heimdall de Hug-Mun para resolución de nombres, comprobación de permisos del llamante y devolución de valores e identificadores de fuente.
- Gestión de desacuerdos entre registros: si dos rutas de lectura discrepan o un alias es ambiguo, el plugin puede retener una respuesta única en lugar de emitir un dato factual.
- Soporte de seguimiento con alias previo en el campo de sujeto, reverificado por el anfitrión (sin caché privada de conversación).
- Ejecución en proceso sin servidor de modelo, sin Python, sin GGUF y sin llama.cpp.
- No dispone de decodificador, chat libre, reparación automática ni capacidad general de text-to-Cypher.

## Casos de uso

- Consulta de estado actual en un grafo operativo: el clasificador identifica la intención de "estado actual" y el plugin devuelve la fila vigente con valor, día y fuente (por ejemplo, el estado de una entidad concreta en un snapshot dado).
- Trazabilidad de afirmaciones: para preguntas del tipo "¿de dónde sale esta afirmación?", el modelo selecciona la lectura de fuente y el plugin devuelve el identificador de evidencia asociado.
- Auditoría temporal: consultas con fecha concreta (por ejemplo, 2024-05-31) se enrutan a la lectura fechada y devuelven el estado válido en ese intervalo, útil en sistemas con historial de cambios.
- Control de acceso en consultas sensibles: el plugin comprueba permisos antes de ejecutar la lectura; en la demo, las peticiones denegadas realizaron cero consultas al grafo.
- Detección de conflictos entre registros: cuando dos caminos de lectura discrepan, el sistema retiene la respuesta en lugar de fusionar datos contradictorios, lo que sirve en flujos donde la consistencia prima sobre la cobertura.
- Despliegue embebido en el host: al ejecutarse como biblioteca compartida dentro del proceso anfitrión (con `NORNICDB_HEIMDALL_PLUGINS_DIR` y `NORNICDB_EXPERIMENTAL_GUIDED_TRAVERSAL_ENABLED=true`), encaja en entornos donde no se quiere levantar un servidor de inferencia adicional.
- Enrutado de intenciones en pipelines de consulta sobre grafos: como primera etapa que decide qué lectura ejecutar antes de invocar resolutores de base de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una demostración cualitativa sobre dos snapshots aislados de base de datos: la pregunta "What is the current status of opal crane?" devolvió `calibrated` en el primer grafo y `quarantined` al cambiar solo el grafo, mientras que la consulta fechada a 2024-05-31 devolvió `inspection` en ambos. El autor indica explícitamente que esto demuestra la búsqueda sobre valores nuevos bajo el mismo esquema y no establece rendimiento en esquemas desconocidos ni en datos reales de producción. El estudio de completitud de evidencia enlazado prueba un lector experimental separado y sus resultados no miden la precisión de estos pesos por sí solos.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU con aritmética de enteros con signo sobre 3.584 filas de pesos.
- GPU recomendadas: no se requiere GPU para inferencia. El entrenamiento se realizó con MLX sobre Apple Metal.
- Cabe en cualquier equipo: al ejecutarse dentro del proceso anfitrión como biblioteca compartida, no necesita GPU de consumo ni acelerador dedicado.
- Opciones de despliegue: plugin Heimdall de Hug-Mun embebido en NornicDB (acción interna `heimdall_hugmun_ask`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI, y la model card indica explícitamente que no se usa GGUF ni llama.cpp en inferencia.
- Requisitos del entorno de demo: Mac compatible, Go 1.27.4, cgo y Python 3; la biblioteca compartida generada debe coincidir con la build del host, sus tags y versiones de dependencias.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SÁGA 0.2 | Clasificador lineal disperso de 18 clases | 3.584 filas de pesos (int8 o ternario) | 1.024 bytes de entrada | MIT | Hugging Face, JSON |
| Selector previo basado en Qwen (mencionado en la model card) | Modelo generativo usado como selector de intención | No disponible | No disponible | No disponible | No disponible; esta versión no contiene pesos de Qwen |
| Modelos de enrutado de intenciones basados en embeddings (referencias arXiv 1607.01759, 1607.04606, 2406.02528) | Clasificadores de texto / embeddings | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes; la model card indica "independent review pending" y está generada por IA.
- Solo cubre operaciones de lectura a través del plugin enlazado; no tiene decodificador, chat libre, reparación automática ni text-to-Cypher general.
- Idioma único: inglés. No hay soporte multilingüe.
- Límite de entrada de 1.024 bytes por petición; no hay ventana de contexto larga.
- Acoplamiento fuerte al contrato de grafo experimental de Hug-Mun: alias, claves de entidad, intervalos de validez semiabiertos, enlaces de línea temporal, rutas TRACK guiadas y referencias de evidencia. No ingiere informes en bruto ni establece si son ciertos.
- La demo no ejercitó un servidor de producción ni login remoto; la autorización debe verificarse contra el host propio.
- La licencia MIT permite uso comercial, pero el estado experimental y la ausencia de evaluación en datos reales desaconsejan su uso en producción sin validación propia.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el sistema puede retener respuestas cuando hay desacuerdos o alias ambiguos, lo que puede traducirse en falta de cobertura.
- La biblioteca compartida debe coincidir exactamente con la build del host, sus tags y versiones de dependencias; una discrepancia impide la carga.

## Enlaces

- Hugging Face: https://huggingface.co/OrneryD/SAGA
- Sitio de investigación interactivo: https://nornicdb-graphrows.corkyfern6.chatgpt.site/
- Estudio de completitud de evidencia: https://nornicdb-graphrows.corkyfern6.chatgpt.site/#evidence
- Plugin Heimdall (repositorio Hug-Mun): https://github.com/orneryd/hug-mun/tree/4ccef1bca0a94692378928bffb38198db4d2b02d/evidence/heimdall-assistant
- Código de entrenamiento: https://github.com/orneryd/hug-mun/blob/4ccef1bca0a94692378928bffb38198db4d2b02d/evidence/heimdall-assistant/train.py
- Prompts de entrenamiento: https://github.com/orneryd/hug-mun/blob/4ccef1bca0a94692378928bffb38198db4d2b02d/evidence/heimdall-assistant/training.jsonl
- Contrato de grafo experimental: https://github.com/orneryd/hug-mun/blob/4ccef1bca0a94692378928bffb38198db4d2b02d/notes/ai-generated/heimdall-assistant/README.md
- Demo de dos snapshots: https://github.com/orneryd/hug-mun/blob/4ccef1bca0a94692378928bffb38198db4d2b02d/evidence/heimdall-assistant/demo/main.go
- Lector del plugin: https://github.com/orneryd/hug-mun/blob/4ccef1bca0a94692378928bffb38198db4d2b02d/evidence/heimdall-assistant/read.go
- Repositorio NornicDB: https://github.com/orneryd/NornicDB
- Referencia mitológica (Grímnismál, estrofa 7): https://germanicmythology.com/PoeticEdda/GRM07.html
