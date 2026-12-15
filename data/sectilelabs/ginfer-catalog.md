# SectileLabs/ginfer-catalog

## Resumen

`SectileLabs/ginfer-catalog` no es un modelo de inteligencia artificial, sino un repositorio de catálogo publicado por SectileLabs bajo licencia Apache 2.0. Contiene un único archivo JSON, `catalog.json`, que enumera los paquetes de modelos GInfer que la aplicación GChat ofrece para su descarga. El archivo actúa como índice de metadatos: GChat lo lee directamente y, a partir de él, gestiona las descargas y la carga de los modelos.

Cada entrada del catálogo describe un paquete concreto con su nombre, identidad del modelo, URL de descarga fijada a un commit, tamaño exacto en bytes, hash SHA-256 de verificación, tamaño de paralelismo tensorial (1 o 2 GPU), arquitecturas NVIDIA o tipos de procesador (AVX2, AVX-512, AMX) sobre los que se ha probado, memoria mínima por GPU, capacidades soportadas (por ejemplo herramientas o visión) y ajustes de lanzamiento recomendados.

Su relevancia es operativa más que algorítmica: cualquier desarrollador que quiera integrar o auditar el ecosistema GInfer/GChat necesita entender este archivo para saber qué modelos están disponibles, dónde se alojan y con qué garantías de integridad. No contiene pesos, arquitectura de red ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es un catálogo JSON de paquetes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los paquetes no son safetensors ni GGUF; formato propietario de GInfer) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`catalog.json`); los paquetes referenciados usan un formato propio de GInfer no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado. Su contenido es un archivo JSON con `manifest_version: 1` y `schema_version: 1`, un campo `updated_at` con la fecha de generación y una lista `models` donde cada entrada incluye una lista `releases`. GChat solo acepta la versión 1 del esquema.

El diseño del catálogo incorpora mecanismos de integridad y reproducibilidad: cada URL apunta a un archivo concreto dentro de un repositorio de SectileLabs fijado a un commit (`.../resolve/<commit>/<file>`), de modo que la descarga corresponde siempre al archivo listado aunque el repositorio reciba nuevos commits. El tamaño en bytes y el SHA-256 del catálogo coinciden con los metadatos de Hugging Face y GChat los verifica tras la descarga. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones algorítmicas porque no existe un modelo subyacente descrito aquí.

## Capacidades

- Índice centralizado de paquetes de modelos GInfer disponibles para GChat.
- Metadatos por paquete: nombre, identidad del modelo, URL de descarga, tamaño en bytes y SHA-256.
- Indicación de paralelismo tensorial (1 GPU o 2 GPU) por paquete.
- Declaración de plataformas de ejecución: arquitecturas NVIDIA GPU con memoria mínima por GPU probada, o tipos de procesador CPU (AVX2, AVX-512, AMX).
- Declaración de capacidades del modelo empaquetado (por ejemplo soporte de herramientas y visión).
- Ajustes de lanzamiento probados que GChat ofrece al cargar el modelo.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling ni agentes por sí mismo: esas capacidades pertenecen a los modelos referenciados, no al catálogo.

## Casos de uso

- Descubrimiento de modelos en GChat: la aplicación lee `catalog.json` para listar los modelos disponibles y ofrecer al usuario las opciones de descarga y carga sin consultar cada repositorio por separado.
- Verificación de integridad en despliegues: un pipeline de aprovisionamiento puede descargar el paquete y comprobar el SHA-256 y el tamaño contra los valores del catálogo antes de cargarlo en producción.
- Selección de hardware: un script de planificación puede leer el campo de paralelismo tensorial y la memoria mínima por GPU para decidir si un paquete cabe en el parque de GPU disponible (por ejemplo, nodos con A100 o H100) o si debe ejecutarse en CPU con AVX-512.
- Auditoría de versiones: al fijar cada URL a un commit, un equipo de cumplimiento puede reproducir exactamente la misma versión de un modelo meses después, sin riesgo de que el repositorio haya cambiado.
- Automatización de pruebas de regresión: los ajustes de lanzamiento probados que incluye el catálogo pueden usarse como configuración base en pruebas de integración de GChat.
- Generación de inventario interno: una organización puede parsear el JSON para construir un inventario de modelos aprobados, sus licencias (definidas en cada repositorio de modelo) y sus requisitos de hardware.
- Integración con herramientas de selección de modelo: un orquestador puede filtrar entradas por capacidad declarada (herramientas, visión) para enrutar peticiones al paquete adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un catálogo de metadatos y no de un modelo, no existen métricas de calidad (MMLU, HumanEval, GSM8K u otras) asociadas a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el catálogo; cada paquete referenciado declara su propia memoria mínima por GPU en el campo correspondiente del JSON.
- GPU recomendadas: no disponible de forma agregada; el catálogo indica arquitecturas NVIDIA y memoria mínima por GPU probada por paquete.
- Cabe en consumer GPU: no disponible; depende del paquete concreto y de su paralelismo tensorial (1 o 2 GPU).
- Opciones de despliegue: exclusivamente GInfer y GChat. Los paquetes no son safetensors ni GGUF, por lo que no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- Ejecución en CPU: soportada para paquetes que declaren tipos de procesador AVX2, AVX-512 o AMX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen catálogos equivalentes publicados por otros proyectos con el mismo formato y esquema, y el repositorio no es comparable con modelos de lenguaje por su naturaleza de índice de metadatos.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni ejecuta inferencia; cualquier expectativa de uso como LLM es incorrecta.
- Dependencia total de GInfer y GChat: los paquetes referenciados solo se ejecutan en ese ecosistema y no son compatibles con formatos estándar como safetensors o GGUF.
- Esquema cerrado: GChat solo acepta la versión 1 del esquema; cambios futuros de versión pueden romper clientes antiguos.
- Licencias heterogéneas: aunque el catálogo es Apache 2.0, las licencias de los modelos referenciados están definidas en cada repositorio de modelo y deben revisarse individualmente antes de uso comercial.
- Riesgo de obsolescencia: el campo `updated_at` refleja la última generación del archivo; un catálogo desactualizado puede no incluir paquetes nuevos o mantener entradas retiradas.
- Sin datos de rendimiento: el catálogo no publica benchmarks ni métricas de calidad de los modelos que referencia.
- Sin información de idiomas ni sesgos: no aplica al catálogo, pero tampoco se documenta en este repositorio para los modelos referenciados.
- Repositorio con cero descargas y cero likes en el momento de la consulta: ecosistema poco adoptado, con soporte comunitario limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SectileLabs/ginfer-catalog
- Archivo de catálogo: https://huggingface.co/SectileLabs/ginfer-catalog/blob/main/catalog.json
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
