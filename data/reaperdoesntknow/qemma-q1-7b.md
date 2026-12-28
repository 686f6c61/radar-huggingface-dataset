# reaperdoesntknow/Qemma-Q1.7B

## Resumen

Qemma-Q1.7B es un modelo de lenguaje hibrido creado por el usuario reaperdoesntknow (Convergent Intelligence LLC) que fusiona a nivel de pesos dos modelos abiertos: la columna vertebral MLP de google/gemma-3-1b-it y el mecanismo de atencion, con parametros de estilo Qwen (Qwen3-1.7B), alineado y proyectado al tamano oculto de Gemma. No emplea adaptadores: es una fusion directa de pesos seguida de un ajuste supervisado (SFT) para seguimiento de instrucciones y razonamiento paso a paso.

El modelo se presenta como una prueba de concepto dentro del marco Discrepancy Calculus (DISC), una formulacion matematica del autor orientada a medir la discontinuidad entre comportamiento esperado y observado durante el entrenamiento. El repositorio suma mas de 2.600 descargas y se distribuye con pesos en safetensors y licencia OSL-3.0 (Open Software License, permisiva pero con obligaciones de licencia para obras derivadas en algunos supuestos).

Con cerca de 1.000 millones de parametros (999.891.712 segun los metadatos del Hub), un contexto declarado por el autor de hasta 242.144 posiciones mediante RoPE scaling tipo Yarn, y soporte unicamente de ingles, Qemma-Q1.7B esta pensado como modelo experimental para investigacion, prototipado rapido y como base para nuevos ciclos de SFT/RLHF de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido por fusion de pesos: backbone MLP de Gemma-3 (26 capas, hidden 1152, MLP 6912) con atencion estilo Qwen (16 cabezas de atencion, 8 cabezas KV, head_dim 128, hidden 2048, intermediate_size 6144, 28 capas segun model card) |
| Parametros totales | 999.891.712 (metadatos del Hub) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | Hasta 242.144 posiciones con RoPE scaling tipo Yarn, ratio 1:* respecto a max_position_embeddings |
| Tipos de cuantizacion | BF16 (torch_dtype bfloat16 en el ejemplo de uso); no se han publicado variantes GGUF ni cuantizaciones especificas |
| Idiomas soportados | Ingles (en) |
| Licencia | OSL-3.0 (Open Software License) |
| Formato de pesos | safetensors (transformers); tamano del repo 8,1 GB |

## Arquitectura y entrenamiento

Qemma-Q1.7B se construye mediante una fusion directa a nivel de pesos combinando el backbone de Gemma-3 (1B) con el mecanismo de atencion de Qwen3-1.7B, proyectado y alineado al tamano oculto de Gemma. La model card indica que la logica de fusion se actualizo para permitir fusion por capas y alineacion post-fusion de embeddings. Se reagrupan las cabezas Qwen en 4x256 cabezas de Gemma, empleando tokenizer y plantilla conversacional de Gemma-3 (chat_template.jinja). El modelo usa RoPE scaling tipo Yarn con ratio 1:* y max_position_embeddings = 242.144.

El entrenamiento se llevo a cabo con TRL 0.25.0, Transformers 4.57.1 y PyTorch 2.8.0+cpu, e incluye aproximadamente 512 pasos de warm-start sobre HuggingFaceH4/ultrachat_200k, seguidos de 8 pasos post-fusion para reajuste de embeddings y aproximadamente 256 pasos de SFT sobre TIGER-Lab/MathInstruct y HuggingFaceH4/ultrachat_200k. No se reportan fases de RLHF o DPO. El autor enmarca el trabajo en su marco Discrepancy Calculus (operador de discrepancia, conjuntos de salto y "ghost imprinting") como metodologia de analisis del entrenamiento.

## Capacidades

- Generacion de texto en ingles con seguimiento basico de instrucciones (SFT sobre ultrachat_200k).
- Razonamiento paso a paso incentivado por SFT (la model card menciona entrenamiento para "stepwise reasoning" y muestra un prompt con etiquetas think).
- Resolucion de problemas matematicos basicos derivada del uso de MathInstruct.
- Plantilla de chat integrada de Gemma-3 (chat_template.jinja), que define roles user/assistant.
- Soporte de pipeline text-generation y compatibilidad con text-generation-inference y endpoints compatibles.
- No se declara soporte de tool calling, function calling, agentes o vision; no disponible.
- Capacidades multilingues: limitadas a ingles segun los metadatos; no disponible para otros idiomas.

## Casos de uso

