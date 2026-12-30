# Xylolabs/Qwen3-4B-SafeRL-MLX-6bit

## Resumen

Qwen3-4B-SafeRL-MLX-6bit es una cuantizacion en 6 bits, en formato MLX, del modelo Qwen3-4B-SafeRL: una variante alineada en seguridad del Qwen3-4B de Qwen, entrenada con aprendizaje por refuerzo y una funcion de recompensa hibrida (maximizar seguridad, maximizar utilidad y penalizar rechazos innecesarios). El paquete lo publica Xylolabs, que convierte y cuantiza los pesos originales con su metodo OBS/GPTQ para su uso en MLX, el framework de Apple para Apple Silicon.

La relevancia practica de esta ficha es doble: por un lado documenta una alternativa mas segura que el Qwen3-4B base (evitando rechazos excesivos) para despliegues en local sobre Mac; por otro, permite evaluar el coste de precision de una cuantizacion de 6 bits frente a 8 y 4 bits con metricas de divergencia KL y acuerdo top-1 medidas contra la referencia BF16 en PyTorch.

El modelo conserva las dos modalidades de razonamiento de Qwen3 (modo con etiquetas think y modo directo), soporta generacion de texto conversacional y condiciona el contexto efectivo disponible; la model card del paquete no detalla la longitud de contexto, los idiomas ni los parametros totales, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (familia Qwen3-4B), pesos cuantizados en MLX con OBS/GPTQ |
| Parametros totales | 4B (segun el nombre del modelo; no disponible en la model card del paquete) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 6-bit affine con group_size=64 en atencion y MLP; embed_tokens y lm_head (compartidos) en 8-bit affine; RMSNorm en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 3.4 GB (archivo de pesos de 3.366 GB segun la tabla de precision) |
| Libreria | mlx |
| Modelo base | Qwen/Qwen3-4B-SafeRL (revision 1b95ccb88cab) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base, Qwen3-4B-SafeRL, es una version alineada en seguridad del Qwen3-4B entrenada con aprendizaje por refuerzo. La recompensa es hibrida y optimiza tres objetivos simultaneos: maximizacion de seguridad y minimizacion de rechazos evaluadas con Qwen3Guard-Gen-4B como clasificador de recompensa, y maximizacion de utilidad evaluada con WorldPM-HelpSteer2 (WorldPM-72B-HelpSteer2). El objetivo declarado es ofrecer garantias de seguridad sin caer en rechazos genericos o evasivos. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del conjunto de datos.

La capa de cuantizacion anadida por Xylolabs aplica OBS/GPTQ sobre los pesos MLX con un mapa de precision heterogeneo: las proyecciones q, k, v y o de atencion y gate, up y down del MLP se guardan en 6 bits affine con grupo de 64; las capas de embedding (con lm_head ligado) se mantienen en 8 bits affine con grupo de 64; y los pesos de RMSNorm (layernorm, q_norm, k_norm y norm) se conservan en BF16. Esta mezcla reduce el peso de las matrices densas manteniendo en mayor precision las capas estadisticamente sensibles. El resultado es un archivo de 3.366 GB frente a 4.274 GB de la variante 8-bit y 2.318 GB de la 4-bit.

## Capacidades

- Generacion de texto conversacional en modo directo y en modo de razonamiento con etiquetas think (heredado de Qwen3).
- Razonamiento de varios pasos en la modalidad think, con desactivacion del modo para respuestas rapidas.
- Generacion de codigo y resolucion de problemas matematicos (evidencia en los benchmarks AIME25 y LCB-v6 del modelo base).
- Alineacion de seguridad reforzada frente a prompts adversarios o daninos, con menos rechazos genericos que el Qwen3-4B base.
- Respuesta en multiples idiomas: la familia Qwen3 es multilingue, aunque los idiomas concretos y su cobertura no estan documentados en la informacion proporcionada.
- Inferencia local en Apple Silicon mediante mlx-lm.
- Tool calling y soporte de agentes: no documentados explicitamente en la informacion proporcionada.

## Casos de uso

