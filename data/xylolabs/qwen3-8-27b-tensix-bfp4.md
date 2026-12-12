# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tensix-BFP4 es una cuantizacion del modelo multimodal Qwen3.8-27B de Qwen, adaptada especificamente para su ejecucion sobre aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). La desarrolla Xylolabs y emplea block floating point (bfloat4_b y bfloat8_b) en lugar de las cuantizaciones habituales orientadas a GPU, con el objetivo de aprovechar las unidades de computo matricial de los chips Tensix mediante el stack tt-metal/ttnn.

El modelo base Qwen3.8-27B es un transformer multimodal de tipo image-text-to-text, con 27.781 millones de parametros, que forma parte de la generacion Qwen3.8, construida sobre la base arquitectonica de Qwen3.5. La cuantizacion de Xylolabs reduce el peso de 47,9 GB del repositorio completo a una carpeta BFP4 empaquetada de 19,414 GB o una BFP8 de 32,770 GB, con una degradacion medida en terminos de divergencia KL respecto a BF16.

El interes practico reside en que permite desplegar un modelo de 27B en hardware Tensix sin GPU, con formatos empaquetados como tiles nativos de TT-NN y una perdida de calidad cuantificada (KL medio de 0,02894 en BFP4 y 0,00074 en BFP8). La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base arquitectonica Qwen3.5; incluye modulos DeltaNet segun la model card |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el servicio alojado Qwen Cloud anuncia 1M por defecto, no confirmado para los pesos) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en attention, DeltaNet y MLP; LM head en bfloat8_b; resto bf16) y BFP8 (bfloat8_b en attention, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL usa texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (tensix_pack.json, quant4.json); conversion a bf16 para Transformers mediante tensix_bfp.packed |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Qwen con 27.781 millones de parametros, orientado a tareas image-text-to-text. La model card del cuantizador menciona modulos de attention, DeltaNet y MLP como los bloques sometidos a cuantizacion, lo que sugiere una arquitectura hibrida con capas de atencion lineal tipo DeltaNet junto a attention convencional, aunque no se detalla la proporcion ni la configuracion exacta de capas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de post-entrenamiento (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica documentada corresponde al proceso de cuantizacion de Xylolabs: block floating point con bloques empaquetados como tiles Tensix, con evaluacion de la divergencia KL frente a BF16 sobre posiciones de Wikipedia en ingles y coreano y sobre respuestas generadas por el propio modelo en su plantilla de chat. Para BFP4, la KL se mide sobre 16.240 posiciones (cuatro textos, cuatro secuencias de hasta 1.024 tokens); para BFP8, sobre 4.094 posiciones de WikiText-2 y Wikipedia en coreano.

## Capacidades

- Generacion de texto y razonamiento en el marco del modelo base Qwen3.8-27B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Generacion de codigo y matematicas, segun las capacidades declaradas de la familia Qwen.
- Soporte de conversacion multi-turno mediante plantilla de chat (la evaluacion KL puntua respuestas en la plantilla del modelo).
- Capacidades multilingues: la evaluacion del cuantizador incluye ingles y coreano, lo que confirma manejo de al menos esos idiomas.
- Tool calling y function calling: no confirmado en la informacion proporcionada para estos pesos.
- Modo thinking con etiquetas think: no confirmado en la informacion proporcionada.
- Ejecucion en NPU Tensix mediante tensix-runner (version e4361257 o posterior).

## Casos de uso

- Inferencia en hardware Tenstorrent sin GPU: desplegar el modelo en tarjetas Wormhole o Blackhole usando la carpeta bfp4-packed y tensix-runner, reduciendo el consumo de memoria a 19,414 GB empaquetados frente a los 47,9 GB del repositorio completo.
- Servicios de vision-lenguaje en el borde: al ser un modelo image-text-to-text de 27B cuantizado a BFP4, encaja en tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y respuesta a preguntas sobre capturas, ejecutadas en aceleradores de bajo consumo.
- Evaluacion de calidad de cuantizacion: usar las metricas KL publicadas (0,02894 en BFP4 y 0,00074 en BFP8) para decidir entre ambos formatos segun la tolerancia a la degradacion en una aplicacion concreta.
- Investigacion en cuantizacion block floating point: servir como referencia reproducible para comparar BFP4/BFP8 frente a Q4_K_M en tareas de generacion y perplejidad, con los scripts de tensix-bfp-gptq.
- Prototipado de asistentes multilingues: aprovechar el soporte observado de ingles y coreano para construir prototipos de atencion al cliente o resumen de documentacion en esos idiomas sobre infraestructura Tensix.
- Despliegue en entornos con restricciones de licencia: al ser Apache 2.0, permite integracion comercial y modificacion sin las restricciones de licencias copyleft, con los cambios documentados en NOTICE.
- Conversion a Transformers para pipelines existentes: desempaquetar la carpeta bfp4-packed a un checkpoint bf16 con tensix_bfp.packed y ejecutarlo en vLLM, SGLang o Transformers cuando no se disponga de hardware Tensix.

## Benchmarks y rendimiento

La model card publica unicamente metricas de fidelidad de cuantizacion (divergencia KL frente a BF16), no resultados de tareas estandar como MMLU, HumanEval o GSM8K.

| Formato | Tamano empaquetado (GB) | KL medio a BF16 | Posiciones evaluadas | Referencia |
|---|---|---|---|---|
| BFP4 (bfp4-packed) | 19,414 | 0,02894 | 16.240 | 1,39 veces Q4_K_M |
| BFP8 (bfp8-packed) | 32,770 | 0,00074 | 4.094 | limite de 1,5 veces Q4_K_M |

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El autor remite a BENCHMARKS.md del repositorio para la comparacion completa con rivales.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole; no esta pensado para GPU convencional en su formato empaquetado.
- Memoria: la carpeta BFP4 ocupa 19,414 GB empaquetados y la BFP8 32,770 GB; a ello hay que sumar el espacio de trabajo del runtime y las activaciones.
- GPU consumer: no aplicable en formato Tensix; para ejecucion en GPU es necesario desempaquetar a bf16 (aproximadamente 55 GB en bf16 para 27,78B parametros), lo que exige GPU de 80 GB o reparto en varias.
- Opciones de despliegue: tensix-runner (e4361257 o posterior) para Tensix; tras desempaquetar a bf16, Transformers, vLLM, SGLang o TokenSpeed, segun indica la model card del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3.8-27B-Tensix-BFP4 | 27,78B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | KL 0,02894 (BFP4) y 0,00074 (BFP8) frente a BF16 |
| Qwen/Qwen3.8-27B (base) | 27,78B | no disponible | safetensors bf16, GPU | Apache 2.0 | Referencia de calidad completa; 47,9 GB de repo |
| Cuantizaciones GGUF Q4_K_M del mismo base | 27,78B | no disponible | GGUF, CPU/GPU | Apache 2.0 (heredada) | Referencia usada por Xylolabs para el limite KL (1,5 veces) |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02894 frente a BF16; puede degradar tareas sensibles a la precision, como matematicas o generacion de codigo largo.
- Los pesos empaquetados solo se cargan con tensix-runner e4361257 o posterior; no son directamente utilizables por Transformers sin desempaquetar.
- El pipeline declarado es image-text-to-text, pero la evaluacion de cuantizacion se limita a texto en ingles y coreano; el impacto de BFP4 en el procesamiento de imagenes no esta documentado.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto efectiva de estos pesos no se especifica; el dato de 1M de contexto corresponde al servicio alojado Qwen Cloud y no debe asumirse para esta cuantizacion.
- El repositorio se ha reorganizado varias veces (eliminacion de las carpetas bfp4/ y bfp8/ sin empaquetar el 2026-12-12), lo que puede romper scripts que referencien rutas antiguas.
- Aunque la licencia es Apache 2.0, conviene revisar NOTICE para conocer los cambios introducidos por el cuantizador antes de su redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model card upstream del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Qwen3 (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Servicio alojado Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Comparativa completa de benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
