# RadixArk/Qwen4-35B-A3B-NVFP4

## Resumen

RadixArk/Qwen4-35B-A3B-NVFP4 es la version cuantizada a NVFP4 del modelo multimodal Qwen4-35B-A3B de Qwen (Alibaba). Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: RadixArk aplica cuantizacion post-entrenamiento con NVIDIA Model Optimizer (v0.48.0) sobre los pesos originales en BF16, reduciendo el tamano del repositorio de 113,6 GB a 46,9 GB sin reentrenar ni ajustar el modelo.

El modelo base es un transformer MoE hibrido y nativamente multimodal, con 40 capas de lenguaje que combinan atencion lineal Gated DeltaNet (30 capas) y Qwen Sparse Attention (10 capas), 256 expertos enrutados por capa con top-8, un experto compartido y una capa MTP para decodificacion especulativa. El contexto nativo alcanza 1.048.576 tokens y acepta texto, imagen y video como entrada.

La relevancia de este checkpoint es practica: permite desplegar un modelo de 35B parametros totales (unos 3B activos por token) en precision FP4 sobre hardware NVIDIA Blackwell, con un footprint de pesos de 46,9 GB en 11 shards, lo que facilita su servicio en configuraciones de dos GPU GB300 con SGLang y decodificacion especulativa NEXTN lista para usar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + Qwen Sparse Attention), multimodal nativo |
| Parametros totales | 56.823.261.843 (dato de safetensors); 35B en el modelo base, ~3B activos por token, mas 20B de embedding n-gram y 2B de MTP |
| Parametros activos | ~3B por token (MoE top-8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, group size 16, escalas FP8-E4M3), FP8-E4M3 (embedding PLE n-gram); resto en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 46,9 GB); libreria Model Optimizer |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion: 40 capas de lenguaje organizadas en 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguidas de 1 x (Qwen Sparse Attention -> MoE). Esto da 30 capas de atencion lineal GDN y 10 capas de atencion completa QSA, con un indexer en las capas QSA. Cada capa MoE contiene 256 expertos enrutados (top-8) mas un experto compartido, con hiperconexiones residuales de 4 flujos (rango de cuello de botella 256). Ademas incluye un embedding PLE n-gram de 128 shards (10 millones de bigramas/trigramas en la capa 2), un codificador de vision de 27 bloques y una capa MTP/NextN nativa.

RadixArk no entreno ni ajusto este checkpoint: la informacion de entrenamiento se hereda del modelo base de Qwen y no se detalla en la model card de la version cuantizada. La cuantizacion se aplico unicamente a los expertos enrutados de las 40 capas MoE (30.720 entradas lineales) en NVFP4 W4A4 con group size 16, y al embedding PLE en FP8-E4M3. El resto de componentes (atencion, hiperconexiones, expertos compartidos, routers, normas, embeddings de token, lm_head, codificador de vision y los 31 tensores MTP) se mantienen en BF16 nativo byte a byte (1.258 tensores sin cambios). La calibracion uso 512 muestras empaquetadas con zero-padding a longitud 2.048 del dataset nvidia/Nemotron-Post-Training-Dataset-v3, con metodo local_hessian y propagacion QDQ por capas. La cache KV no esta cuantizada.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo thinking (etiquetas think) y parametros de muestreo recomendados (temperature 1.0, top_p 0.95, top_k 20).
- Comprension multimodal de imagen y video como entrada, con salida exclusivamente de texto.
- Generacion de codigo y uso en flujos agenticos, incluyendo Terminal-Bench 2.1 como benchmark de referencia.
- Razonamiento matematico (GSM8K, AIME 2025 evaluados en este checkpoint).
- Soporte de tool calling / function calling mediante el parser qwen4 de SGLang.
- Capacidad de contexto largo: hasta 1.048.576 tokens nativos.
- Decodificacion especulativa NEXTN con la capa MTP en BF16, funcional out of the box.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con documentos extensos adjuntos gracias a su ventana de 1.048.576 tokens, manteniendo contexto de historiales largos sin truncado.
- Generacion de codigo en produccion: con tool calling y parser qwen4 en SGLang, se integra en pipelines de CI/CD y asistentes de IDE que necesitan invocar herramientas externas y razonar sobre repositorios completos.
- Agentes autonomos de terminal: el modelo fue evaluado en Terminal-Bench 2.1, por lo que es adecuado para agentes que ejecutan comandos, interpretan salida y encadenan pasos multi-step.
- Analisis de documentos con imagenes: al aceptar imagen y texto, sirve para extraer y razonar sobre capturas, diagramas o paginas escaneadas en flujos de back office.
- Procesamiento de video para resumenes: la entrada de video permite generar descripciones, transcripciones de eventos visuales o resumenes de reuniones en pipelines de contenido.
- Razonamiento matematico asistido: util para tutoria automatica o validacion de problemas en entornos educativos, con el modo thinking activado para problemas de varios pasos.
- Despliegue economico en Blackwell: al reducir los pesos a 46,9 GB en NVFP4, permite servir un modelo de 35B totales en dos GPU GB300 con TP=2 y decodificacion especulativa, abaratando el coste por token frente al BF16.

