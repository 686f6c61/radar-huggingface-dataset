# th-nuernberg/gemma-3-12b-pt-online-counselling

## Resumen

`th-nuernberg/gemma-3-12b-pt-online-counselling` es un adaptador LoRA sobre el checkpoint preentrenado `google/gemma-3-12b-pt`, desarrollado por la Technische Hochschule Nürnberg Georg Simon Ohm. El adaptador ajusta el modelo base para generar turnos del lado del consejero en conversaciones de orientación psicológica en alemán e inglés, mediante *fine-tuning* con preservación de conversación: los turnos del cliente permanecen visibles en el contexto, pero solo los turnos del consejero contribuyen a la pérdida.

El modelo es un artefacto de investigación asociado al artículo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact). Su propósito es medir en qué puntos las respuestas generadas por modelos de lenguaje se desvían de la práctica profesional real, no prestar un servicio de orientación. El adaptador ocupa 548 MB (0.6 GB en el repositorio) y se distribuye bajo una licencia de solo investigación y prohibición de uso clínico.

Su relevancia actual reside en que ofrece una metodología reproducible (adaptadores LoRA entrenados con QLoRA sobre cinco familias de modelos) para auditar el registro conversacional de los LLM en un dominio sensible como la salud mental, con datos profesionales en alemán e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3, `Gemma3ForConditionalGeneration`) con adaptador LoRA |
| Parametros totales | 12B en el modelo base; adaptador LoRA de 548 MB (r=64, alpha=128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; la ventana nativa del base no se detalla en la información disponible |
| Tipos de cuantizacion | Backbone entrenado en 4-bit NF4 con doble cuantizacion (QLoRA); el adaptador se infiere en bfloat16 con el base |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Research-only, no clinical use, junto con Gemma Terms of Use |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `gemma-3-12b-pt`, un transformer de 12.000 millones de parámetros de la familia Gemma 3 con torre de visión SigLIP. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, con rango 64, alpha 128 y dropout 0.05. Como los módulos se especificaron por nombre sin prefijo, PEFT los aplicó también a las proyecciones `q_proj`, `k_proj` y `v_proj` del codificador de visión; sus matrices B son cero (inicialización LoRA) porque ninguna imagen pasó por el codificador durante el entrenamiento, de modo que la parte visual del adaptador no altera el codificador. El entrenamiento fue solo de texto.

El ajuste fue un SFT supervisado con pérdida únicamente en los turnos del consejero, sobre el backbone cuantizado a 4-bit NF4 con doble cuantización (QLoRA). Se usó tasa de aprendizaje 5e-5 con schedule coseno y 3 % de warmup, 3 épocas, tamaño de lote efectivo 8 (1 por dispositivo × 8 pasos de acumulación), longitud máxima de secuencia 2.048 tokens, optimizador paged AdamW de 32 bits en bfloat16, gradient checkpointing, sin packing y semilla 42. No se realizó búsqueda de hiperparámetros; la receta es común a las cinco familias de modelos, variando la tasa de aprendizaje y la longitud de secuencia según el tamaño del modelo (la parte preentrenada se entrena con una tasa mayor que la instruida).

Los datos combinan cuatro corpus con respuestas de consejeros profesionales: GEMCo (GEMCo-A y GEMCo-B, orientación por correo electrónico, alemán), HOPE (sesiones transcritas, inglés), AnnoMI (demostraciones transcritas de entrevista motivacional, inglés) y CounselChat (plataforma de preguntas y respuestas de orientación en línea, inglés). Cada conversación se incluye en su idioma original y traducida al otro, lo que da 17.806 filas bilingües de entrenamiento. La partición es 70/10/20 por identificador hasheado, y las traducciones heredan la partición de su fuente. La referencia alemana real (real-DE) quedó fuera del entrenamiento y se usó solo como test.

## Capacidades

- Generación de texto conversacional en alemán e inglés con el registro del lado del consejero.
- Continuación de diálogos multi-turno en formato de texto plano con líneas `User:` y `Counsellor:`.
- Aprendizaje del lado del consejero en conversación (los turnos del cliente quedan en contexto sin contribuir a la pérdida).
- Generación en los cuatro escenarios de los corpus: orientación por correo electrónico, sesiones transcritas, entrevista motivacional y preguntas y respuestas en línea.
- Inferencia solo de texto: el adaptador no altera el codificador de visión pese a contener pesos LoRA para él.
- No se documenta soporte de *tool calling*, *function calling*, modo de razonamiento explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Investigación sobre registro conversacional: medir de forma sistemática en qué se desvían los turnos generados por LLM de los de consejeros profesionales, como hace el artículo asociado.
- Evaluación comparativa de familias de modelos: el adaptador acompaña a otras nueve versiones LoRA (cinco familias × dos checkpoints: base e instruido) para comparar el efecto del *fine-tuning* en el registro.
- Auditoría de sesgos y práctica clínica simulada: generar respuestas de consejero en alemán e inglés sobre corpus con licencia de investigación para detectar patrones no recomendables antes de desplegar sistemas reales.
- Docencia y formación en escucha activa y entrevista motivacional: usar las respuestas como material contrastable frente a transcripciones profesionales (HOPE, AnnoMI).
- Análisis de datos bilingües de salud mental: procesar conversaciones en alemán e inglés manteniendo la conversación completa en el contexto y generando únicamente el turno del consejero.
- Prototipado de sistemas de apoyo a la escritura de respuesta: generar candidatos de respuesta en orientación por correo electrónico que luego revisa un profesional, siempre como estudio interno y no con usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en bfloat16: alrededor de 24-26 GB de VRAM para el modelo base de 12B más el adaptador; no cabe en GPU de consumo de 16 GB en precisión completa.
- Inferencia cuantizada (4-bit NF4, QLoRA): aproximadamente 8-10 GB de VRAM; requiere cargar el base en 4 bits mediante `bitsandbytes` con el adaptador PEFT.
- GPU recomendadas: A100 de 40/80 GB o H100 para bfloat16; L4, RTX 3090, RTX 4090 y RTX A6000 para cuantización 4-bit.
- Entrenamiento: QLoRA de 12B con longitud de 2.048 tokens y lote efectivo 8 exige alrededor de 16-24 GB de VRAM, viable en RTX 4090 o A100.
- Opciones de despliegue: `transformers` con `peft` + `bitsandbytes` (receta oficial), vLLM y TGI mediante fusión previa de los pesos LoRA; llama.cpp/Ollama requerirían convertible a GGUF tras fusionar el adaptador.
- Acceso: es necesario aceptar la licencia de `google/gemma-3-12b-pt` en Hugging Face antes de descargar el base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| th-nuernberg/gemma-3-12b-pt-online-counselling | 12B + LoRA (548 MB) | 2.048 (entrenamiento) | Research-only, no clinical use | Adaptador de orientación en alemán e inglés; solo investigación |
| google/gemma-3-12b-pt | 12B | No detallado en esta información | Gemma Terms of Use | Checkpoint base sin ajuste en orientación |
| th-nuernberg/gemma-3-12b-it-online-counselling | 12B + LoRA | No disponible | Research-only, no clinical use | Versión sobre el checkpoint instruido (misma línea de investigación, según la model card) |
| Otros adaptadores de la misma línea (5 familias × 2 checkpoints) | Variable | No disponible | Research-only, no clinical use | Diez adaptadores publicados en el marco del artículo |

## Limitaciones y advertencias

- Diseñado como artefacto de investigación para medir registro conversacional; no debe utilizarse con personas que buscan ayuda ni en contextos clínicos.
- Licencia de solo investigación con prohibición de uso clínico; el uso comercial está restringido y sujeto además a los Gemma Terms of Use.
- El prompt debe respetar el formato de texto plano de entrenamiento (`User:` / `Counsellor:` y línea de sistema), no la plantilla de chat del modelo base; desviarse de ese formato degrada el comportamiento esperado.
- Solo se documento alemán e inglés; las traducciones automáticas del corpus pueden introducir artefactos.
- El adaptador contiene pesos LoRA en el codificador de visión con matrices B a cero; debe tratarse como modelo solo de texto.
- Riesgo de alucinación propio de un LLM de 12B en respuestas sensibles de salud mental; las salidas nunca deben presentarse como consejo profesional.
- Los datos de entrenamiento no se distribuyen con el adaptador, lo que limita la reproducibilidad del ajuste.
- No se documentan resultados de benchmarks ni evaluación cuantitativa en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/th-nuernberg/gemma-3-12b-pt-online-counselling)
- [Checkpoint base google/gemma-3-12b-pt](https://huggingface.co/google/gemma-3-12b-pt)
- [Código y artículo (GitHub)](https://github.com/th-nuernberg/aiu)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- Artículo: *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact). Enlace no disponible en la información proporcionada.
