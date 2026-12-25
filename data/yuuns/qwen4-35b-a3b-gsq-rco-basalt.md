# yuuns/Qwen4-35B-A3B-GSQ-RCO-Basalt

## Resumen
Qwen4-35B-A3B-GSQ-RCO-Basalt es una redistribucion en el formato Basalt de los cuantizados GGUF GSQ-RCO de ISTA-DASLab para el modelo Qwen4-35B-A3B. El modelo es una variante de arquitectura Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, orientada a tareas de imagen-texto-a-texto, es decir, con capacidad de entrada multimodal de imagenes.

El autor, yuuns, ha empaquetado en un unico archivo `.basalt` los pesos cuantizados, el proyector de vision (`mmproj` en BF16) y un borrador DFlash2 para decodificacion especulativa, eliminando la necesidad de descargar componentes separados. La relevancia principal es practica: ofrece alternativas de 2 y 3 bits (entre 28 y 31,3 GB) que permiten ejecutar un modelo multimodal de 35B en GPUs de consumo o en nodos con VRAM limitada, algo inviable en precision completa.

La ficha corresponde a un artefacto de cuantizacion experimental: la propia model card advierte explicitamente de que las conversiones no han sido verificadas todavia y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL (2 bits); IQ3_XXS, IQ3_S (3 bits); segunda parte IQ4_NL n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (`.basalt`, archivo unico con pesos + mmproj + drafter) |

Tabla de archivos publicados:

| Bits | Cuantizacion | Tamano del archivo |
|---|---|---|
| 2-bit | IQ2_S | 28 GB |
| 2-bit | Q2_K_XL | 29,1 GB |
| 3-bit | IQ3_XXS | 30,2 GB |
| 3-bit | IQ3_S | 31,3 GB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. La porcion multimodal corresponde a un proyector de vision en BF16 (`mmproj`) que permite el pipeline `image-text-to-text`.

Sobre esta base, ISTA-DASLab aplica una cuantizacion GSQ-RCO (mixed-precision con un primer bloque GSQ-RCO en GGUF y una segunda parte IQ4_NL n-gram de Unsloth). El artefacto de yuuns anade un borrador DFlash2 para decodificacion especulativa, integrado en el mismo archivo, y se convierte con `tools/convert/convert.py` de Basalt usando las opciones `--mmproj`, `--compat-bf16` y `--drafter`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, composicion de datos ni si hubo RLHF o DPO del modelo base.

## Capacidades
- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Entrada de imagenes: el archivo incluye el proyector de vision BF16, habilitando tareas de vision-lenguaje (descripcion, VQA, OCR aproximado).
- Decodificacion especulativa mediante el borrador DFlash2 incluido, que puede acelerar la generacion.
- Compatibilidad con el ecosistema de cuantizacion GGUF de origen (GSQ-RCO e IQ4_NL).
- Ejecucion en un unico archivo, sin descargas adicionales de mmproj o drafter.
- Soporte de tool calling, agentes, modo thinking, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue multimodal en GPU de consumo: con cuantizaciones de 28-31 GB, el modelo puede cargarse en GPUs como RTX 6000 Ada, RTX A6000 o similares con 32-48 GB de VRAM para prototipos de vision-lenguaje.
- Asistentes de descripcion de imagen y analisis visual en entornos con presupuesto de memoria limitado, aprovechando el mmproj integrado sin componentes externos.
- Evaluacion y benchmarking de cuantizaciones GSQ-RCO: el paquete permite comparar IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S en un mismo pipeline Basalt.
- Pruebas de decodificacion especulativa: el DFlash2 drafter integrado permite medir el speedup de generacion frente a decodificacion autoregresiva estandar.
- Investigacion sobre modelos MoE multimodal cuantizados: util para estudiar la degradacion de calidad entre 2 y 3 bits en tareas de imagen-texto.
- Prototipado rapido de aplicaciones RAG multimodal o extraccion de informacion de documentos escaneados en infraestructura propia.
- Validacion de formatos Basalt en pipelines de inferencia alternativos (la libreria declarada es `basalt`).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte de que las conversiones no estan verificadas y el repositorio no incluye metricas (MMLU, HumanEval, GSM8K, MMMU ni similares).

## Requisitos de hardware
- VRAM estimada: 28 GB para IQ2_S, 29,1 GB para Q2_K_XL, 30,2 GB para IQ3_XXS y 31,3 GB para IQ3_S, mas overhead de contexto KV y del backend Basalt.
- GPU recomendadas: RTX 6000 Ada / A6000 (48 GB), RTX 4090 (24 GB, insuficiente para cargar el archivo completo), A100/H100 (64-80 GB) para margen amplio.
- En consumer GPU: no cabe integro en RTX 4090 de 24 GB; requeriria offloading parcial y perdida de rendimiento. Si cabe en GPUs de 32 GB o mas.
- Opciones de despliegue: backend Basalt (libreria declarada). La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta indicada; al derivar de GGUF, podria requerir conversion adicional, aunque el archivo `.basalt` no es un GGUF estandar.
- Latencia y throughput: no disponibles; el DFlash2 drafter podria reducir la latencia, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yuuns/Qwen4-35B-A3B-GSQ-RCO-Basalt | 35B totales / 3B activos | no disponible | sin benchmarks | Apache-2.0 | HF, 0 descargas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | no disponible | no disponible | no disponible | HF (base de este artefacto) |
| Qwen4-35B-A3B (modelo base) | 35B / 3B activos | no disponible | no disponible | no disponible | HF (Qwen team) |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria (por ejemplo, otros MoE multimodal de ~35B). La comparativa se limita a la relacion de derivacion entre los tres artefactos.

## Limitaciones y advertencias
- Conversiones no verificadas: la model card indica "Not tested yet"; el estado experimental puede implicar errores de conversion.
- Sin benchmarks ni evaluaciones de calidad de la cuantizacion: el impacto de la cuantizacion a 2 y 3 bits sobre capacidades de vision y razonamiento no esta medido.
- Sin datos de sesgos, idiomas soportados ni riesgo de alucinacion cuantificados.
- Licencia Apache-2.0 en este artefacto, pero la licencia y condiciones del modelo base Qwen4-35B-A3B no se detallan aqui; conviene verificar antes de uso comercial.
- El formato `.basalt` es especifico de la libreria Basalt; la portabilidad a frameworks estandar (vLLM, llama.cpp) no esta garantizada.
- Repositorio sin traccion (0 descargas, 0 likes) y creado el 24-12-2026, lo que sugiere un artefacto reciente y no validado por la comunidad.
- La segunda parte del cuantizado proviene de Unsloth (IQ4_NL n-gram), lo que introduce dependencia de terceros y de su procedencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yuuns/Qwen4-35B-A3B-GSQ-RCO-Basalt
- Modelo base (cuantizados GGUF GSQ-RCO): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Archivos individuales: https://huggingface.co/yuuns/Qwen4-35B-A3B-GSQ-RCO-Basalt/tree/main
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
