# smolnikov/Ameli-2B-GGUF

## Resumen

Ameli-2B es un modelo de lenguaje y visión de tipo agéntico, con prioridad por el ruso, desarrollado por Kirill Smolnikov (CapyAgent) y publicado bajo licencia Apache-2.0. Se distribuye en formato GGUF para su uso con llama.cpp y cuenta con 1.942.653.248 parámetros totales (aproximadamente 1,94 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para despliegue en hardware modesto. Su diseño está orientado a tareas de agente: selección y llamada de herramientas, recuperación tras errores y resistencia a inyección indirecta de prompts.

La versión publicada es la v0.6-flagship y se ha entrenado mediante LoRA SFT (3224 pasos, fusionados) con razonamiento en ruso dentro de etiquetas think. El modelo incorpora un proyector de visión en BF16 (mmproj-Ameli-2B-BF16.gguf, 671 MB) y un módulo Native MTP (multi-token prediction) embebido con 15 tensores y nextn_predict_layers=1, lo que permite decodificación especulativa nativa. La longitud de contexto declarada es de 262.144 tokens en el formato GGUF.

Su relevancia actual radica en la combinación poco habitual de tamaño reducido (2B), capacidades multimodales, soporte de tool calling verificado en BFCL v3 y un contexto muy amplio, todo con licencia permisiva. Está pensado para despliegues locales y entornos con recursos limitados donde se requiere un agente conversacional con visión y buen comportamiento en ruso, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con vision projector y Native MTP (multi-token prediction) embebido |
| Parametros totales | 1.942.653.248 (aprox. 1,94B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (declarado en GGUF) |
| Tipos de cuantizacion | Q8_0 (2,08 GB) y Q4_K_M (1,34 GB); proyector de vision en BF16 (671 MB) |
| Idiomas soportados | Ruso (prioritario) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision GGUF BF16 |

## Arquitectura y entrenamiento

Ameli-2B es un transformer denso de aproximadamente 1,94 mil millones de parámetros, exportado a GGUF para llama.cpp. Incorpora dos componentes adicionales destacables: un proyector de visión en BF16 (mmproj-Ameli-2B-BF16.gguf, 671 MB) que habilita entrada multimodal, y un módulo Native MTP embebido (mtp.layers.0, 15 tensores, nextn_predict_layers=1) que actúa como cabecera de predicción multi-token para decodificación especulativa. El modelo incluye un chat_template.jinja limpio y admite el formato de razonamiento deepseek en llama-server.

El entrenamiento se realizó mediante LoRA SFT con 3224 pasos y posterior fusión de los adaptadores. Los objetivos de entrenamiento declarados cubren el razonamiento en ruso dentro de etiquetas think, la selección y llamada de herramientas, la recuperación tras errores y la resistencia a inyección indirecta de prompts. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovación de atención más allá del uso de MTP para decodificación especulativa.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento explícito en ruso mediante etiquetas think, con formato de razonamiento compatible con deepseek en llama-server.
- Tool calling y function calling, con resultados verificados en BFCL v3 Non-Live (categorías simple, multiple, parallel, parallel_multiple e irrelevance).
- Comportamiento agéntico: selección de herramientas, ejecución en sandbox, recuperación tras errores y seguridad ante ausencia de herramienta (no_tool_safety).
- Resistencia a inyección indirecta de prompts, según el objetivo de entrenamiento declarado.
- Capacidades multimodales de visión mediante el proyector BF16 (validado con 5/5 en pruebas de visión).
- Decodificación especulativa nativa mediante Native MTP (--spec-type draft-mtp).
- Capacidades matemáticas y de código: GSM8K, MATH-500, HumanEval+ y MBPP+ evaluados.
- Soporte multilingüe limitado a ruso e inglés.

## Casos de uso

- Agente conversacional local en ruso: el modelo puede gestionar diálogos multi-turno con contexto de hasta 262.144 tokens, adecuado para asistentes desplegados en entornos con requisitos de soberanía de datos y sin acceso a APIs externas.
- Automatización de atención al cliente en ruso: con su soporte de tool calling y su comportamiento ante ausencia de herramienta (no_tool_safety 14/20 en Agent80), puede decidir cuándo consultar un backend y cuándo responder directamente.
- Pipelines de agente con ejecución de herramientas: su rendimiento en sandbox_exec (16/20) y error_recovery (13/15) lo hace apto para orquestar llamadas a funciones en entornos controlados con recuperación de fallos.
- Procesamiento de documentos con imágenes: gracias al proyector de visión BF16 puede extraer información de capturas, formularios o diagramas y combinarla con razonamiento textual en ruso.
- Asistente de código en entornos con recursos limitados: con HumanEval pass@1 del 40,9% y MBPP del 38,6%, puede emplearse para autocompletado y generación de funciones en un despliegue de 2,08 GB en Q8_0.
- Resolución de problemas matemáticos escolares en ruso: GSM8K del 67,32% y MGSM-ru del 47,60% lo sitúan como opción para tutores automáticos de matemáticas básicas y medias.
- Despliegue en dispositivos de borde o estaciones de trabajo sin GPU dedicada: el tamaño de 1,34 GB en Q4_K_M permite ejecución en CPU mediante llama.cpp con contexto moderado.
- Filtrado y clasificación de consultas con tool calling: su categoría irrelevance en BFCL (65,83%) permite decidir cuándo no invocar herramientas, útil en enrutadores de intenciones.

## Benchmarks y rendimiento

Resultados declarados por el autor para Ameli-2B-Q8_0.gguf, con llama-server en NVIDIA L4 (slots=8, ctx=65536, KV-cache f16, temperature=0.0, max_tokens=4096). No verificados de forma independiente.

| Benchmark | Split / volumen | Metrica | Resultado |
|---|---|---|---|
| IFEval | 541 prompts | Prompt Strict / Inst Strict | 48,43% / 58,15% |
| IFEval (Loose) | 541 prompts | Prompt / Inst Loose | 53,05% / 61,75% |
| HumanEval / HumanEval+ | 164 tareas | pass@1 Base / Plus | 40,9% / 38,4% |
| MBPP / MBPP+ | 378 tareas | pass@1 Base / Plus | 38,6% / 34,7% |
| GSM8K | 1.319 test | Accuracy | 67,32% (888/1319) |
| MATH-500 | 500 tareas | Accuracy | 39,6% (198/500) |
| MGSM-ru | 250 tareas (ru) | Accuracy | 47,60% (119/250) |
| BFCL v3 Non-Live | 1.240 casos | Macro / Micro AST | 78,12% / 79,68% |

Desglose adicional:

| Benchmark | Categoria / nivel | Resultado |
|---|---|---|
| MATH-500 | L1 / L2 / L3 / L4 / L5 | 62,79% / 67,78% / 40,95% / 35,94% / 15,67% |
| BFCL v3 Non-Live | simple | 90,25% (361/400) |
| BFCL v3 Non-Live | multiple | 90,50% (181/200) |
| BFCL v3 Non-Live | parallel | 69,50% (139/200) |
| BFCL v3 Non-Live | parallel_multiple | 74,50% (149/200) |
| BFCL v3 Non-Live | irrelevance | 65,83% (158/240) |

Pruebas internas del autor:

| Prueba | Resultado |
|---|---|
| Agent80 (Q8_0) | 66/80 (82,5%): tool_select 23/25, no_tool_safety 14/20, error_recovery 13/15, sandbox_exec 16/20 |
| Agent80 (Q4_K_M) | 56/80 (70,0%) |
| Identidad | 20/20 (identity_leaks=0, cjk=0) |
| Vision + Native MTP | 5/5 en modo normal y con draft-mtp |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para Q8_0 (2,08 GB de pesos) y 1,4 GB para Q4_K_M (1,34 GB), más el proyector de visión BF16 (671 MB) si se usa multimodalidad, más la caché KV según la longitud de contexto.
- La caché KV crece con el contexto: a 65.536 tokens con KV-cache f16 el consumo adicional es significativo; a 16.384 tokens el consumo es más contenido.
- GPU recomendadas: NVIDIA L4 (usada por el autor en la evaluación), así como cualquier GPU con al menos 4-6 GB de VRAM para Q8_0 con visión y contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) para Q4_K_M o Q8_0 con contexto reducido.
- Despliegue: llama.cpp (llama-server) es el soporte principal; el autor proporciona una línea de comandos con --mmproj, --reasoning-format deepseek, --spec-type draft-mtp y parámetros de muestreo (temp 0,6, top-p 0,95, top-k 20, min-p 0,0, presence-penalty 0,5).
- Latencia y throughput: no se han publicado cifras de latencia o throughput en la información disponible. El uso de Native MTP con draft-mtp permite decodificación especulativa, que puede reducir la latencia en generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ameli-2B (v0.6-flagship) | 1,94B | 262.144 | Si (mmproj BF16) | Si (BFCL v3 78,12% macro AST) | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | No | Si | Apache-2.0 | safetensors y GGUF |
| Llama-3.2-1B-Instruct | 1,2B | 131.072 | No | Si | Llama 3.2 Community | safetensors y GGUF |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | No | Parcial | Apache-2.0 | safetensors y GGUF |

La comparativa se basa en características publicadas de cada modelo; no se dispone de resultados de benchmarks cruzados en la información proporcionada. Ameli-2B destaca por combinar visión, contexto de 262.144 tokens y tool calling verificado en un tamaño de 2B con licencia Apache-2.0, si bien su orientación al ruso limita la comparación directa con modelos mayoritariamente ingleses.

## Limitaciones y advertencias

- Modelo con prioridad por el ruso: el rendimiento en inglés y en otros idiomas puede ser inferior; solo se declaran ru y en como idiomas soportados.
- Riesgo de alucinación inherente a modelos de 2B; los resultados de GSM8K (67,32%) y MATH-500 (39,6%) indican un rendimiento matemático limitado en niveles altos (L5: 15,67%).
- Presupuesto de razonamiento: con max_tokens=4096 se registraron 82 truncamientos por longitud en MATH-500 (empty_content=54) y empty_content=52 en IFEval; es necesario aumentar el límite de tokens para cadenas de razonamiento largas.
- Resultados de benchmarks declarados por el autor y marcados como no verificados; las pruebas Agent80 son internas y no comparables con estándares externos.
- La categoría irrelevance de BFCL v3 (65,83%) sugiere margen de mejora en la decisión de no invocar herramientas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre sesgos ni sobre el rendimiento en dominios específicos.
- El contexto declarado de 262.144 tokens no está validado de forma independiente; el autor usa ctx=65536 en sus evaluaciones, por lo que el rendimiento a contextos muy largos no está documentado.
- El despliegue recomendado es llama.cpp; no se documenta soporte oficial para vLLM, TGI u otros motores en la información disponible.
- Solo hay dos cuantizaciones publicadas (Q8_0 y Q4_K_M); no se ofrecen variantes Q5, Q6 o IQ para ajustar el equilibrio tamaño/calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Colección de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Benchmarks públicos en JSON: https://huggingface.co/smolnikov/Ameli-2B-GGUF/blob/main/benchmarks_public.json