- Investigacion sobre fusion de pesos: el modelo sirve como referencia reproducible para experimentar con tecnicas de merge entre arquitecturas distintas (Gemma y Qwen) sin adaptadores, midiendo efectos en perplejidad y calidad de instrucciones.
- Prototipado rapido de asistentes conversacionales en ingles: su tamano reducido y bfloat16 permiten levantarlo en una GPU consumer y usarlo en demos personales o entornos de CI/ChatOps.
- Evalucacion de tecnicas de post-fusion y alineacion de embeddings: los pasos reportados (~8 pasos de reajuste) e informacion sobre truncacion de capas sugieren valor como caso de estudio para investigadores.
- Generacion de razonamiento paso a paso en tareas escolares: tras SFT sobre ultrachat y MathInstruct, es adecuado para experimentos de modelos "estilo thinking" de baja capacidad, sin pretender precision matematica avanzada.
- Base para nuevos ciclos de SFT/RLHF en ingles: el autor indica explicitamente "further SFT/RLHF" como uso previsto; su tamano hace viable el ajuste en una sola GPU consumer.
- Aprendizaje academico sobre arquitecturas hibridas: permite analizar como interactuan un backbone MLP con atencion Qwen proyectada sobre un hidden size mayor (1152 -> 2048 en atencion), y como afecta RoPE scaling Yarn a secuencias largas declaradas (242.144 posiciones).
- Pruebas de integracion con TGI y endpoints compatibles: resulta util para validar pipelines de despliegue (Transformers) antes de migrar a modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,2 GB solo para pesos (1B parametros) mas overhead de activaciones, contexto KV y buffers; el repo ocupa 8,1 GB en disco.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40GB o H100 son mas que suficientes; tambien cabe en GPUs consumer con 8-16 GB.
- Cabe en GPUs consumer: si, por ejemplo RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090; en GPUs de 8 GB se recomienda contexto corto o cuantizacion (no publicada oficialmente).
- Opciones de despliegue: Transformers (ejemplo oficial en la model card), text-generation-inference (pipeline_tag text-generation, tag text-generation-inference), endpoints compatibles; no se ofrecen GGUF ni Ollama de forma oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qemma-Q1.7B | ~1B (999.891.712) | hasta 242.144 declaradas con RoPE Yarn | en | OSL-3.0 | Fusion experimental Gemma-3 + Qwen3; SFT ligero (ultrachat_200k, MathInstruct) |
| google/gemma-3-1b-it | ~1B | 32K-128K segun variante | en y multilingue | Gemma Terms of Use | Modelo original de un solo backbone; mas consolidado y documentado |
| Qwen/Qwen3-1.7B | 1.7B | 32K nativo ampliable con Yarn | multilingue | Apache 2.0 | Mayormente mas parametros, soporte de tool calling y thinking nativo |
| Meta Llama 3.2 1B Instruct | 1.2B | 128K | en y multilingue | Llama 3.2 Community License | Referencia comunitaria con amplio ecosistema (GGUF, Ollama, vLLM) |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Gemma-3 y Qwen3 en ingles; la model card los menciona de forma general, sin analisis especifico.
- Riesgo de alucinacion: reconocido en la model card ("may hallucinate"); no adecuado para decisiones medicas, legales, financieras o de seguridad critica.
- Limitaciones de contexto e idioma: solo ingles; la longitud efectiva de 242.144 posiciones depende de la configuracion RoPE Yarn y no esta validada en benchmarks publicos.
- Inconsistencia arquitectonica documental: la model card menciona 26 capas del backbone Gemma y 28 capas de atencion Qwen, lo que puede indicar comportamiento hibrido no estandar; verificar al usarlo.
- Parametros totales: los metadatos del Hub reportan 999.891.712, mientras que la nomenclatura del modelo (Q1.7B) sugiere mayor tamano; posible disparidad entre nombre y peso efectivo.
- Licencia OSL-3.0: es permisiva pero incluye obligaciones adicionales cuando la obra se distribuye como software; revisar antes de produccion.
- Uso de etiquetas think: conviene revisar como se gestionan estas etiquetas en produccion para evitar salida no deseada.
- Alternativa de modelo estable: al tratarse de un modelo experimental de un solo autor, no tiene soporte oficial ni manteimiento garantizado; para produccion es preferible acudir a los modelos base originales.
- Entrenamiento muy corto: ~512 warm-start + ~8 post-fusion + ~256 SFT pasos implican cobertura limitada frente a modelos instructivamente ajustados extensamente.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qemma-Q1.7B
- Perfil del autor / portfolio: https://huggingface.co/reaperdoesntknow
- Paper Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Citación previa Structure Over Scale: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Citación previa DualMind Methodology: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy (DOI: 10.57967/hf/8184)
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base gemma-3-1b-it: https://huggingface.co/google/gemma-3-1b-it
- Repositorio TRL: https://github.com/huggingface/trl
- Coleccion DistilQwen del autor: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069
