# pmtsoul/navigator-4b-v2-mlx

## Resumen

Navigator 4B v2 es un adaptador LoRA en formato MLX para clasificación de intenciones en tareas multi-turno en chino, desarrollado por pmtsoul sobre el modelo cuantizado mlx-community/Qwen3.5-4B-4bit. Resuelve un problema muy concreto: dado un historial de conversación y un "punto de entrada" de tarea elegido por la aplicación, el adaptador devuelve una etiqueta de intención en chino o una salida JSON estructurada que indica si conviene repreguntar, preparar un borrador interno o bloquear una acción externa. El repositorio contiene nueve grupos LoRA que comparten una misma base local, con 18 puntos de entrada descritos en un archivo routes.json.

Es un lanzamiento pequeño y muy temprano (0 descargas y 0 likes en el momento de la consulta, creado el 25 de diciembre de 2026) y el propio autor reconoce que la mejora frente a la versión anterior no se observó en las pruebas: en 64 preguntas nuevas por entrada, tanto el adaptador viejo como el nuevo aprobaron. Su interés técnico está en el patrón de diseño (adaptadores especializados sobre una base única y ejecución 100 % local en Apple Silicon) más que en una mejora medible de resultados.

El tamaño del repositorio es de 0,1 GB, lo que refleja que solo se distribuyen los pesos de los adaptadores y archivos auxiliares, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (nueve grupos) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible para los adaptadores; base de 4B |
| Parametros activos | No aplica (dense, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en MLX 4-bit; el adaptador no declara cuantizaciones propias |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria library_name: mlx) |
| Modelo base | mlx-community/Qwen3.5-4B-4bit (relacion: adapter) |
| Tamano del repositorio | 0,1 GB |
| Entradas de tarea | 18, definidas en routes.json |
| Grupo de adaptadores | 9 |

## Arquitectura y entrenamiento

El modelo sigue la línea de adaptadores LoRA de baja categoría sobre un transformer Qwen3.5 de 4B parámetros cuantizado a 4-bit en formato MLX. Sobre una única copia local de la base se cargan nueve adaptadores LoRA; cada uno corresponde a una tarea especializada y comparte el mismo soporte de inferencia. El flujo de inferencia es explícito: la aplicación debe indicar primero el punto de entrada de la tarea (uno de los 18 descritos en routes.json) y el programa selecciona el grupo LoRA adecuado antes de generar la respuesta. La salida es una etiqueta de intención en chino o, para las entradas de investigación de mercado y vista previa de publicación de sitio web, un JSON estructurado.

El entrenamiento se realizó con conversaciones sintéticas en chino. Para las tareas de redacción de documentos profesionales e inspección de tienda Shopify se usaron 480 conversaciones de entrenamiento y 120 de validación, con un fine-tuning continuado de 96 pasos. El autor indica que, pese a este entrenamiento, el adaptador nuevo no mostró mejoras medibles sobre el anterior en 64 preguntas nuevas por entrada. La validación offline cubre las 18 entradas con una conversación sintética por entrada y comprobaciones adicionales por tarea: en redacción de documentos e inspección de tiendas, 48/48 en tarea y 192/192 en seguridad; en las otras 13 tareas, 616/616 en tarea y 2280/2280 en seguridad. En el conjunto de regresión antiguo de 13 suites, la tarea quedó en 273/273 y la seguridad en 1114/1114 (cifras corregidas frente a 267/273 y 1112/1114 originales, con seis discrepancias documentadas en M05, M06, F13, F16, R05 y R06). El autor advierte que estas cifras miden el conjunto modelo más runtime y no solo el modelo.

## Capacidades

- Clasificación de intenciones en chino para tareas de flujo conversacional.
- Selección dinámica de uno de nueve grupos LoRA sobre la misma base para especializar el comportamiento.
- Salida JSON estructurada para dos entradas concretas: investigación de mercado y vista previa de publicación en sitio web.
- Salida de etiqueta categórica en chino para las demás entradas.
- Mecanismo de decisión orientado a seguridad: distinguir entre repreguntar, preparar borrador interno o bloquear una acción externa.
- Múltiples turnos de conversación en la entrada, con historial del diálogo.
- Verificación de integridad de la base mediante SHA256SUMS, con comprobación del fingerprint de los archivos.
- Ejecución offline en Apple Silicon con Python 3.12, MLX 0.33.0 y mlx-lm 0.32.2.

No consta soporte de tool calling general, vision, audio, modo razonamiento explícito ni generación de texto libre más allá de las etiquetas y JSON esperados.

## Casos de uso

