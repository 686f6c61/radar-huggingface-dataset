# tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF es una compilacion GGUF derivada de Qwen/Qwen4-35B-A3B, publicada por tenet-lab. El autor aplica una reduccion de expertos mediante una tecnica propia denominada REAP combinada con Teacher Top-64 Forward-KL Compact, que recorta la mezcla de expertos del modelo base de 256 a 112 expertos, dando lugar a una variante que el autor etiqueta como 12B-A3B (12.000 millones de parametros totales y 3.000 millones activos). El resultado se empaqueta en formato GGUF para su uso con llama.cpp y Ollama.

La innovacion principal del paquete es el denominado split GPU Backbone + CPU PLE/Engram: los pesos densos de la mezcla de expertos se distribuyen en dos fragmentos, de modo que una parte (7,77 GiB) reside en VRAM de la GPU y otra (10,73 GiB) en memoria RAM del host, con una tabla dispersa de embeddings por capa (PLE) alojada en CPU. Esto permite ejecutar un modelo de base 35B en hardware de consumo con un consumo de VRAM moderado, a costa de mayor latencia por el trafico entre GPU y CPU.

El modelo conserva la modalidad image-text-to-text del modelo base (incluye proyector multimodal mmproj) y esta orientado, segun sus etiquetas, a tareas de conversacion, seguridad de aplicaciones (appsec) y generacion de codigo. La licencia es Apache-2.0 y el repositorio ocupa 38,8 GB. Es relevante ahora porque demuestra una via practica de comprimir modelos MoE grandes para inferencia local en GPU de consumo, aunque con datos de validacion limitados y no verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B; reduccion de expertos de 256 a 112 |
| Parametros totales | 33.662.338.944 (modelo base en safetensors); el autor denomina la variante como 12B-A3B |
| Parametros activos | 3B (segun la denominacion del autor, A3B) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de arranque con `-c 16384`) |
| Tipos de cuantizacion | CKA-Q4_K_M, CKA-IQ3_M, IQ4_NL (tabla PLE); incluye proyector multimodal mmproj |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos fragmentos mas un archivo engram independiente |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 256 expertos y aproximadamente 3.000 millones de parametros activos por token. Sobre el, tenet-lab aplica un proceso de poda de expertos guiado por calibracion de activaciones (REAP) y una compactacion por divergencia KL con profesor Top-64 (Forward-KL Compact), reduciendo el numero de expertos de 256 a 112. El autor denomina a este esquema reap-hope y lo combina con un ajuste posterior etiquetado como terse-unslop v4, orientado a producir respuestas mas concisas y sin relleno conversacional.

El empaquetado separa los pesos en dos fragmentos GGUF: el primero contiene los pesos MoE principales en Q4_K_M (7,77 GiB) y se carga en VRAM, mientras que el segundo (10,73 GiB) contiene la tabla dispersa de embeddings por capa en IQ4_NL y se carga en RAM del host mediante la opcion `-ot per_layer_token_embd=CPU`. El total CKA-Q4_K_M asciende a 18,50 GiB e incluye CKA-IQ3_M y el proyector multimodal. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con un ajuste orientado a respuestas concisas (terse-unslop).
- Razonamiento matematico: el autor reporta 86,67 % de precision en GSM8K en modo 0-shot.
- Generacion de codigo: 88,33 % de Pass@1 en HumanEval segun el autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, con proyector mmproj incluido).
- Soporte de tool calling y function calling a traves del modo `--jinja` de llama.cpp, que aplica la plantilla de chat del modelo.
- Uso en flujos de agente y razonamiento multi-paso, segun las etiquetas del autor (conversational, appsec).
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: con 88,33 % de Pass@1 en HumanEval y soporte de plantilla Jinja para tool calling, puede integrarse en editores y pipelines de CI/CD para autocompletado, revision de parches y generacion de tests en maquinas sin GPU de datacenter.
- Razonamiento matematico y resolucion de problemas: el 86,67 % en GSM8K permite usarlo en tutoria automatizada, verificacion de calculos y generacion de problemas con solucion paso a paso.
- Analisis de capturas y documentos escaneados: al conservar el proyector multimodal, puede procesar imagenes y texto combinados, por ejemplo para extraer datos de formularios o describir diagramas tecnicos.
- Revision de seguridad de aplicaciones (appsec): las etiquetas del autor apuntan a este dominio; puede emplearse para triaje de hallazgos de analisis estatico, explicacion de vulnerabilidades y redaccion de recomendaciones de remediacion.
- Despliegue en estaciones de trabajo con GPU de consumo: el split GPU + RAM permite servir el modelo en un equipo con 8-12 GB de VRAM y 16 GB de RAM, adecuado para prototipos y entornos de desarrollo internos.
- Chatbot de atencion al cliente con contexto medio: la ventana de 16.384 tokens cubre conversaciones multi-turno y documentos adjuntos de tamano moderado, con el ajuste terse-unslop reduciendo respuestas verbosas.
- Procesamiento por lotes en CPU/GPU mixto: mediante llama.cpp u Ollama puede ejecutarse en segundo plano para clasificacion, resumen y extraccion de entidades sin depender de APIs externas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros), medidos con CKA-Q4_K_M en llama-server con CUDA:

