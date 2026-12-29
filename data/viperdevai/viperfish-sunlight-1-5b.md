# viperdevAI/Viperfish-Sunlight-1.5B

## Resumen
Viperfish Sunlight 1.5B es un ajuste fino (fine-tune) de Qwen2.5-Coder-1.5B-Instruct orientado a generacion de codigo Swift y SwiftUI, desarrollado por viperdevAI. El modelo se presenta como la variante mas pequena de la familia Viperfish (junto a Twilight, Midnight y Hadal) y esta pensado para ejecutarse en Macs con Apple Silicon de 8 GB de memoria unificada.

El ajuste se realizo mediante LoRA sobre el modelo base de Qwen, con 6.164 pasos de entrenamiento y datos extraidos de The Stack v1 (deduplicado). En la practica, el modelo mejora la tasa de compilacion de respuestas SwiftUI respecto al base (31 frente a 16 sobre 60 prompts) a costa de un retroceso notable en Python: HumanEval baja de 67,7 % a 56,1 %.

Esta ficha describe concretamente la build MLX en cuantizacion 4-bit (unos 840 MB), distribuida bajo licencia Apache-2.0 y con libreria mlx. Existe tambien una version GGUF publicada por el mismo autor para entornos sin Apple Silicon o para usar con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2, base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1,5B (modelo base de referencia, no verificado en el recuento del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base; no confirmada) |
| Tipos de cuantizacion | 4-bit (build MLX); existe build GGUF para mlx-lm alternativo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors); build GGUF en repo separado |
| Metodo de ajuste | LoRA (rango 8, escala 20, 16 capas), fusionado en el base 4-bit |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros con tokenizador Qwen2. Sobre esa base se aplico un ajuste LoRA de rango 8, escala 20 y cobertura de 16 capas, entrenado durante 6.164 pasos con batch size 1, longitud de secuencia 1024 y tasa de aprendizaje 5e-5 con decaimiento coseno. Posteriormente, el adaptador se fusiono en el modelo base cuantizado a 4-bit para producir la build MLX.

Los datos de entrenamiento son 6.164 archivos de codigo Swift y SwiftUI extraidos de The Stack v1 (deduplicado). El dataset no se redistribuye y las licencias originales de los archivos siguen vigentes. El entrenamiento se realizo sobre codigo fuente en bruto, no sobre conversaciones con formato chat, lo que explica algunas peculiaridades de formato en las respuestas. No se ha indicado si se aplico RLHF, DPO o cualquier otra fase de alineamiento adicional.

## Capacidades
- Generacion de codigo Swift y, especialmente, vistas SwiftUI.
- Generacion de codigo en otros lenguajes heredada del base, aunque degradada respecto a Qwen2.5-Coder-1.5B-Instruct.
- Uso conversacional (chat) gracias a la plantilla heredada del instruct base.
- Ejecucion en Apple Silicon con mlx-lm (comando `mlx_lm.chat` y API Python).
- Compatibilidad con cuantizacion 4-bit para consumo reducido de memoria.
- Soporte de tool calling / function calling: no disponible en la informacion (no se documenta explicitamente).
- Modo thinking o razonamiento explicito: no disponible.
- Capacidades multimodales (vision, audio): no soportadas.
- Idiomas distintos del ingles: no disponibles (solo se declara en).

## Casos de uso
- Asistente de escritura de vistas SwiftUI en Xcode: el fine-tune produce respuestas que compilan mas a menudo que el base en prompts SwiftUI (31/60 frente a 16/60), lo que resulta util como autocompletado o generacion de boilerplate de interfaz.
- Prototipado rapido en entornos macOS con 8 GB: la build MLX 4-bit ocupa unos 840 MB y se ejecuta via mlx-lm sin GPU discreta, adecuada para demos y desarrollo sobre un portatil Apple Silicon.
- Integracion en herramientas CLI o apps nativas Swift: la libreria mlx y la naturaleza de solo texto en ingles facilitan la incorporacion a utilidades de generacion de codigo para ecosistema Apple.
- Generacion offline de fragmentos de codigo para documentacion tecnica o ejemplos de SwiftUI en guias internas, donde se valida la compilacion antes de publicar.
- Evaluacion comparativa de fine-tunes de codigo en dominios especificos: sirve como referencia metodologica para analizar el trade-off entre especializacion (Swift) y capacidad general (Python HumanEval).
- Chatbot tecnico de codigo Swift en ingles para consultas puntuales, aceptando que las respuestas deben compilarse y revisarse por posibles APIs inventadas.

