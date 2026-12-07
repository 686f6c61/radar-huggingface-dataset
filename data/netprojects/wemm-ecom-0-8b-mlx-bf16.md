# netprojects/WeMM-Ecom-0.8B-MLX-bf16

## Resumen

WeMM-Ecom-0.8B-MLX-bf16 es la conversion a formato MLX, en precision bf16, del modelo vision-lenguaje WeMM-Ecom-0.8B desarrollado por Tencent (WeChat Vision) y afinado a partir de Qwen3.5 del equipo Qwen de Alibaba Cloud. El modelo original esta disenado especificamente para tareas de comercio electronico: lectura de imagenes de producto, comparacion de multiples imagenes y comprension de video combinados con texto, en chino e ingles. Esta version concreta la publica NetProjects (Internet Projects Ltd), un tercero no afiliado a Tencent ni a Alibaba, con el objetivo de hacer el modelo ejecutable de forma nativa en Apple Silicon mediante la libreria mlx-vlm.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo multimodal de 853 millones de parametros en hardware de consumo Apple (MacBook con chip M-series), sin necesidad de GPUs dedicadas. El modelo conserva el codificador de vision y los pesos en bf16 sin cuantizar, lo que garantiza una fidelidad del 100% en el siguiente token respecto a los pesos originales de Tencent, a cambio de un mayor consumo de memoria (1,7 GB de pesos, 2,4 GB de pico en pruebas con imagen).

Arquitectonicamente hereda la estructura de Qwen3.5 (transformer multimodal con codificador de vision) e incorpora un modo de razonamiento hibrido: por defecto opera en modo instruct (sin razonamiento explicito) y puede activarse el modo thinking por peticion mediante el parametro `enable_thinking`. La licencia Apache-2.0 facilita su uso comercial, aunque con las advertencias habituales sobre sesgos y alucinaciones en dominios especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basado en Qwen3.5, con codificador de vision incluido |
| Parametros totales | 852.985.920 (aproximadamente 0,85 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); existe build 8-bit del mismo autor |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen3.5, con un codificador de vision integrado que permite procesar imagenes (una o varias) y video junto con texto. La build MLX conserva la arquitectura original sin modificaciones: el tokenizador, la plantilla de chat y los ficheros de procesador son los de Tencent, sin cambios, y el codificador de vision esta incluido en todos los builds. La conversion se realizo con mlx-vlm sobre la revision `b402979` del repositorio original, verificando que todos los ficheros coinciden en tamano y hash SHA-256 con el Hub.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card de esta build remite a la tarjeta original de Tencent para esos detalles. La innovacion tecnica destacable es el modo de razonamiento hibrido: el modo instruct (por defecto) responde directamente, mientras que el modo thinking genera primero un bloque de razonamiento (delimitado por etiquetas think) y despues la respuesta, activable por peticion. Tencent recomienda parametros de muestreo distintos segun el modo (temperatura 0,7 y top_p 0,8 en instruct; temperatura 1,0 y top_p 0,95 en thinking).

## Capacidades

- Generacion de texto y descripcion de imagenes de producto en chino e ingles.
- Comprension de multiples imagenes simultaneas (por ejemplo, comparar dos listados del mismo producto en distintos colores).
- Procesamiento de video combinado con texto.
- Razonamiento hibrido: modo instruct por defecto y modo thinking activable con `enable_thinking`.
- Generacion de titulos de producto y puntos de venta a partir de una imagen.
- Comparacion y analisis de diferencias entre listados o variantes de producto.
- Respuesta a preguntas sobre atributos de producto (color, precio, categoria).
- Soporte de API compatible con OpenAI mediante `mlx_vlm.server`.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion automatica de fichas de producto: a partir de una imagen, el modelo produce un titulo corto y tres puntos de venta, tal como se muestra en el ejemplo oficial de la model card, agilizando la creacion de catalogos en plataformas de comercio electronico.
- Comparacion de listados duplicados: el modelo puede recibir dos imagenes y determinar si representan el mismo producto y en que difieren, util para moderacion o deduplicacion de inventario.
- Enriquecimiento de catalogos multilingues: al soportar chino e ingles, permite generar descripciones en ambos idiomas para mercados internacionales sin reentrenamiento.
- Analisis de videos de producto: la capacidad de video permite extraer descripciones o atributos de demostraciones y unboxings grabados.
- Asistencia en atencion al cliente: responder consultas sobre color, precio o caracteristicas a partir de la imagen que envia el usuario, en un entorno de chat compatible con la API de OpenAI.
- Prototipado en Mac: investigadores y desarrolladores pueden probar el modelo localmente en un MacBook con chip M-series (pico de 2,4 GB con imagen) antes de desplegarlo en produccion.
- Verificacion de calidad de imagenes de catalogo: comprobar que la imagen corresponde al producto descrito y detectar discrepancias de color o presentacion.

