# wxxtae/jejuhufs-qwen3-0.6b-lora-v2

## Resumen

JejuHufs Qwen3-0.6B Jeju Dialect LoRA v2 es un adaptador LoRA para traduccion bidireccional entre el dialecto de Jeju (제주어) y el coreano estandar, construido sobre el modelo base Qwen/Qwen3-0.6B de Alibaba Qwen. Lo desarrolla el usuario wxxtae y se distribuye como adaptador PEFT en formato safetensors con un peso aproximado de 77 MB (38,5 MB en fp16 para MLX), lo que lo hace apto para despliegue en movil y en navegador.

El entrenamiento sigue un enfoque data-centric con sobremuestreo de hablantes mayores de 60 anos y casos dificiles, y emplea 1.044 pares lexicos de jeju sin fuga de datos. Segun la model card, el adaptador alcanza el primer puesto en la categoria movil v2 con 87,10 chrF++ y 83,24 sacreBLEU sobre un conjunto de test sellado de 200 muestras sin solapamiento de hablantes, por delante de un fine-tune completo de 88M y de un modelo KoBART de 124M.

Es relevante porque demuestra que un adaptador de menos de 80 MB sobre un modelo de 0,6B puede superar a modelos especificos mas grandes en una tarea de traduccion de bajo recurso, y porque forma parte de un ecosistema desplegable (variante ONNX para navegador, variante Pro de 4B y aplicacion web en vivo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-0.6B (transformer decoder-only) |
| Parametros totales | 0,6B en el modelo base; adaptador LoRA de ~77 MB (38,5 MB fp16 MLX) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe una variante ONNX en repo aparte) |
| Idiomas soportados | coreano (ko), con foco en dialecto de Jeju y coreano estandar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B parametros. La libreria declarada es peft y el peso del repositorio ocupa 0,1 GB, coherente con un adaptador de ~77 MB mas metadatos. Se menciona tambien una version en fp16 para MLX de 38,5 MB, orientada a ejecucion en dispositivos Apple.

El entrenamiento se describe como data-centric: se aplico sobremuestreo de hablantes mayores de 60 anos y de casos dificiles, junto con 1.044 pares lexicos de jeju sin fuga de datos. No se especifican el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan hiperparametros de LoRA (rango, alpha, modulos objetivo) ni la longitud de secuencia usada.

## Capacidades

- Traduccion bidireccional entre dialecto de Jeju y coreano estandar (pipeline declarado: translation).
- Generacion de texto en coreano heredada del modelo base Qwen3-0.6B.
- Razonamiento y codigo heredados del modelo base, aunque el adaptador esta especializado en traduccion.
- Capacidad multilingue limitada al coreano como idioma declarado.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think especificas del adaptador.

## Casos de uso

- Traduccion de documentos administrativos o turisticos del dialecto de Jeju al coreano estandar: el adaptador convierte textos escritos en 제주어 a 표준 한국어 con 87,10 chrF++ en el test sellado, util para digitalizacion de patrimonio linguistico.
- Aplicacion movil o web de bolsillo: al ocupar ~77 MB (38,5 MB en fp16 MLX) y existir variante ONNX, puede ejecutarse en navegador o en dispositivos sin GPU dedicada, como demuestra la app en vivo jejuhufs.vercel.app.
- Asistencia a hablantes mayores de 60 anos: el entrenamiento con sobremuestreo de este segmento logra 76,75 chrF++ en hablantes 60+, adecuado para interfaces de comunicacion con personas mayores en servicios publicos de la isla de Jeju.
- Traduccion en el dominio de viajes (여행지): con 90,09 chrF++ y 57,89% de Exact Match en ese segmento, encaja en guias turisticas y chatbots de atencion al visitante.
- Normalizacion de transcripciones dialectales en corpus de investigacion linguistica: el modelo sirve para preprocesar entrevistas o textos dialectales antes de analisis morfologico o sintactico.
- Integracion en pipelines de traduccion de bajo coste: al ser un adaptador PEFT, puede cargarse sobre el modelo base en vLLM o Transformers sin duplicar el peso completo, reduciendo huella de memoria en produccion.
- Deteccion y correccion de frases dificiles: el salto de 73,56 a 77,86 en chrF++ sobre casos dificiles lo hace util como segunda pasada en sistemas de traduccion hibridos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjunto de test sellado, disjunto por hablante, 0% de fuga y 200 muestras:

