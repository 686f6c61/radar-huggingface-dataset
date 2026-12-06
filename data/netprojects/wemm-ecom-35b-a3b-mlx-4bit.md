# netprojects/WeMM-Ecom-35B-A3B-MLX-4bit

## Resumen

WeMM-Ecom-35B-A3B es un modelo de vision-lenguaje especializado en comercio electronico desarrollado por Tencent (WeChat Vision), afinado a partir de Qwen3.5. Lee imagenes de producto, varias imagenes simultaneamente y video junto con texto, en chino e ingles, e incorpora razonamiento hibrido con modo thinking activado por defecto y desactivable por peticion. Esta ficha describe la conversion a MLX en 4 bits publicada por NetProjects para Apple Silicon, con el codificador visual incluido y un tamano de repositorio de 20,4 GB.

La arquitectura es un transformer de mezcla de expertos (MoE) de 35.107.181.936 parametros totales, con aproximadamente 3B activos por token, 40 capas, 256 expertos y 8 activos por token. Su relevancia actual reside en que permite ejecutar un modelo multimodal de 35B en Macs con memoria unificada moderada, manteniendo el 94,5% de coincidencia en el siguiente token respecto a los pesos bf16 originales de Tencent.

La cuantizacion es afin de 4 bits con tamano de grupo 64, realizada con mlx-vlm. El modelo base es tencent/WeMM-Ecom-35B-A3B (revision 0cdd077) y la licencia es Apache-2.0, la misma que el original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje-video), base Qwen3.5 |
| Parametros totales | 35.107.181.936 |
| Parametros activos | Aproximadamente 3B por token (40 capas, 256 expertos, 8 activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afin, tamano de grupo 64 (existen builds de 6 y 8 bits del mismo autor) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), codificador visual incluido |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas, 256 expertos y 8 expertos activos por token, lo que resulta en unos 3B parametros activos sobre un total de 35B. Incorpora un codificador visual que procesa imagenes individuales, multiples imagenes y video, junto con el texto. El modo thinking es hibrido: activado por defecto y desactivable por peticion mediante el parametro `enable_thinking`, lo que permite alternar entre razonamiento explicito y respuesta directa.

