# Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4 es una cuantizacion NVFP4 del modelo base DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU, empaquetada por Solstice-AI para inferencia optimizada en hardware NVIDIA Blackwell. El modelo original es un merge GAIN de pesos de la familia Qwen 3.8 de 27B de parametros, orientado a razonamiento, generacion de codigo y tareas agénticas de largo horizonte. Esta version concreta reduce los pesos a 4 bits de coma flotante con microscaling de dos niveles, aprovechando los Tensor Cores FP4 de arquitecturas como B200, GB200 y RTX 5090.

El checkpoint declara 26.895.998.464 parametros y un contexto nativo de 262.144 tokens. Incorpora cabezas de decodificacion especulativa Multi-Token Prediction (MTP) que, segun el autor, generan dos tokens por pasada forward con una aceleracion de 1,72x a 2,20x. Tambien incluye un proyector multimodal `mmproj-BF16.gguf` para entrada image-text-to-text, lo que permite procesar esquemas tecnicos, capturas de interfaz y fotogramas de video junto con texto.

La relevancia de esta ficha radica en su orientacion a despliegue de produccion: formato `compressed-tensors` autodetectado por vLLM, soporte declarado para SGLang, licencia Apache 2.0 y una model card que reclama una ventaja empirica sobre Claude Opus 4.6 Max en nueve suites de evaluacion. Es importante tratar esas cifras con cautela, ya que proceden del propio autor y no de una evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen 3.8: 75% de capas con atencion lineal GDN (Gated Delta Recurrent Network) y 25% con atencion global GQA |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (4-bit floating point con microscaling de dos niveles); se mencionan variantes 8-bit y 4-bit en las evaluaciones ARC; el repo incluye tambien formato GGUF |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors`, GGUF; proyector multimodal `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen 3.8 hibrida: la mayor parte de las capas usan atencion lineal GDN con complejidad de memoria O(1), mientras que una cuarta parte mantiene atencion global con Grouped-Query Attention. Esta combinacion busca sostener contextos de 262K tokens sin el coste cuadratico completo de un transformer clasico. Sobre esa base, DavidAU aplica un merge de pesos GAIN (Guided Activation Interleaved Normalization) para combinar checkpoints con buen rendimiento en razonamiento, y despues un proceso de abliteration bajo el nombre Project Heretic que elimina los vectores de rechazo del alineamiento original.

Solstice-AI realiza la cuantizacion NVFP4 con factores de microscaling de dos niveles, lo que preserva el rango dinamico de coma flotante a la vez que duplica el throughput de computo frente a GEMM INT4 estandar en Tensor Cores Blackwell. El checkpoint incluye cabezas MTP de drafting especulativo con doble flujo. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de cadena de pensamiento (etiquetas think).
- Generacion y depuracion de codigo, con enfasis declarado en tareas de ingenieria de software agéntica.
- Razonamiento matematico y abstracto, con resultados declarados en ARC-Challenge y ARC-Easy.
- Vision espacial y temporal: el proyector `mmproj-BF16.gguf` habilita entrada image-text-to-text para esquemas, interfaces y fotogramas de video.
- Tool calling y function calling, implicitos en las suites agénticas declaradas (OSWorld, AndroidWorld, CoWorkBench).
- Control de sistemas operativos y automatizacion de escritorio y movil.
- Seguimiento de restricciones complejas en instrucciones largas (IFBench).
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa MTP integrada para acelerar la generacion.
- Modo sin censura (abliterated): el autor declara eliminacion de vectores de rechazo.

## Casos de uso

- Ingenieria de software agéntica: el modelo puede recorrer repositorios completos, localizar fallos y proponer parches dentro de un contexto de 262K tokens, lo que encaja con los resultados declarados en SWE-bench Pro y QwenSWEBench.
- Automatizacion de CI/CD: integrado via vLLM con tool calling, puede revisar pull requests, ejecutar pruebas y generar correcciones en pipelines automatizados.
- Control de escritorio y movil: con las capacidades medidas en OSWorld-Verified y AndroidWorld, sirve para agentes que operan interfaces graficas, rellenan formularios o navegan aplicaciones.
- Analisis de documentacion tecnica multimodal: gracias al proyector de vision, puede interpretar diagramas de arquitectura, capturas de pantalla de errores y fotogramas de video junto a texto explicativo.
- Asistencia a investigacion cientifica: su rendimiento declarado en ARC-Challenge lo hace util para razonamiento abstracto y resolucion de problemas de nivel avanzado en dominios cientificos.
- Generacion de codigo en produccion con latencia baja: la cuantizacion NVFP4 y las cabezas MTP permiten servir el modelo en GPUs Blackwell con mayor throughput que una version BF16 equivalente.
- Flujos de trabajo multi-archivo de largo horizonte: CoWorkBench mide precisamente tareas que requieren mantener coherencia entre muchos ficheros, un escenario tipico de refactorizaciones grandes.
- Desarrollo de sistemas de seguridad y analisis ofensivo: la abliteration elimina rechazos, lo que el autor presenta como adecuado para investigacion en seguridad, aunque conlleva riesgos evidentes de uso indebido.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y no de una evaluacion independiente. Se presentan tal cual, con la advertencia correspondiente.

