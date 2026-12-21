# Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-GGUF es la version cuantizada en formato GGUF del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por Xylolabs. Se trata de un modelo de 8.490 millones de parametros disenado especificamente para tareas de decision: recibe una lectura de contexto (instrucciones, opciones candidatas, estado y plantilla) y devuelve decisiones estructuradas en JSON con probabilidades y puntuaciones asociadas.

El modelo base emplea una arquitectura Ministral 3 de tipo Transformer denso con atencion bidireccional, en precision BFloat16, y soporta una longitud maxima de entrada de 131.072 tokens (128K) por lectura. La variante GGUF permite ejecutar el modelo en hardware consumer y en entornos con memoria limitada mediante llama.cpp, con cuantizaciones que van desde Q8_0 (9,03 GB) hasta Q3_K_M (4,24 GB).

Su relevancia actual radica en que cubre un nicho poco comun: modelos especializados en clasificacion, triaje y decision estructurada con contexto muy largo, en lugar de generacion libre de texto. Al estar cuantizado con imatrix y publicado bajo licencia OpenMDW-1.1, resulta directamente desplegable en local sin dependencias de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 dense Transformer con atencion bidireccional |
| Parametros totales | 8,49B (8.489.553.920) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (128K) por lectura |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (base en BF16) |

## Arquitectura y entrenamiento

El modelo base es un Transformer denso de 8,49B de parametros con arquitectura Ministral 3 y atencion bidireccional. El diseno es peculiar: no es un modelo autoregresivo de generacion libre, sino un modelo de decision que realiza una unica pasada forward por lectura, donde cada pregunta o consulta tiene su propia lectura por defecto. La entrada puede ser texto o JSON, y la salida son decisiones JSON con probabilidades y puntuaciones. La ventana de entrada alcanza 131.072 tokens por lectura, incluyendo estado, instrucciones, opciones candidatas y tokens de plantilla.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La variante GGUF ha sido cuantizada por Xylolabs con imatrix, midiendo la divergencia KL frente al modelo BF16 en WikiText-2, chat y texto retenido, con resultados de Top-1 agreement entre el 94,87% (Q3_K_M) y el 99,38% (Q8_0).

## Capacidades