## Benchmarks y rendimiento

La model card de esta build remite a las tablas de benchmarks de la tarjeta original de Tencent (comparativas de comercio electronico y generales, en modo instruct y thinking), presentadas como imagenes, pero no se incluyen los valores numericos en la informacion disponible. No se han publicado cifras concretas de MMLU, HumanEval, GSM8K u otros benchmarks en el texto proporcionado.

Lo que si se documenta es la fidelidad de la conversion respecto a los pesos originales de Tencent:

| Metrica | Build 8-bit | Build bf16 (esta) |
|---|---|---|
| Mismo siguiente token que el original bf16 | 99,4% | 100,0% |
| KL media frente al original | 0,0018 | 0,0000 |
| Tamano | 1,0 GB | 1,7 GB |
| Memoria pico en prueba con imagen | 1,8 GB | 2,4 GB |

Las pruebas se realizaron en un MacBook Pro M5 Max (128 GB) el 25 de noviembre de 2026, con mlx 0.32.4 y mlx-vlm 0.7.11, sobre 10 prompts cortos en ingles y chino (4 con thinking activado y 6 desactivado) y 355 posiciones forzadas por el profesor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,7 GB para los pesos en bf16; 2,4 GB de pico en prueba con imagen. La build 8-bit reduce el pico a 1,8 GB.
- Hardware objetivo: Apple Silicon (chips M-series). Las pruebas oficiales se hicieron en un MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con chip M-series con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para margen.
- No esta pensado para GPUs NVIDIA (A100, H100, RTX 4090): el formato MLX es especifico de Apple Silicon; para esas GPUs habria que usar los pesos originales de Tencent.
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate`), servidor `mlx_vlm.server` con API compatible con OpenAI, y mencion de lm-studio y mlx-lm en las etiquetas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-0.8B-MLX-bf16 (esta build) | 0,85 B | no disponible | zh, en | Apache-2.0 | Hugging Face, formato MLX |
| WeMM-Ecom-0.8B (original Tencent) | 0,85 B | no disponible | zh, en | Apache-2.0 | Hugging Face, pesos originales |
| WeMM-Ecom-0.8B-MLX-8bit (mismo autor) | 0,85 B | no disponible | zh, en | Apache-2.0 | Hugging Face, 1,0 GB, 99,4% fidelidad |
| Qwen3.5 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa disponible es la fidelidad de las builds MLX frente a los pesos originales de Tencent.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar especializado en comercio electronico y entrenado principalmente en chino e ingles, puede presentar sesgos culturales o de dominio.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar atributos de producto (precios, colores, especificaciones) no presentes en la imagen; conviene validar las salidas en produccion.
- Limitaciones de idioma: solo chino e ingles declarados; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no disponible, lo que dificulta planificar conversaciones o catalogos de gran tamano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el fichero LICENSE es el de Tencent, con su seccion de terceros para Qwen3.5 (Alibaba Cloud, Apache-2.0); conviene revisarlo antes de redistribuir.
- Esta build es una conversion de un tercero (NetProjects), no afiliada a Tencent ni a Alibaba; para produccion critica se recomienda contrastar con los pesos originales.
- Formato MLX: no es portable a GPUs NVIDIA ni a entornos CUDA sin conversion adicional.
- El modo thinking consume mas tokens (hasta 4096 en el ejemplo oficial) y aumenta la latencia; en modo instruct la calidad de razonamiento puede ser menor en tareas complejas.

## Enlaces

- Repositorio de esta build: https://huggingface.co/netprojects/WeMM-Ecom-0.8B-MLX-bf16
- Modelo original de Tencent: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Build 8-bit recomendada: https://huggingface.co/netprojects/WeMM-Ecom-0.8B-MLX-8bit
- Perfil del autor de la conversion: https://huggingface.co/netprojects
- Sitio del autor de la conversion: https://netprojects.com
- Libreria mlx-vlm: no disponible como enlace directo en la informacion proporcionada