El afinamiento parte de Qwen3.5 (Qwen Team, Alibaba Cloud) y se orienta a tareas de comercio electronico. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La conversion a MLX preserva sin cambios el tokenizer, la plantilla de chat y los ficheros de procesador de Tencent, e incluye el codificador visual en todas las builds.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes de producto.
- Comprension de multiples imagenes simultaneamente (comparacion de listados, variantes de color).
- Comprension de video junto con texto.
- Modo thinking hibrido con etiquetas think, activable o desactivable por peticion.
- Generacion de titulos de producto, descripciones y puntos de venta.
- Comparacion y verificacion de equivalencia entre listados de producto.
- Capacidades multilingues limitadas a chino e ingles.
- Servido mediante API compatible con OpenAI a traves de `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de fichas de producto: a partir de una imagen, el modelo produce un titulo corto y tres puntos de venta, como muestra el ejemplo de la model card con una camiseta azul y precio de 99 yuanes.
- Verificacion de duplicados en catalogos: con dos imagenes de listados distintos, el modelo compara y explica las diferencias para detectar el mismo producto publicado varias veces.
- Analisis de variantes de producto: con dos imagenes del mismo articulo en colores distintos, describe las diferencias, util para generar fichas de variante.
- Extraccion de atributos visuales: identifica producto, color y precio visibles en la imagen, lo que permite poblar campos estructurados de un catalogo.
- Moderacion y control de calidad de listados: el modo thinking permite razonar sobre discrepancias entre imagen y texto antes de emitir una respuesta, adecuado para revisiones que requieren justificacion.
- Procesamiento de video de producto: al aceptar video junto con texto, puede analizar demostraciones o unboxings para generar resumenes descriptivos.
- Despliegue local en estaciones de trabajo Apple Silicon: al ocupar 20,4 GB y requerir unos 20,1 GB de memoria pico en la prueba con imagen, permite prototipar flujos multimodales sin GPU dedicada.

## Benchmarks y rendimiento

Tencent reporta, segun la model card, que sobre 28 benchmarks de comercio electronico en 8 escenarios la puntuacion media de WeMM-Ecom-35B-A3B supera en +3,92 a Qwen3.5-35B-A3B, en +3,36 a Qwen3.6-35B-A3B y en +8,22 a MiniCPM-V-4.7-35B-A3B. Sobre 64 benchmarks generales, la mejora es de +0,17 frente a Qwen3.5-35B-A3B. Las tablas detalladas no estan incluidas en la informacion disponible; se referencian como imagenes en la model card original.

Metricas de fidelidad de la cuantizacion frente a los pesos bf16 originales:

| Build | Tamano | Mismo siguiente token | KL media | Memoria pico (prueba con imagen) |
|---|---|---|---|---|
| 6 bits (recomendada) | 29,1 GB | 98,8% | 0,0053 | 28,1 GB |
| 8 bits | 37,7 GB | 98,8% | 0,0026 | 36,2 GB |
| 4 bits (esta ficha) | 20,4 GB | 94,5% | 0,0265 | 20,1 GB |

Las mediciones se realizaron en un MacBook Pro M5 Max de 128 GB, el 25 de noviembre de 2026, con mlx 0.32.4 y mlx-vlm 0.7.11, sobre 10 prompts cortos en ingles y chino (thinking activado en 4 y desactivado en 6) y 346 posiciones con teacher forcing.

## Requisitos de hardware

- Memoria pico medida en la prueba con imagen: 20,1 GB para la build de 4 bits.
- Tamano en disco del repositorio: 20,4 GB.
- Hardware de referencia de las pruebas: MacBook Pro con chip M5 Max y 128 GB de memoria unificada.
- Cabe en Apple Silicon con memoria unificada de 24 GB o superior, aunque con margen ajustado; 32 GB o mas es recomendable para contexto largo o video.
- No esta pensado para GPU NVIDIA ni CUDA: es una conversion MLX exclusiva para Apple Silicon.
- Despliegue mediante mlx-vlm (version 0.7.11 o superior), con CLI `mlx_vlm.generate` y servidor `mlx_vlm.server` con API compatible con OpenAI. Tambien se etiqueta para LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B (esta ficha, MLX 4 bits) | 35B totales, ~3B activos | no disponible | Vision-lenguaje-video para comercio electronico | Apache-2.0 | Hugging Face, formato MLX |
| Qwen3.5-35B-A3B | 35B totales, ~3B activos | no disponible | Vision-lenguaje general | Apache-2.0 (segun licencia del base) | Hugging Face |
| Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible | Vision-lenguaje general | no disponible | Hugging Face |
| MiniCPM-V-4.7-35B-A3B | 35B totales, ~3B activos | no disponible | Vision-lenguaje | no disponible | Hugging Face |

Segun las cifras de Tencent, WeMM-Ecom-35B-A3B supera a los tres en la media de benchmarks de comercio electronico (+3,92, +3,36 y +8,22 respectivamente) y practicamente empata con Qwen3.5-35B-A3B en benchmarks generales (+0,17). Los datos de contexto y de rendimiento detallado de los comparadores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantizacion a 4 bits reduce la fidelidad: 94,5% de coincidencia en el siguiente token y KL media de 0,0265, frente al 98,8% y 0,0053 de la build de 6 bits. Para produccion con requisitos de calidad alta se recomienda la build de 6 u 8 bits.
- El modo thinking esta activado por defecto y consume muchos mas tokens; conviene desactivarlo con `enable_thinking=False` en tareas de extraccion simple para controlar coste y latencia.
- Es una conversion no oficial de un tercero (NetProjects), no publicada por Tencent; el soporte y las garantias dependen del autor de la conversion.
- Exclusivo para Apple Silicon mediante MLX; no es desplegable en CUDA sin reconvertir los pesos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el fichero LICENSE es el de Tencent e incluye la seccion de terceros de Qwen3.5 (Alibaba Cloud); conviene revisarlo antes de redistribuir.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas de video o conversaciones largas con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-4bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Build de 6 bits (recomendada): https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-8bit
- Perfil del autor de la conversion: https://ne (enlace truncado en la model card)