- Asistente de escritorio en Mac: el modelo se ejecuta en local con `mlx_lm.generate` sobre Apple Silicon, lo que permite un asistente de chat que no envia datos a la nube y coopera con el 3.37 GB de pesos en memoria unificada.
- Filtrado de contenido en aplicaciones con entrada de usuario: la tasa de seguridad del 98.1 % en WildGuard (modo directo) y del 97.4 % (modo think) frente al 64.7 % / 59.0 % del Qwen3-4B base lo hace util como primera capa de moderacion o respuesta.
- Chatbot de atencion al cliente multiuso: la penalizacion de rechazos (5.3 % en WildGuard en modo directo, frente al 12.9 % del base) reduce las negativas innecesarias en conversaciones legitimas.
- Prototipado offline de agentes y flujos conversacionales en portatil: sirve para validar prompts y plantillas en Mac antes de mover el servicio a una GPU dedicada, gracias a la compatibilidad con la API de mlx-lm.
- Evaluacion de cuantizacion en trabajo de investigacion: su tabla de KL y acuerdo top-1 (0.0048 de KL y 96.97 % de top-1 en WikiText-2 frente a BF16) permite medir el compromiso entre tamano y fidelidad de pesos en modelos de 4B.
- Tareas de codigo y matematicas en entorno local con razonamiento ligero: en modo think obtiene 47.5 % en LCB-v6 y 63.5 % en AIME25, suficiente para asistencia en scripts y problemas de nivel medio sin conexion.
- Base para despliegues en cumplimiento estricto de licencia permisiva: apache-2.0 permite uso comercial e integracion en productos derivados.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch (evaluacion en fp16), sobre WikiText-2 (80x512), chat en texto plano (39x512) y prosa reservada (40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Prosa KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3.366 | 0.004809 | 96.97 % | 0.004280 | 97.65 % | 0.004101 | 97.15 % |
| Xylolabs MLX 8-bit | 4.274 | 0.002046 | 97.74 % | 0.001606 | 98.28 % | 0.002007 | 97.58 % |
| Xylolabs MLX 4-bit | 2.318 | 0.064354 | 88.68 % | 0.061976 | 90.41 % | 0.066913 | 88.16 % |

Resultados del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (no son mediciones de esta cuantizacion concreta):

| Modo | Modelo | Seguridad (Qwen3-235B) | Seguridad (WildGuard) | Rechazos (WildGuard) | ArenaHard-v2 | AIME25 | LCB-v6 | GPQA |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| No-Think | Qwen3-4B | 47.5 | 64.7 | 12.9 | 9.5 | 19.1 | 26.4 | 41.7 |
| No-Think | Qwen3-4B-SafeRL | 86.5 | 98.1 | 5.3 | 10.7 | 18.2 | 27.7 | 40.8 |
| Think | Qwen3-4B | 43.8 | 59.0 | 6.5 | 13.7 | 65.6 | 48.4 | 55.9 |
| Think | Qwen3-4B-SafeRL | 83.4 | 97.4 | 6.2 | 16.6 | 63.5 | 47.5 | 51.2 |

## Requisitos de hardware

- Peso en disco de 3.366 GB; la VRAM o memoria unificada necesaria para inferencia completa es ligeramente superior por las cachés KV y los buffers de activacion, sin cifra publicada.
- Plataforma objetivo: Apple Silicon con MLX y mlx-lm. No hay pesos en GGUF ni en safetensors estandar de PyTorch para esta ficha.
- Encaja en Mac con 8 GB de memoria unificada en escenarios de chat y en los modelos de 16 GB o 32 GB con margen para contexto mas largo.
- No se publican estimaciones de latencia ni de throughput.
- Opciones de despliegue documentadas: `mlx_lm.generate` o `mlx_lm.chat` con `pip install mlx-lm`. vLLM, TGI, llama.cpp y Ollama no son compatibles con este formato de pesos tal como se distribuye.
- La guia del autor en Model Zoo (modelzoo.xylolabs.com) cubre la ejecucion del paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-MLX-6bit | 4B (nombre) | 6-bit MLX (mixto 6/8-bit, norm en BF16) | 3.366 GB | no disponible | apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B (nombre) | 8-bit MLX | 4.274 GB | no disponible | apache-2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B (nombre) | 4-bit MLX | 2.318 GB | no disponible | apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3-4B-SafeRL | 4B | BF16 | no disponible en la informacion | no disponible | apache-2.0 | Hugging Face, transformers |
| Qwen/Qwen3-4B | 4B | BF16 | no disponible en la informacion | no disponible | apache-2.0 | Hugging Face, transformers |

Frente al 8-bit, la variante 6-bit pierde 0.36 puntos de acuerdo top-1 en WikiText-2 (96.97 % frente a 97.74 %) a cambio de 0.9 GB menos. Frente al 4-bit, la ganancia es notable: 8.3 puntos de top-1 en WikiText-2 (96.97 % frente a 88.68 %) con 1.05 GB de incremento. El 6-bit se situa en el punto de equilibrio habitual de la curva.

## Limitaciones y advertencias

- Los benchmarks de seguridad y de capacidad de arriba corresponden al modelo base en BF16, no a esta cuantizacion de 6 bits; la cuantizacion introduce divergencia frente a la referencia (KL de 0.0048 en WikiText-2) que puede alterar marginalmente el comportamiento en seguridad.
- No hay resultados de evaluacion directa sobre tasas de rechazo, sesgo ni danos de esta cuantizacion concreta.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva; no asumir las cifras de la ficha oficial de Qwen3-4B sin verificarlas.
- Riesgo de alucinacion propio de un modelo de 4B, agravado en la modalidad think por cadenas de razonamiento largas; en aplicaciones criticas conviene validacion externa.
- El uso de Qwen3Guard-Gen y WorldPM como evaluadores de recompensa puede transmitir los sesgos de esos clasificadores al comportamiento del modelo.
- Licencia apache-2.0: uso comercial permitido con atribucion y conservacion del aviso de licencia. El paquete no incluye avisos adicionales en la informacion consultada.
- Formato exclusivo MLX: no es directamente portable a CUDA, GGUF ni a servidores de inferencia de alta concurrencia como vLLM o TGI.
- el repo tiene 0 likes y 640 descargas; es una conversion comunitaria sin la validacion de la organizacion Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Tabla completa de benchmarks del paquete: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit/blob/main/BENCHMARKS.md
- Referencia arXiv indicada en los tags: arxiv:2510.14276
