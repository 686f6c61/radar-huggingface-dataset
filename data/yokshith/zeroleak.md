# YOKSHITH/zeroleak

## Resumen

ZeroLeak es un adaptador LoRA de deteccion de informacion personal y secretos, afinado sobre el modelo base Qwen/Qwen3.5-2B y publicado por el usuario YOKSHITH. Su proposito es identificar spans sensibles (datos personales, credenciales, identificadores) en texto libre y devolverlos tipados segun una taxonomia de 15 categorias, para que una capa determinista en Python pueda enmascararlos con marcadores reversibles antes de enviar el texto a un servicio de IA en la nube.

El modelo no se distribuye como clasificador autonomo: forma parte de una pipeline que combina regex con validacion de checksums, un filtro de politicas y enmascarado por offsets. La deteccion se apoya en un modelo de 2B parametros afinado con LoRA (r=16, alpha=32, modulos all-linear, 3 epocas) y se publica como GGUF cuantizado Q4_K_M de aproximadamente 1,3 GB para inferencia en CPU con llama.cpp.

Es relevante porque aborda un problema practico de privacidad en flujos de trabajo con LLM en la nube, con un enfoque de defensa en profundidad (modelo + reglas + filtros) y con datos de entrenamiento enteramente sinteticos, lo que evita exponer informacion personal real durante el desarrollo. El soporte declarado cubre ingles, hindi y telugu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-2B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (modelo base de 2B; el adaptador LoRA usa r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~1,3 GB) |
| Idiomas soportados | Ingles, hindi, telugu |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros, y se afina mediante LoRA con rango 16, alpha 32 y modulos all-linear durante 3 epocas usando Adaption AutoScientist. El adaptador se fusiona en el modelo base y se cuantiza a GGUF Q4_K_M para ejecucion en CPU con llama.cpp. La tarea formulada es de extraccion de spans: dado un fragmento de texto, el modelo devuelve un JSON con la estructura `{"spans":[{"text":..., "type":...}]}` tipado contra una taxonomia de 15 categorias.

El conjunto de entrenamiento consta de 5.000 filas sinteticas generadas por plantillas y combinaciones de personas ficticias (nombres indios, empresas, direcciones e identificadores con formato valido pero inexistentes, como Aadhaar y PAN con checksums correctos), mas 1.390 filas procedentes de la pipeline Adaptive Data de Adaption con traducciones y localizaciones a hindi, telugu e ingles indio, tras descartar 1.811 filas que no superaron los controles de calidad. Se incluyen negativos dificiles deliberados (valores de relleno como `YOUR_API_KEY_HERE`, figuras publicas, nombres de variables de entorno, direcciones localhost y frases cuasi-identificativas) etiquetados como no privados, para ensenar al modelo que no debe enmascarar. No se empleo ningun dato personal real.

## Capacidades

- Deteccion de spans de informacion personal y secretos en texto libre, con tipado segun una taxonomia de 15 categorias.
- Salida estructurada en JSON con offsets y tipo por span.
- Discriminacion de negativos dificiles: valores de relleno, figuras publicas, variables de entorno y direcciones locales no se marcan como privados.
- Cobertura multilingue en ingles, hindi y telugu, incluyendo texto con cambio de codigo (code-switching) indio-ingles.
- Integracion con una capa determinista de regex y checksums (Verhoeff para Aadhaar, Luhn para tarjetas) que se fusiona con la salida del modelo.
- Enmascarado reversible mediante marcadores como `«PERSON_1»` y restauracion posterior de los valores reales en la respuesta del modelo remoto.
- No dispone de tool calling, modo de razonamiento explicito ni capacidades de vision o audio segun la informacion disponible.

## Casos de uso

- Saneamiento previo de prompts hacia servicios de IA en la nube: el usuario ejecuta ZeroLeak en local antes de pegar registros de chat, correos o notas, de modo que el texto enviado al proveedor contiene marcadores en lugar de valores reales y la respuesta se restaura despues. Es adecuado porque la pipeline combina modelo y regex para reducir fugas.
- Proteccion de ficheros `.env` y logs en flujos de depuracion asistida: el modelo detecta claves de API, tokens y contrasenas en cadenas de conexion antes de compartirlas con un asistente, y la capa de checksums y patrones cubre credenciales con formatos conocidos.
- Anonimizacion de notas medicas o facturas para consulta a un LLM: el modelo identifica nombres, direcciones e identificadores fiscales en textos administrativos y los sustituye por marcadores, permitiendo resumir o clasificar documentos sin exponer datos del paciente o cliente.
- Procesamiento de conversaciones de atencion al cliente con PII: los historiales de chat se filtran antes de pasarlos a un modelo mayor para analisis de sentimiento o generacion de respuestas, evitando que telefonos, correos o numeros de tarjeta salgan del entorno local.
- Cobertura de mercados indios con texto code-switched: el soporte de hindi, telugu e ingles indio permite filtrar comunicaciones reales de usuarios de esas regiones, incluyendo identificadores como Aadhaar o PAN con validacion de checksum.
- Auditoria de conjuntos de datos antes de publicarlos o compartirlos: el modelo puede ejecutarse sobre lotes de texto para localizar spans sensibles y revisarlos manualmente antes de liberar el dataset, con la salvedad de que no sustituye la revision humana en documentos regulados.
- Filtrado en pipelines de CI/CD o herramientas internas: al ejecutarse en CPU con llama.cpp sobre un GGUF de ~1,3 GB, puede integrarse como paso previo en scripts de exportacion de logs o de generacion de informes sin requerir GPU.

