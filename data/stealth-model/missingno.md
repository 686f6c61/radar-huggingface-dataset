# stealth-model/missingno

## Resumen

MISSINGNO. es el nombre de un checkpoint publicado por Stealth Models que, segun su propia model card, corresponde a Beam 1.0, el modelo de Reflection AI con pesos abiertos bajo licencia Apache 2.0. El repositorio aloja exclusivamente cuantizaciones GGUF del modelo base `reflection/Beam-1.0-501B-A23B`, un transformer de tipo mezcla de expertos (MoE) con 501.267.612.352 parametros totales y 23.000 millones de parametros activos por token, segun la nomenclatura A23B del identificador.

El modelo esta orientado a generacion de texto con enfasis en codigo, razonamiento y uso de herramientas (tool calling), incluyendo llamadas paralelas. Su ventana de contexto declarada es de 262.144 tokens y, en las pruebas del publicador, alcanza unos 846 tokens por segundo. La relevancia actual del repositorio es practica: ofrece una via de despliegue del modelo de 501B en hardware de gama alta pero no de centro de datos, mediante cuantizacion agresiva IQ2_XXS y offload de las capas de expertos a memoria del sistema.

El repositorio tiene un volumen de descargas bajo (32 en el momento de la consulta) y una unica reaccion, lo que sugiere una distribucion reciente y poco difundida. La fecha de creacion registrada es el 28 de octubre de 2026 y la ultima actualizacion el 4 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 501.267.612.352 |
| Parametros activos | 23.000 millones (deducido del identificador A23B del modelo base) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_XXS (unica publicada en el repo, en 4 partes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); el modelo base se distribuye en safetensors |
| Tamano del repositorio | 133,9 GB |
| Entrada | Texto |
| Tool calling | Si, incluidas llamadas paralelas |
| Velocidad declarada | Aproximadamente 846 tok/s en las pruebas del publicador |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de una arquitectura de mezcla de expertos con 501.267.612.352 parametros totales y 23.000 millones activos, pero no detalla el numero de capas, la dimension oculta, el numero de expertos por capa ni el mecanismo de enrutamiento. La model card menciona que el modelo base comparte tokenizer con MiMo-V2.6-Pro, un dato relevante para quienes planifiquen comparaciones o reutilicen plantillas de chat.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. El unico detalle tecnico operativo es la recomendacion de ejecutar con `--jinja` y `-fa on` (flash attention) en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 262.144 tokens.
- Razonamiento y codigo, segun las etiquetas del repositorio (coding, reasoning).
- Uso de herramientas: soporta tool calling y llamadas paralelas, lo que permite orquestar varias funciones en un solo turno.
- Flujos de agente con razonamiento en varios pasos, apoyados por el contexto largo y el tool calling.
- Capacidades multilingues: no disponibles; no se especifica la cobertura de idiomas.
- Capacidades de vision: la model card incluye puntuaciones de "Visual Intelligence" en su benchmark StealthMark, pero el campo de entrada declarado es solo texto, por lo que no se confirma entrada multimodal.
- Modo de razonamiento explicito (thinking): no disponible en la informacion.

## Casos de uso

- Agente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para revisar parches, generar tests y proponer correcciones, combinando tool calling con contexto de repositorio de hasta 262.144 tokens.
- Asistente de refactorizacion sobre codebases grandes: la ventana de contexto permite cargar varios ficheros y el historial de cambios en una sola llamada, reduciendo la perdida de coherencia entre modulos.
- Orquestacion de herramientas empresariales: con llamadas paralelas, puede consultar simultaneamente varias APIs (inventario, facturacion, CRM) y sintetizar la respuesta en un unico turno.
- Analisis de documentos extensos: informes, contratos o expedientes de decenas de miles de tokens se pueden procesar sin troceado agresivo, manteniendo referencias cruzadas dentro del mismo contexto.
- Automatizacion de soporte tecnico de segundo nivel: el modelo puede leer logs extensos junto con la documentacion interna y proponer diagnosticos, usando tool calling para consultar sistemas de monitorizacion.
- Despliegue en hardware de gama alta no-datacenter: con la cuantizacion IQ2_XXS y offload de expertos a RAM, es viable en estaciones de 192 GB o en una GPU de 32 GB con 128 GB de RAM del sistema, lo que permite prototipar agentes localmente sin depender de la nube.
- Generacion de codigo en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede incorporarse a productos comerciales sin las restricciones de licencias tipo community.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los del benchmark propio del publicador (StealthMark 1.8.10) sobre Beam 1.0:

| Metrica | Puntuacion |
|---|---|
| StealthMark (global) | 31,9 |
| General Intelligence | 30,9 |
| Visual Intelligence | 33,8 |
| Beach | 52,4 |
| Foresight | 49,4 |
| Raccoon | 46,3 |
| Selfie | 45,4 |
| Latch | 37,3 |
| Ground Truth | 27,9 |
| Newton's Mirror | 21,7 |
| Mona Lisa | 0,7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden de una evaluacion propietaria del distribuidor y no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM/RAM: la unica cuantizacion publicada, IQ2_XXS, ocupa 134 GB repartidos en 4 ficheros. El publicador la recomienda para maquinas de 192 GB, o para una GPU de 32 GB combinada con 128 GB de RAM del sistema.
- GPU recomendadas: no se especifican modelos concretos; por el perfil de memoria, encajan GPU de 24-48 GB (RTX 4090, A6000, L40S) con offload parcial, y soluciones de mayor capacidad (A100 80 GB, H100) si se busca menor dependencia de la RAM del sistema.
- Viabilidad en GPU de consumo: si, en configuraciones con 32 GB de VRAM o mas y al menos 128 GB de RAM del sistema, manteniendo las capas de expertos en RAM (`--n-cpu-moe 52`). En un Mac de 192 GB de memoria unificada el publicador indica que no es necesario ese ajuste.
- Opciones de despliegue: llama.cpp (llama-server), con `--jinja`, `-fa on` y `-ngl all`. El repositorio esta etiquetado como compatible con endpoints, lo que facilita su integracion en servicios tipo API. Otros motores como vLLM o TGI no se mencionan para esta cuantizacion.
- Rendimiento: aproximadamente 846 tok/s segun las pruebas del publicador. La latencia no se detalla y dependera en gran medida del ancho de banda entre GPU y RAM cuando se aplica offload de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MISSINGNO. / Beam 1.0 (este repo) | 501B totales, 23B activos | 262.144 | Apache 2.0 | GGUF IQ2_XXS | Unica cuantizacion publicada; tool calling con llamadas paralelas |
| reflection/Beam-1.0-501B-A23B | 501B totales, 23B activos | 262.144 | Apache 2.0 | Safetensors | Modelo base sin cuantizar; requiere mucha mas memoria |
| MiMo-V2.6-Pro | no disponible | no disponible | no disponible | no disponible | Comparte tokenizer con Beam 1.0 segun el publicador; comparativa enlazada en la model card |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; las unicas cifras son las de StealthMark, que no se han aplicado a los alternativos.

## Limitaciones y advertencias

- La cuantizacion IQ2_XXS es la mas agresiva de la familia; es esperable una degradacion de calidad respecto a los pesos originales en safetensors, especialmente en tareas de razonamiento y codigo. No se han publicado mediciones de esa perdida.
- Solo existe una variante de cuantizacion publicada; no hay opciones intermedias (Q4, Q5, Q8) para quienes necesiten mayor fidelidad.
- No se documentan sesgos conocidos, composicion del dataset ni procesos de alineamiento, lo que dificulta evaluar riesgos de sesgo y de alucinacion en produccion.
- El modelo puede alucinar, como cualquier LLM; en tareas de codigo o tool calling conviene validar las salidas y las llamadas a funciones antes de ejecutarlas.
- La cobertura de idiomas no esta declarada; no se puede asumir un rendimiento solido en castellano sin evaluacion previa.
- El rendimiento de 846 tok/s corresponde a las pruebas del publicador y no especifica hardware ni configuracion exacta; no debe tomarse como garantia.
- El repositorio tiene muy poca traccion (32 descargas, 1 like) y una antiguedad de dias en el momento de la consulta; conviene verificar la integridad de los ficheros y la procedencia antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base en `reflection/Beam-1.0-501B-A23B` por si hubiera terminos adicionales.
- La model card incluye referencias a evaluaciones visuales (Visual Intelligence, Selfie, Mona Lisa) pese a declarar entrada solo de texto; la naturaleza de esas pruebas no esta explicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/missingno
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Sitio del publicador: https://stealthmodels.com/
- Prueba de conteo de tokens: https://stealthmodels.com/missingno#tokenizer
- Comparativa Beam 1.0 frente a MiMo-V2.6-Pro: https://stealthmodels.com/compare/beam-1.0-501b-a23b-vs-mimo-v2.6-pro
- Leaderboard StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
