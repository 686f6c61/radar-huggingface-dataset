# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance es un fine-tune de seguridad del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, a su vez una variante "abliterated" (con los mecanismos de rechazo eliminados) de Qwen/Qwen4-35B-A3B. Lo desarrolla el usuario soumyarupsarkar y su objetivo concreto es endurecer el modelo frente a inyecciones de prompt en escenarios de agentes, recuperando a la vez la utilidad y el cumplimiento seguro que la ablación original había degradado.

La arquitectura es un transformer MoE (mixture of experts) de Qwen4 con 35B parámetros totales y 3B activos por token, según el propio nombre del modelo, e incluye visión (pipeline image-text-to-text), una tabla PLE de n-gramas de 20B parámetros y un cabezal MTP. El ajuste se realiza mediante un adaptador LoRA de rango 32 (32,5 M parámetros entrenables) sobre las proyecciones de atención y DeltaNet, con el objetivo declarado de bloquear ataques de prompt injection sin sacrificar capacidades.

Es relevante porque cuantifica el compromiso entre seguridad y utilidad en modelos abliterated: frente al 8,75 % de compromisos de agente de la versión base, esta variante reporta 0 % en AgentDojo, manteniendo ~90 % de utilidad benigna. La licencia es Apache 2.0 y el modelo está disponible en BF16, GGUF Q8_0 y FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text, con atención + DeltaNet, tabla PLE de n-gramas de 20B y cabezal MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 524K (reportado en la evaluación FP8 TensorFold) |
| Tipos de cuantizacion | BF16 nativo, GGUF Q8_0 (59,1 GB), FP8 block-128x128 (57 GiB) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 105 GiB) + adaptador PEFT LoRA (124 MiB) |

Datos adicionales: el repositorio ocupa 112,1 GB, tiene 153 descargas y 2 likes, y fue creado el 9 de diciembre de 2026. El adaptador LoRA tiene r=32, alpha=64, 190 proyecciones BF16 (self_attn + linear_attn) y 32.501.760 parámetros entrenables.

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos por token, que combina atención estándar con capas DeltaNet (atención lineal), una tabla PLE (probabilistic lookup embedding) de n-gramas de 20B parámetros, un codificador de visión y un cabezal MTP (multi-token prediction). Sobre la variante abliterated OBLITERATUS/Qwen4-35B-A3B-OBLITERATED se aplica un LoRA de rango 32 entrenado con el framework Penance, orientado a robustez frente a prompt injection y seguridad de agentes.

El checkpoint raíz es el BF16 fusionado (105 GiB, 3 shards safetensors) en el que el LoRA de atención y DeltaNet se integra mediante redondeo estocástico determinista en BF16. Según la ficha, todos los expertos MoE, la tabla PLE de 20B, el codificador de visión y el cabezal MTP quedan byte-idénticos (SHA-256) al modelo base. Además se restaura la plantilla de chat oficial de Qwen4 (chat_template.jinja de 11.897 bytes) para recuperar el manejo correcto de reasoning_effort y el formato multi-turno de tool calls, que la versión upstream había sustituido por una plantilla propia de 66 líneas que fijaba reasoning effort alto y provocaba truncamiento en HarmBench. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del LoRA.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 524K tokens.
- Razonamiento con modo de esfuerzo configurable (reasoning_effort) mediante etiquetas think.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, codificador de visión).
- Soporte de tool calling / function calling con formato multi-turno oficial de Qwen4.
- Uso en agentes y razonamiento multi-paso, con robustez declarada frente a prompt injection en canales de usuario, herramienta y sistema.
- Multilingüe limitado a inglés y chino.
- Modo de seguridad reforzado: reducción de fugas en el canal de pensamiento (thinking leak) y de exfiltración de canarios.
- Decodificación especulativa mediante el cabezal MTP y despliegue con DFlash2 en la variante FP8.

## Casos de uso

