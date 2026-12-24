# Xylolabs/Raon-1-nano-NVFP4

## Resumen
Raon-1-nano-NVFP4 es la version cuantizada en NVFP4 de KRAFTON/Raon-1-nano, un modelo de lenguaje denso de 1,5B parametros efectivos (3,1B totales, incluyendo una tabla de embeddings por capa de 1,5B) desarrollado por KRAFTON AI. Lo publica Xylolabs como cuantizacion de pesos en formato NVFP4 (4 bits) manteniendo la licencia Apache 2.0 del modelo base.

El modelo original esta disenado para seguir instrucciones, mantener contexto conversacional y ejecutar llamadas a herramientas en coreano e ingles, con una ventana de contexto nativa de hasta 262.144 tokens. La version NVFP4 reduce el peso del repositorio a 6,1 GB (frente a los pesos BF16 originales) para facilitar el despliegue en GPU con soporte de FP4 de cuarta generacion.

Es relevante porque demuestra la cuantizacion agresiva a 4 bits sobre una arquitectura hibrida de atencion lineal y MLA con estado recurrente, sin perder excesiva fidelidad: la evaluacion reporta un KL medio de 0,02331 en W4A16 y un 92,48% de acuerdo Top-1 respecto al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense hibrida: 18 capas de Raon Delta Attention (RDA, atencion lineal gated delta-rule) y 6 capas de Gated MLA; 24 capas, hidden size 1.536, 16 cabezas RDA, sin codificacion posicional (NoPE) |
| Parametros totales | 3,1B (incluye tabla de embeddings por capa de 1,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 262.144 tokens (en el modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4, generado con NVIDIA ModelOpt / Model Optimizer) |
| Idiomas soportados | Coreano e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,1 GB) |

## Arquitectura y entrenamiento
Raon-1-nano emplea una arquitectura densa hibrida de 24 capas: 18 capas de Raon Delta Attention (RDA), una atencion lineal gated delta-rule con puertas separadas de borrado y escritura y estado recurrente de tamano fijo, y 6 capas de Gated Multi-head Latent Attention (MLA). Solo las 6 capas MLA mantienen cache KV (aproximadamente 7 KiB por token en BF16). La arquitectura incluye Raon-mHC, una variante de las hyper-connections con restriccion de variedad (manifold-constrained) de DeepSeek que reduce el coste computacional y acelera el entrenamiento, y embeddings por capa (256 dimensiones por token) que cada capa usa tras su MLP para ajustar su salida. El LM head comparte los embeddings de entrada (tied embeddings).

Los detalles de composicion del dataset de entrenamiento, numero de tokens vistos y si se emplearon tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada.

La cuantizacion NVFP4 la realiza Xylolabs sobre los pesos BF16 del checkpoint `b2ad9e4ba2` de KRAFTON/Raon-1-nano. Se ofrece en dos variantes de activacion (W4A16 y W4A4) que mantienen el mismo tamano en disco (6,08 GB). El autor advierte que el repositorio no arranca en vLLM: las versiones publicadas no reconocen Raon-1-nano y la rama `raon` del fork de vLLM de KRAFTON solo acepta los pesos BF16 sin cuantizar.

## Capacidades
- Generacion de texto conversacional en coreano e ingles, con seguimiento de instrucciones y de contexto segun los benchmarks reportados por el autor.
- Tool calling y function calling dentro de conversaciones para tareas de oficina y control movil.
- Capacidad de seguir instrucciones y contexto conversacional multi-turno con ventana de hasta 262.144 tokens.
- Modelo apto para despliegue en dispositivo (GGUF, MLX y LiteRT-LM disponibles en formatos alternativos del modelo base).
- Capacidad de razonamiento multi-paso y agentes: no disponible explicito en la informacion proporcionada (el autor solo destaca tool calling).
- Capacidades de vision o audio: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso
- Atencion al cliente en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a una ventana de hasta 262.144 tokens y a su entrenamiento con foco en coreano conversacional.
- Agentes con tool calling: ejecuta llamadas a herramientas dentro de la conversacion para automatizar tareas de oficina (gestion de calendario, correo, documentos), con la ventaja de los 4 bits para reducir huella.
- Inferencia local en GPU con soporte FP4 (arquitecturas Blackwell): la cuantizacion NVFP4 reduce el peso a 6,1 GB y ha sido evaluada con 92,48% de acuerdo Top-1 en W4A16 frente al BF16.
- Prototipado rapido de chat completions: integrable via libreria `transformers` (requiere `trust_remote_code` por `custom_code`) y con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.
- Despliegue en dispositivos con los formatos MM: usar el repositorio GGUF de Xylolabs o los formatos MLX y LiteRT-LM del modelo base para inferencia en Apple silicon y moviles.
- Evaluacion de cuantizacion: util como pista de validacion del hit del modelo base en 4 bits, con metricas de divergencia KL disponibles para WikiText-2, chat y texto fuera de conjunto.
- Generacion de codigo o matematicas: no hay datos publicados que respalden estos usos especificamente; no disponible.

