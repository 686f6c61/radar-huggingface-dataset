# Xylolabs/Qwen4-35B-A3B-NVFP4

## Resumen

Xylolabs/Qwen4-35B-A3B-NVFP4 es una version cuantizada en NVFP4 (formato FP4 E2M1 con grupos de 16 elementos, precision mixta de ModelOpt) del modelo multimodal Qwen/Qwen4-35B-A3B. La cuantizacion se ha realizado con OBS/GPTQ para inferencia FP4 en GPUs Hopper y Blackwell, y esta pensada para su uso con vLLM, SGLang o TensorRT-LLM. El repositorio ocupa 46,9 GB y mantiene la licencia Apache 2.0 del modelo base.

El modelo base Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision, de arquitectura MoE (35B parametros totales, 3B activos segun el sufijo A3B), que combina atencion lineal con atencion dispersa y un contexto nativo de 1.000.000 de tokens. Esta orientado a capacidades agenticas de largo horizonte, programacion y tareas de productividad sostenidas, con mejoras en eficiencia de tokens y un modo de razonamiento con niveles de esfuerzo.

La relevancia de esta ficha radica en que permite desplegar un modelo MoE multimodal de 35B en GPUs Hopper/Blackwell con un formato de pesos de 4 bits que reduce el espacio de memoria frente a BF16, a cambio de una degradacion medible en calidad (KL y top-1) documentada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion lineal + atencion dispersa) con codificador de vision; tipo qwen4_moe |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun sufijo A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card del modelo base) |
| Tipos de cuantizacion | NVFP4 (ModelOpt MIXED_PRECISION, grupo-16 FP4 E2M1); variantes W4A16 y W4A4 con activaciones FP4 dinamicas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de atencion lineal y atencion dispersa, disenada para reducir el coste de inferencia y la huella de cache en secuencias largas, lo que habilita la ventana de 1.000.000 de tokens. Incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo ni memoria de acelerador. Es un modelo de lenguaje causal con codificador de vision, entrenado en dos fases (preentrenamiento y postentrenamiento) y con un modo de razonamiento por niveles de esfuerzo.