| Puesto | Modelo | Parametros / setup | chrF++ | sacreBLEU | CER (%) | Exact Match | Hard chrF++ |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | JejuHufs Qwen3-0.6B v2 (este modelo) | 0.6B LoRA (39m) | 87,10 | 83,24 | 6,11 | 50,0% | 77,86 |
| 2 | JejuHufs Qwen3-4B Pro (ckpt-2000) | 4B LoRA (0.69ep) | 86,81 | 82,21 | 6,04 | 49,0% | 77,67 |
| 3 | JejuHufs Qwen3-0.6B v1 | 0.6B LoRA (46m) | 85,79 | 82,08 | 6,66 | 47,0% | 73,56 |
| 4 | postcn/Jeju-Standard_Korean_Translator | 88M full fine-tune | 85,15 | 78,18 | 6,68 | 47,0% | 74,58 |
| 5 | sbaru/jeju-satoru | KoBART 124M | 83,02 | 70,91 | 8,92 | 21,5% | 72,33 |

Ganancias por segmento de v1 a v2 segun la model card: dialecto de Jeju dificil (72 muestras) de 73,56 a 77,86 (+4,30); hablantes mayores de 60 de 73,23 a 76,75 (+3,52); dominio de viajes de 86,83 a 90,09, con Exact Match de 57,89%.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 0,6B en fp16 requiere del orden de 1,2 GB de pesos, y el adaptador anade ~77 MB. La variante MLX fp16 ocupa 38,5 MB.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: si, cualquier GPU con 4 GB o mas de VRAM puede cargar el modelo base en fp16 junto con el adaptador; en cuantizacion de 4 bits cabe en menos de 1 GB.
- Opciones de despliegue: Transformers + PEFT (libreria declarada), y segun los repositorios enlazados, MLX para Apple Silicon y ONNX para navegador. No se menciona vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / setup | chrF++ | sacreBLEU | Exact Match | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| JejuHufs Qwen3-0.6B v2 (este) | 0.6B LoRA (39m) | 87,10 | 83,24 | 50,0% | apache-2.0 | Hugging Face + app web |
| JejuHufs Qwen3-4B Pro | 4B LoRA (0.69ep) | 86,81 | 82,21 | 49,0% | no disponible en la informacion | Hugging Face |
| postcn/Jeju-Standard_Korean_Translator | 88M full fine-tune | 85,15 | 78,18 | 47,0% | no disponible en la informacion | Hugging Face |
| sbaru/jeju-satoru | KoBART 124M | 83,02 | 70,91 | 21,5% | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el sobremuestreo de hablantes mayores de 60 y de casos dificiles puede sobrerrepresentar ese registro y penalizar el dialecto juvenil o el jeju mixto con coreano estandar; no se documenta analisis de sesgo.
- Riesgo de alucinacion: como todo modelo generativo de 0,6B, puede inventar terminos dialectales o traducciones plausibles pero incorrectas; conviene validar en dominios no cubiertos por el test.
- Limitaciones de contexto o idioma: solo se declara coreano (ko); no hay datos sobre longitud de contexto maxima ni sobre comportamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen/Qwen3-0.6B, cuyas condiciones deben verificarse por separado; la model card no detalla la licencia del modelo base.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-30, por lo que no hay evidencia de uso comunitario; el benchmark procede del propio autor y no de una evaluacion independiente.
- No se documentan hiperparametros de LoRA ni detalles del dataset, lo que dificulta reproducir el entrenamiento; los resultados por segmento se basan en subconjuntos pequenos (72 muestras en dialecto dificil).
- La variante ONNX y la Pro de 4B son repositorios distintos; no se garantiza paridad de comportamiento entre ellos.

## Enlaces

- Hugging Face: https://huggingface.co/wxxtae/jejuhufs-qwen3-0.6b-lora-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante Pro 4B: https://huggingface.co/wxxtae/jejuhufs-qwen3-4b-lora
- Variante ONNX para navegador: https://huggingface.co/wxxtae/jejuhufs-qwen3-0.6b-onnx
- Aplicacion en vivo: https://jejuhufs.vercel.app
- Modelo comparable postcn/Jeju-Standard_Korean_Translator: https://huggingface.co/postcn/Jeju-Standard_Korean_Translator
- Modelo comparable sbaru/jeju-satoru: https://huggingface.co/sbaru/jeju-satoru
