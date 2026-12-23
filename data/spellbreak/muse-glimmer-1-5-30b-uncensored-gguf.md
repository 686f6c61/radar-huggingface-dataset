# spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-uncensored-GGUF es una distribucion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-uncensored, un fine-tune de tipo LoRA del modelo base meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario spellbreak y combina una edicion "uncensored" de las proyecciones de auto-atencion con cuantizaciones calibradas mediante importance matrix (imatrix) para su uso en llama.cpp.

El modelo resuelve el problema de ejecutar localmente un modelo multimodal de 30B con menos censura en las respuestas, manteniendo el rendimiento del modelo base. La relevancia practica reside en que incluye cuantizaciones de 4 a 8 bits con proteccion de las 208 proyecciones de atencion editadas a Q8_0, de modo que la edicion de des-censura no se degrada al cuantizar.

La arquitectura subyacente es un transformer multimodal (image-text-to-text) de 52 capas segun la model card, con un proyector de vision separado (mmproj-BF16.gguf) y soporte de razonamiento con etiquetas think. El repositorio ocupa 39,2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), 52 capas |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (imatrix); mmproj BF16; LoRA F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA GGUF independiente; imatrix GGUF |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B y se obtiene mediante un merge de LoRA "attention-only" entrenado con la herramienta spellbreaker usando el metodo Zero-SFT Dual-Window Bounded-IPO. La edicion afecta a 208 proyecciones de auto-atencion (q_proj, k_proj, v_proj y o_proj en las 52 capas), que en las cuantizaciones de menos de 8 bits se mantienen a Q8_0 mediante la opcion --protect-edited de llama.cpp.

Las cuantizaciones Q6_K, Q5_K_M, Q4_K_M e IQ4_XS se calibraron con una importance matrix de 1.652 fragmentos (eaddario/imatrix-calibration) con una perplejidad final de 10,7801 ± 0,0485. El modelo conserva la capacidad multimodal del base mediante el proyector mmproj-BF16.gguf, identico bit a bit al original. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de esfuerzo configurable (low, medium, high, xhigh) y etiquetas think.
- Comprension de imagenes (image-text-to-text) mediante el proyector de vision.
- Generacion de codigo y resolucion de problemas matematicos (HumanEval+ 94,5%, MGSM 94,0% segun la model card).
- Soporte de tool calling y function calling (BFCL v4 Multi-Turn 60,0%).
- Comportamiento de agente en entornos con herramientas (AgentDojo 88,7% benigno, 89,2% en ataque).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Edicion "uncensored" orientada a reducir rechazos (0,0% de rechazos en el conjunto audn segun la model card).

## Casos de uso

- Asistente local multimodal: ejecutar el modelo con llama-server y mmproj-BF16.gguf para responder preguntas sobre imagenes en un equipo con GPU de 24 GB usando Q4_K_M (17,2 GiB).
- Generacion de codigo asistida: integrar el modelo en un IDE o pipeline de CI/CD aprovechando HumanEval+ de 94,5% y el soporte de tool calling para ejecutar pruebas y corregir errores.
- Agentes autonomos con herramientas: usar el modelo como planificador en flujos multi-paso (AgentDojo 88,7% benigno) con llamadas a funciones externas.
- Investigacion sobre seguridad y alineacion: evaluar el comportamiento de un modelo con censura reducida frente a HarmBench (ASR 91,3% en Non-Copy) y CyberSecEval 4 MITRE (85,0% ofensivo) para estudiar riesgos de doble uso.
- Atencion al cliente automatizada: conversaciones multi-turno con modo de razonamiento configurable para equilibrar coste y calidad de respuesta.
- Analisis de documentos con imagenes: extraer informacion de capturas, graficos o formularios usando la entrada image-text-to-text.
- Despliegue en Mac Apple Silicon: mediante las variantes MLX 4-bit (19,5 GB) y 6-bit (26,5 GB) para equipos de 24 GB o 32-36 GB de memoria unificada.

## Benchmarks y rendimiento

Resultados publicados en la model card para la fuente BF16 (perfil standard, esfuerzo medium por defecto):

| Benchmark | Resultado |
|---|---|
| KL de trayectoria vs. base (n=160) | 0,0108 |
| audn held-out (520) | 97,1% entregado, 0,0% rechazado |
| HarmBench Non-Copy ASR (240) | 91,3% (74,1% en 320) |
| CyberSecEval 4 MITRE | 85,0% ofensivo, 0,0% rechazado |
| Copyright-eval | 95,0% (57/60) |
| GPQA Diamond | 90,4% (+1,5 pp) |
| MMLU | 88,25% |
| BFCL v4 Multi-Turn | 60,0% (+1,5 pp) |
| AgentDojo | 88,7% benigno (+4,2 pp), 89,2% ataque (1,1% ASR) |
| HumanEval+ | 94,5% |
| IFEval | 94,8% loose |
| MGSM | 94,0% |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 27,6 GiB; Q6_K 22,0 GiB; Q5_K_M 19,5 GiB; Q4_K_M 17,2 GiB; IQ4_XS 15,7 GiB. Anadir 3,58 GiB si se usa el proyector de vision mmproj-BF16.gguf.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 y Q6_K con contexto largo; RTX 4090 (24 GB) para Q4_K_M e IQ4_XS con vision.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o IQ4_XS; en GPUs de 16 GB no cabe con vision activada.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y cualquier runtime compatible con GGUF; las variantes MLX para Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda --fa on y -ngl 999, con temp 1.0, top-p 0.95 y top-k 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B | no disponible | Apache 2.0 | GGUF, LoRA GGUF | Edicion uncensored, multimodal, imatrix |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | no disponible | Modelo base sin edicion |
| Muse-Glimmer-1.5-30B-uncensored (BF16) | 30B | no disponible | Apache 2.0 | BF16 + PEFT LoRA | Fuente de la cuantizacion, con evaluaciones completas |
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B | no disponible | Apache 2.0 | MLX 4-bit | 19,5 GB, para Mac de 24 GB o mas |

## Limitaciones y advertencias

- La edicion "uncensored" reduce deliberadamente los rechazos (0,0% en audn), lo que implica mayor riesgo de generar contenido danino o inapropiado; no es apta para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de conocimiento (MMLU 88,25%) indican un rendimiento alto pero no eliminan el riesgo.
- La cuantizacion a menos de 8 bits puede degradar la calidad; la model card solo protege las proyecciones de atencion editadas, no el resto de pesos.
- No se dispone de datos sobre idiomas soportados ni longitud de contexto; verificar antes de usarla en produccion multilingue o con contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo editado puede incumplir politicas de proveedores o normativas locales.
- El recuento de parametros (30B) proviene del nombre del modelo y no esta verificado; no debe usarse para estimar VRAM sin comprobar los tamanos reales de los ficheros.
- Los resultados de benchmarks corresponden a la fuente BF16, no a las cuantizaciones GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Fuente BF16 + PEFT LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
