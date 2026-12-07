# netprojects/WeMM-Ecom-4B-MLX-4bit

## Resumen

WeMM-Ecom-4B es un modelo de vision-lenguaje especializado en comercio electronico desarrollado por Tencent WeChat Vision, afinado a partir de Qwen3.5. Este repositorio concreto es una conversion no oficial a MLX de 4 bits realizada por NetProjects, pensada para ejecutar el modelo en Apple Silicon con la libreria mlx-vlm. El modelo procesa imagenes de producto, multiples imagenes simultaneas y video junto con texto, en chino e ingles, e incorpora modo de razonamiento hibrido activado por defecto y desactivable por peticion.

La relevancia de esta build radica en que reduce el modelo original de bf16 a 3,0 GB de pesos, lo que permite ejecutarlo en Macs con memoria unificada modesta, a costa de una fidelidad del 93,6% en el siguiente token respecto a los pesos originales y una divergencia KL media de 0,0572. NetProjects publica tambien una build de 8 bits (5,1 GB) que recomienda como opcion principal por su mayor fidelidad (98,9% de coincidencia, KL 0,0008).

El modelo base cuenta con 4.539.265.536 parametros totales y arquitectura Qwen3.5, con codificador visual incluido en la conversion. La licencia es Apache-2.0, heredada del modelo original, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (vision-lenguaje, transformer multimodal con codificador visual) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afina, group size 64 (esta build); existe build de 8 bits del mismo autor |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Tamano del repo | 3,1 GB (pesos 4 bits: 3,0 GB) |
| Fidelidad vs. original bf16 | 93,6% mismo siguiente token; KL media 0,0572 |
| Memoria pico en prueba de imagen | 3,9 GB |
| Revision del modelo base | 6b89c78 |

## Arquitectura y entrenamiento

El modelo base WeMM-Ecom-4B es un vision-lenguaje construido sobre Qwen3.5, con un codificador visual que procesa imagenes individuales, lotes de varias imagenes y video, combinados con entrada de texto. Tencent lo ha afinado especificamente para tareas de comercio electronico, e incorpora un modo de razonamiento hibrido: el bloque de pensamiento esta activo por defecto y puede desactivarse por peticion mediante el parametro `enable_thinking`, lo que permite alternar entre modo instruct y modo thinking con la misma instancia.

Esta build de NetProjects no reentrena el modelo: convierte los pesos bf16 de Tencent a MLX con cuantizacion afina de 4 bits y group size 64, incluyendo el codificador visual. El tokenizador, la plantilla de chat y los ficheros de procesador son los originales de Tencent sin modificar. La verificacion se realizo el 25 de noviembre de 2026 en un MacBook Pro M5 Max de 128 GB con mlx 0.32.4 y mlx-vlm 0.7.11, comparando 362 posiciones teacher-forced con 10 prompts cortos en ingles y chino. No se dispone de detalles sobre el dataset de entrenamiento, numero de tokens o tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Comprension de imagenes de producto: identificacion de articulo, color, precio y atributos visibles.
- Razonamiento sobre multiples imagenes simultaneas (por ejemplo, comparar dos listados del mismo producto en distintos colores).
- Procesamiento de video junto con texto.
- Generacion de texto en chino e ingles.
- Modo de razonamiento hibrido: thinking activado por defecto, desactivable por peticion con `enable_thinking`.
- Generacion de contenido de comercio electronico: titulos de producto, puntos de venta, descripciones.
- Comparacion y verificacion de listados (misma referencia, diferencias entre variantes).
- Servido mediante API compatible con OpenAI a traves de `mlx_vlm.server`.
- Soporte de integracion con LM Studio y mlx-lm segun los tags del repositorio.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion automatica de fichas de producto: a partir de una foto, el modelo produce titulo y tres puntos de venta en una sola llamada con thinking desactivado, usando los parametros de muestreo recomendados (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5).
- Deduplicacion de catalogo: comparar dos imagenes de listados para determinar si corresponden al mismo producto y que diferencias presentan, aprovechando el soporte de multiples imagenes por peticion.
- Control de calidad de variantes: verificar que una imagen de variante (por ejemplo, camiseta en verde) coincide con la referencia esperada y detectar discrepancias de color o atributos.
- Extraccion de atributos para motores de busqueda: leer precio, color y categoria de una imagen y volcar esos campos en un indice de busqueda o en un ERP.
- Analisis de video de producto: procesar clips de demostracion o unboxing para generar resumenes textuales o descripciones en chino e ingles.
- Asistencia en atencion al cliente de e-commerce: responder consultas sobre productos adjuntando imagenes, con razonamiento activado para comparaciones complejas y desactivado para respuestas rapidas.
- Localizacion de contenido entre chino e ingles: generar titulos y descripciones en ambos idiomas para mercados distintos a partir de la misma imagen.
- Prototipado en local en Apple Silicon: validar flujos multimodales en un Mac antes de desplegar la version bf16 en servidor, gracias a los 3,9 GB de memoria pico.