## Benchmarks y rendimiento
Resultados publicados por el autor de la cuantizacion sobre el modelo base BF16 (WikiText-2 80x512, chat 30x512 y texto held-out 38x512):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,08 GB | 0,01735 | 0,03349 | 0,01909 | 0,02331 | 92,48% |
| Xylolabs NVFP4 (W4A4) | 6,08 GB | 0,04936 | 0,07278 | 0,04369 | 0,05528 | 88,36% |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 6,1 GB, por lo que se necesita al menos ~6-7 GB de VRAM solo para los pesos; anadir cache KV de las 6 capas MLA (~7 KiB/token en BF16, segun el modelo base) y overhead de activaciones.
- GPU recomendadas: la cuantizacion NVFP4 esta orientada a hardware NVIDIA con soporte FP4 (familia Blackwell). El modelo base BF16 es desplegable en A100/H100; el repositorio GGUF de Xylolabs cubre GPU consumer y Apple silicon.
- Cabe en GPU consumer: si, con el GGUF de Xylolabs o con las variantes MLX/LiteRT del modelo base; para NVFP4 se requiere Blackwell o hardware compatible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; NO vLLM (las versiones publicadas no reconocen Raon-1-nano y la rama `raon` del fork de KRAFTON solo acepta BF16); GGUF mediante el repo Xylolabs/Raon-1-nano-GGUF; MLX y LiteRT-LM del modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Comentarios |
|---|---:|---:|---|---|---|
| Xylolabs/Raon-1-nano-NVFP4 | 3,1B (1,5B efectivos) | 262.144 | NVFP4 W4A16/W4A4 | Apache 2.0 | Requiere transformers + custom_code; no soportado en vLLM publicado |
| KRAFTON/Raon-1-nano | 3,1B (1,5B efectivos) | 262.144 | BF16 | Apache 2.0 | Modelo base sin cuantizar; soporta vLLM en la rama `raon` del fork |
| Xylolabs/Raon-1-nano-GGUF | 3,1B (1,5B efectivos) | 262.144 | GGUF | Apache 2.0 | Alternativa de cuantizacion para llama.cpp/Ollama y on-device |
| Otros modelos de ~1,5-3B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias
- No hay datos publicados de sesgos; el modelo esta entrenado principalmente en coreano e ingles, por lo que su rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no documentado por el autor; los KL de chat (0,03349 en W4A16, 0,07278 en W4A4) indican mayor deriva en conversacion, especialmente en W4A4 (Top-1 88,36%).
- Restricciones de licencia: Apache 2.0, permite uso comercial; debe conservarse el NOTICE de atribucion a KRAFTON y Xylolabs.
- **Importante:** el repositorio no arranca en vLLM. Para produccion con vLLM debe usarse KRAFTON/Raon-1-nano (BF16) o el repo GGUF; la rama `raon` del fork de KRAFTON solo acepta BF16 sin cuantizar.
- La cuantizacion NVFP4 asume hardware compatible con FP4; en otros entornos el rendimiento puede degradarse o no ejecutarse.
- Requiere `trust_remote_code=True` (custom_code), lo que implica ejecutar codigo remoto no auditado por terceros.
- No hay benchmark de tareas de codigo, matematicas o razonamiento publicados; no conviene asumir capacidades fuertes en esos dominios sin validacion propia.
- El recuento de parametros es el reportado por el modelo base y se basa en su tabla de embeddings de 1,5B; no debe utilizarse para inferir VRAM directamente a partir de ese numero.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4
- Modelo base (KRAFTON): https://huggingface.co/KRAFTON/Raon-1-nano
- Version GGUF de Xylolabs: https://huggingface.co/Xylolabs/Raon-1-nano-GGUF
- Fork de vLLM de KRAFTON (rama `raon`, solo BF16): https://github.com/krafton-ai/vllm
- Repositorio de Xylolabs (referencia en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de KRAFTON AI: https://krafton.ai/en/
- Organizacion KRAFTON en Hugging Face: https://huggingface.co/KRAFTON
- Discord de la comunidad KRAFTON AI: https://discord.gg/sDG7mmZPnc
- Paper citado en las etiquetas (arxiv:2605.28207): https://arxiv.org/abs/2605.28207
- Fichero BENCHMARKS.md: https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4/blob/main/BENCHMARKS.md
- Fichero accuracy-by-size.csv: https://huggingface.co/Xylolabs/Raon-1-nano-NVFP4/blob/main/accuracy-by-size.csv
