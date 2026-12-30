# wxxtae/jejuhufs-qwen3-4b-lora

## Resumen

JejuHufs Qwen3-4B Jeju Dialect LoRA (Pro) es un adaptador LoRA de traduccion bidireccional entre el dialecto de Jeju (제주어) y el coreano estandar (표준 한국어), desarrollado por wxxtae como parte de la familia de modelos JejuHufs (Rafiq). Se construye sobre el modelo base Qwen/Qwen3-4B y se distribuye como adaptador PEFT, no como modelo completo: el repositorio ocupa 0,3 GB y requiere cargar aparte el modelo base de 4.000 millones de parametros.

El adaptador resuelve la falta de herramientas precisas para traducir un dialecto coreano de baja disponibilidad, con un conjunto de datos curado de 100.000 registros bidireccionales (80.000 jeju→estandar y 20.000 estandar→jeju). Su relevancia actual reside en que el autor presenta resultados que superan a traductores anteriores en tamaño de parametros en un conjunto de prueba sellado y sin fuga de hablantes, con chrF++ de 86,81 y sacreBLEU de 82,21.

La familia JejuHufs se divide en dos pistas: la pista Pro (este repositorio, orientada a servidor y alta precision) y la pista Mobile (wxxtae/jejuhufs-qwen3-0.6b-onnx, para ejecucion en dispositivo con WebGPU/WASM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | Base de 4.000 millones; adaptador con 66,06 millones de parametros entrenables (1,62 %) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko); dialecto de Jeju y coreano estandar |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT; libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador mas un modelo base Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El LoRA usa rango r=32, lora_alpha=64 y se aplica a todas las proyecciones de atencion y MLP (q/k/v/o/gate/up/down_proj), con 66,06 millones de parametros entrenables, un 1,62 % del total. El adaptador se distribuye como checkpoint de PEFT y necesita cargarse sobre Qwen/Qwen3-4B; el checkpoint destacado es ckpt-2000, entrenado aproximadamente 0,69 epocas.

Los datos proceden de 100.000 registros bidireccionales (80.000 jeju→estandar y 20.000 estandar→jeju) derivados de `Junhoee/Jeju-Standard-Translation`, con 13.934 filas eliminadas por ruido de transcripcion (AI Hub) y particion estricta por perfil de hablante con 0 % de solapamiento entre entrenamiento y prueba (conjunto de 200 frases y 229 perfiles de hablante no vistos). No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni el numero de tokens de entrenamiento. La model card menciona etiquetas think a traves del parametro `enable_thinking=False` del template de chat.

## Capacidades

- Traduccion bidireccional jeju → coreano estandar y coreano estandar → jeju, con salida de una sola traduccion limpia.
- Ajuste de tono y significado segun el prompt de sistema; el ejemplo oficial pide conservar significado y tono y emitir solo la traduccion.
- Ejecucion de inferencia en modo sin pensamiento mediante `enable_thinking=False` en el template de chat de Qwen3.
- Hereda capacidades generales del modelo base Qwen3-4B (generacion de texto, razonamiento, codigo), aunque el adaptador esta especializado en traduccion dialectal.
- Integracion con el ecosistema PEFT/Transformers, lo que permite cargarlo sobre el base sin fusionar pesos.

## Casos de uso

- Traduccion automatica de contenidos en dialecto de Jeju: transcripciones de entrevistas, documentos historicos o publicaciones regionales se traducen a coreano estandar con un chrF++ de 86,81 en el conjunto de prueba del autor, lo que lo hace apto para procesar grandes volumenes con revision humana ligera.
- Atencion ciudadana y administracion publica: se puede desplegar en un endpoint de servidor que traduzca las consultas de hablantes de Jeju a coreano estandar antes de pasarlas a un sistema de tickets o a un agente conversacional.
- Subtitulado y transcripcion de audio en dialecto: como etapa downstream de un ASR sobre audio en Jeju, el modelo unicamente escribe la traduccion; se combina con un pipeline STT → LoRA → postproceso.
- Normalizacion de corpus dialectal para investigacion linguistica: el modelo permite homogeneizar corpus con ortografia dialectal heterogenea a coreano estandar para analisis comparado y anotacion.
- Traduccion inversa (estandar → jeju) en productos culturales: generacion de dialogos o material educativo en dialecto a partir de textos estandar, con el conjunto de entrenamiento que incluye 20.000 pares de este tipo.
- Servicio en dispositivo movil con la misma familia: aunque este checkpoint es la pista Pro para servidor, los prompts y el formato de salida son compatibles con la variante ONNX de 0,6B (pista Mobile), lo que permite un desarrollo y validacion unicos.
- Evaluacion de chatbots regionales: la familia JejuHufs incluye una aplicacion en vivo (jejuhufs.vercel.app) que sirve como demo interactiva, y este adaptador puede alojar la variante de servidor de mayor precision.

## Benchmarks y rendimiento