## Benchmarks y rendimiento

Las metricas publicadas corresponden a la pipeline completa (modelo + regex + filtros), no al modelo aislado, y se midieron en modo de politica estricta con coincidencia por contencion. El conjunto sintetico congelado tiene 300 casos y el conjunto manuscrito de comprobacion real tiene 198 casos.

| Conjunto | Metrica | Valor |
|---|---|---|
| Test sintetico congelado (300 casos) | macro-F1 | 0,994 |
| Test sintetico congelado | Elementos criticos filtrados | 0 de 251 (cota superior del 95% ~1,2%) |
| Test sintetico congelado | Textos limpios enmascarados por error | 0 de 120 |
| Test sintetico congelado, por split | test_id / test_ood / test_adversarial | 1,000 / 0,982 / 0,971 |
| Conjunto manuscrito real (198 casos) | macro-F1 | 0,717 |
| Conjunto manuscrito real | Elementos criticos filtrados | 3 de 75 (4,0%) |
| Conjunto manuscrito real | Textos limpios enmascarados por error | 0 de 59 |

Las cifras del conjunto sintetico son posteriores a una correccion informada por el test (una regla regex para etiquetas PAN escritas con espacios). Las del conjunto manuscrito son posteriores a dos correcciones de errores reales (truncado de contrasenas con `@` literal y ausencia de patron para secretos `whsec_`); la tasa de fuga critica paso del 6,67% (5/75) al 4,0% (3/75), y los tres fallos restantes no se consideran fugas reales segun la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el formato publicado; el GGUF Q4_K_M ocupa aproximadamente 1,3 GB y esta pensado para inferencia en CPU con llama.cpp.
- GPU recomendadas: no disponible. El autor indica ejecucion offline en un portatil convencional.
- Cabe en GPU consumer: si, en principio cualquier GPU con al menos ~2 GB de VRAM libres para el GGUF Q4_K_M, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp con el GGUF Q4_K_M; el repositorio incluye pesos safetensors para uso con frameworks compatibles con Qwen3, aunque no se detallan otros servidores como vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada para establecer una comparativa cuantitativa. A nivel estructural, la comparacion cualitativa es la siguiente:

| Aspecto | ZeroLeak | Clasificadores PII basados en regex | Modelos generales tipo Qwen3.5-2B sin afinar |
|---|---|---|---|
| Enfoque | LoRA sobre Qwen3.5-2B + pipeline regex/checksums | Solo reglas y diccionarios | Generacion general |
| Parametros | Base 2B, adaptador LoRA fusionado | No aplica | 2B |
| Contexto | No disponible | No aplica | No disponible |
| Idiomas | Ingles, hindi, telugu | Depende de las reglas | Multilingue |
| Licencia | Apache-2.0 | Variable | Apache-2.0 |
| Disponibilidad | GGUF Q4_K_M y safetensors en Hugging Face | Variable | Hugging Face |

## Limitaciones y advertencias

- El modelo no debe usarse como clasificador autonomo fuera de la pipeline ZeroLeak; su salida pasa siempre por filtros de politica y por el escaneo independiente de regex y checksums.
- No sustituye la revision humana en documentos regulados o legales.
- El conjunto manuscrito real muestra una caida notable de rendimiento frente al sintetico (macro-F1 de 0,717 frente a 0,994), lo que indica riesgo de generalizacion a textos reales fuera de la distribucion de entrenamiento.
- Los datos de entrenamiento son enteramente sinteticos y estan centrados en formatos indios (Aadhaar, PAN) y en ingles, hindi y telugu; la cobertura de otros paises e idiomas no esta garantizada.
- Los identificadores con checksum se generan con formato valido pero ficticio, por lo que el comportamiento ante identificadores reales de otros formatos no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del mismo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o estar en proceso de subida; conviene comprobarlo antes de integrarlo.
- No hay informacion sobre sesgos linguisticos, tasas de alucinacion en la salida JSON ni comportamiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YOKSHITH/zeroleak
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
