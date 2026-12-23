# Xylolabs/clairic-flash-GGUF

## Resumen

Clairic Flash GGUF es la version cuantizada en formato GGUF de Cloudflare/clairic-flash, un modelo multimodal de 9.000 millones de parametros (8.953.803.264 segun los metadatos del Hub) afinado a partir de Qwen/Qwen3.5-9B para tareas de extraccion estructurada de informacion. Lo publica Xylolabs, que ha realizado la conversion a GGUF y la cuantizacion con imatrix para su uso con llama.cpp, incluyendo el codificador de vision en un fichero mmproj separado. El pipeline declarado es image-text-to-text, de modo que acepta imagenes y texto de entrada y devuelve texto, con soporte explicito de salida estructurada conforme a un esquema JSON.

La relevancia practica del modelo reside en su enfoque: en lugar de un asistente generalista, es un extractor especializado que combina entrada visual y textual con restricciones de formato (json_schema en llama-server o --json-schema en llama-cli). La familia de cuantizaciones publicada cubre desde Q8_0 (9,53 GB) hasta IQ1_S (2,45 GB), lo que permite desplegarlo desde estaciones con GPU de consumo hasta entornos con memoria muy limitada, con datos de divergencia KL y acuerdo top-1 frente a BF16 publicados por el autor para cada nivel de cuantizacion.

El repositorio ocupa 85,6 GB e incluye todas las variantes, el mmproj y el fichero imatrix (8,8 MB). La licencia es Apache 2.0 y el modelo acumula 31.098 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); fine-tune de Qwen/Qwen3.5-9B; detalles internos de capas no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de ejecucion de la model card; maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj GGUF para el codificador de vision y fichero imatrix |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic-flash, descrito por el autor de la cuantizacion como un fine-tune de Qwen/Qwen3.5-9B orientado a extraccion estructurada. La arquitectura subyacente es, por tanto, la de Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros, al que se anade un codificador de vision que en el despliegue con llama.cpp se carga como fichero mmproj independiente (mmproj-clairic-flash-Q8_0.gguf). No se publican en la informacion disponible detalles sobre numero de capas, dimensiones de atencion, composicion del dataset de entrenamiento, numero de tokens vistos ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el proceso de cuantizacion: Xylolabs ha generado cuantizaciones con imatrix (fichero clairic-flash.imatrix.gguf de 8,8 MB) y ha publicado metricas de fidelidad frente a BF16 medidas con llama.cpp e4b620af y -ngl 99 sobre WikiText-2 (80 x 512) y texto reservado (40 x 512). El modelo soporta etiquetas think de Qwen3.5, desactivables mediante --chat-template-kwargs '{"enable_thinking":false}', lo que resulta relevante para tareas de extraccion donde el razonamiento intermedio no aporta y penaliza la latencia.

## Capacidades

- Generacion de texto y extraccion estructurada de informacion a partir de texto e imagenes (pipeline image-text-to-text).
- Salida conforme a esquema JSON: response_format con json_schema en llama-server, o --json-schema en llama-cli.
- Entrada multimodal: imagenes combinadas con instrucciones textuales para extraer campos, tablas o entidades.
- Modo de razonamiento configurable mediante etiquetas think (activado por defecto en Qwen3.5, desactivable en la plantilla de chat).
- Conversacion multiturno (tag conversational) con plantilla Jinja (--jinja).
- Capacidades de tool calling y function calling: no disponibles en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible; el autor no declara idiomas soportados.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe la imagen del documento y un esquema JSON con los campos a poblar (numero, fecha, base imponible, IVA, total) y devuelve el JSON validado gracias a json_schema en llama-server, evitando post-procesado heuristico.
- Digitalizacion de formularios escaneados en back-office: con 32.768 tokens de contexto en el ejemplo de ejecucion, puede procesar documentos de varias paginas y devolver registros estructurados por pagina, integrándose en un pipeline de ingesta hacia base de datos.
- Extraccion de entidades de capturas de pantalla o tickets en aplicaciones moviles: el codificador de vision en mmproj permite clasificar y extraer texto de imagenes en un servidor local con llama.cpp, sin depender de APIs externas.
- Procesamiento de documentacion tecnica con imagenes de diagramas: combina la descripcion visual con la extraccion de parametros concretos (referencias, valores, tablas) en un unico paso de inferencia.
- Clasificacion y enrutado de correo con adjuntos: el modelo puede leer la imagen adjunta y devolver una categoria y campos clave en JSON, lo que permite automatizar el triaje en un sistema de tickets.
- Generacion de datasets etiquetados a partir de imagenes: al forzar un esquema de salida, se puede usar para anotar lotes de imagenes con etiquetas consistentes y revisar despues solo los casos de baja confianza.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ3_M (4,48 GB) o Q3_K_M (4,69 GB) permiten ejecutar el modelo en GPUs de consumo de 8 GB o en CPU con llama.cpp, manteniendo un acuerdo top-1 del 87,26-87,32 % frente a BF16.

## Benchmarks y rendimiento

