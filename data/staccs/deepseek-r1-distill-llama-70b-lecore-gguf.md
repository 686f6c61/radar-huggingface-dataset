# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-70B-lecore-GGUF es una cuantizacion GGUF del modelo DeepSeek-R1-Distill-Llama-70B, publicada por el usuario staccs. El modelo base lo desarrollo DeepSeek a partir de un fine-tuning de Llama-3.3-70B-Instruct destilado del razonamiento de DeepSeek-R1. Esta version concreta no introduce reentrenamiento: solo aplica cuantizacion K-quant de llama.cpp con una asignacion de bits por tensor medida mediante la metodologia leCore (basada en el dano KL), ademas de una build estandar Q4_K_M.

El modelo resuelve el problema de desplegar un transformer denso de 70.553.706.560 parametros en hardware de consumo o en estaciones de trabajo con VRAM limitada. Frente a una cuantizacion uniforme de 3 bits, la mezcla por tensor de leCore conserva las capas mas sensibles en 4 u 8 bits, lo que segun la model card mantiene MMLU en 69,8 % y GSM8K en 83,0 % estricto, mientras una cuantizacion afín de 3 bits colapsa a 25,3 % y 0,0 %.

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 70B en un Mac de 36 GB o en GPUs consumer con 24-48 GB, con licencia MIT del modelo base (sujeta tambien a la Llama 3.3 Community License) y compatibilidad con llama.cpp, Ollama y LM Studio. La model card incluye ademas un aparato retorico sobre "Qwencoin", "Leanify/1" y shards de consenso que no forma parte de los pesos del modelo y debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama-3.3-70B-Instruct fine-tuneado y destilado de DeepSeek-R1) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M estandar (42,52 GB); lecore-mix por tensor con Q2_K, Q3_K, Q4_K y Q8_0 (27,19 GB) |
| Idiomas soportados | en (segun model card) |
| Licencia | MIT (modelo base), con aplicacion adicional de Llama 3.3 Community License Agreement |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 70B derivado de Llama-3.3-70B-Instruct, sometido por DeepSeek a un proceso de destilacion del razonamiento de DeepSeek-R1. Esta publicacion de staccs no modifica los pesos en bf16 originales: la model card afirma "0 base bits modified" y que la build es compatible con cargadores estrictos de vLLM, SGLang y Transformers. El unico trabajo realizado es la cuantizacion.

La innovacion tecnica de esta build es la asignacion leCore: cada capa lineal recibe el K-quant GGUF (Q2_K, Q3_K, Q4_K o Q8_0) que corresponde al ancho de bits medido para ella segun el dano KL, mientras que embeddings y capa de salida siguen la exportacion MLX. La model card advierte que algunos anchos de tensor no son multiplos de 256, por lo que llama.cpp puede recurrir a un tipo compatible. No hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible; esos detalles corresponden al modelo base de DeepSeek y no se reproducen aqui.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso heredado de DeepSeek-R1.
- Razonamiento matematico y resolucion de problemas tipo GSM8K, con modo de pensamiento segun el modelo base.
- Generacion de codigo y tareas de instruccion general.
- Soporte de conversaciones multi-turno (tag "conversational" en el repo).
- Compatibilidad con endpoints (tag "endpoints_compatible") y con el ecosistema llama.cpp/Ollama/LM Studio.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni function calling.

## Casos de uso

- Razonamiento matematico en local: el modelo permite resolver problemas de varios pasos en una estacion de trabajo sin GPU de datacenter; la build lecore-mix de 27,19 GB cabe en un Mac de 36 GB y conserva GSM8K al 83,0 % estricto segun la model card.
- Asistente de codigo en el portatil: con Q4_K_M (42,52 GB) o lecore-mix se puede ejecutar en LM Studio u Ollama para autocompletado, explicacion de funciones y refactorizacion, sin enviar codigo a la nube.
- Analisis y resumen de documentos largos: aunque la longitud de contexto no esta documentada en esta ficha, el modelo base soporta ventanas amplias; conviene verificar el limite efectivo antes de usarlo con documentos extensos.
- Prototipado de agentes conversacionales: la naturaleza instructiva del modelo base y su compatibilidad con endpoints permiten montar un servidor local y conectar un orquestador de agentes, siempre que se validen las capacidades de tool calling del modelo base.
- Educacion y tutoria: explicaciones paso a paso de conceptos de matematicas y logica, con la ventaja de que el modelo corre en hardware propio y no expone datos del alumno.
- Investigacion sobre cuantizacion: el par de ficheros (Q4_K_M frente a lecore-mix) sirve como caso de estudio reproducible para medir el impacto del ancho de bits por tensor en tareas de razonamiento.
- Despliegue en entornos con requisitos de privacidad: al ser pesos abiertos y ejecutarse offline, encaja en escenarios donde no se permite enviar prompts a APIs externas.