- Decision estructurada: recibe texto o JSON y devuelve decisiones en JSON con probabilidades y puntuaciones.
- Clasificacion y triaje: pensado como tarea final (clasificacion, enrutamiento, categorizacion).
- Razonamiento multi-paso como componente de sistemas mayores: el modelo puede actuar como paso de decision dentro de un pipeline.
- Contexto muy largo: hasta 131.072 tokens por lectura, adecuado para documentos extensos o historiales completos.
- Entrada en formato JSON: integracion directa con APIs y sistemas de agentes.
- Una pasada forward por lectura: inferencia rapida y determinista en comparacion con generacion autoregresiva.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el historial completo del ticket (hasta 128K tokens) y devuelve una decision JSON con la categoria, prioridad y probabilidad asociada, lo que permite enrutar automaticamente a equipos especializados.
- Clasificacion de documentos largos: contratos, informes o expedientes que superan la ventana tipica de otros modelos pueden procesarse en una sola lectura y devolver etiquetas con puntuacion de confianza.
- Moderacion de contenido con contexto: al aceptar hasta 131K tokens, puede evaluar conversaciones multi-turno completas y emitir una decision de moderacion con probabilidad, reduciendo falsos positivos por perdida de contexto.
- Enrutamiento de consultas en sistemas RAG: como paso intermedio que decide que indice, herramienta o subagente debe atender una consulta, devolviendo JSON con la ruta y su confianza.
- Evaluacion automatica de respuestas: dado un prompt, una respuesta candidata y criterios de evaluacion, el modelo emite una puntuacion estructurada, util para pipelines de evaluacion de calidad.
- Deteccion de intencion en asistentes conversacionales: clasifica la intencion del usuario con contexto largo y devuelve probabilidades por clase, integrándose en el orquestador del asistente.
- Decisiones de negocio sobre datos estructurados: al aceptar JSON de entrada, puede recibir un registro o estado y devolver una decision (aprobar/rechazar/escalar) con score, adecuado para scoring de riesgo o admision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion publicada es la fidelidad de cuantizacion frente al modelo BF16, medida con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,03 GB | 0,00216 | 0,00087 | 0,00333 | 0,00212 | 99,38% |
| Q6_K | 6,97 GB | 0,00388 | 0,00305 | 0,01372 | 0,00689 | 98,69% |
| Q5_K_M | 6,24 GB | 0,00743 | 0,00695 | 0,01599 | 0,01013 | 98,66% |
| Q5_K_S | 5,92 GB | 0,00979 | 0,00981 | 0,02226 | 0,01396 | 98,08% |
| Q4_K_M | 5,21 GB | 0,01285 | 0,01332 | 0,02496 | 0,01704 | 97,68% |
| Q4_K_S | 5,17 GB | 0,01529 | 0,01471 | 0,02729 | 0,01910 | 97,68% |
| IQ4_XS | 4,95 GB | 0,02511 | 0,03225 | 0,06525 | 0,04087 | 96,43% |
| Q3_K_M | 4,24 GB | 0,08824 | 0,06312 | 0,14716 | 0,09951 | 94,87% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,24 GB (Q3_K_M) y 9,03 GB (Q8_0) solo para pesos; anadir overhead de contexto KV, especialmente con ventanas de 128K tokens.
- Modelo base BF16: aproximadamente 17 GB de pesos mas overhead, segun la model card upstream.
- GPU recomendadas: NVIDIA Ampere o superiores (compute capability 8.0+) para el modelo BF16; para GGUF, cualquier GPU compatible con llama.cpp, incluidas RTX 3090, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_M (5,21 GB) o inferiores en GPUs de 8 GB o mas; Q8_0 requiere 10-12 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el modelo base BF16 puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles. Al ser un modelo de una sola pasada forward por lectura, la latencia deberia ser inferior a la de modelos autoregresivos de tamano similar, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks que permitan una comparativa cuantitativa fiable. A nivel de categoria, el modelo se posiciona frente a:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Decision 8B (GGUF) | 8,49B | 128K | Decision estructurada | OpenMDW-1.1 | Hugging Face (GGUF y BF16) |
| Nemotron 3.5 Decision 8B (BF16) | 8,49B | 128K | Decision estructurada | OpenMDW-1.1 | Hugging Face, NVIDIA API Catalog |
| Nemotron 3.5 Decision 8B (NVFP4) | 8,49B | 128K | Decision estructurada | OpenMDW-1.1 | Hugging Face |

No se identifican en la informacion disponible modelos comparables de otros autores especializados en decision estructurada con contexto de 128K.

## Limitaciones y advertencias

- Modelo especializado en decision: no esta disenado para generacion de texto libre, codigo ni conversacion abierta; usarlo fuera de su tarea prevista degrada la calidad.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue solido sin evaluacion previa.
- Riesgo de alucinacion en las decisiones: aunque devuelve probabilidades, estas no garantizan calibracion; conviene validar umbrales en datos propios.
- La cuantizacion Q3_K_M presenta una divergencia KL notablemente mayor (0,09951) y un Top-1 del 94,87%; no se recomienda para produccion con requisitos de precision.
- La ventana de 128K tokens implica un consumo de memoria KV significativo; en GPUs consumer con cuantizaciones bajas puede ser necesario reducir el contexto efectivo.
- Licencia OpenMDW-1.1: es necesario revisar los terminos completos antes de uso comercial; la model card indica que coincide con la del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion reciente sin validacion comunitaria extensa.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-NVFP4
- NVIDIA API Catalog: https://build.nvidia.com/nvidia/nemotron-3.5-decision-8b
- Pagina de desarrollador Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de herramientas de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Decision-8B-GGUF/blob/main/accuracy-by-size.csv