El autor publica fidelidad de cuantizacion frente a BF16 (divergencia KL y acuerdo top-1) sobre WikiText-2 (80 x 512) y texto reservado (40 x 512), medida con llama.cpp e4b620af y -ngl 99. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | KL WikiText-2 | KL reservado | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,0039 | 0,0014 | 0,0026 | 98,21 % |
| Q6_K | 7,37 GB | 0,0060 | 0,0029 | 0,0045 | 97,31 % |
| Q5_K_M | 6,50 GB | 0,0110 | 0,0064 | 0,0087 | 96,22 % |
| Q4_K_M | 5,69 GB | 0,0169 | 0,0143 | 0,0156 | 94,59 % |
| IQ4_NL | 5,42 GB | 0,0383 | 0,0324 | 0,0353 | 92,10 % |
| Q4_K_S | 5,37 GB | 0,0256 | 0,0246 | 0,0251 | 93,06 % |
| IQ4_XS | 5,27 GB | 0,0310 | 0,0281 | 0,0296 | 92,54 % |
| Q3_K_M | 4,69 GB | 0,0822 | 0,0852 | 0,0837 | 87,26 % |
| IQ3_M | 4,48 GB | 0,1017 | 0,0822 | 0,0919 | 87,32 % |
| IQ3_S | 4,37 GB | 0,1525 | 0,1121 | 0,1323 | 84,81 % |
| Q2_K | 3,93 GB | 0,1057 | 0,0994 | 0,1025 | 86,09 % |
| IQ3_XXS | 3,79 GB | 0,1306 | 0,1629 | 0,1468 | 83,23 % |
| IQ2_M | 3,41 GB | 0,2422 | 0,3148 | 0,2785 | 76,54 % |
| IQ2_S | 3,21 GB | 0,3343 | 0,4198 | 0,3771 | 72,76 % |
| IQ2_XS | 3,06 GB | 0,3364 | 0,4835 | 0,4100 | 71,87 % |
| IQ2_XXS | 2,86 GB | 0,4538 | 0,7032 | 0,5785 | 66,81 % |
| IQ1_M | 2,60 GB | 0,8224 | 1,2905 | 1,0564 | 54,56 % |
| IQ1_S | 2,45 GB | 1,2041 | 2,0191 | 1,6116 | 46,27 % |

Las variantes por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan pensadas para equipos con memoria muy limitada y muestran degradaciones acusadas por debajo de IQ3_M.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,45 GB (IQ1_S) y 9,53 GB (Q8_0) solo para los pesos del modelo de lenguaje; hay que anadir la memoria del mmproj de vision (tamano no disponible en la informacion proporcionada) y la cache KV para el contexto elegido.
- Cuantizaciones recomendadas segun memoria: Q4_K_M (5,69 GB) para GPUs de 8 GB; Q5_K_M (6,50 GB) o Q6_K (7,37 GB) para GPUs de 10-12 GB; Q8_0 (9,53 GB) para GPUs de 16 GB o superiores.
- GPUs recomendadas: A100, H100 o L40S para produccion con contexto largo; RTX 4090 (24 GB) permite Q8_0 con margen amplio; GPUs de consumo de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) admiten Q4_K_M o inferiores.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con Q4_K_M o cuantizaciones menores; en tarjetas de 6 GB solo con IQ3_M o inferiores, con perdida notable de fidelidad.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli) con version e4b620af1 o posterior; soporte de --jinja para plantilla de chat y -ngl 99 para descarga completa en GPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Clairic Flash GGUF (esta ficha) | 9B (8.953.803.264) | 32.768 en ejemplo | Multimodal, extraccion estructurada | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-9B | 9B (aproximado) | No disponible | LLM generalista con vision | No disponible | No disponible |
| Cloudflare/clairic-flash | 9B (aproximado) | No disponible | Modelo base multimodal, extraccion estructurada | Apache 2.0 | No disponible |

El modelo base Qwen3.5-9B es la referencia natural para comparar: Clairic Flash es un fine-tune del mismo con especializacion en extraccion estructurada, por lo que deberia superar al base en tareas de salida JSON y vision aplicada, a costa de perder generalidad conversacional. No se dispone de datos de benchmarks comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor no documenta sesgos conocidos del modelo ni del fine-tune; al derivar de Qwen3.5-9B hereda los sesgos de su dataset de preentrenamiento, que no se detalla.
- Riesgo de alucinacion: en tareas de extraccion con esquema JSON, el modelo puede rellenar campos ausentes en la imagen con valores plausibles; conviene validar la salida contra reglas de negocio y registrar los casos de campo vacio.
- Limitaciones de contexto: el ejemplo de ejecucion fija 32.768 tokens, pero no se declara el maximo nativo; para documentos muy largos con multiples imagenes hay que verificar experimentalmente el limite efectivo.
- Idiomas: no se declara cobertura linguistica, por lo que no hay garantia de calidad fuera del ingles o el chino (idiomas predominantes en la familia Qwen).
- Cuantizaciones agresivas: por debajo de IQ3_M la fidelidad cae bruscamente (Q2_K con 86,09 % de top-1 y KL medio 0,1025; IQ1_S con 46,27 % de top-1), lo que las hace inadecuadas para extraccion precisa.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; hay que conservar el fichero LICENSE del repositorio.
- Dependencia de version de llama.cpp: la model card exige e4b620af1 o posterior; versiones anteriores pueden no cargar correctamente el mmproj o la plantilla Jinja.
- El codificador de vision debe cargarse como fichero mmproj separado; olvidarlo desactiva la capacidad multimodal sin aviso claro en algunos clientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clairic-flash-GGUF/blob/main/accuracy-by-size.csv
- Grafica KL medio: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica top-1: https://huggingface.co/Xylolabs/clairic-flash-GGUF/resolve/main/accuracy-top1-dark.png