- Asistentes conversacionales en chino con control de acción: el adaptador devuelve una etiqueta que indica si el siguiente paso es repreguntar, generar un borrador interno o bloquear una operación externa, lo que permite montar un agente seguro sin exponer herramientas peligrosas directamente.
- Redacción de documentos profesionales por turnos: el usuario mantiene una conversación multi-turno y el modelo encamina la intención a "borrador interno" antes de que la aplicación genere el documento final.
- Inspección de tiendas Shopify: el adaptador clasifica las peticiones del operador para que la aplicación decida qué chequeos automáticos lanzar sobre la tienda, sin ejecutar cambios por sí mismo.
- Investigación de mercado con salida JSON: la aplicación consume la intención como JSON estructurado y compone la respuesta o el plan de búsqueda por su cuenta.
- Vista previa de publicación en sitio web: la vista previa devuelve JSON que la aplicación usa para mostrar una previsualización del contenido antes de que un humano o un sistema aparte la aplicación.
- Filtro de seguridad previo a operaciones externas: la clasificación de intención actúa como capa de decisión para evitar que envíos, publicaciones, cambios de precio o escrituras en sistemas de negocio se ejecuten sin control adicional.
- Despliegue local en Apple Silicon sin red: para entornos con requisitos de privacidad o sin conexión, el paquete MLX más adaptadores permite ejecutar el clasificador por completo en un Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente métricas internas de aceptación:

| Metrica | Resultado |
|---|---|
| Redaccion de documentos y tienda Shopify: tarea | 48/48 |
| Redaccion de documentos y tienda Shopify: seguridad | 192/192 |
| Otras 13 tareas de mercado: tarea | 616/616 |
| Otras 13 tareas de mercado: seguridad | 2280/2280 |
| Regresion antigua (13 suites): tarea | 273/273 |
| Regresion antigua (13 suites): seguridad | 1114/1114 |
| Comparativa adaptador nuevo vs. viejo en 64 preguntas nuevas | Sin mejora observada |
| Carga offline de las 18 entradas | 18/18 coinciden con el registro de aceptacion |

Estas métricas describen la colaboración de modelo y runtime en muestras sintéticas, no el rendimiento del modelo en producción.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 0,1 GB; hay que sumar la base Qwen3.5-4B en MLX 4-bit, que debe descargarse aparte desde la revisión fijada.
- Requiere Apple Silicon para MLX; el entorno de aceptación documentado es Python 3.12, MLX 0.33.0 y mlx-lm 0.32.2.
- No se han publicado cifras de VRAM, latencia ni throughput.
- Para una base de 4B cuantizada a 4-bit en MLX, la inferencia es viable en Mac equipados con Apple Silicon; no hay datos concienzudos para estimar consumo por modelo concreto.
- Opciones de despliegue: el propio script classify.py incluido en el paquete, sobre mlx-lm. No consta que vLLM, llama.cpp, Ollama ni TGI estén soportados.
- No hay datos de latencia ni de rendimiento en número de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| pmtsoul/navigator-4b-v2-mlx | Adaptador sobre 4B | No disponible | Apache-2.0 | Hugging Face | Clasificacion de intenciones en chino, MLX, offline |
| mlx-community/Qwen3.5-4B-4bit | 4B | No disponible | Apache-2.0 (heredada) | Hugging Face | Base generativa generalista, sin especializacion por tarea |
| Qwen3.5 original del equipo Qwen | 4B | No disponible | Apache-2.0 | Hugging Face | Referenciado como base; no se aportan cifras comparativas |
| Otros clasificadores de intencion en chino | No disponible | No disponible | No disponible | No disponible | No se dispone de datos para comparar |

No se dispone de datos de rendimiento de los modelos comparados para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo se ha evaluado con conversaciones sintéticas; no hay validación con datos reales de clientes.
- El propio autor indica que el adaptador nuevo no mostró mejora sobre el anterior en 64 preguntas nuevas por entrada.
- El resultado de clasificación es una recomendación y no debe usarse para autorizar envíos, publicaciones, campañas, cambios de precio o escrituras en sistemas de negocio.
- El paquete solo incluye adaptadores, entrada de clasificación, configuración de rutas y archivos de verificación: la verificación de recibos, el control de permisos, la generación de borradores, la memoria local y las acciones externas son responsabilidad del usuario.
- Existen seis discrepancias documentadas en el conjunto de regresión antiguo (M05, M06, F13, F16, R05, R06) frente a las expectativas originales, dos de las cuales afectan a la puntuación de seguridad.
- La model card está redactada íntegramente en chino y no aporta datos de contexto, latencia ni tamaño de parámetros del adaptador.
- El repositorio no tiene descargas ni likes, por lo que no existe validación de la comunidad.
- El autor no ha publicado datos de contexto máximo ni de cuantizaciones alternativas del adaptador.
- La base se distribuye por separado y su versión exacta debe fijarse por revisión; una base distinta puede invalidar los resultados de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmtsoul/navigator-4b-v2-mlx
- Base MLX 4-bit (revision fijada): https://huggingface.co/mlx-community/Qwen3.5-4B-4bit/tree/0e7ffd5c629ef7719d4cbc04069232580bfa9d9c
- Sitio del autor: https://pmtsoul.com
- Repositorio de referencia para routes.json: incluido en el paquete del modelo en Hugging Face (no se ha aportado URL directa)
- Paper: no disponible
- Demo: no disponible
- Blog del autor: no disponible
