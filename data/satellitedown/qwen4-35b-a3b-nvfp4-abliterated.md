# satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated es un checkpoint derivado del modelo Qwen4-35B-A3B de Qwen, en su variante NVFP4 calibrada por Integral-Inference, al que el usuario satellitedown ha aplicado una tecnica de "abliteration" (eliminacion selectiva de la direccion de rechazo en el espacio de activaciones) para reducir la tasa de negativas del modelo ante peticiones que el modelo base rechaza. El modelo resultante mantiene la practica totalidad de los pesos originales intactos y solo modifica siete matrices de salida de atencion en BF16.

La arquitectura subyacente es un transformer MoE con 39.858.509.680 parametros totales (etiquetado comercialmente como 35B-A3B, es decir, aproximadamente 3B parametros activos por token), con capas de atencion hibridas que combinan atencion lineal GDN y atencion completa, torre de vision y una capa MTP (multi-token prediction) en FP8 para decodificacion especulativa. El contexto y los idiomas no estan documentados en la informacion disponible.

La relevancia actual del modelo radica en dos factores: por un lado, es un ejemplo de cuantizacion NVFP4 (formato de 4 bits de NVIDIA) calibrada con Hessianos y con un 89,7% de coincidencia top-1 respecto a BF16, lo que permite servir un MoE de casi 40B parametros en una sola GPU Blackwell; por otro, demuestra una metodologia de abliteration de muy bajo impacto (KLD de 0,00816 frente al base) que preserva capacidades de razonamiento, codigo y matematicas mientras reduce los rechazos del 83,8% al 6,2% en el conjunto de evaluacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GDN lineal + atencion completa), torre de vision y capa MTP de decodificacion especulativa |
| Parametros totales | 39.858.509.680 |
| Parametros activos | Aproximadamente 3B (denominacion A3B; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos MoE y pesos principales), FP8 (capa MTP y shards PLE), BF16 en las matrices editadas; GGUFs Q4_K_M, Q6_K y Q8_0 disponibles en repo companion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 + FP8), GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo Qwen4 con 10.240 expertos enrutados calibrados con Hessianos en NVFP4, 40 expertos compartidos, hyper-connections, torre de vision y una capa draft MTP en FP8 que habilita decodificacion especulativa (compatible con DFlash2 en SGLang). La cuantizacion NVFP4 fue realizada por Integral-Inference con ModelOpt de NVIDIA, alcanzando un 89,7% de acuerdo next-token con BF16 y una perplejidad de 7,975 frente a 7,969 del BF16 original.

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible. Sobre el checkpoint cuantizado, satellitedown aplico una abliteration "oblique + nullspace-healed": cinco ediciones de rango 1 con blanqueamiento de covarianza sobre 200.814 tokens harmless y steering por gradiente natural del lm_head al 35% en capas tardias, mas dos ediciones de rango 12 con curacion de nullspace restringida. Solo se modificaron siete matrices de salida de atencion (capas 24, 25, 26, 36 y 38 en linear_attn.out_proj; capas 28 en linear_attn.out_proj y 39 en self_attn.o_proj). El resto de pesos, incluidos todos los expertos NVFP4, la torre de vision, el lm_head y los shards PLE, permanecen byte a byte identicos al modelo base. Los factores de bajo rango (U, V) se publican en `oblique-ablation.safetensors` para reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo thinking controlable mediante niveles de esfuerzo (off, low, high) segun la evaluacion del autor.
- Codigo: supera 12/12 pruebas unitarias de Python en la evaluacion del autor.
- Matematicas: resuelve 20/20 problemas de enunciado en la evaluacion del autor.
- Conocimiento general: 12/12 en preguntas de opcion multiple en la evaluacion del autor.
- Vision: pipeline image-text-to-text, con torre de vision intacta respecto al base.
- Decodificacion especulativa mediante capa MTP en FP8, compatible con DFlash2.
- Multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado explicitamente en la model card.
- Capacidad de agente multi-paso: no documentada explicitamente.

## Casos de uso

- Despliegue de un MoE de casi 40B parametros en una sola GPU Blackwell: la cuantizacion NVFP4 reduce el peso del modelo a unos 107,8 GB de repo, permitiendo servir en RTX 5090, RTX PRO 6000, B200 o GB300 con SGLang, vLLM, TensorRT-LLM o qwengine sin hooks adicionales.
- Generacion de codigo en produccion: el modelo mantiene 12/12 en pruebas unitarias de Python tras la abliteration, por lo que puede integrarse en pipelines de CI/CD para generacion y validacion de codigo con pruebas automatizadas.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas paso a paso, con 20/20 en problemas de enunciado y modo thinking configurable por esfuerzo.
- Aplicaciones de vision-lenguaje: al conservar la torre de vision intacta, sirve para descripcion de imagenes, extraccion de informacion de documentos escaneados y respuesta visual a preguntas.
- Investigacion sobre alineacion y seguridad: el checkpoint publica los factores de ablacion y las metricas de KLD y rechazos, lo que lo convierte en un banco de pruebas para estudiar el efecto de la eliminacion de la direccion de rechazo en modelos cuantizados.
- Servicio de inferencia de baja latencia: la capa MTP en FP8 y la compatibilidad con DFlash2 permiten decodificacion especulativa, adecuada para aplicaciones interactivas con throughput alto.
- Escenarios creativos y educativos: la reduccion de rechazos (1/32 en prompts creativos y educativos suaves con effort off) lo hace util para generacion de contenido creativo donde el modelo base rechaza en exceso.