Esta variante concreta no ha sido reentrenada: es una conversion y cuantizacion de los pesos de Qwen/Qwen4-35B-A3B mediante OBS/GPTQ, con precision mixta de ModelOpt y bloques de 16 elementos en FP4 E2M1. El autor documenta la evaluacion en NVIDIA H200 en dos modos: W4A16 (descuantizado a BF16) y W4A4 (con activaciones FP4 dinamicas). No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (modo de pensamiento, con etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de vision.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card del modelo base.
- Capacidades agenticas de largo horizonte y razonamiento multi-paso, orientadas a tareas de conocimiento sostenidas.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso, segun el autor del modelo base.
- Compatibilidad con vLLM, SGLang y TensorRT-LLM (cuantizacion modelopt / modelopt_fp4).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con una ventana de 1.000.000 de tokens, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia sin truncar, reduciendo la necesidad de resumenes intermedios.
- Agentes de productividad de largo horizonte: tareas que requieren decenas de pasos (busqueda, edicion, verificacion) se benefician del modo de razonamiento por niveles de esfuerzo y de la eficiencia de tokens, que reduce el coste por tarea completada.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante vLLM o SGLang con cuantizacion modelopt; el soporte de imagenes permite ademas revisar capturas de interfaz o diagramas.
- Desarrollo frontend y creativo asistido: el codificador de vision y las capacidades de codigo permiten convertir maquetas o capturas en codigo de interfaz, y asistir en flujos de modelado 3D o desarrollo de juegos.
- Analisis de documentos largos con imagenes: informes, contratos o manuales tecnicos con figuras y tablas, aprovechando el contexto de 1M tokens y la entrada multimodal.
- Despliegue self-hosted en GPUs Hopper/Blackwell: el formato NVFP4 reduce el espacio de pesos a 46,88 GB, lo que permite servir el modelo en una sola GPU H200 o B200 con vLLM/SGLang/TensorRT-LLM.
- Asistente de investigacion tecnica: resumen y comparacion de articulos con figuras, manteniendo el hilo de una sesion larga gracias al contexto extendido.

## Benchmarks y rendimiento

Datos publicados por el autor en NVIDIA H200 (PyTorch), comparando frente a BF16 en WikiText-2, chat y texto reservado. W4A16 se descuantiza a BF16; W4A4 usa activaciones FP4 dinamicas.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 46,88 GB | 0,065372 | 90,19% | 0,027413 | 0,074712 | 90,84% | 7/7 |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,108185 | 87,09% | 0,052129 | 0,123247 | 87,70% | - |
| Xylolabs Q8_0 | 59,89 GB | 0,029014 | 93,21% | 0,014375 | 0,031739 | 93,90% | 7/7 |
| Xylolabs Q6_K | 51,75 GB | 0,031585 | 92,77% | 0,013721 | 0,032931 | 93,74% | 7/7 |
| Xylolabs Q5_K_M | 42,37 GB | 0,034533 | 92,40% | 0,018050 | 0,039316 | 93,39% | 7/7 |
| Xylolabs Q4_K_M | 35,17 GB | 0,045978 | 91,76% | 0,024647 | 0,058253 | 91,85% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor remite a BENCHMARKS.md del repositorio para el detalle completo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 46,88 GB en NVFP4; hay que sumar cache KV y activaciones. Con contexto de 1M tokens el coste de cache crece, aunque la arquitectura hibrida de atencion lineal reduce la huella frente a atencion completa. No se proporciona cifra exacta de VRAM total.
- GPUs recomendadas: NVIDIA Hopper (H100, H200) y Blackwell (B200 y superiores), unico soporte de FP4 nativo. El autor evalua en H200.
- GPU de consumo: no cabe en GPUs de consumo actuales por el tamano de pesos (46,88 GB) y la falta de soporte FP4 nativo en RTX 4090/5090; para esas GPUs existen las variantes GGUF Q4_K_M (35,17 GB) y Q5_K_M (42,37 GB) del mismo autor.
- Opciones de despliegue: vLLM (`--quantization modelopt --trust-remote-code`), SGLang (`--quantization modelopt_fp4 --trust-remote-code`) y TensorRT-LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-NVFP4 | 35B MoE (3B activos) | 1.000.000 | NVFP4 W4A16 | 46,88 GB | apache-2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-GGUF (Q8_0) | 35B MoE (3B activos) | 1.000.000 | Q8_0 GGUF | 59,89 GB | apache-2.0 | Hugging Face |
| Xylolabs/Qwen4-35B-A3B-GGUF (Q4_K_M) | 35B MoE (3B activos) | 1.000.000 | Q4_K_M GGUF | 35,17 GB | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (3B activos) | 1.000.000 | BF16 | no disponible | apache-2.0 | Hugging Face |

Frente a las variantes GGUF, NVFP4 ofrece un mejor compromiso que Q4_K_M (KL de 0,065 frente a 0,046 en WikiText-2 y top-1 de 90,19% frente a 91,76%), a costa de un mayor tamano y de requerir hardware Hopper/Blackwell. Frente al modelo base en BF16, la cuantizacion introduce una degradacion medible documentada en la tabla de benchmarks.

## Limitaciones y advertencias

- Degradacion de calidad: la cuantizacion NVFP4 pierde unos 3-4 puntos de top-1 frente a Q8_0/Q6_K y presenta mayores divergencias KL; en modo W4A4 la caida es aun mayor (87,09% en WikiText-2).
- Hardware restringido: solo funciona en GPUs Hopper y Blackwell con soporte FP4 nativo; no es utilizable en GPUs anteriores ni en CPU.
- Dependencias de software: requiere versiones de vLLM, SGLang o TensorRT-LLM con soporte de Qwen4 y ModelOpt MIXED_PRECISION NVFP4, ademas de `--trust-remote-code`.
- Riesgo de alucinacion: inherente a modelos de lenguaje de este tipo; no hay datos especificos de evaluacion de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no se especifica la lista de idiomas soportados; la model card del modelo base no detalla cobertura linguistica en la informacion disponible.
- Licencia: Apache 2.0, permisiva para uso comercial, con la obligacion de mantener el aviso de licencia y las atribuciones correspondientes.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El contexto de 1M tokens es una capacidad del modelo base; el rendimiento real con contextos muy largos en esta cuantizacion no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variantes GGUF del mismo autor: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Detalle de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face del modelo