## Benchmarks y rendimiento

| Modelo | SwiftUI (60 prompts) | Swift plano (33 prompts) | HumanEval (164) |
|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (4-bit) | 16 | 13 | 67,7 % (111) |
| Viperfish Sunlight 1.5B | 31 | 14 | 56,1 % (92) |

Los datos proceden de la model card del autor y se midieron sobre conjuntos de prompts propios y pequenos; las respuestas Swift se evaluaron compilando con `swiftc` y HumanEval con el estandar de Python. Deben interpretarse como indicativos, no definitivos. No se han publicado benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada para inferencia: unos 840 MB en 4-bit (build MLX); entorno de 8 GB de memoria unificada suficiente en Apple Silicon segun el autor.
- GPU recomendadas: Apple Silicon (M1, M2, M3 o superior) con mlx-lm. Alternativa GGUF para CUDA/CPU via llama.cpp u Ollama.
- Cabe en consumer GPU: si, por el tamano (1,5B en 4-bit) cabe en GPUs con 4-8 GB de VRAM; no se documentan pruebas concretas con RTX 4090, etc.
- Opciones de despliegue: mlx-lm (recomendada), build GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish Sunlight 1.5B | 1,5B | no disponible | Swift/SwiftUI | Apache-2.0 | MLX 4-bit y GGUF |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Codigo general | Apache-2.0 | Amplia (transformers, GGUF, MLX) |
| Viperfish Twilight 4B | 4B (aprox., segun nombre) | no disponible | Swift/SwiftUI (familia) | no disponible en la info | Enlazado por el autor |
| Viperfish Midnight 7B / Hadal 14B | 7B / 14B | no disponible | Swift/SwiftUI (familia) | no disponible en la info | En familia viperfish.dev |

Frente al base Qwen2.5-Coder-1.5B-Instruct, Sunlight mejora SwiftUI pero degrada Python (HumanEval 67,7 % → 56,1 %). El resto de miembros de la familia Viperfish solo se mencionan por nombre y tamano, sin especificaciones tecnicas detalladas publicadas en la informacion disponible.

## Limitaciones y advertencias
- Regresion en Python: HumanEval cae 11,6 puntos. Si se necesita un modelo de codigo generalista, conviene usar el base.
- Datos de entrenamiento en codigo fuente sin formato chat: el modelo tiende a no cerrar el bloque final de codigo y puede extenderse en respuestas largas.
- Tamano 1,5B: errores frecuentes, APIs inventadas e idiomas SwiftUI obsoletos; todo el codigo generado debe compilarse y revisarse.
- Especializacion estricta en Swift/SwiftUI: no se garantiza la generalizacion a otros lenguajes.
- Solo ingles declarado; no hay informacion de capacidades multilingues.
- Los benchmarks son propios y pequenos; no constan evaluaciones independientes.
- Licencia Apache-2.0: uso comercial permitido, pero conviene revisar tambien las licencias upstream de The Stack para datos de entrenamiento derivados.
- Caveats de produccion: al ser 4-bit y sin tool calling documentado, no se recomienda como backend de agentes sin validar comportamiento previo.

## Enlaces
- Hugging Face (build MLX 4-bit): https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Build GGUF: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo hermano 4B: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B
- Dataset The Stack v1 (dedup): https://huggingface.co/datasets/bigcode/the-stack
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Proyecto viperfish.dev: https://viperfish.dev
- Documentacion de uv (entorno de ejecucion del quick start): https://docs.astral.sh/uv/