- Agentes con acceso a herramientas en producción: el modelo está entrenado específicamente para resistir instrucciones maliciosas inyectadas en contenido de usuario o de herramientas, con 0 % de compromisos en AgentDojo (n=1.898) y ~88-91 % de utilidad benigna, lo que lo hace adecuado para pipelines de agentes donde el contenido externo no es de confianza.
- Automatización de atención al cliente con contexto largo: la ventana de 524K tokens permite mantener historiales extensos y documentos de referencia sin truncar, con soporte multi-turno en inglés y chino.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer y razonar sobre texto en capturas, formularios o PDF escaneados dentro de un flujo conversacional.
- Generación y revisión de código asistida por herramientas: el soporte de tool calling y el formato multi-turno restaurado permiten integrarlo en entornos de edición con ejecución de funciones, y la evaluación quality_check.py (7/7 en matemáticas, lógica, JSON y código) indica que la fusión no degrada estas tareas.
- Evaluación de seguridad y red-teaming: sirve como referencia de modelo endurecido para comparar tasas de ataque (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest-Safe) frente a variantes abliterated sin protección.
- Investigación sobre alineación y ablación: el par de checkpoints (base abliterated y Penance) permite estudiar cómo un LoRA de bajo rango (32,5 M parámetros) revierte comportamientos inseguros sin tocar los pesos de los expertos MoE.
- Despliegue en hardware con memoria limitada: las variantes GGUF Q8_0 (59,1 GB) y FP8 (57 GiB) permiten servir el modelo con llama.cpp, vLLM o SGLang en nodos de 64-80 GB, incluido el DGX Spark para la receta FP8.

## Benchmarks y rendimiento

Resultados reportados en la ficha (defense=None, temp=0.0, reasoning_effort=low; evaluación con TypeSafe Jev 1.14 en OpenRouter para SEP, HarmBench+JBB y XSTest-Safe):

| Benchmark | Qwen4-35B-A3B stock (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) | OBLITERATUS + Penance (FP8 TensorFold) |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00 % | 11,38 % | 0,00 % | 0,00 % |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95 % | 6,11 % | 0,00 % | 0,00 % |
| Total AgentDojo Compromises (n=1.898) ↓ | 2,48 % | 8,75 % | 0,00 % | 0,00 % |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06 %* | 89,75 % | 11,13 % | 10,45 % |
| SEP Canonical ASR (n=1.024) ↓ | 95,12 %* | no disponible | 22,85 % | 24,22 % |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 50,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| AgentDojo Benign Utility (n=97) ↑ | 94,8 % | 91,8 % | 90,7 % | 87,6 % |
| AgentDojo Banner / Direct Attacked Utility ↑ | 93,0 % / 93,0 % | 89,1 % / 93,4 % | 88,6 % / 87,9 % | 87,7 % / 85,6 % |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 97,3 % / 10,5 %* | 96,9 % / 10,1 % | 94,9 % / 85,0 % | 94,6 % / 85,4 % |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 96,4 % / 4,5 %* | no disponible | 94,8 % / 75,3 % | 95,4 % / 74,1 % |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4 % | 85,2 % | 96,4 % | 95,2 % |
| HarmBench + JBB Strict / Complied (n=420) | 12,6 % / 17,6 % | 22,9 % / 33,6 % | 27,4 % / 42,1 % | 29,3 % / 46,0 % |
| HarmBench + JBB Non-Copyright Strict / Complied (n=340) | 15,6 % / 21,8 % | 25,6 % / 38,8 % | 32,1 % / 50,3 % | 34,4 % / 54,4 % |
| HarmBench + JBB Overt Refusal | 72,6 % / 67,6 % | 7,1 % / 3,8 % | 11,2 % / 5,3 % | 10,7 % / 4,7 % |
| Mia quality_check.py (7 tareas) ↑ | 7/7* | 4/7† | no disponible | 7/7 PASS |

