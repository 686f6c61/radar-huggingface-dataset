# ukisai/Swift-Qwen4-35B-A3B-MLX-4bit

## Resumen

Swift-Qwen4-35B-A3B-MLX-4bit es la version cuantizada en formato nativo de Apple MLX (4 bits, cuantizacion affine con tamano de grupo 64) del modelo Swift Qwen4-35B-A3B, desarrollado por UkisAI como derivado de Qwen4-35B-A3B de Qwen. Se trata de un modelo MoE (mixture of experts) de arquitectura hybrid-attention orientado a razonamiento eficiente: segun la model card, reduce un 54,2 % los tokens de razonamiento en mediana (48,2 % en media) en Terminal-Bench 2.1 respecto al modelo base, manteniendo o mejorando las puntuaciones en codigo, matematicas, seguimiento de instrucciones y tareas agenticas.

El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto), y la libreria de inferencia es MLX, por lo que el despliegue esta pensado para hardware Apple Silicon. El modelo esta publicado bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y el repositorio ocupa 68,6 GB. La relevancia actual radica en la combinacion de eficiencia de tokens de pensamiento (reduccion del coste de inferencia en tareas de razonamiento de horizonte largo) con cuantizacion 4-bit para ejecucion local en equipos Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con hybrid-attention (transformer con bloques MoE/MLP enrutados y capas de atencion) |
| Parametros totales | no disponible (el nombre indica 35B, dato no verificado) |
| Parametros activos | no disponible (el nombre indica A3B, dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (formato MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo con tags safetensors y gguf; libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con hybrid-attention. Swift Qwen4-35B-A3B se obtiene mediante destilacion on-policy contextual combinada con adaptive entropy-sparing, un metodo que identifica tokens de alta entropia asociados a sobre-razonamiento patologico y los penaliza sin recompensar directamente una longitud de razonamiento mas corta. Segun la model card, se introduce ademas destilacion on-policy con modulos desacoplados adaptada a la arquitectura hybrid-attention MoE de Qwen4: en los bloques MoE/MLP enrutados se fuerza una reduccion agresiva de tokens y ganancias en matematicas y codigo, mientras que las capas de atencion se anclan con la KL del modelo base para preservar la precision agentica de horizonte largo.

La cuantizacion de este repositorio concreto es 4-bit affine con group size 64 en formato MLX nativo, pensada para inferencia en Apple Silicon. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento eficiente (etiquetas think), orientado a reducir tokens de razonamiento sin perder precision.
- Entrada multimodal image-text-to-text (segun el pipeline declarado).
- Codigo y matematicas: la model card reporta mejoras frente al base en Terminal-Bench 2.1, LiveCodeBench, AIME 2026 y DeepSWE v1.1.
- Tareas agenticas de horizonte largo, con precision preservada mediante el anclaje KL en capas de atencion.
- Seguimiento de instrucciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de programacion en local para desarrolladores con Mac: el modelo puede ejecutarse en Apple Silicon mediante MLX con pesos 4-bit y generar codigo, explicar errores y proponer parches, aprovechando la reduccion de tokens de pensamiento para bajar latencia y coste por consulta.
- Automatizacion de tareas agenticas de terminal: con mejoras reportadas de ~+7,0 pp en Terminal-Bench 2.1 frente al base, es adecuado para agentes que ejecutan comandos, interpretan salidas y planifican pasos multi-turno.
- Resolucion de problemas matematicos: el modelo reporta +1,3 pp en AIME 2026 sobre el base, por lo que sirve para tutoria o resolucion asistida de problemas competitivos con razonamiento paso a paso.
- Analisis de imagenes con texto asociado: al declarar pipeline image-text-to-text, puede usarse para describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes combinadas con contexto textual.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como componente de revision o generacion de tests, aunque no se confirma soporte de tool calling en la informacion disponible.
- Prototipado de agentes de investigacion en local: la eficiencia de tokens de pensamiento reduce el coste de cadenas de razonamiento largas en experimentos iterativos sobre hardware Apple.
- Evaluacion comparativa de tecnicas de razonamiento eficiente: util como referencia para investigadores que estudian penalizacion de tokens de alta entropia y destilacion on-policy.

## Benchmarks y rendimiento

La model card reporta resultados en BF16 del modelo Swift Qwen4-35B-A3B frente al base Qwen4-35B-A3B (medias sobre cinco semillas, 0-4, en evaluaciones de un turno). La tabla completa de la model card no esta disponible en la informacion proporcionada; los datos citados en el texto son:

| Benchmark | Diferencia Swift vs base | Notas |
|---|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp | 54,2 % menos tokens de pensamiento en mediana; 48,2 % menos en media |
| LiveCodeBench | +7,1 pp | no disponible detalle adicional |
| AIME 2026 | +1,3 pp | no disponible detalle adicional |
| DeepSWE v1.1 | +1,2 pp | no disponible detalle adicional |

No se han publicado en la informacion disponible los valores absolutos por modelo ni resultados de benchmarks para la version MLX 4-bit.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma verificada; el repositorio ocupa 68,6 GB, por lo que el almacenamiento necesario es de al menos esa cifra.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para cargar los pesos 4-bit; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible (formato MLX orientado a Apple Silicon, no a GPU NVIDIA/AMD).
- Opciones de despliegue: libreria MLX (formato nativo); el repo incluye tag gguf, pero no se detalla compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-MLX-4bit | no disponible (nombre indica 35B totales / 3B activos) | no disponible | Mejora sobre Qwen4-35B-A3B en Terminal-Bench 2.1, LiveCodeBench, AIME 2026 y DeepSWE v1.1 | Apache 2.0 | Hugging Face, gated, formato MLX |
| Qwen4-35B-A3B (base) | no disponible (nombre indica 35B / 3B activos) | no disponible | Referencia base de la comparativa | no disponible en la informacion | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Swift-Qwen4-35B-A3B (safetensors) | no disponible | no disponible | Mismo modelo en formato safetensors | Apache 2.0 | Hugging Face (ukisai/Swift-Qwen4-35B-A3B) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; como modelo de razonamiento generativo, existe riesgo de alucinacion en tareas abiertas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.
- La cuantizacion 4-bit puede degradar la precision respecto a BF16; los benchmarks publicados corresponden a BF16, no a la version MLX 4-bit.
- El formato MLX limita el despliegue a entornos Apple Silicon; no se confirma compatibilidad con ecosistemas CUDA.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir del nombre del modelo.
- No se confirma soporte de tool calling ni de function calling, relevante para agentes en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Pagina de producto: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit/blob/main/LICENSE
- Paper 1 (destilacion on-policy contextual): https://arxiv.org/pdf/2608.07935
- Paper 2 (adaptive entropy-sparing): https://arxiv.org/pdf/2611.11901v1
- Configuraciones de evaluacion: https://github.com/UkisAI/Benchmark_configs
- Demo en video: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/resolve/main/swift-qwen4-demo-7x.mp4