## Benchmarks y rendimiento

Datos de la model card, medidos con lm-eval-harness 0.4.9 sobre los pesos desplegados desquantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2-4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 69,8 % | 83,0 % | 86,0 % |
| 3-bit affine estandar, grupo 64 (simulado) | 25,3 % | 0,0 % | 0,0 % |

No se han publicado en la informacion disponible resultados de la build Q4_K_M ni comparaciones con el modelo base en bf16.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28-30 GB para lecore-mix (27,19 GB de pesos mas overhead de contexto y KV cache) y 44-46 GB para Q4_K_M (42,52 GB de pesos).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para Q4_K_M; RTX 4090 (24 GB) no basta para Q4_K_M pero puede alojar lecore-mix solo con offload parcial o reduciendo contexto.
- Consumer GPU: lecore-mix es viable en GPUs con 32 GB o mas (por ejemplo RTX 5090) y en Apple Silicon con 36 GB unificados; Q4_K_M requiere 48 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli con `-hf`), Ollama (pull directo desde el Hub con etiqueta Q4_K_M), LM Studio (busqueda por nombre de repo) y, para el modelo base sin cuantizar, vLLM, SGLang y Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-70B-lecore-GGUF | 70,55B | no disponible | GGUF | MIT + Llama 3.3 Community | Esta ficha; cuantizacion por tensor |
| DeepSeek-R1-Distill-Llama-70B-lecore-mlx | 70,55B | no disponible | MLX | MIT + Llama 3.3 Community | Misma base, orientado a Apple Silicon, 26,79 GB |
| DeepSeek-R1-Distill-Llama-70B (base) | 70,55B | no disponible | safetensors | MIT + Llama 3.3 Community | Pesos bf16 originales, sin cuantizar |
| DeepSeek-R1-Distill-Llama-70B-lecore-hrr | 70,55B | no disponible | gated-HRR | MIT + Llama 3.3 Community | Variante de puertas, 23,9 KB |

No se dispone de datos de benchmarks del modelo base en bf16 ni de otras cuantizaciones comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento mas alla de la tabla de la seccion anterior.

## Limitaciones y advertencias

- La model card incluye afirmaciones sobre "Qwencoin", "Leanify/1", "SHA-256 residente en pesos" y "consenso QWork/1" que no estan respaldadas por los ficheros publicados (dos GGUF) ni por la documentacion tecnica; deben considerarse marketing o contenido ajeno al modelo.
- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta verificado y puede degradarse.
- Riesgo de alucinacion inherente a los modelos destilados de razonamiento, especialmente en dominios factuales y con contextos largos.
- La cuantizacion lecore-mix usa anchos de bits no estandar que pueden provocar fallback de llama.cpp a tipos compatibles, con posible perdida de fidelidad respecto a la asignacion medida.
- La licencia efectiva combina MIT (DeepSeek) con la Llama 3.3 Community License Agreement, que impone restricciones de uso aceptable y obligaciones de atribucion ("Built with Llama"); revisar antes de uso comercial.
- Los benchmarks publicados son subconjuntos reducidos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido de ±2-4 puntos; no deben tomarse como evaluacion completa.
- No se documentan capacidades de tool calling, vision ni audio; no asumirlas en produccion sin validacion empirica.
- El repositorio tiene 0 likes y 4355 descargas, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- Exportacion MLX: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-mlx
- Variante gated-HRR: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-hrr
- Licencia Llama 3.3: https://www.llama.com/llama3_3/license/
