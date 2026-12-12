# SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt es un empaquetado cuantizado en formato NVFP4 del checkpoint ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic, que a su vez deriva del modelo Llama 3.1 8B de Meta con un proceso de abliteración (eliminación de la dirección de rechazo en el espacio de activaciones) y un ajuste fino orientado a reducir negativas. Lo publica el usuario SeniorGrandMaster como pack para el motor de inferencia Basalt, una implementación propia que añade soporte para la arquitectura `llama` y para el formato NVFP4 sobre GPUs NVIDIA Blackwell (sm_120).

El interés técnico del pack no está en el modelo base, sino en la cadena de cuantización: se parte del checkpoint fp16, se cuantiza con llm-compressor 0.15 usando el esquema NVFP4 (códigos E2M1, escalas por bloque de 1×16 y escala global por tensor) y se convierte a un único fichero de 5,15 GiB que el motor Basalt carga directamente. El autor reporta 269,4 t/s de decodificación y 30.595 t/s de prefill a 16K en una RTX 5090, con una fidelidad medida frente a los pesos fp16 originales (KLD medio 0,031, top-1 95,13 %).

Es relevante ahora porque documenta el primer soporte funcional de la arquitectura Llama-3 en Basalt (kernels de cabeza de 128 dimensiones, tokenizadores Metaspace y `llama3`, dialecto de chat y gramática de tool calling), enviado upstream en los PR #2452 y #2453 del repositorio. El modelo conserva el comportamiento "uncensored" del checkpoint original: la sonda de rechazo del autor devuelve 2/100 negativas frente a las ~35/100 del modelo sin abliterar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizado NVFP4 |
| Parámetros totales | 8 030 millones (8B, según el modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 131 072 tokens (configurado con `--max-context 131072` en Basalt) |
| Tipos de cuantización | NVFP4 (E2M1, bloques 1×16, escala global FP32); `lm_head` en F8_E4M3; embeddings en BF16; normas en F32 |
| Idiomas soportados | Inglés (declarado en la model card); el resto, no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | `.basalt` (formato propio del motor Basalt, tipo ggml 45 `NVFP4_PLANES`); no hay safetensors ni GGUF en el repo |
| Tamaño del pack | 5,148 GiB (7 secciones) |
| Motor requerido | Basalt 0.7.3 o superior |
| Hardware de referencia | NVIDIA Blackwell sm_120 (RTX 5090 32 GB) |
| SHA256 | `91d878ef5f65f18678d00ff454b3ade108c38ebb9f93a0ccca36531fddf66ec1` |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B: un transformer decoder-only con atención GQA (32 cabezas de consulta y 8 de clave/valor, 128 dimensiones por cabeza), RoPE, normalización RMSNorm y activación SwiGLU. Sobre esa base, ChiKoi7 aplicó un proceso de abliteración (proyección ortogonal que elimina la dirección de rechazo de los pesos) y un ajuste fino posterior que da lugar a la variante "Lexi Uncensored V2 Heretic". No se dispone de detalles sobre el dataset de ajuste ni sobre el volumen de tokens empleados.

La contribución de este pack es la cuantización: se usó llm-compressor 0.15 con el modificador de cuantización NVFP4 sobre 256 muestras de calibración de NeelNanda/pile-10k, ignorando `lm_head`, y se generó un checkpoint en formato compressed-tensors que después se convirtió con `tools/convert/convert.py` de Basalt al formato propietario. Las matrices de atención (q, k, v, o) y del MLP (gate, up, down) se almacenan como plano de códigos NVFP4 más plano de escalas teselado; `lm_head` se redondea a F8_E4M3; los embeddings quedan en BF16 en RAM de host paginada y las normas en F32 sin pérdida. El motor rechaza cachés KV en nvfp4 o k8v5 para esta familia porque las cabezas son de 128 dimensiones y esas cuantizaciones tratan la cabeza como una transformación de 256, por lo que se usa `--kv int8`.

## Capacidades

- Generación de texto en inglés con estilo conversacional y contexto largo (hasta 131 072 tokens).
- Razonamiento y respuesta multi-turno, incluyendo conversaciones extensas.
- Generación de código y matemáticas a nivel de un modelo de 8B, sin datos específicos publicados.
- Tool calling / function calling mediante la gramática de herramientas del dialecto `llama3` implementada en Basalt.
- Compatibilidad con las APIs de OpenAI y Anthropic a través del servidor `basalt serve`.
- Comportamiento "uncensored": la abliteración se mantiene tras la cuantización (2/100 rechazos en la sonda del autor).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistentes conversacionales sin filtros editoriales: el pack conserva la abliteración del checkpoint original, lo que permite desplegar un chat que responde a peticiones que un Llama 3.1 estándar rechazaría, con contexto de hasta 131K tokens para hilos largos.
- Inferencia de bajo coste en GPU de consumo: con 5,15 GiB de pesos, cabe en tarjetas de 16 GB (RTX 4080, 4060 Ti 16 GB, RTX 5070 Ti) y en Blackwell de 32 GB, permitiendo servir un 8B a velocidad interactiva en un solo dispositivo.
- Despliegue en local para investigación sobre alineación y abliteración: la sonda de rechazo de 100 prompts y las métricas de fidelidad (KLD, top-1, PPL) permiten reproducir experimentos sobre cuánto sobrevive el comportamiento tras cuantizar a 4 bits.
- Prototipado de agentes con tool calling: el dialecto `llama3` y la gramática de herramientas de Basalt permiten integrar el modelo en flujos de llamada a funciones y razonamiento multi-paso mediante las APIs compatibles de OpenAI.
- Generación de texto a gran escala con throughput alto: los 269,4 t/s de decodificación y 12.124 t/s de prefill a 64K en una RTX 5090 lo hacen adecuado para tareas de síntesis por lotes donde la latencia por token importa menos que el coste por millón de tokens.
- Evaluación comparativa de cuantizaciones: el autor publica una variante Q8_0 del mismo modelo (8,398 GiB, 134 t/s), lo que permite medir el compromiso entre tamaño, velocidad y fidelidad en el mismo hardware y corpus.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una RTX 5090 32 GB (i7-14700K, 63 GiB RAM, PCIe 5.0 x16), KV int8, ejecuciones en frío, fila `community-1` de la tabla comunitaria de Basalt:

| Cuantización | Tamaño | Decode (t/s) | Prefill 16K (t/s) | Prefill 64K (t/s) |
|---|---:|---:|---:|---:|
| NVFP4 (este pack) | 5,148 GiB | 269,4 | 30.595,2 | 12.124,3 |
| Q8_0 | 8,398 GiB | 134,0 | 14.122,6 | 8.365,4 |

Fidelidad frente al checkpoint fp16 (referencia vLLM, pesos fp16, cómputo bf16; 410 conversaciones, 192.402 filas de asistente, bootstrap con 2000 remuestreos):

| Métrica | Valor |
|---|---|
| KLD media | 0,03147 ± 0,00072 |
| KLD mediana | 0,00074 |
| KLD p99 | 0,38911 |
| Top-1 agreement | 95,13 ± 0,11 % |
| Ratio de perplejidad | 1,0345 ± 0,0010 |
| PPL cuantizado | 1,207730 ± 0,005348 |
| PPL referencia | 1,167429 ± 0,004313 |
| Rechazos (sonda de 100 prompts) | 2/100 (NVFP4) frente a 1/100 (Q8_0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 5,15 GiB de pesos más caché KV int8 y overhead del motor; con contexto de 131K el consumo de KV crece de forma proporcional, por lo que conviene dimensionar según la longitud de secuencia.
- GPU de referencia: NVIDIA RTX 5090 32 GB (Blackwell, sm_120); el motor está compilado para esa arquitectura.
- Cabe en GPU de consumo de 16 GB (RTX 4080, 4060 Ti 16 GB, 5070 Ti) según el propio autor; en tarjetas de 8 GB no hay margen para contexto largo.
- No hay soporte documentado para GPUs Ampere o Ada en este pack: el formato NVFP4 y los kernels de Basalt apuntan a Blackwell.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve ... --kv int8 --max-context 131072`), que expone APIs compatibles con OpenAI y Anthropic. No hay GGUF, por lo que llama.cpp, Ollama y vLLM no pueden cargar este fichero directamente; para esos motores habría que usar el checkpoint original o generar una cuantización GGUF aparte.
- Throughput: 269,4 t/s de decodificación y 12.124 t/s de prefill a 64K en la RTX 5090 de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este pack (NVFP4 Basalt) | 8B | 131 072 | `.basalt` | Llama 3.1 | Solo motor Basalt, Blackwell |
| ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic | 8B | 131 072 | safetensors (fp16) | Llama 3.1 | vLLM, TGI, transformers |
| Variante Q8_0 del mismo autor | 8B | 131 072 | `.basalt` | Llama 3.1 | Basalt, 8,398 GiB, 134 t/s |
| Llama 3.1 8B Instruct (Meta) | 8B | 131 072 | safetensors, GGUF | Llama 3.1 | Amplia, todos los motores |

La comparación con Llama 3.1 8B Instruct es la más directa en cuanto a arquitectura y licencia, pero no en comportamiento: el proceso de abliteración cambia la política de rechazo de forma deliberada. Frente al checkpoint fp16 del que deriva, este pack ocupa un 61 % de los bytes y duplica la velocidad de decodificación a costa de un KLD medio de 0,031 y de mover aproximadamente uno de cada veinte tokens respecto al ganador fp16. No se dispone de comparativas con otras cuantizaciones de 4 bits (AWQ, GPTQ, GGUF Q4) en la información proporcionada.

## Limitaciones y advertencias

- La licencia Llama 3.1 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligación de atribución y cláusulas de uso aceptable que deben revisarse antes de desplegar en producción.
- El modelo está abliterado de forma deliberada: no aplica las salvaguardas de contenido del Llama 3.1 original, lo que traslada al operador toda la responsabilidad sobre moderación y cumplimiento normativo.
- Riesgo de alucinación propio de un modelo de 8B, agravado por la cuantización a 4 bits: la cola de divergencia (KLD p99 de 0,389) indica que en algunos pasajes la distribución se aleja notablemente de la fp16.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- Dependencia total del motor Basalt 0.7.3 y de hardware Blackwell: no hay pesos en safetensors ni GGUF en este repositorio, y las cachés KV nvfp4/k8v5 no están soportadas para esta familia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el soporte de la arquitectura `llama` en Basalt está pendiente de fusión upstream (PR #2452 y #2453), por lo que la estabilidad a largo plazo del formato no está garantizada.
- El tamaño del repo (5,5 GB) incluye el fichero de pesos y material auxiliar; conviene verificar el SHA256 antes de cargar el pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt
- Modelo base (fp16): https://huggingface.co/ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic
- Variante Q8_0 del mismo autor: https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #2452 (soporte de arquitectura llama): https://github.com/jesdga95/basalt/pull/2452
- PR #2453 (vocabulario del pack): https://github.com/jesdga95/basalt/pull/2453
- PR #2478 (tabla de benchmarks comunitaria): https://github.com/jesdga95/basalt/pull/2478
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
