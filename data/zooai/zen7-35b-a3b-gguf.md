# zooai/zen7-35b-a3b-GGUF

## Resumen

Zen 7 Base 35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Zen LM junto con Hanzo AI, Zoo Labs Foundation y la organizacion zooai, distribuido en formato GGUF bajo el identificador `zooai/zen7-35b-a3b-GGUF`. El modelo parte del checkpoint base `zenlm/zen7-35b-a3b` y se publica como una coleccion de cuantizaciones GGUF destinadas a inferencia local y despliegue con runtimes compatibles con llama.cpp.

La arquitectura es un MoE hibrido de 40 capas con 256 expertos enrutados de los que se activan 8 por token, lo que da un modelo con 35B parametros nominales y aproximadamente 3B activos por token. Los metadatos del Hub declaran 20.480.458.752 parametros de pesos completos. El modelo soporta ingles, chino y uso multilingue, y se publica bajo licencia Apache-2.0, lo que facilita su uso comercial.

Una particularidad importante del paquete es la separacion de la tabla de embeddings en un archivo independiente (`PLE-Q8_0`), junto con pesos de recurrencia opcionales y cinco cuantizaciones del modelo de lenguaje. La card del autor no incluye informes de benchmarks ni certificacion de formatos emparejados, por lo que la evaluacion debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con PLE (tabla de embeddings separada) y pesos de recurrencia |
| Parametros totales | 35B nominales (20.480.458.752 segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (8 de 256 expertos enrutados por token) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q6_K, Q8_0 (+ PLE-Q8_0 para la tabla de embeddings) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (y safetensors para los pesos de recurrencia en `extras/`) |

## Arquitectura y entrenamiento

El modelo es un MoE hibrido de 40 capas con 256 expertos enrutados, de los cuales se activan 8 por token. La configuracion incluye `ple_layer_ids = [2]` a nivel de modelo base, aunque en los archivos GGUF la tabla PLE aparece con `ple.layers` en `[1]` y los seis tensores adaptadores PLE se ubican en `blk.1`. Este desajuste de numeracion entre configuracion y GGUF es un detalle que el autor advierte explicitamente y que obliga a verificar la numeracion de capas del runtime antes de usar la tabla separada.

El paquete incluye ademas un archivo de pesos de recurrencia (`extras/zen7_loop_weights.safetensors`, 24.549.787 bytes), lo que sugiere un componente recurrente en el modelo, aunque la card no detalla como se integra en la inferencia. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que no se acompana ningun informe de benchmarks con los pesos.

## Capacidades

- Generacion de texto en ingles, chino y otros idiomas multilingues.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de contenido general propio de un modelo base MoE.
- Contexto nominal de hasta 1.048.576 posiciones, aunque el autor advierte que el limite de posiciones no garantiza calidad de recuperacion en esa longitud.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Inferencia mediante runtimes GGUF (hanzo-engine, llama.cpp y compatibles).
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local en estaciones de trabajo: las cuantizaciones Q4_K_M (22,1 GB) y Q3_K_M (17,5 GB) permiten ejecutar un MoE de 35B en GPUs consumer de gama alta o en configuraciones con memoria unificada, aprovechando que solo se activan 8 de 256 expertos por token.
- Despliegue en servidores con GPU de 24-48 GB: Q4_K_M y Q6_K encajan en A6000, L40S o dos RTX 4090, ofreciendo un equilibrio entre calidad y huella de memoria para servicios de generacion de texto.
- Atencion al cliente multilingue: el soporte de ingles, chino y multilingue, junto con el pipeline conversacional, permite construir asistentes multi-turno para mercados internacionales.
- Generacion de contenido en ingles y chino: util para redaccion, resumen y traduccion asistida en pipelines de procesamiento de documentos.
- Procesamiento de documentos largos: el contexto nominal de 1.048.576 posiciones permite alimentar documentos extensos, siempre que se valide la calidad de recuperacion en la longitud real de uso.
- Experimentacion e investigacion: al ser Apache-2.0 y estar disponible en GGUF, es adecuado para pruebas de arquitecturas MoE hibridas y para comparar configuraciones de cuantizacion (Q2_K a Q8_0) en entornos academicos.
- Integracion en aplicaciones de escritorio o edge con memoria limitada: la variante Q2_K (13,6 GB) reduce el requisito de memoria a costa de una perdida de calidad previsible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se acompana ningun informe de benchmarks con los pesos de este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia (solo modelo de lenguaje, sin contar el archivo PLE-Q8_0 de 21,8 GB): Q2_K ~13,6 GB; Q3_K_M ~17,5 GB; Q4_K_M ~22,1 GB; Q6_K ~29,6 GB; Q8_0 ~38,2 GB.
- La tabla de embeddings separada (`PLE-Q8_0.gguf`) ocupa 21,8 GB adicionales, lo que eleva de forma significativa el requisito total de memoria si se carga aparte.
- GPU recomendadas: A100 80 GB, H100, L40S, A6000 48 GB para las cuantizaciones Q6_K y Q8_0; RTX 4090 (24 GB) para Q4_K_M o Q3_K_M si el runtime gestiona la tabla PLE de forma eficiente.
- Cabe en GPU consumer: si, en RTX 4090 para Q3_K_M y Q4_K_M, y en GPUs con 16-24 GB para Q2_K, siempre que se resuelva la memoria de la tabla PLE.
- Opciones de despliegue: hanzo-engine (tag del autor), llama.cpp y runtimes compatibles con GGUF; no se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 Base 35B-A3B (este) | 35B nominales, ~3B activos | 1.048.576 | Sin benchmarks publicados | Apache-2.0 | GGUF en Hugging Face |
| Zen 7 Mini 35B-A3B | 35B-A3B (expertos ternarios, precision mixta) | no disponible | no disponible | no disponible | GGUF en `zenlm/zen7-mini-35b-a3b-GGUF` |
| Otros MoE 35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con la variante Zen 7 Mini del mismo autor, que emplea expertos ternarios y precision mixta. No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden el rendimiento; cualquier evaluacion debe hacerse por cuenta propia.
- El contexto nominal de 1.048.576 posiciones no garantiza buena recuperacion en esa longitud, segun advierte el propio autor.
- La numeracion de capas de PLE difiere entre la configuracion (`ple_layer_ids = [2]`) y los GGUF (`ple.layers = [1]`), lo que puede provocar errores si el runtime no se configura correctamente.
- La tabla de embeddings se distribuye como archivo separado de 21,8 GB, lo que complica el despliegue y aumenta el consumo de memoria.
- La certificacion de formatos emparejados permanece sin verificar segun el autor.
- El paquete es una coleccion de cuantizaciones; la calidad final depende del tipo de cuantizacion elegida y de la precision perdida en Q2_K y Q3_K_M.
- No hay informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos del modelo.
- No se confirma soporte de tool calling, agentes, vision ni audio.
- Licencia Apache-2.0: permite uso comercial, pero requiere mantener avisos de atribucion y licencia (ver NOTICE).

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/zooai/zen7-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante Zen 7 Mini: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Checksums SHA256 (referenciados en la card): https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
