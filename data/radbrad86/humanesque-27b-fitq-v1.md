# radbrad86/Humanesque-27B-FITQ-v1

## Resumen

Humanesque-27B-FITQ-v1 es un ajuste fino orientado a escritura natural del modelo base Qwen/Qwen3.8-27B, publicado por el usuario radbrad86. El modelo se ha post-entrenado en dos fases (SFT sobre prosa humana previa a 2022 y RL con GRPO usando un detector de texto IA como recompensa junto a verificadores deterministas de estilo, anti-repeticion y preservacion factual) para producir texto con registro natural y sin muletillas de IA en diez registros de escritura, sin necesidad de system prompt personalizado.

El artefacto distribuido es una cuantizacion FITQ de 4.1 bits por peso (bpw) generada con la herramienta Morrowmake/fitq 1.0.5, que ocupa 14.667 GiB en disco y conserva la ventana de contexto nativa de 262.144 tokens, las cabezas MTP-1 y los tensores de vision en int8row. El modelo tiene 27B parametros segun la nomenclatura del base, esta licenciado bajo CC-BY-4.0 y su relevancia actual radica en que aborda de forma explicita el problema del "slop" o estilo reconociblemente generado por IA, un criterio cada vez mas exigente en contenidos editoriales, marketing y soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen/Qwen3.8-27B (familia qwen3_5), con cabezas MTP-1 y torre de vision (333 tensores `model.visual.*`) |
| Parametros totales | 27B (segun nomenclatura del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | FITQ 4.1 bpw (asignacion de bits: t2p5: 6, t3: 12, t3p5: 37, t4: 196, t5: 147, t6: 10; 400 proyecciones cuantizadas); lm_head en plain8, embed y vision en int8row |
| Idiomas soportados | no disponible (la model card no lista idiomas; el base Qwen3.8-27B es multilingue pero no se confirma para este ajuste) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | FITQ (fichero `Humanesque-27B-FITQ-v1-4.1bpw.fitq`, 14.667 GiB, SHA-256 `f498c1d3cce5e7c83c3ad0b520dfb6c9c089a2baf4b7e3a06bec4501a8acf8d0`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con ventana de 262.144 tokens, cabezas de prediccion multi-token (MTP-1) y torre de vision. Sobre ese base se aplico un post-entrenamiento en dos etapas: primero un SFT con escritura humana curada anterior a 2022 en diversos registros, para fijar una voz de prosa natural manteniendo las capacidades generales de instrucciones y uso de herramientas; despues un RL online con GRPO cuyo reward combina el detector `mesmertech/mesmer-ai-detector-9b` con verificadores deterministas de calidad de prosa, anti-repeticion, longitud y preservacion factual.

La cuantizacion FITQ 1.0.5 se aplico con redondeo Hessiano bilateral `H_out` (`--quality max --effort 2x --allow-lowbit --mtp keep`), asignacion de sensibilidad `2pt-fp32`, y preservacion de las cabezas MTP-1 y de los tensores de vision. La verificacion de integridad (`fitq verify`) paso con 1.461/1.461 hashes de payload y 4.744.304 escalas FP16 finitas. La fidelidad frente a los pesos BF16 fusionados con LoRA del ajuste se midio en 84 documentos (200.711 tokens puntuados): delta de perplejidad relativa de +0.399%, KL media de 0.00794, coincidencia top-1 del 96.97% y top-5 del 99.98%, con 27 flips de alta confianza sobre 102.477 (0.026%).

## Capacidades

- Generacion de prosa en diez registros: ensayos, ficcion literaria, no ficcion, memorandos de empresa, avisos legales, copy de marketing, blogs, correos electronicos, atencion al cliente y publicaciones sociales.
- Escritura natural orientada a evitar cliches y frases plantilla de IA, con ajuste recomendado sin system prompt personalizado.
- Capacidades generales heredadas del base: seguimiento de instrucciones y uso de herramientas (la model card menciona que el SFT retiene instruction-following y tool-use).
- Capacidades multimodales: los tensores de vision se conservan en la cuantizacion (int8row), aunque la model card no detalla el alcance de la evaluacion multimodal.
- Ventana de contexto larga de 262.144 tokens, adecuada para reescritura y edicion de documentos extensos.
- Modo de razonamiento: la configuracion recomendada es `enable_thinking=False`; no se documentan evaluaciones en modo thinking.
- Multilingue: no confirmado para este ajuste (idiomas no disponibles en la model card).

## Casos de uso

- Edicion y reescritura de documentos largos: con 262.144 tokens de contexto, el modelo puede reescribir informes, articulos o manuales completos manteniendo nombres, cifras y fechas; la model card reporta una metrica especifica de preservacion factual en suites de reescritura.
- Generacion de contenido editorial y blogs: el ajuste busca prosa sin cliches medibles (Slop Index) y con baja repeticion de 5-gramas, lo que encaja en redacciones que publican a gran volumen y necesitan estilo natural.
- Copy de marketing y publicaciones sociales: cubre registros especificos de marketing y social posts, con temperatura recomendada de 0.85 y top_p 0.95 para variar el texto entre generaciones.
- Atencion al cliente automatizada: el registro de customer support esta entre los diez entrenados; la ventana larga permite conversaciones multi-turno con historial extenso.
- Avisos legales y memorandos internos: el modelo esta entrenado en registros formales de negocio y legales, util para borradores que luego revisa un profesional.
- Ficcion literaria y narrativa: el SFT sobre escritura humana previa a 2022 y el RL anti-slop apuntan a prosa narrativa con ritmo y variedad de frase, medidos por la metrica Craft.
- Pipelines de reescritura en produccion: al conservar tool-use del base y no requerir system prompt, puede integrarse en flujos de post-procesado de texto generado por otros modelos.

## Benchmarks y rendimiento

La model card reporta evaluaciones de estilo y fidelidad de cuantizacion, no benchmarks academicos clasicos (MMLU, HumanEval, GSM8K no aparecen).

Fidelidad de cuantizacion frente a BF16 fusionado (84 documentos, 200.711 tokens, activacion a8):

| Metrica | Resultado |
|---|---:|
| `rel_delta_ppl_pct` | +0.399% |
| `kl_mean` / `kl_macro_mean` | 0.00794 / 0.00604 |
| `top1_match` / `top5_match` | 96.97% / 99.98% |
| Flips de alta confianza (p >= 0.90) | 27 / 102.477 (0.026%) |
| Dominio chat: flips HC / delta ppl | 0 / 7.132 / +0.326% |
| Dominios code / stem / agentic / multilingual: flips HC | 0 en los cuatro (+0.044% / +0.035% / +0.116% / +0.305%) |

Evaluacion de estilo `prose_30` (30 prompts, detector Mesmer, % clasificado como humano, mayor es mejor):

| Modelo | Mesmer-4B (held-out) | Mesmer-9B |
|---|---:|---:|
| Qwen/Qwen3.8-27B stock | 10.0% | 3.3% |
| Slashy Prose (referencia) | 83.3% | 76.7% |
| Humanesque-27B-FITQ-v1 (4.1 bpw) | 90.0% | 83.3% |

La model card menciona una evaluacion completa de 5 suites (prose_30 y otras cuatro) pero la informacion proporcionada se corta antes de mostrar la tabla completa; no se dispone de esos resultados. Tampoco se ejecutaron detectores de terceros de pago (Pangram 4, GPTZero).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 14.667 GiB y los pesos de texto en GPU 14.037 GiB; con overhead de contexto KV y activaciones, se necesita aproximadamente 16-18 GiB para contexto corto y mas para contextos largos (la ventana es de 262.144 tokens, lo que exige mucha memoria KV en contextos extensos).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 5090 deberian bastar para contexto moderado; para contexto largo o lotes mayores, A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o mas (RTX 3090, 4090, 5090) con contexto contenido.
- Opciones de despliegue: el formato es FITQ, propio de la libreria `fitq` (Morrowmake/fitq 1.0.5); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI. La model card solo documenta inferencia con la libreria fitq a bs=1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanesque-27B-FITQ-v1 | 27B | 262.144 | Ajuste de prosa anti-slop + cuantizacion FITQ 4.1 bpw | CC-BY-4.0 | Hugging Face (62 descargas, 0 likes) |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 | Modelo general multimodal | no disponible en la informacion | Hugging Face |
| Slashy Prose (referencia en la model card) | no disponible | no disponible | Ajuste de prosa | no disponible | no disponible |

En la evaluacion `prose_30` con detector Mesmer-4B held-out, Humanesque-27B-FITQ-v1 obtiene 90.0% frente al 10.0% del Qwen3.8-27B stock y el 83.3% de Slashy Prose; con Mesmer-9B, 83.3% frente a 3.3% y 76.7% respectivamente. No hay mas modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- El RL se optimizo contra `mesmer-ai-detector-9b`; aunque el detector held-out `mesmer-4b` puntua mas alto (75.4% vs 67.5% macro doc segun la model card), existe riesgo de sobreajuste a detectores de la familia Mesmer y no se valido con detectores comerciales (Pangram 4, GPTZero).
- Riesgo de alucinacion: no se reportan benchmarks factuales academicos; la preservacion factual solo se mide en tareas de reescritura con texto fuente.
- Idiomas soportados no documentados para este ajuste; no asumir multilingue sin validar.
- La cuantizacion a 4.1 bpw introduce una degradacion medible (+0.399% de perplejidad relativa, 27 flips de alta confianza), pequena pero no nula.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; verificar tambien las condiciones del modelo base Qwen/Qwen3.8-27B, no detalladas aqui.
- El formato FITQ requiere la libreria `fitq`; no hay conversion documentada a GGUF ni soporte confirmado en vLLM, Ollama o llama.cpp, lo que limita el despliegue a ese ecosistema.
- La model card recomienda `enable_thinking=False`; el comportamiento en modo thinking no esta evaluado.
- Modelo con muy poca traccion (62 descargas, 0 likes) y publicado recientemente; no hay historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/radbrad86/Humanesque-27B-FITQ-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Detector usado en RL: https://huggingface.co/mesmertech/mesmer-ai-detector-9b
- Detector held-out: https://huggingface.co/mesmertech/mesmer-ai-detector-4b