| Suite | Enfoque | Modelo (segun autor) | Claude Opus 4.6 Max | Diferencia |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agéntica | 61,7% | 53,4% | +8,3% |
| LiveCodeBench v6 | Resolucion de problemas en tiempo real | 90,3% | 88,8% | +1,5% |
| QwenSWEBench | Depuracion de repositorios completos | 79,0% | 63,8% | +15,2% |
| OSWorld-Verified | Control de sistema operativo | 84,3% | 72,7% | +11,6% |
| AndroidWorld | Autonomia en SO movil | 81,9% | 62,0% | +19,9% |
| IFBench | Seguimiento de restricciones complejas | 79,5% | 62,5% | +17,0% |
| CoWorkBench | Flujos multi-archivo de largo horizonte | 70,7% | 68,2% | +2,5% |
| ARC-C (Challenge) | Abstraccion cientifica | 735 (8-bit) / 719 (4-bit) | ~710-720 | Nivel frontier |
| ARC-E (Easy) | Razonamiento de sentido comun | 882 | ~870 | Por encima del frontier cerrado |

Las condiciones declaradas son temperatura 1,0, top_p 0,95 y ventanas de contexto de 256K tokens bajo el arnes oficial de Claude Code. No se han publicado resultados independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos NVFP4 de aproximadamente 4 bits, el modelo de 26,9B ocupa del orden de 14-16 GB en pesos, mas overhead de activaciones y cache KV. El repo completo pesa 20,6 GB, lo que incluye artefactos adicionales.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090) para aprovechar los Tensor Cores FP4; el autor menciona tambien Ada Lovelace (RTX 4090) como objetivo compatible.
- Cabe en GPU de consumo: si, en RTX 5090 de forma nativa para NVFP4 y presumiblemente en RTX 4090 mediante las variantes GGUF incluidas en el repo.
- Opciones de despliegue: vLLM como via principal (autodetecta `compressed-tensors` desde `config.json`, sin flag `--quantization`), SGLang, y llama.cpp/Ollama para los pesos GGUF.
- Aceleracion: cabezas MTP con speedup declarado de 1,72x a 2,20x por pasada forward.
- Latencia y throughput concretos: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NVFP4 (este) | 26,9B | 262K | Apache 2.0 | Razonamiento, codigo, agentes, multimodal | Hugging Face |
| Modelo base DavidAU (BF16/NM-DAU) | 27B | 262K (declarado) | Apache 2.0 | Mismo, sin cuantizar | Hugging Face |
| Claude Opus 4.6 Max | no disponible | no disponible | Propietaria | Modelo frontier cerrado | API Anthropic |

La comparacion con Claude Opus 4.6 Max solo puede hacerse a traves de las cifras declaradas por el autor, que no son verificables de forma independiente. Frente al modelo base, esta version sacrifica precision numerica a cambio de velocidad y menor huella de memoria en Blackwell. No se dispone de datos de otros modelos abiertos de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks proceden exclusivamente del autor del modelo; no hay validacion independiente y deben tratarse con escepticismo.
- La cuantizacion NVFP4 puede degradar la precision frente al checkpoint BF16 original, especialmente en tareas de razonamiento fino; los propios datos muestran una caida de 735 a 719 en ARC-C entre 8-bit y 4-bit.
- El proceso de abliteration elimina los rechazos de seguridad: el modelo puede generar contenido danino, instrucciones peligrosas o material sesgado sin filtro. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por la cuantizacion agresiva.
- El pipeline declarado es image-text-to-text, pero la multimodalidad depende del proyector `mmproj-BF16.gguf` y de la ruta de inferencia; no todos los backends lo soportan.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incorpora pesos derivados de Qwen y de merges comunitarios; conviene verificar la cadena de licencias antes de un despliegue comercial.
- El checkpoint esta optimizado para Blackwell; en GPUs sin soporte FP4 nativo el rendimiento puede ser inferior al esperado o requerir conversion.
- El numero de descargas (288) y de likes (0) sugiere una adopcion todavia muy limitada, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Notas de reproduccion: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-NEO-CODER-NVFP4/tree/main/reproduce
- Perfil del autor original: https://huggingface.co/DavidAU
- Perfil del cuantizador: https://huggingface.co/Solstice-AI
