# UGREENDEV/RK182X-LLM-Youtu-LLM-2B

## Resumen

UGREENDEV/RK182X-LLM-Youtu-LLM-2B es una distribucion en formato RKNN del modelo Youtu-LLM-2B de Tencent YouTu Research, convertido para ejecutarse sobre el chip NPU RK1828 de Rockchip. El repositorio no contiene los pesos originales en safetensors, sino un paquete listo para desplegar en hardware embebido con RKNN Runtime v1.1.0, cuantizado a w4a16 y configurado para usar 8 nucleos NPU con una longitud de contexto de 11.264 tokens y KVCache en fp16.

El modelo base es un LLM de 2.000 millones de parametros orientado a generacion de texto conversacional. La relevancia de este repositorio radica en que permite ejecutar un LLM de ese tamano en un SoC con NPU dedicada (RK1828), un escenario habitual en dispositivos de borde, set-top boxes, routers, camaras inteligentes o equipos industriales donde no hay GPU ni capacidad para servir modelos en la nube.

El paquete ocupa 1,8 GB e incluye el directorio de configuracion `Youtu-LLM-2B-w4a16-8-11264`, ficheros de licencia y sumas SHA-256 para verificar la integridad de la descarga. El repo tiene 163 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Youtu-LLM-2B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 2B (2.000 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 11.264 tokens (configuracion `w4a16-8-11264`) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | other (Youtu-LLM License, con terminos adicionales de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (paquete para RKNN Runtime v1.1.0); no se distribuyen safetensors ni GGUF en este repo |
| Runtime | RKNN Runtime v1.1.0 |
| Chips soportados | RK1828 |
| Nucleos NPU | 8 |
| Tamano del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Youtu-LLM-2B: no se indica si usa atencion completa, atencion lineal, GQA, ni detalles de la capa de embeddings o del tokenizador. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o SFT.

Lo que si documenta este repositorio es el proceso de conversion y despliegue: el modelo original de Tencent YouTu Research se ha convertido a formato RKNN mediante RKNN Toolkit y se ha cuantizado a w4a16 para ejecutarse en 8 nucleos NPU del chip RK1828. La configuracion seleccionada fija el contexto en 11.264 tokens y mantiene la KVCache en fp16, lo que equilibra huella de memoria y precision de la atencion. El repositorio incluye un fichero `config.json` con el manifiesto de ficheros y un `SHA256SUMS` para validar la integridad antes del despliegue.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno, con hasta 11.264 tokens de contexto.
- Razonamiento y respuesta a instrucciones propias de un LLM de 2B parametros.
- Ejecucion local en NPU RK1828 sin depender de GPU ni de servicios en la nube.
- Integracion con el runtime RKNN v1.1.0 y con el driver correspondiente del chip.
- Soporte de KVCache en fp16 para mantener precision en la atencion durante conversaciones largas.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Cobertura multilingue: no disponible; no se especifican idiomas soportados.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo puede gestionar dialogos multi-turno con hasta 11.264 tokens de contexto en un SoC RK1828, lo que permite integrar un asistente local en routers, set-top boxes o equipos industriales sin conexion a la nube.
- Automatizacion de atencion al cliente en kioscos o terminales fisicos: al ejecutarse en NPU local, se elimina la latencia de red y se mantienen los datos del usuario en el dispositivo, algo critico en entornos con requisitos de privacidad.
- Generacion de texto en herramientas de accesibilidad: por ejemplo, resumen de documentos o transcripciones en un dispositivo empotrado con RK1828, aprovechando la ventana de 11k tokens para procesar textos largos en una sola pasada.
- Procesamiento de lenguaje natural en camaras o sensores inteligentes: descripcion de eventos, generacion de alertas en lenguaje natural o clasificacion de incidencias a partir de registros textuales, todo en local.
- Prototipado de aplicaciones de IA en hardware Rockchip: el paquete RKNN listo para usar permite validar cargas de trabajo de LLM en NPU antes de invertir en infraestructura GPU o cloud.
- Educacion e investigacion en sistemas embebidos: util para estudiar tecnicas de cuantizacion w4a16, gestion de KVCache en fp16 y despliegue de LLM en NPU con RKNN Runtime.
- Asistencia offline en entornos sin conectividad: equipos de campo, vehiculos o instalaciones remotas donde un LLM local de 2B cubre tareas de resumen, extraccion de informacion o generacion de respuestas basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput en RK1828.

## Requisitos de hardware

- Hardware obligatorio: chip Rockchip RK1828 con NPU; el paquete no esta pensado para ejecutarse en GPU ni CPU generica.
- Runtime: RKNN Runtime v1.1.0 y driver compatible; verificar la version en el dispositivo con `rknn-smi -v` antes de ejecutar.
- Nucleos NPU: la configuracion `w4a16-8-11264` esta pensada para 8 nucleos NPU.
- Memoria: el repositorio ocupa 1,8 GB; la huella en ejecucion depende de la KVCache fp16 para 11.264 tokens y del runtime, pero no se proporcionan cifras exactas de VRAM o RAM.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato: el paquete es especifico de RKNN y no se distribuyen pesos GGUF ni safetensors para llama.cpp, vLLM, Ollama o TGI.
- Opciones de despliegue: RKNN Runtime v1.1.0 sobre RK1828; no se documentan otras rutas de despliegue en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-Youtu-LLM-2B (este) | 2B | 11.264 | RKNN (w4a16) | other (Youtu-LLM License) | NPU RK1828 |
| Tencent-YouTu-Research/Youtu-LLM-2B (modelo base) | 2B | no disponible | safetensors (presumible, no confirmado) | Youtu-LLM License | GPU/CPU generica |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | safetensors, GGUF | Apache 2.0 | GPU/CPU |
| Llama 3.2 1B Instruct | 1B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | GPU/CPU |

La comparativa con modelos de proposito general es solo orientativa: este repositorio no compite en la misma categoria de despliegue, ya que su unico formato distribuido es RKNN para RK1828. Para ejecucion en GPU o CPU habria que acudir al modelo base Youtu-LLM-2B o a alternativas como Qwen2.5-1.5B-Instruct o Llama 3.2 1B Instruct, con contextos mucho mayores y licencias mas permisivas en el caso de Qwen.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en RK1828 con RKNN Runtime v1.1.0 y driver compatible; no es portable a GPU, CPU ni a otros chips Rockchip sin reconversion.
- La cuantizacion w4a16 puede degradar la calidad de generacion frente al modelo base en fp16/bf16; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Licencia "other": el uso esta sujeto a la Youtu-LLM License del modelo base, ademas de los terminos de RKNN Toolkit y RKNN Runtime; es necesario revisar `LICENSE` y `Notice` antes de un uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un modelo de 2B, es esperable una capacidad de razonamiento limitada en tareas complejas.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso; no asumir su disponibilidad en produccion.
- El contexto maximo es de 11.264 tokens, inferior al de muchos LLM contemporaneos; conversaciones o documentos mas largos requieren truncado o estrategias de resumen.
- Verificar la integridad con `sha256sum -c SHA256SUMS` antes de desplegar; el repositorio incluye checksums precisamente para detectar descargas corruptas.
- El repositorio tiene muy poca traccion (163 descargas, 0 likes) y no hay evidencia publica de uso en produccion; conviene validar el comportamiento en el dispositivo objetivo antes de adoptarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Youtu-LLM-2B
- Modelo base en ModelScope: https://modelscope.cn/models/Tencent-YouTu-Research/Youtu-LLM-2B
- Documentacion de la configuracion (ingles): `Youtu-LLM-2B-w4a16-8-11264/README.md` dentro del repositorio
- Documentacion de la configuracion (chino): `Youtu-LLM-2B-w4a16-8-11264/README_CN.md` dentro del repositorio
- Licencia: `LICENSE` en la raiz del repositorio
- Atribucion y requisitos de uso: `Notice` en la raiz del repositorio