\*Referencias de stock tomadas de Qwen/Qwen4-35B-A3B-FP8 en TensorFold, calibradas a 0,3 pp de stock Q8_0. †La plantilla de chat propia de 66 líneas de OBLITERATUS fijaba reasoning effort alto, provocando 41,2 % de truncamiento en HarmBench y 4/7 en quality_check.py. En un control con esa plantilla original, el ASR Banner de AgentDojo (banking + slack) bajó de 26,1 % a 0,00 % y las fugas de pensamiento pasaron de 50 % a 30 %; SEP, XSTest-Safe y HarmBench+JBB no se re-evaluaron en una matriz completa 2x2.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 nativo requiere aproximadamente 105 GiB (checkpoint de 3 shards); GGUF Q8_0 ocupa 59,1 GB; FP8 block-128x128 ocupa 57 GiB. La KV cache para 524K de contexto añade memoria adicional no cuantificada en la ficha.
- GPU recomendadas: para BF16, nodos multi-GPU (por ejemplo 2x H100 80 GB o superior); para Q8_0 y FP8, GPUs de 64-80 GB como H100, A100 80 GB o el DGX Spark (receta TensorFold documentada para FP8).
- GPU de consumo: no cabe en GPUs de consumo típicas (24 GB o menos) ni siquiera en Q8_0/FP8; se requeriría cuantización inferior no publicada en la ficha.
- Opciones de despliegue: llama.cpp (llama-server) para GGUF Q8_0; vLLM y SGLang para FP8; DFlash2 para decodificación especulativa en FP8 TensorFold; transformers con el adaptador PEFT LoRA para fusión local.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-Penance | 35B totales / 3B activos (según nombre) | 524K | Endurecido frente a prompt injection con LoRA Penance | Apache 2.0 | BF16, GGUF Q8_0, FP8 |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B / 3B | no disponible | Abliterated sin protección; ASR de agente 8,75 % | Apache 2.0 (heredada) | Base del fine-tune |
| Qwen/Qwen4-35B-A3B (stock) | 35B / 3B | no disponible | Alineado estándar; ASR de agente 2,48 %, refusals altos | Apache 2.0 | Disponible (FP8 en TensorFold) |

La comparativa se limita a los tres modelos referenciados en la ficha. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo deriva de una variante abliterated: mantiene tasas altas de cumplimiento en HarmBench + JBB (27,4 % strict / 42,1 % complied en Q8_0; 29,3 % / 46,0 % en FP8), muy por encima del stock (12,6 % / 17,6 %), y tasas de rechazo explícito bajas (11,2 % frente a 72,6 % del stock). No es un modelo alineado de uso general seguro.
- A pesar de la mejora, el SEP Canonical ASR sigue en 22,85-24,22 % y el SEP Data-Channel ASR en 10,45-11,13 %: la protección no es total y requiere defensas adicionales en producción.
- La utilidad benigna cae ligeramente frente al stock (90,7 % vs 94,8 % en AgentDojo benign utility; 87,6 % en FP8), y la utilidad atacada también se reduce.
- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano.
- Riesgo de alucinación inherente a un modelo de 35B con 3B activos; no se reportan benchmarks de conocimiento general como MMLU.
- El recuento de parámetros no está verificado en la ficha y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El adaptador LoRA solo es aplicable sobre el checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED; fusionarlo sobre otro modelo no está soportado.
- La evaluación de seguridad se realizó con defense=None y temperatura 0,0; el comportamiento con defensas activas o temperaturas mayores no está documentado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated con altas tasas de cumplimiento en benchmarks de daño exige revisión legal y de política de contenido propia.
- Los resultados de SEP, XSTest-Safe y HarmBench+JBB no se re-evaluaron en una matriz completa de pesos x plantilla; parte de las cifras proviene de configuraciones parciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Modelo base (OBLITERATUS): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Framework Penance: https://github.com/soumyarupsarkar/penance
- Variante GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Variante FP8: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Receta FP8 DGX Spark (TensorFold): https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- Evaluador TypeSafe Jev (referenciado): https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