Evaluacion en un conjunto de prueba sellado, disjunto por perfil de hablante (0 % de fuga), de 200 frases con 229 perfiles de hablante no vistos (72 dificiles, 76 medios, 52 faciles):

| Puesto | Modelo | Configuracion | chrF++ | sacreBLEU | CER (%) | Exact match | Hard chrF++ |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | JejuHufs Qwen3-4B Pro (ckpt-2000) | LoRA 4B, r=32, 0,69 epocas | 86,81 | 82,21 | 6,04 | 49,0 % | 77,67 |
| 2 | JejuHufs Qwen3-0.6B Mobile (fp16) | LoRA 0,6B, r=32, 1 epoca | 85,79 | 82,08 | 6,66 | 47,0 % | 73,56 |
| 3 | postcn/Jeju-Standard_Korean_Translator | Ajuste completo 88M | 85,15 | 78,18 | 6,68 | 47,0 % | 74,58 |
| 4 | sbaru/jeju-satoru | KoBART 124M | 83,02 | 70,91 | 8,92 | 21,5 % | 72,33 |

El adaptador Pro lidera en todas las metricas, con una ventaja de 1,66 puntos de chrF++ sobre el segundo clasificado y de 3,09 puntos de sacreBLEU sobre el tercero. La diferencia es especialmente marcada en frases dificiles (77,67 frente a 73,56 del movil y 74,58 del traductor de 88M). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-4B en bfloat16 exige aproximadamente 8 GB de VRAM solo para los pesos; el adaptador suma 66,06 millones de parametros (unos 0,13 GB en bfloat16) y el repositorio ocupa 0,3 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para servicio en produccion con vLLM o TGI; tarjetas de 16 GB como RTX 4080, RTX 4090 o RTX A4000 son suficientes en bfloat16 o con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura y en tarjetas de 12-16 GB si se cuantiza el base.
- Opciones de despliegue: Transformers + PEFT (ejemplo oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama tras convertir el base y los pesos a GGUF. La pista Mobile de la familia usa ONNX con WebGPU/WASM, pero es otro repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / setup | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| JejuHufs Qwen3-4B Pro (este) | 4B base + 66,06M LoRA | Traduccion bidireccional jeju-coreano | Apache 2.0 | Hugging Face (PEFT) |
| JejuHufs Qwen3-0.6B Mobile | 0,6B base + LoRA | On-device (ONNX, WebGPU/WASM) | No disponible en la informacion proporcionada | Hugging Face (ONNX) |
| postcn/Jeju-Standard_Korean_Translator | 88M, ajuste completo | Traduccion jeju-coreano | No disponible en la informacion proporcionada | Hugging Face |
| sbaru/jeju-satoru | 124M (KoBART) | Traduccion jeju-coreano | No disponible en la informacion proporcionada | Hugging Face |

En rendimiento, el adaptador Pro supera a los dos traductores especializados de menor tamano en todas las metricas del conjunto de prueba del autor. Su desventaja es de recursos: necesita aproximadamente 8 GB de VRAM frente al rango de 1-2 GB de los modelos de 88M y 124M.

## Limitaciones y advertencias

- Datos de evaluacion generados y publicados por el propio autor: no hay verificacion independiente de los resultados de chrF++, sacreBLEU y exact match, y la evaluacion se limita a 200 frases.
- El modelo traduce solo coreano y dialecto de Jeju; no se declara soporte de otros idiomas.
- Longitud de contexto sin documentar en la model card; conviene probar frases largas o parrafos antes de usarlo en produccion con entradas extensas.
- El adaptador esta entrenado sobre Qwen/Qwen3-4B y deberia cargarse solo sobre ese base; fusionarlo o montarlo sobre otro checkpoint rompe el comportamiento entrenado.
- El ejemplo usa `do_sample=False` y `max_new_tokens=96`, lo que sugiere una tarea de salida corta: no esta pensado para generaciones narrativas largas.
- Riesgo de alucinacion y sesgo heredados del modelo base Qwen3-4B, ademas de los sesgos propios del corpus dialectal de origen, que no se detalla.
- La licencia Apache 2.0 del adaptador es permisiva, pero el uso comercial requiere verificar tambien la licencia del modelo base (Apache 2.0) y de la fuente de los datos, `Junhoee/Jeju-Standard-Translation` (cobertura de la retirada de filas de AI Hub no se detalla).
- Repositorio muy reciente (creado y actualizado el 30 de diciembre de 2026) y con cero descargas y cero likes en el momento de la ficha: no hay historial de uso comunitario que valide la estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/wxxtae/jejuhufs-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Pista Mobile: https://huggingface.co/wxxtae/jejuhufs-qwen3-0.6b-onnx
- Aplicacion en vivo: https://jejuhufs.vercel.app
- Dataset de origen citado: `Junhoee/Jeju-Standard-Translation` (no se proporciona URL directa en la informacion disponible)
- Comparativa externa: `postcn/Jeju-Standard_Korean_Translator` y `sbaru/jeju-satoru` (no se proporcionan URL directas en la informacion disponible)
