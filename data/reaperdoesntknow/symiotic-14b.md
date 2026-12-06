# reaperdoesntknow/Symiotic-14B

## Resumen

Symiotic-14B (publicado tambien como SymbioticLM-14B) es un ajuste fino experimental sobre Qwen3-14B desarrollado por el usuario reaperdoesntknow, vinculado a la serie SymbioticAI de Convergent Intelligence LLC. El modelo se presenta como un hibrido simbolico-transformer con memoria persistente, enrutamiento simbolico multi-etapa y modulos adicionales (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor) que se anaden sobre el backbone transformer de Qwen3-14B.

La model card describe una intencion arquitectonica de razonamiento cognitivo con memoria auto-organizada y evolucion simbolica generativa, orientada a agentes de razonamiento, asistentes de investigacion y generacion simbolica de matematicas y codigo. No obstante, el propio autor aclara que se trata de un checkpoint de investigacion y que las capacidades descritas reflejan la intencion del diseno, no resultados medidos en benchmarks.

El modelo tiene 14.768.307.200 parametros reales segun los pesos en safetensors (aunque la model card menciona 17.800 millones, cifra no coincidente con los ficheros). El repositorio ocupa 74,7 GB, esta disponible bajo licencia AFL-3.0, solo declara ingles y acumula unas 2.900 descargas y 12 likes desde su creacion en mayo de 2025. Es relevante ahora como ejemplo de la corriente de hibridos simbolico-neuronales de nicho, pero debe tratarse con cautela por la falta de validacion empirica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-14B con embeddings rotatorios y FlashAttention, mas modulos simbolicos (ThoughtDynamicsLNN, LiquidThoughtProcessor, CrystallineProcessor, HelicalDNAProcessor) y banco de memoria simbolica |
| Parametros totales | 14.768.307.200 (segun safetensors); la model card declara 17.800 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (repo con safetensors y model.bin; sin GGUF publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | afl-3.0 |
| Formato de pesos | safetensors, model.bin (PyTorch), memory.pt (banco de 4096 vectores simbolicos en FP32) |

## Arquitectura y entrenamiento

El modelo parte del backbone transformer de Qwen3-14B, con embeddings rotatorios y FlashAttention, y le superpone una capa simbolica de dimension 8192 compuesta por varios modulos: ThoughtDynamicsLNN (atencion LSTM multi-cabeza), LiquidThoughtProcessor, CrystallineProcessor basado en una GNN DNAConv y HelicalDNAProcessor con codificacion helicoidal lineal. Ademas incorpora un banco de memoria de 4096 estados simbolicos en FP32 recuperados mediante entropia y similitud contextual, un enrutador (clasificador de intencion con compuerta por entropia) que selecciona la ruta de procesamiento y un modo "Dream" de simulacion simbolica en segundo plano.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El unico dataset referenciado es 0xZee/dataset-CoT-Advanced-Calculus-268, orientado a cadenas de razonamiento de calculo avanzado. La model card vincula el diseno a un marco matematico propio denominado Discrepancy Calculus (DISC), que propone un operador de discrepancia y una energia de discrepancia como criterio de estabilidad de la consolidacion de memoria; se trata de material teorico del autor sin validacion independiente en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno sobre el backbone Qwen3-14B.
- Razonamiento simbolico y planificacion de demostraciones teoricas segun la intencion declarada por el autor.
- Memoria persistente mediante un banco de 4096 estados simbolicos con recuperacion por entropia y similitud contextual.
- Enrutamiento simbolico multi-etapa mediante clasificador de intencion y compuerta por entropia.
- Generacion de matematicas y codigo en dominios discontinuos o no suaves (planteamiento del autor, sin benchmarks).
- Tokens especiales simbolicos anadidos (por ejemplo, etiquetas del tipo `<D_LIM>`, `<PROOF>`, `<BY_MEASURE>`).
- Modo "Dream" de simulacion simbolica en segundo plano para cognicion abierta.
- Soporte de tool calling / function calling: no disponible (no confirmado en la informacion).
- Capacidades multilingues: limitadas al ingles segun la metadata.

## Casos de uso

- Agentes de razonamiento multi-paso con memoria: el banco de 4096 estados simbolicos permitiria mantener contexto estructurado entre interacciones, adecuado para prototipos de agentes de investigacion que necesiten recuperar conocimiento previo.
- Planificacion de demostraciones matematicas: el ajuste sobre un dataset de cadenas de razonamiento de calculo avanzado y los tokens simbolicos de prueba lo orientan a generar esquemas de demostracion, siempre con revision humana.
- Asistencia a investigacion cientifica: dialogo tecnico con recuperacion de estados simbolicos para explorar hipotesis en dominios no suaves o discontinuos.
- Generacion de codigo con estructura simbolica: uso en pipelines experimentales donde se requiera razonamiento sobre estructuras formales, no como generador de codigo de produccion sin validacion.
- Simulacion simbolica y prototipado cognitivo: el modo "Dream" y los procesadores simbolicos permiten experimentar con arquitecturas de memoria auto-organizada en entornos de laboratorio.
- Investigacion sobre hibridos simbolico-neuronales: como checkpoint de referencia para estudiar la integracion de modulos simbolicos sobre un transformer Qwen3, comparando comportamiento con el modelo base.
- Base para ajuste adicional: al derivar de Qwen3-14B y compartir tokenizer, puede servir como punto de partida para experimentos de ajuste con memoria persistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las capacidades descritas reflejan la intencion arquitectonica y no resultados medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano (14,77 mil millones de parametros) y los pesos en safetensors/BF16, se requeririan del orden de 30 GB solo para pesos, a lo que se sumaria el banco de memoria en FP32 y los modulos simbolicos, que la model card advierte que incrementan el uso de VRAM durante la generacion.
- GPU recomendadas: no confirmadas en la informacion; por tamano, serian necesarias GPU de clase profesional (A100 40/80 GB, H100) para inferencia comoda en precision completa.
- Cabe en GPU de consumo: no disponible; en teoria una RTX 4090 de 24 GB no alojaria los pesos en BF16 sin cuantizacion, y no se publican pesos GGUF.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symiotic-14B | 14,77 B | no disponible | AFL-3.0 | Hugging Face | Hibrido simbolico sobre Qwen3-14B, sin benchmarks publicados |
| Qwen3-14B (base) | 14,8 B | no disponible en la informacion | Apache-2.0 (segun modelo base, no confirmado aqui) | Hugging Face | Transformer denso de referencia, con benchmarks publicos por el autor original |
| Symbiotic-8B (misma serie) | no disponible | no disponible | no disponible | Hugging Face | Version menor de la misma familia simbolico-transformer |
| Symbiotic-1B (misma serie) | no disponible | no disponible | no disponible | Hugging Face | Version pequena de la familia |

## Limitaciones y advertencias

- La model card advierte que es un checkpoint de investigacion experimental: las capacidades descritas son intencion de diseno, no resultados validados.
- No hay benchmarks publicados, por lo que no puede evaluarse su rendimiento frente al Qwen3-14B base ni frente a alternativas.
- Discrepancia entre parametros declarados (17,8 B) y reales en safetensors (14,77 B), lo que genera dudas sobre la composicion exacta del checkpoint.
- La memoria persistente requiere curacion y siembra manual para ser util, segun el propio autor.
- El modelo no esta ajustado por instrucciones para QA general, lo que limita su uso directo como asistente conversacional.
- FlashAttention y los modulos simbolicos incrementan el uso de VRAM durante la generacion.
- Solo declara soporte de ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion no cuantificado; al ser un ajuste experimental sobre matematicas y demostraciones, la verificacion humana es imprescindible.
- Licencia AFL-3.0: permite uso comercial con obligacion de compartir mejoras bajo la misma licencia; conviene revisar los terminos antes de integrarlo en productos.
- El marco teorico DISC y las afirmaciones matematicas proceden del propio autor y no cuentan con validacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Coleccion SymbioticAI: https://huggingface.co/collections/reaperdoesntknow/symbioticai-a-collection-of-symbolic-transformers-for-th-681a7f98b5e2397d10192c9a
- Symbiotic-1B: https://huggingface.co/reaperdoesntknow/Symbiotic-1B
- Symbiotic-8B: https://huggingface.co/reaperdoesntknow/Symbiotic-8B
- Symbiotic-Beta: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
