# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2

## Resumen

Swift-Qwen4-35B-A3B-WSQ-T2 es una cuantizacion del modelo multimodal ukisai/Swift-Qwen4-35B-A3B, publicada por el usuario thelogicalgate. No se trata de un modelo entrenado desde cero, sino de una compresion agresiva de los pesos originales mediante una tecnica propietaria denominada WSQ (tier T2), disenada especificamente para ejecutar el modelo en Macs con Apple Silicon a traves de la libreria MLX y del servidor MLX-Serve. El modelo base es un Mixture-of-Experts (MoE) con capacidades de vision (pipeline image-text-to-text) y una cabeza de decodificacion especulativa MTP (Multi-Token Prediction).

La relevancia de esta publicacion radica en que comprime un MoE de gran tamano hasta 31,5 GB en disco con un consumo de RAM activa de aproximadamente 19,5 GiB a contexto de 64K, manteniendo segun el autor el 100,1 % de la calidad de una cuantizacion MLX de 8 bits a la mitad de RAM. Esto permite ejecutar un modelo multimodal MoE en equipos de consumo con 24-32 GB de memoria unificada, un escenario historicamente reservado a GPUs de datacenter.

El dato de parametros totales reportado en los safetensors es de 7.779.592.971 (unos 7,8 mil millones), que no coincide con la denominacion comercial "35B-A3B" del modelo base; esta discrepancia debe tenerse en cuenta al planificar el despliegue. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con vision encoder Qwen3-VL ViT y cabeza MTP de decodificacion especulativa |
| Parametros totales | 7.779.592.971 segun safetensors (la denominacion comercial del modelo base es 35B-A3B; discrepancia no aclarada) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | 64K (contexto de referencia usado en las mediciones de RAM) |
| Tipos de cuantizacion | WSQ-T2: 3,15 bits en bancos MoE enrutados, 8 bits g64 en capas densas/atencion/MTP, BF16 en vision, embeddings, routers y normas, 4 bits g32 en tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 120 bancos de expertos enrutados, capas densas de atencion, modulos GDN (Gated Delta Network) y expertos compartidos. Incluye un encoder de vision BF16 basado en Qwen3-VL ViT y una cabeza MTP nativa de 8 bits para decodificacion especulativa exacta en MLX-Serve. La cuantizacion WSQ-T2 aplica precision variable por tipo de capa: los expertos MoE se comprimen a 3,15 bits, mientras que las capas sensibles (atencion densa, GDN, expertos compartidos, lm_head, MTP) se mantienen a 8 bits con grupo de 64, y la vision, embeddings, routers y normas se preservan en BF16 exacto. Adicionalmente se incluye una tabla n-gram de 4 bits (12,8 GB) mapeada en CPU bajo demanda.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que la model card solo documenta la cuantizacion. La innovacion tecnica destacable es el esquema de cuantizacion por capas WSQ con tres tiers (T0, T1, T2) y la integracion de una cabeza MTP para decodificacion especulativa, que segun el autor alcanza 205-233 tok/s en generacion de codigo con GPU PLE en un M5 Max de 40 GPU.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text) mediante el encoder de vision Qwen3-VL BF16.
- Generacion de codigo, con throughput medido de 205-233 tok/s en modo GPU PLE.
- Decodificacion especulativa nativa mediante cabeza MTP de 8 bits.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en MLX-Serve como servidor local de generacion de codigo, aprovechando el throughput de 205-233 tok/s con GPU PLE y el contexto de 64K para trabajar sobre repositorios medianos sin salir del equipo.
- Analisis de documentos con imagenes en equipos de consumo: gracias al encoder de vision BF16 y la ventana de 64K, permite procesar capturas, diagramas o paginas escaneadas junto con texto en un Mac de 24-32 GB.
- Prototipado de agentes multimodales: la cabeza MTP y el soporte de MLX-Serve permiten construir pipelines de razonamiento multi-paso localmente, aunque el soporte explicito de tool calling no esta documentado.
- Investigacion sobre cuantizacion extrema: el esquema WSQ-T2 con precision variable por capa sirve como caso de estudio para analizar el impacto de comprimir expertos MoE a 3,15 bits manteniendo capas sensibles en 8 bits.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse integramente en local sobre Apple Silicon, es adecuado para procesar datos sensibles sin enviarlos a la nube.
- Evaluacion comparativa de tiers de cuantizacion: los tres tiers (T0, T1, T2) permiten a un equipo medir el compromiso entre RAM activa, velocidad y calidad retenida (98,9 % a 100,1 %) para elegir el adecuado a su hardware.
- Servidor de inferencia personal con contexto largo: el prefill de 2.872 t/s a 16K y la RAM activa de 19,5 GiB a 64K lo hacen viable como backend local para aplicaciones de chat con historial extenso.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor sobre hardware Apple Silicon (M5 Max 40-GPU), no benchmarks academicos estandar:

| Metrica | WSQ-T2 | WSQ-T1 | WSQ-T0 | MLX 8-bit (referencia) |
|---|---|---|---|---|
| Precision MoE | 3,15 bits | 2,65 bits | 2,15 bits | 8 bits |
| bpw efectivo del tronco | 4,05 | 3,59 | 3,13 | no disponible |
| Tamano en disco | 31,5 GB | 29,5 GB | 27,4 GB | no disponible |
| RAM activa a 64K | 19,5 GiB | 18,7 GiB | 15,4 GiB | 38,6 GiB |
| Calidad retenida (376 items) | 100,1 % | 98,9 % | 98,9 % | 100 % (base) |
| Decodificacion 1 slot | 157 tok/s (233 con GPU PLE) | 154 tok/s (243 con GPU PLE) | 150 tok/s (245 con GPU PLE) | no disponible |
| Prefill 16K | 2.872 t/s | 2.861 t/s | 2.649 t/s | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM activa estimada: 19,5 GiB a contexto de 64K sin vision; anadir 0,83 GiB si se carga el encoder de vision BF16.
- Hardware objetivo: Macs con Apple Silicon. El tier T2 se recomienda para 24-32 GB o mas de memoria unificada; T1 para 24 GB; T0 para 16-24 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas, el formato es MLX y requiere Apple Silicon.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada de 24 GB o superior.
- Opciones de despliegue: MLX-Serve v26.12.2 con el plugin nativo wsq.dylib (obligatorio, binario precompilado de codigo cerrado). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 157 tok/s en decodificacion de un slot (233 tok/s con GPU PLE en codigo) y 2.872 t/s de prefill a 16K, medidos en un M5 Max de 40 GPU.
- La tabla n-gram de 4 bits (12,8 GB) se mapea en CPU bajo demanda y no consume VRAM salvo que se active GPU PLE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-T2 | 7,78B reportados (denominacion 35B-A3B) | 64K | MLX / Apple Silicon | Apache-2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-WSQ-T1 | mismo base | 64K | MLX / Apple Silicon | Apache-2.0 | Hugging Face |
| Swift-Qwen4-35B-A3B-WSQ-T0 | mismo base | 64K | MLX / Apple Silicon | Apache-2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 / safetensors | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks academicos que permitan comparar con modelos de otras familias; la comparativa disponible se limita a los tiers del mismo autor y al modelo base.

## Limitaciones y advertencias

- Requiere un plugin nativo de codigo cerrado (wsq.dylib) distribuido como binario precompilado; el autor advierte explicitamente de que se instala y ejecuta bajo responsabilidad del usuario. Verificar el SHA-256 indicado (78f805b8...) y las librerias enlazadas antes de usarlo.
- Solo funciona en Apple Silicon con MLX-Serve v26.12.2; no hay soporte para GPUs NVIDIA, AMD ni para frameworks estandar de inferencia.
- La cuantizacion a 3,15 bits en expertos MoE puede degradar tareas no cubiertas por la evaluacion del autor (376 items), especialmente razonamiento matematico o codigo complejo; la cifra de calidad retenida es una medicion propia, no un benchmark independiente.
- Discrepancia entre el nombre comercial (35B-A3B) y los parametros reales reportados en safetensors (7,78B); conviene verificar el modelo base antes de asumir capacidades.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo ni de robustez.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Aunque la licencia es Apache-2.0, el uso comercial depende tambien de la licencia del binario wsq.dylib, cuya licencia no se especifica en la informacion disponible.
- La tabla n-gram de 4 bits (12,8 GB) anade complejidad operativa y espacio en disco; su desactivacion puede afectar al rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante WSQ-T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Variante WSQ-T0: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Repositorio del plugin wsq-mlx-serve: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del binario wsq.dylib: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guia de instalacion para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Verificacion VirusTotal del binario: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
