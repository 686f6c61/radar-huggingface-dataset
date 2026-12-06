# webbrain-one/ling3-tr-tiny-pruned-hukuk-v2-MLX-4bit

## Resumen

Ling3-TR-Tiny-Pruned-Hukuk v2 (MLX 4-bit) es una cuantizacion en 4 bits para Apple Silicon del modelo juridico turco de la familia Ling, desarrollado por webbrain-one. Se trata de un modelo derivado de inclusionAI/Ling-3.0-tiny, podado y adaptado al turco, con 80 expertos por capa y unos 5.300 millones de parametros totales de los que aproximadamente 1.300 millones estan activos por token. Esta version concreta emplea la libreria MLX y esta pensada para ejecutarse localmente en Macs con chip Apple Silicon dentro de la aplicacion de escritorio PekBilen.

El modelo resuelve el problema de disponer de un asistente juridico en turco que quepa en memoria reducida y funcione sin conexion. La version v2 se ha afinado con el mismo conjunto de datos que la variante Qwen 3.5 9B v2 (`webbrain-one/hukuk-dataset-v2`, 6.013 ejemplos) y con el formato de prompt propio de la aplicacion, eliminando las lineas de planificacion porque la aplicacion ejecuta Ling sin modo de razonamiento. Los pesos son identicos a los de la version GGUF del mismo modelo.

Su relevancia actual reside en que demuestra que un modelo hibrido con mezcla de expertos, podado y cuantizado a 4 bits, puede igualar en tareas de aplicacion a un modelo denso casi el doble de grande con el razonamiento desactivado, a costa de perder parte del conocimiento memorizado de derecho turco. La licencia es propietaria y privada, lo que restringe severamente su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (transformer con mezcla de expertos, 80 expertos por capa) |
| Parametros totales | 5.287.033.168 |
| Parametros activos | aproximadamente 1.300 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, grupo de 64 (MLX); existe version GGUF IQ4_XS |
| Idiomas soportados | turco (tr) |
| Licencia | proprietary-private (license: other, todos los derechos reservados) |
| Formato de pesos | safetensors (MLX), GGUF en la variante homonima |

## Arquitectura y entrenamiento

El modelo parte de inclusionAI/Ling-3.0-tiny, una arquitectura hibrida con mezcla de expertos de 80 expertos por capa, que fue podada y adaptada al turco para dar lugar a `webbrain-one/ling3-turkish-tiny-pruned`. Sobre esa base, la version v2 incorpora un ajuste fino con LoRA por experto (rango 32, alfa 32) aplicado a todas las capas lineales, con la perdida calculada unicamente sobre los tokens del asistente, tasa de aprendizaje 1e-4, una epoca y una longitud maxima de 12.288 tokens. El conjunto de entrenamiento es `webbrain-one/hukuk-dataset-v2`, con 6.013 ejemplos en el formato de prompt propio de la aplicacion y validados por los verificadores de la misma.

La cuantizacion se realizo con mlx-lm 0.32.2 en 4 bits affine con grupo de 64, la misma configuracion que el paquete MLX de la version v1. El archivo `config.json` declara `model_type: bailing_hybrid` y `rope_scaling: null` para la implementacion en mlx-lm. Los archivos `.py` incluidos solo sirven para compatibilidad con transformers y MLX no los ejecuta. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en turco orientada al dominio juridico.
- Respuesta a preguntas de legislacion turca (por ejemplo, condiciones del exceso de dificultad en la ejecucion segun el articulo 138 del Codigo de Obligaciones turco).
- Ejecucion de tareas de aplicacion con un unico turno de llamada (139 tareas evaluadas en el benchmark del autor).
- Funcionamiento sin modo de razonamiento: la aplicacion invoca el modelo con `enable_thinking=False` y las lineas de planificacion fueron eliminadas del entrenamiento.
- Inferencia local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Asistencia juridica de escritorio en turco: la aplicacion PekBilen usa el modelo para responder consultas sobre legislacion turca en local, sin enviar datos a la nube, gracias a su tamano reducido y a la cuantizacion de 4 bits.
- Consulta de articulos concretos del Codigo de Obligaciones: el modelo responde a preguntas como las condiciones del articulo 138, adecuado por el ajuste fino sobre el corpus `hukuk-dataset-v2`.
- Resumen y explicacion de decisiones judiciales recientes: la evaluacion del autor incluye 20 decisiones actuales no vistas en entrenamiento, lo que indica capacidad de trabajar con textos juridicos nuevos.
- Integracion en flujos de atencion al ciudadano: al ser un modelo conversacional de un solo turno y bajo consumo, puede gestionar respuestas acotadas en formularios o chats de orientacion legal.
- Prototipado de herramientas juridicas offline: desarrolladores que necesiten un modelo turco de dominio legal en un Mac pueden cargarlo con mlx-lm y validar ideas sin infraestructura de servidor.
- Filtrado y clasificacion de consultas legales: la respuesta controlada y el formato de prompt fijo permiten usarlo como primer nivel de triaje antes de derivar a un profesional.
- Educacion y formacion juridica: sirve para generar explicaciones de conceptos del derecho turco con la advertencia de que las salidas deben verificarse en la fuente primaria.