## Benchmarks y rendimiento

La model card de esta build remite a las tablas de benchmarks de Tencent en la model card original, presentadas como imagenes (comparativas de e-commerce y generales, en modo instruct y thinking). No se incluyen cifras numericas en texto en la informacion proporcionada, por lo que no se reproducen valores concretos.

| Metrica de la conversion | 4 bits | 8 bits |
|---|---|---|
| Mismo siguiente token vs. bf16 original | 93,6% | 98,9% |
| KL media vs. bf16 original | 0,0572 | 0,0008 |
| Tamano de pesos | 3,0 GB | 5,1 GB |
| Memoria pico en prueba de imagen | 3,9 GB | 5,8 GB |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta build cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,9 GB de pico en prueba de imagen para la build de 4 bits; 5,8 GB para la de 8 bits.
- Hardware de referencia de la verificacion: MacBook Pro con chip M5 Max y 128 GB de memoria unificada.
- Cabe en GPU de consumo Apple Silicon con memoria unificada moderada; el requisito real es la memoria compartida del SoC, no VRAM dedicada.
- No esta pensado para GPUs NVIDIA: la build es exclusivamente MLX (Apple Silicon).
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate` y API Python), `mlx_vlm.server` con API compatible con OpenAI, LM Studio.
- Version minima de libreria: mlx-vlm >= 0.7.11; probado con mlx 0.32.4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/WeMM-Ecom-4B-MLX-4bit | 4,54 B | no disponible | 4 bits MLX | Apache-2.0 | Hugging Face |
| netprojects/WeMM-Ecom-4B-MLX-8bit | 4,54 B | no disponible | 8 bits MLX | Apache-2.0 | Hugging Face |
| tencent/WeMM-Ecom-4B | 4,54 B | no disponible | bf16 | Apache-2.0 | Hugging Face |

Las tres variantes comparten arquitectura y capacidades; difieren en precision, tamano y fidelidad respecto a los pesos originales. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad en 4 bits: solo el 93,6% de coincidencia en el siguiente token y KL media de 0,0572 frente al bf16 original; para tareas sensibles se recomienda la build de 8 bits.
- Idiomas limitados a chino e ingles; no se documenta soporte de castellano.
- Especializacion en comercio electronico: el rendimiento en dominios generales puede ser inferior al de modelos de proposito general del mismo tamano.
- Riesgo de alucinacion en la lectura de atributos de imagen (precios, textos pequenos) no cuantificado en la informacion disponible.
- Exclusiva para Apple Silicon: no ejecutable en CUDA ni en CPU generica mediante esta build.
- Conversion no oficial: publicada por NetProjects (Internet Projects Ltd), sin afiliacion con Tencent ni Alibaba; el soporte y las actualizaciones dependen del tercero.
- Licencia Apache-2.0 heredada, incluida la seccion de terceros de Qwen3.5 (Alibaba Cloud); conviene revisar el fichero LICENSE y NOTICE del repositorio antes de uso comercial.
- El modo thinking esta activo por defecto y consume mas tokens; debe desactivarse explicitamente para respuestas cortas o de baja latencia.
- Longitud de contexto no documentada en la informacion disponible; planificar los prompts con margen.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/WeMM-Ecom-4B-MLX-4bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-4B
- Build de 8 bits recomendada: https://huggingface.co/netprojects/WeMM-Ecom-4B-MLX-8bit
- Perfil del autor de la conversion: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Libreria mlx-vlm: no disponible en la informacion proporcionada
- Paper o blog tecnico de Tencent sobre WeMM-Ecom: no disponible en la informacion proporcionada