| Benchmark | Metrica | Resultado |
|---|---|---|
| GSM8K | Accuracy (0-shot) | 86,67 % |
| HumanEval | Pass@1 | 88,33 % |
| WikiText-2 | Perplejidad | 2,9045 |

No se han publicado en la informacion disponible resultados comparativos con el modelo base ni con otras variantes cuantizadas.

## Requisitos de hardware

- VRAM estimada: 7,77 GiB para el fragmento principal en Q4_K_M (shard 1); el total CKA-Q4_K_M de 18,50 GiB incluye la parte alojada en RAM del host.
- RAM del host: al menos 10,73 GiB para el fragmento IQ4_NL de la tabla PLE, mas margen para el contexto (se recomiendan 16 GB o mas).
- GPU recomendadas: cualquier GPU con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en datacenter, A100 o H100 con `-ngl 99` para cargar todas las capas posibles.
- Cabe en GPU de consumo: si, gracias al split GPU + CPU; no cabe integramente en una GPU de 8-12 GB.
- Opciones de despliegue: llama.cpp (version igual o superior a la build #33626, segun el autor), llama-server con `-ot per_layer_token_embd=CPU -ngl 99 -fa on --jinja`, y Ollama por compatibilidad con GGUF.
- Latencia y throughput: no disponibles; el trafico entre GPU y CPU por la tabla PLE en RAM penalizara la velocidad frente a una carga totalmente en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4 | 33,66B totales (3B activos, 112 expertos) | 16.384 | Apache-2.0 | GGUF | Split GPU + RAM; GSM8K 86,67 %, HumanEval 88,33 % (autor) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (3B activos, 256 expertos) | no disponible | Apache-2.0 | safetensors | Modelo original sin poda; requiere mas VRAM |
| Otras variantes GGUF del mismo base | no disponible | no disponible | Apache-2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, por lo que la comparacion de rendimiento queda limitada a los valores declarados por el autor de esta variante.

## Limitaciones y advertencias

- Los benchmarks (GSM8K, HumanEval, WikiText-2) estan declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- La poda de 256 a 112 expertos puede degradar capacidades no evaluadas en los benchmarks reportados, especialmente en dominios especializados y lenguas distintas del ingles.
- El split GPU + CPU introduce latencia adicional por el trafico de la tabla PLE; no es adecuado para escenarios de baja latencia estricta.
- La ventana de contexto documentada en el ejemplo es de 16.384 tokens; no se confirma si el modelo soporta contextos mayores.
- Idiomas soportados no disponibles; el ajuste terse-unslop esta orientado presumiblemente al ingles y podria afectar a la calidad en castellano.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la compresion de expertos; requiere validacion en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y sus derivados deben conservar los avisos de atribucion correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- La fecha de creacion indicada (2026-12-12) es posterior a la fecha actual, lo que sugiere que los metadatos pueden no ser fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenet-lab/Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper Tenet v4: https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
