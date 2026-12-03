# OpenMed/OpenMed-Medical-27B-Preview-02-GGUF

## Resumen

OpenMed Medical 27B Preview 02 GGUF es la version cuantizada en formato GGUF del modelo experimental OpenMed/OpenMed-Medical-27B-Preview-02, un ajuste fino de dominio medico construido sobre Qwen3.8-27B del equipo Qwen (Alibaba). Lo desarrolla OpenMed, una organizacion que mantiene mas de 2.300 modelos abiertos orientados a texto clinico y biomedico, junto con un SDK en Python (Apache-2.0) para desidentificacion, NER clinico e interoperabilidad FHIR/HL7. El objetivo del modelo es responder preguntas medicas razonando primero y contestando despues, con un bloque de razonamiento separado de la respuesta final.

El modelo cuenta con 27.320.697.856 parametros totales y se distribuye exclusivamente como pesos GGUF para llama.cpp y las aplicaciones construidas sobre el, con dos cuantizaciones: Q4_K_M (17,0 GB) y Q8_0 (29,0 GB). La model card lo etiqueta explicitamente como preview experimental compartido para recabar feedback, no como producto sanitario. Solo procesa texto en ingles: los componentes de vision del modelo base no estan incluidos en estos ficheros.

Su relevancia ahora es practica: permite ejecutar un modelo medico de 27B en hardware propio con un solo comando (`llama-server -hf ...`), exponiendo una API compatible con OpenAI y usando la plantilla de chat propia del modelo mediante `--jinja`, de modo que el bloque de razonamiento se devuelve por separado de la respuesta. La licencia Apache-2.0 facilita su uso comercial, aunque con las advertencias clinicas que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B; detalles especificos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; los ejemplos de uso emplean `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (17,0 GB) y Q8_0 (29,0 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp, commit `115deee8ecfb`) |
| Modelo base | OpenMed/OpenMed-Medical-27B-Preview-02, ajustado desde Qwen/Qwen3.8-27B |
| Modalidad de entrada | Solo texto (sin vision) |
| Formato de salida | Bloque de razonamiento seguido de la respuesta |
| Tamano del repositorio | 46,1 GB |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.8-27B, un transformer decoder-only del equipo Qwen, sobre el que OpenMed aplica un ajuste fino de dominio medico. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset clinico ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. Lo que si se documenta es el comportamiento resultante: el modelo genera primero un bloque de razonamiento y despues la respuesta, siguiendo el patron de los modelos con modo de pensamiento.

El proceso de cuantizacion esta descrito con detalle: se convirtio el checkpoint publico Preview 02 a GGUF en BF16 y a partir de ahi se generaron los ficheros Q8_0 y Q4_K_M con `llama-quantize`. Antes de la publicacion, el equipo sirvio el Q8_0 desde disco con `llama-server --jinja` y el Q4_K_M mediante el comando `-hf`, y ambos resolvieron correctamente una pregunta sobre interaccion warfarina-ciprofloxacino y un calculo de dosificacion por Cockcroft-Gault (Q8_0 dio 27,8 mL/min y Q4_K_M "aproximadamente 28 mL/min", frente a 27,8 calculado a mano). La plantilla de chat propia del modelo, activada con `--jinja`, es lo que permite separar el razonamiento de la respuesta final.

## Capacidades

- Generacion de texto con razonamiento previo: produce un bloque de pensamiento separado antes de la respuesta, lo que facilita auditar el razonamiento clinico.
- Razonamiento medico y farmacologico: interacciones entre farmacos, ajustes de dosis, interpretacion de parametros analiticos (el ejemplo de la model card cubre INR/PT, funcion renal y Cockcroft-Gault).
- Calculo numerico con verificacion: resuelve calculos clinicos como el aclaramiento de creatinina, aunque la propia model card advierte de que puede equivocarse con seguridad en las cifras.
- Conversacion multi-turno: el pipeline es `text-generation` y el tag `conversational` aparece en los metadatos; los ejemplos usan el endpoint `/v1/chat/completions` compatible con OpenAI.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el bloque de razonamiento sugiere capacidad de descomposicion, pero no hay confirmacion de soporte de agentes.
- Capacidades multilingues: solo ingles.
- Vision: no incluida en estos ficheros GGUF (los componentes de vision del modelo base no se distribuyen aqui).
- Audio: no disponible.

## Casos de uso

- Apoyo a la revision de interacciones farmacologicas: el modelo puede recibir un caso concreto (farmaco A, farmaco B, edad del paciente) y devolver que parametros conviene monitorizar y por que, como en el ejemplo de warfarina y ciprofloxacino de la model card. Es adecuado porque razona antes de responder y expone el fundamento.
- Calculo y comprobacion de dosis renales: con la formula de Cockcroft-Gault u otras, el modelo estima aclaramientos y sugiere ajustes; util como segunda opinion para un clinico, siempre verificando la aritmetica a mano.
- Formacion medica y simulacion de casos: al ejecutarse en local con llama.cpp, permite desplegar un tutor de casos clinicos sin enviar datos de pacientes a terceros.
- Procesamiento de literatura biomedica en local: resumir y razonar sobre articulos o guias en ingles dentro de un pipeline propio, aprovechando que todo el procesamiento ocurre en la maquina del usuario.
- Prototipado de asistentes clinicos con API compatible con OpenAI: `llama-server` expone `/v1/chat/completions`, de modo que se puede integrar en aplicaciones existentes sin cambiar el cliente, usando `--jinja` para obtener el razonamiento por separado.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_M y Q8_0 del mismo ajuste, sirve para medir en produccion cuanto degrada la cuantizacion la calidad de las respuestas medicas antes de fijar una version.
- Investigacion sobre razonamiento en dominio sanitario: el bloque de pensamiento separado permite estudiar la cadena de razonamiento del modelo en preguntas clinicas, con la salvedad de que es un preview experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta dos comprobaciones cualitativas: la respuesta a la pregunta de warfarina/ciprofloxacino y el calculo de Cockcroft-Gault (27,8 mL/min en Q8_0 y "aproximadamente 28 mL/min" en Q4_K_M frente a 27,8 manual).

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para Q4_K_M y 29 GB para Q8_0, solo para los pesos; hay que sumar el espacio de la cache KV, que crece con el contexto (los ejemplos usan 16.384 tokens).
- GPU recomendadas: para Q8_0, GPU de 40 GB o mas (A100 40GB, A100 80GB, H100); para Q4_K_M, GPU de 24 GB como la RTX 4090 o la A6000 pueden alojar los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: Q4_K_M si, en tarjetas de 24 GB (RTX 3090, RTX 4090) con contexto moderado; Q8_0 no cabe en GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y las aplicaciones construidas sobre el; el endpoint es compatible con la API de OpenAI. No se documenta soporte de vLLM, TGI u Ollama en la informacion disponible.
- Parametros de muestreo recomendados por la model card: `--temp 1.0 --top-p 0.95 --top-k 20`, con `-c 16384` y margen para 8.192 tokens nuevos o mas en preguntas dificiles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo deriva de Qwen3.8-27B (Apache-2.0) y comparte tamano con otros ajustes de 27B, pero no se han facilitado cifras de benchmarks que permitan contrastarlos.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| OpenMed-Medical-27B-Preview-02-GGUF | 27,3B | no disponible | Apache-2.0 | GGUF | no disponible |
| Qwen3.8-27B (base) | 27B (aproximado) | no disponible | Apache-2.0 | safetensors (original) | no disponible en esta ficha |
| Alternativas medicas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un preview experimental, no un dispositivo medico: cada respuesta debe ser revisada por un profesional cualificado y no puede usarse de forma autonoma para tomar decisiones sobre pacientes.
- Puede equivocarse con seguridad, incluidos los numeros: hay que verificar cualquier calculo que muestre.
- La cuantizacion altera ligeramente los pesos, por lo que las respuestas no coinciden palabra por palabra con el modelo FP16.
- Solo texto: los componentes de vision del modelo base no estan incluidos en estos ficheros.
- Solo ingles: no hay soporte documentado de otros idiomas, incluido el castellano.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: la model card lo reconoce implicitamente al advertir de respuestas erroneas con alta confianza; no se cuantifica.
- Contexto maximo: no se especifica en la model card; los ejemplos usan 16.384 tokens, pero no debe asumirse ese valor como limite del modelo.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad clinica y regulatoria recae en quien despliega el modelo; no sustituye a las certificaciones sanitarias exigibles.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02-GGUF
- Modelo base (Preview 02): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-02
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- llama.cpp: https://github.com/ggml-org/llama.cpp
- OpenMed en X: https://x.com/OpenMed_AI
