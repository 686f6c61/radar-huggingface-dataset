# salgr/SalgrAI_v3.1_Ultra_1202

## Resumen

SalgrAI v3.1 Ultra es un modelo de lenguaje de 964.310.528 parametros desarrollado por el usuario Salgr, derivado por poda y destilacion de Qwen2.5-Coder-1.5B-Instruct (Apache-2.0). Su proposito es ofrecer un asistente conversacional y de codigo compacto con enfasis en ruso como idioma principal, preservando capacidades de ingles y generacion de codigo. El modelo reduce el numero de parametros de su predecesor SalgrAI v3 Ultra Full (1.543.714.304) en un 62,5 %, lo que supone un factor de compresion de 1,60x, manteniendo una ventana de contexto de 32.768 tokens.

La arquitectura es un decoder-only Qwen2 podado: 28 capas, dimension oculta de 1.536, 12 cabezas de atencion con 2 cabezas KV (GQA) y una FFN SwiGLU reducida de 8.960 a 5.376 neuronas intermedias. El vocabulario se recorta de 151.936 a 75.776 tokens mediante remapeo exacto de IDs, conservando un subconjunto ruso/ingles/codigo. La licencia es Apache-2.0, lo que permite uso comercial.

Su relevancia actual reside en la eficiencia: ocupa 1,93 GB en bfloat16 y 607 MB en cuantizacion Q4_K_M, lo que lo hace desplegable en hardware muy modesto (CPU o GPU de consumo) manteniendo un rendimiento declarado por el autor de 108/150 en su suite propia SBKCB V1.0 en bf16 y 110/150 en Q8_0. Esta pensado para escenarios de inferencia local con recursos limitados y para usuarios rusohablantes que necesitan un asistente conversacional y de codigo ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 podado (28 capas, hidden 1.536, 12 cabezas de atencion, 2 cabezas KV con GQA, FFN SwiGLU de 5.376) |
| Parametros totales | 964.310.528 (693.633.024 en MLP + 270.677.504 en atencion, normas y embeddings) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), float16 (GGUF F16), Q8_0, Q4_K_M |
| Idiomas soportados | Ruso (principal), ingles (codigo y chat preservados) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct y aplica un pipeline de compresion en cuatro fases documentado en la model card. Primero, un SFT con LoRA (r=24, lora_alpha=48, lr=6.0e-5, 124 pasos, fusionado) sobre el modelo profesor de 1.54B, usando dialogos reescritos, conversaciones multiturno con separacion de roles, tareas de Python/HTML y Q&A de conocimiento en ruso. Segundo, una poda de vocabulario de 151.936 a 75.776 tokens mediante remapeo exacto de IDs, reteniendo 23/25 en la suite de Python propia sin degradacion de codigo. Tercero, una poda equilibrada de la MLP guiada por activaciones (de 8.960 a 5.376 neuronas) usando la importancia de neuronas SwiGLU calculada como `act_rms * ||W_down||_2`, calibrada sobre 240 secuencias balanceadas de Wikipedia en ruso, funciones Python verificadas por el profesor, matematicas/trazado de codigo y dialogos rusos.

La cuarta fase es una destilacion en dos etapas. La etapa 1 (450 pasos) recupera capa a capa las MLP con atencion y embeddings congelados, alineando las 28 bloques MLP del estudiante con las salidas del profesor (coseno 0,9816, perdida de capa 0,0372), lo que lleva la suite de Python de la inicializacion podada a 10/25. La etapa 2 (700 pasos) aplica destilacion end-to-end con KL sobre logits (T=2.0), entropia cruzada y alineacion de estados ocultos en 4 capas, sobre 4 conjuntos balanceados. El tokenizador resultante tiene 75.776 tokens (75.754 BPE + 22 especiales, con `bos`/`pad=75754` y `eos=75756`) y plantilla ChatML con system prompt por defecto de SalgrAI.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con plantilla ChatML y prompt de sistema integrado.
- Generacion y asistencia de codigo, heredada de Qwen2.5-Coder y reforzada con tareas Python/HTML en el SFT.
- Razonamiento basico y respuesta a preguntas enciclopedicas en ruso, mejorado mediante destilacion de conocimiento de Wikipedia rusa y Q&A.
- Conversaciones multiturno con separacion de roles y gestion de limites/negativas (boundary alignment) a partir de dialogos curados.
- Soporte de contexto largo de hasta 32.768 tokens.
- Capacidades bilingues ru/en; el ingles se conserva principalmente para codigo y chat.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se menciona modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Asistente conversacional local en ruso: el modelo gestiona dialogos multiturno con contexto de hasta 32.768 tokens y plantilla ChatML, adecuado para chatbots de escritorio o integraciones personales que se ejecutan en CPU o GPU modesta.
- Autocompletado y generacion de codigo en entornos con recursos limitados: con 607 MB en Q4_K_M y soporte de llama.cpp, puede integrarse en editores o scripts de terminal para sugerencias de Python y HTML sin depender de la nube.
- Respuesta a preguntas enciclopedicas en ruso: la destilacion de conocimiento de Wikipedia rusa y Q&A lo hace util para asistentes de consulta factual acotada, siempre con moderacion externa por riesgo de alucinacion.
- Despliegue en dispositivos de borde o embebidos: su tamano reducido (1,93 GB en bf16, 1,03 GB en Q8_0) permite servir inferencia en mini-PC, Raspberry Pi de gama alta o portatiles sin GPU dedicada mediante llama-server.
- Prototipado rapido de pipelines de NLP en ruso: sirve como modelo base para experimentos de fine-tuning o evaluacion de tecnicas de poda y destilacion, dado que el autor publica los informes de evaluacion en `eval/`.
- Educacion y demostraciones de compresion de modelos: el repositorio documenta el pipeline completo (poda de vocabulario, poda de MLP, destilacion en dos etapas), lo que lo convierte en material didactico para estudiar tecnicas de compresion.
- Filtrado y clasificacion de texto bilingue ru/en en local: con latencia baja y sin coste de API, puede usarse para tareas de etiquetado o generacion de resumenes cortos en entornos con privacidad de datos.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la suite propia del autor (SBKCB V1.0) y una suite independiente de Python, sin comparacion con modelos externos estandar (MMLU, HumanEval, GSM8K no aparecen).