## Benchmarks y rendimiento

Las mediciones se realizaron con los mismos pesos en su version GGUF (IQ4_XS, llama.cpp b11724, razonamiento desactivado); el paquete MLX no se midio por separado en tareas de aplicacion.

| Metrica | Ling v1 | Ling v2 | Qwen 3.5 9B v2.1 (sin razonamiento) |
|---|---:|---:|---:|
| Tareas de aplicacion | 67 / 139 | 99 | 97 |
| Preguntas de legislacion | 36 / 40 | 33 | 38 |
| TRLawBench (97 preguntas OSYM) | 30 | 23 | 47 |
| HukukBERT cloze (acc / acc_norm / MCQ conversacional) | 50,8 / 49,3 / 62,7 | 40,8 / 42,5 / 56,3 | 73,6 / 71,1 / no disponible |

Ling v2 supera claramente a v1 en tareas de aplicacion y se situa al nivel de Qwen 3.5 9B v2.1 sin razonamiento, pero pierde parte del conocimiento memorizado de derecho turco (cloze y TRLawBench).

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 3,7 GB, por lo que se necesita algo mas de 4 GB de memoria libre para cargar los pesos en 4 bits.
- GPU recomendadas: no aplica GPU dedicada; el modelo esta disenado para Apple Silicon con el motor MLX.
- Cabe en Macs consumer con chip Apple Silicon (series M1, M2, M3 y M4) con al menos 8 GB de memoria unificada; 16 GB o mas deja margen para el contexto y el resto del sistema.
- Opciones de despliegue: mlx-lm 0.32.2 (requerido por la model card); la variante GGUF permite llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling3-TR-Tiny-Pruned-Hukuk v2 (MLX 4-bit) | 5,3 B totales, ~1,3 B activos | no disponible | 99/139 tareas de aplicacion; 33/40 legislacion | proprietary-private | Hugging Face, requiere autorizacion |
| Qwen 3.5 9B v2.1 | 9 B (denso, segun denominacion) | no disponible | 97/139 tareas de aplicacion; 38/40 legislacion; 47 TRLawBench | no disponible | no disponible en la informacion |
| Ling v1 (Hukuk) | 5,3 B totales, ~1,3 B activos | no disponible | 67/139 tareas de aplicacion; 36/40 legislacion | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Modelo pequeno con aproximadamente 1.300 millones de parametros activos por token: el propio autor advierte que las salidas no sustituyen un dictamen juridico y deben verificarse en la fuente primaria.
- Perdida de conocimiento memorizado respecto a v1 en pruebas de cloze y TRLawBench (40,8 frente a 50,8 en exactitud de cloze), lo que indica menor cobertura de derecho turco en preguntas cerradas.
- Licencia propietaria y privada: prohibida la copia, distribucion, comparticion con terceros y republicacion comercial o en entornos de codigo abierto sin permiso escrito y explicito de webbrain-one.
- Solo soporta turco; no hay capacidades multilingues documentadas.
- Longitud de contexto no especificada, lo que impide planificar casos con documentos largos.
- Disenado para ejecutarse sin modo de razonamiento; no se debe esperar razonamiento multi-paso explicito.
- Las metricas publicadas corresponden a la version GGUF, no al paquete MLX.
- Riesgo de alucinacion inherente a los modelos de lenguaje en dominio juridico; no se documentan sesgos especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/ling3-tr-tiny-pruned-hukuk-v2-MLX-4bit
- Modelo base: https://huggingface.co/webbrain-one/ling3-turkish-tiny-pruned
- Version GGUF: https://huggingface.co/webbrain-one/ling3-tr-tiny-pruned-hukuk-v2-GGUF
- Conjunto de datos de entrenamiento: https://huggingface.co/webbrain-one/hukuk-dataset-v2
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Sitio del autor: https://webbrain.one/
