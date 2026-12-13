# plnguyen2908/qwen_connector_flare_lora

## Resumen

QwenVLConnector FLARE LoRA es un adaptador PEFT (LoRA) publicado por plnguyen2908 sobre el checkpoint ConnectorQwenVL2_5, un modelo vision-lenguaje de dominio medico construido a partir de Qwen2.5-VL-7B. El adaptador ajusta el modelo para la tarea de pregunta-respuesta multimodal 2D del benchmark FLARE 2025, orientada a la interpretacion de imagenes medicas y la generacion de respuestas clinicas textuales.

El modelo subyacente incorpora un componente denominado Connector, una capa densa ligera que agrega caracteristicas visuales de bajo y alto nivel, las alinea mediante el vision Merger preentrenado de Qwen2.5-VL y las fusiona con la representacion visual final sin incrementar la longitud de la secuencia. Este diseno busca unificar bajo un unico objetivo de prediccion del siguiente token tareas heterogeneas: clasificacion, clasificacion multietiqueta, deteccion textualizada, conteo, regresion y generacion libre de informes.

La relevancia del adaptador es acotada: se trata de un artefacto de investigacion con 5 descargas y sin likes en el momento de la consulta, pensado para reproducir resultados en FLARE 2025 y no como un modelo de proposito general. El repositorio ocupa 0,8 GB y contiene unicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VLM Qwen2.5-VL-7B con capa Connector densa multicapa |
| Parametros totales | no disponible (el adaptador ocupa 0,8 GB; el modelo base Qwen2.5-VL-7B tiene 7 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el ejemplo oficial carga el modelo en 8 bits; no se documentan otras opciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre ConnectorQwenVL2_5, que parte de Qwen2.5-VL-7B-Instruct y anade un Connector denso multicapa. Este modulo agrega caracteristicas visuales de bajo y alto nivel, las alinea a traves del vision Merger preentrenado y las fusiona con la representacion visual final sin alargar la secuencia de tokens, lo que reduce el coste computacional en imagenes de alta resolucion. El entrenamiento del adaptador se realiza sobre el dataset FLARE-MLLM-2D para el benchmark FLARE 2025 de QA multimodal medica 2D.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El objetivo de entrenamiento declarado es un unico next-token prediction que cubre clasificacion, clasificacion multietiqueta, deteccion textualizada, conteo, regresion y generacion de informes. El ejemplo de uso oficial carga el modelo en 8 bits y emplea por defecto el procesador de Qwen2.5-VL-7B-Instruct.

## Capacidades

- Generacion de texto clinico y respuestas de pregunta-respuesta sobre imagenes medicas 2D.
- Clasificacion y clasificacion multietiqueta de hallazgos a partir de imagen.
- Deteccion textualizada de estructuras o lesiones y conteo de elementos.
- Regresion sobre valores numericos derivados de la imagen.
- Generacion libre de informes clinicos.
- Procesamiento image-text-to-text mediante el pipeline declarado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Investigacion en benchmarks medicos multimodales: el adaptador permite reproducir la evaluacion sobre FLARE-MLLM-2D con el script oficial de inferencia y comparar variantes del Connector.
- Prototipado de asistentes de lectura de imagen medica 2D: sirve para validar pipelines de pregunta-respuesta sobre radiografias u otras imagenes 2D en entornos de laboratorio antes de escalar a datos propios.
- Generacion automatica de borradores de informe: el modelo puede producir texto descriptivo a partir de la imagen, util como punto de partida para revision humana.
- Clasificacion multietiqueta de hallazgos: permite etiquetar una imagen con varias condiciones simultaneas, adecuado para tareas de triaje experimental.
- Deteccion textualizada y conteo: util para experimentos de localizacion descrita en lenguaje natural y recuento de estructuras.
- Extraccion de valores numericos (regresion): aplicable a la estimacion de medidas clinicas a partir de imagen en estudios de viabilidad.
- Evaluacion comparativa de arquitecturas de Connector: al ser un adaptador LoRA ligero (0,8 GB), facilita experimentar con distintas cabezas de fusion visual sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base es Qwen2.5-VL-7B; en FP16 requiere aproximadamente 14-16 GB de VRAM solo para pesos, mas memoria para activaciones y procesamiento de imagen.
- El ejemplo oficial carga el modelo en 8 bits, lo que reduce el requisito a unos 7-8 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 o H100 para inferencia sin cuantizar con lotes grandes; RTX 4090 (24 GB) para FP16 con margen; RTX 3090 o 4080 para 8 bits.
- Cabe en GPU de consumo: si, en 8 bits en tarjetas de 12 GB o superiores, y en FP16 en tarjetas de 24 GB.
- Opciones de despliegue: el repositorio proporciona `inference.py` con carga en 8 bits; no se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QwenVLConnector FLARE LoRA (este) | adaptador sobre 7B | no disponible | Medico 2D (FLARE 2025) | Apache 2.0 | Hugging Face, 5 descargas |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | Vision-lenguaje general | Apache 2.0 | Amplia |
| ConnectorQwenVL2_5 (base) | 7B + Connector | no disponible | Medico general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion con adopcion minima (5 descargas, 0 likes); no hay validacion independiente.
- Especializado en el benchmark FLARE 2025 2D; su comportamiento fuera de ese dominio no esta documentado.
- Sesgos conocidos: no disponibles, pero al derivar de Qwen2.5-VL hereda los sesgos del backbone y de los datos clinicos de entrenamiento.
- Riesgo de alucinacion clinica: alto en un modelo generativo aplicado a imagenes medicas; no debe usarse para decision clinica sin supervision experta.
- Idiomas soportados no documentados; se desconoce el rendimiento fuera del ingles.
- Longitud de contexto no disponible.
- La licencia Apache 2.0 cubre el codigo del repositorio; la licencia de los pesos del modelo base y del checkpoint Connector no se detalla en la informacion disponible.
- Requiere descargar por separado el checkpoint base ConnectorQwenVL2_5; el repositorio solo contiene el adaptador.
- No se documentan garantias de reproducibilidad de los resultados del benchmark.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/plnguyen2908/qwen_connector_flare_lora
- Checkpoint base: https://huggingface.co/plnguyen2908/ConnectorQwenVL2_5
- Paper: https://huggingface.co/papers/2609.23139
- Codigo: https://github.com/plnguyen2908/QwenConnector
- Dataset: https://huggingface.co/datasets/FLARE-MedFM/FLARE-MLLM-2D
- Licencia del codigo: https://github.com/plnguyen2908/QwenConnector/blob/main/LICENSE