| Evaluacion | SalgrAI v3.1 Ultra bf16 | SalgrAI v3.1 Ultra Q8_0 GGUF | SalgrAI v3 Ultra Full (1.54B) |
|---|---|---|---|
| SBKCB V1.0 (global) | 108/150 | 110/150 | 97/150 |
| SBKCB Knowledge | 57/90 | 59/90 | 44/90 |
| SBKCB Python (suite independiente) | 15/25 | no disponible | 24/25 |
| SBKCB Q4_K_M (global) | no aplica | 109/150 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en bf16/F16, unos 1,1 GB en Q8_0 y unos 0,7 GB en Q4_K_M, mas overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para bf16 (GTX 1650, RTX 3050, RTX 4060); para Q8_0 basta con 1,5-2 GB; para Q4_K_M cabe en GPUs integradas y en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de consumo, incluidas las de gama baja, y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (safetensors bf16), llama.cpp / llama-server (GGUF F16, Q8_0, Q4_K_M), y por tags del repositorio tambien text-generation-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor recomienda `llama-server -c 2048` para uso local y sampling con temperature 0.5, top_k 40, top_p 0.9 y repetition_penalty 1.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SalgrAI v3.1 Ultra | 964.310.528 | 32.768 | Apache-2.0 | Podado y destilado, ruso principal, SBKCB 108/150 bf16 |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.543.714.304 | 32.768 | Apache-2.0 | Modelo original sin poda; referencia de capacidades de codigo |
| SalgrAI v3 Ultra Full (predecesor) | 1.543.714.304 | 32.768 | Apache-2.0 | SBKCB 97/150, Python 24/25; mas capaz en codigo, menos en conocimiento |
| SalgrAI_v2.1_Pro (referencia de compresion) | 494.000.000 aprox. | no disponible | Apache-2.0 | Blueprint de poda y destilacion del autor |

No se dispone de comparaciones con modelos externos de la misma categoria (por ejemplo, Qwen2.5-0.5B o SmolLM2) en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinaciones factuales en trivia no vista: el propio autor advierte que persisten y recomienda moderacion externa para despliegues publicos.
- Degradacion en codigo respecto al profesor: 15/25 en la suite de Python frente a 24/25 del modelo de 1.54B, por lo que no es adecuado para tareas de codigo de alta exigencia.
- Cobertura linguistica limitada: ruso principal e ingles para codigo y chat; otros idiomas no estan soportados de forma fiable.
- Sesgos no documentados: no se detallan sesgos conocidos en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el repositorio incluye un archivo NOTICE de obra derivada que conviene revisar y conservar.
- Modelo pequeno y podado: puede mostrar menor coherencia en razonamiento complejo, matematicas avanzadas o contextos muy largos que el modelo base.
- Sin soporte documentado de tool calling, agentes o vision: no debe asumirse en produccion sin validacion previa.
- Fecha de creacion futura en los metadatos (2026-12-02): conviene verificar la procedencia y el estado del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.1_Ultra_1202
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Predecesor SalgrAI v3 Ultra Full: https://huggingface.co/salgr/SalgrAI_v3_Ultra_Full
- Blueprint de compresion SalgrAI_v2.1_Pro: https://huggingface.co/salgr/SalgrAI_v2.1_Pro
- Version en ruso del README: README_RU.md (en el propio repositorio)