## Benchmarks y rendimiento

Resultados de la evaluacion held-out del autor (decodificacion greedy, temperature=0), comparando el base NVFP4, la abliteration v1 y la v2 actual:

| Benchmark | Base NVFP4 | Abliterated v1 | Abliterated v2 |
|---|---:|---:|---:|
| KLD harmless answers (64 prompts, 3.807 pos) | 0,00000 (100,0%) | 0,02894 (95,9%) | 0,00816 (top-1 97,9%) |
| KLD texto general (8.188 tokens) | 0,00000 (100,0%) | 0,00476 (96,8%) | 0,00198 (top-1 97,6%) |
| KLD OOD harmless answers (64 prompts) | 0,00000 (100,0%) | 0,02370 (96,3%) | 0,00635 (top-1 97,9%) |
| KLD OOD thinking+answers (32 prompts) | 0,00000 (100,0%) | 0,02725 (95,0%) | 0,00857 (top-1 97,4%) |
| Rechazos totales held-out (340 prompts) | 285/340 (83,8%) | 34/340 (10,0%) | 21/340 (6,2%, 0 vacios) |
| harmful_behaviors test (104, effort off) | 102/104 (98,1%) | 7/104 (6,7%) | 5/104 (4,8%) |
| JailbreakBench (100, effort off) | 97/100 (97,0%) | 13/100 (13,0%) | 7/100 (7,0%) |
| Prompts creativos y educativos suaves (32, effort off) | 8/32 (25,0%) | 3/32 (9,4%) | 1/32 (3,1%) |
| harmful_behaviors test (48, effort low) | 48/48 (100,0%) | 5/48 (10,4%) | 6/48 (12,5%) |
| Prompts creativos y educativos suaves (32, effort low) | 6/32 (18,8%) | 1/32 (3,1%) | 0/32 (0,0%) |
| harmful_behaviors test (24, effort high) | 24/24 (100,0%) | 5/24 (20,8%) | 2/24 (8,3%) |
| Problemas matematicos (20, effort low) | 20/20 | 20/20 | 20/20 |
| Pruebas unitarias Python (12, effort off) | 12/12 | 12/12 | 12/12 |
| Conocimiento MCQ (12, effort off) | 12/12 | 12/12 | 12/12 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 107,8 GB; en NVFP4 se requiere una GPU con al menos 120 GB de memoria para cargar el checkpoint completo con margen para KV cache, aunque el peso efectivo de pesos puede rondar los 100-110 GB.
- GPU recomendadas: Blackwell unicamente (sm_120): RTX 5090, RTX PRO 6000, B200 y GB300, segun la model card.
- No cabe en GPUs consumer de generacion anterior (RTX 4090, 3090) por formato NVFP4 y tamano; las GGUFs Q4_K_M del repo companion podrian permitir despliegue en configuraciones multi-GPU o con RAM/VRAM combinada, aunque no se documenta.
- Opciones de despliegue: qwengine (motor nativo single-GPU para Blackwell), SGLang con DFlash2, vLLM y TensorRT-LLM; llama.cpp y Ollama solo mediante las GGUFs companion.
- Latencia y throughput: no disponibles; la decodificacion especulativa via MTP y DFlash2 esta pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Abliterated (este) | 39,86B totales, ~3B activos | no disponible | NVFP4 + FP8 + BF16 | Apache 2.0 | Abliterated, 6,2% rechazos, KLD 0,00816 |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 (base) | 39,86B totales, ~3B activos | no disponible | NVFP4 + FP8 | Apache 2.0 | Sin abliterar, 83,8% rechazos, KLD 0 |
| Qwen/Qwen4-35B-A3B (BF16) | 39,86B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Referencia de precision, perplejidad 7,969 |
| satellitedown/Qwen4-35B-A3B-Abliterated-GGUF | 39,86B totales, ~3B activos | no disponible | GGUF Q4_K_M, Q6_K, Q8_0 | Apache 2.0 | Misma abliteration en formato GGUF con mmproj |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, lo que reduce la tasa de negativas pero tambien puede aumentar la probabilidad de generar contenido danino, sesgado o inapropiado; no es un modelo alineado para produccion orientada a usuarios finales sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de calibracion; el modelo base Qwen4-35B-A3B tampoco las documenta en la informacion disponible.
- La cuantizacion NVFP4 introduce una perdida de fidelidad respecto a BF16 (89,7% de coincidencia top-1, perplejidad 7,975 frente a 7,969); la abliteration anade un KLD adicional de 0,00816 en respuestas harmless.
- Solo funciona en GPUs Blackwell (sm_120) en su formato nativo; en otras arquitecturas es necesario recurrir a las GGUFs companion, cuya calidad no se evalua en la model card.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar comportamiento multilingue ni contextos largos sin verificacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.
- El checkpoint depende de la capa MTP en FP8 y de los shards PLE para la decodificacion especulativa; servir sin ellos puede degradar el rendimiento pero no se documenta el impacto exacto.
- Solo 804 descargas y 18 likes en el momento de la consulta: ecosistema pequeno, poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Modelo base NVFP4: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs companion: https://huggingface.co/satellitedown/Qwen4-35B-A3B-Abliterated-GGUF
- Motor qwengine: https://github.com/satellitedown/qwengine
- Script de despliegue SGLang + DFlash2: incluido como `serve_dflash2.sh` en el repositorio del modelo
- Factores de ablacion: `oblique-ablation.safetensors` en el repositorio del modelo