## Benchmarks y rendimiento

La model card menciona evaluacion en GSM8K, AIME 2025 y Terminal-Bench 2.1 sobre 2x NVIDIA GB300 con SGLang (TP=2, NEXTN 3/1/4), pero la tabla de resultados aparece truncada en la informacion disponible y no se proporcionan las puntuaciones numericas.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 46,9 GB; con cache KV sin cuantizar y contexto largo, el consumo real supera ese valor de forma significativa.
- GPU recomendadas: NVIDIA Blackwell, validado en GB300; la model card indica que el checkpoint se produjo y valido en GB300.
- Configuracion de referencia: 2x GB300 con tensor parallelism TP=2 y decodificacion especulativa NEXTN (3 pasos, topk 1, 4 draft tokens).
- Cabe en consumer GPU: no disponible; no se documenta soporte para RTX 4090 ni GPUs consumer.
- Opciones de despliegue: SGLang es el unico runtime soportado segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Parametros de lanzamiento relevantes: --qsa-indexer-dtype fp8_e4m3, --linear-attn-prefill-backend flashinfer, --linear-attn-decode-backend flashinfer, --mamba-ssm-dtype bfloat16, --reasoning-parser qwen4, --tool-call-parser qwen4.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales (35B base, ~3B activos) | 1.048.576 | NVFP4 W4A4 + FP8 PLE | Apache 2.0 | SGLang (Blackwell) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | 1.048.576 | BF16 nativo | Apache 2.0 | SGLang |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base en BF16: misma arquitectura y capacidades, pero con pesos de 113,6 GB frente a 46,9 GB, lo que reduce los requisitos de memoria y el numero de shards (33 frente a 11). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint derivado: RadixArk no entrena ni ajusta el modelo, por lo que las capacidades, sesgos y limitaciones se heredan del Qwen4-35B-A3B original.
- La cuantizacion NVFP4 puede introducir degradacion de precision frente al BF16, especialmente en tareas sensibles; los benchmarks comparativos no estan disponibles en la informacion.
- Solo se soporta SGLang como runtime y NVIDIA Blackwell como hardware validado; no hay garantia de funcionamiento en otras GPUs o frameworks.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- Idiomas soportados no especificados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datasets de calibracion (nvidia/Nemotron-Post-Training-Dataset-v3) para cumplimiento completo.
- El contexto de 1.048.576 tokens implica un coste de memoria de cache KV elevado; la cache no esta cuantizada en este checkpoint.
- La tabla de benchmarks de la model card aparece truncada, por lo que no se pueden verificar las puntuaciones reales del checkpoint cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base sincronizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- SGLang: https://github.com/sgl-project/sglang
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v3
- Licencia Apache 2.0: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/blob/main/LICENSE
