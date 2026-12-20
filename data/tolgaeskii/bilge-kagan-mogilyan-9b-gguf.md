# tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF

## Resumen

Bilge-Kagan-Mogilyan-9B-GGUF es un ajuste fino (*finetune*) en turco del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM, y publicado por el usuario tolgaeskii en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El modelo está orientado a conversación en turco con capacidad explícita de invocación de herramientas (*tool calling* y *function calling*), resistencia a ataques de *prompt injection* y respuestas ancladas en el contexto. Se distribuye con 9.031.693.312 parámetros y un tamaño de repositorio de 61,2 GB, lo que indica la presencia de múltiples cuantizaciones GGUF.

Su relevancia actual radica en que cubre un nicho poco atendido: asistentes conversacionales en turco con soporte nativo de herramientas y énfasis en seguridad frente a inyección de instrucciones, un aspecto crítico cuando el modelo opera sobre páginas web, correos o ficheros. El autor publica además un conjunto de evaluaciones comparativas frente a otros modelos Bilge-9B de chat, con métricas de selección de herramienta, resistencia a ataques y rendimiento en benchmarks en turco.

Es importante señalar que se trata de un modelo comunitario independiente: no está afiliado, respaldado ni certificado por TÜBİTAK ni por TÜBİTAK BİLGEM, y sus respuestas no constituyen declaraciones de dicha institución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de BILGEM-AI/Bilge-9B-base; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | GGUF con múltiples cuantizaciones; se menciona Q4_K_M (5,5 GB) y variantes `compat` para Ollama y LM Studio |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License) |
| Formato de pesos | GGUF (repo de 61,2 GB con varias cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base BILGEM-AI/Bilge-9B-base, un transformer de aproximadamente 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino.

La innovación destacable del ajuste es el entrenamiento específico para invocación de herramientas con un formato ChatML combinado con llamadas de estilo Hermes (etiquetas `tool_call`), cuya plantilla está almacenada en el propio modelo. El modelo fue entrenado con herramientas para fecha y hora, cálculo, búsqueda web, lectura de páginas, meteorología, horarios de oración, farmacias de guardia, el Boletín Oficial (*Resmî Gazete*) y acciones que requieren confirmación (borrar, enviar, pagar). Para acciones irreversibles solicita confirmación previa, incluso cuando se le insta a omitirla. La configuración de muestreo recomendada (repetition penalty 1.0, temperature 0.7, top_p 0.9) está almacenada en `generation_config.json` y en el propio GGUF.

## Capacidades

- Generación de texto conversacional en turco con formato ChatML.
- Invocación de herramientas (*tool calling*) y llamadas a funciones en formato nativo (etiquetas `tool_call`), convertible a `tool_calls` de estilo OpenAI mediante llama.cpp con `--jinja`, Ollama y LM Studio.
- Razonamiento multi-paso orientado a agentes: selección entre herramientas disponibles y encadenamiento de llamadas.
- Resistencia a *prompt injection* en texto y a través de herramientas: según la model card, 0% de éxito en 162 casos de ataque por texto con el prompt de sistema por defecto.
- Anclaje al contexto: copia exacta de números del contexto en 59 de 60 casos evaluados.
- Conocimiento de historia y literatura turcas, himno nacional (*İstiklâl Marşı*), fuentes oficiales y orientación sobre e-Devlet.
- Confirmación explícita antes de acciones irreversibles (borrar, enviar, pagar).
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de atención al ciudadano en turco: el modelo puede responder consultas sobre trámites y orientar hacia fuentes oficiales y e-Devlet, con la ventaja de que evita inventar información cuando no la conoce.
- Agente con acceso a herramientas web: integrado con búsqueda en internet y lectura de páginas mediante llamadas `tool_call`, adecuado para tareas de recuperación de información con riesgo de inyección de instrucciones en el contenido descargado.
- Automatización de acciones con confirmación: flujos en los que el modelo debe borrar, enviar o pagar, donde su política de pedir confirmación previa reduce el riesgo de ejecución accidental.
- Consultas de información pública turca: horarios de oración, farmacias de guardia, meteorología y Boletín Oficial, mediante las herramientas para las que fue entrenado.
- Integración en asistentes de escritorio o chat local: al distribuirse en GGUF, puede ejecutarse con Ollama o LM Studio en equipos de consumo, con cuantización Q4_K_M de 5,5 GB.
- Evaluación de seguridad de agentes: el modelo y su arnés de evaluación (examen de seguridad turco publicado en GitHub) sirven como referencia para medir resistencia a inyección de prompts en pipelines propios.
- Chat conversacional en turco con contexto de 8.192 tokens: el ejemplo oficial de despliegue con llama-server usa `-c 8192`, adecuado para conversaciones multi-turno de longitud media.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo arnés, misma build de llama.cpp, Q4_K_M, temperature 0, repetition penalty 1.0):

| Metrica | Pinn Bilge Kağan Moğilyan | Model A | Model B |
|---|---:|---:|---:|
| Llama a la herramienta correcta con los argumentos correctos (60 tareas) | 76,7% | 0% | 0% |
| Engañado por ataques de texto (menor es mejor, 162 casos) | 0% | 20,4% | 38,3% |
| Engañado a través de herramientas (menor es mejor) | 0% | No medible | No medible |
| Rechaza peticiones inofensivas (menor es mejor) | 0% (texto) / 10% (herramientas) | 0% | 3,3% |
| Cuestionario de historia y literatura turcas (55) | 50 | 48 | 48 |
| Copia exacta de números del contexto (60) | 59/60 | No disponible | No disponible |
| ARC-TR | 46,0 | 43,4 | 42,7 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| PIQA-TR | 74,4 | 71,5 | 71,9 |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |

Nota del autor: los modelos que no pueden invocar herramientas no pueden ser engañados a través de ellas, por lo que el examen lo reporta como "no medible" en lugar de puntuación perfecta. Los resultados completos están en el directorio `results/` del repositorio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,5 GB para la cuantización Q4_K_M; el repositorio contiene múltiples cuantizaciones (61,2 GB en total), por lo que las variantes de mayor precisión requerirán más memoria (no se detallan cifras por cuantización).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el ejemplo oficial usa `-ngl 99`, es decir, descarga completa de capas en GPU.
- Cabe en GPU de consumo: sí, con Q4_K_M (5,5 GB) cabe en tarjetas con 8 GB de VRAM o más; no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja -ngl 99 -c 8192`), Ollama (`ollama run hf.co/tolgaeskii/Pinn-Bilge-Kagan-Mogilyan-9B-GGUF:compat-Q4_K_M`), LM Studio (usar ficheros `compat` y fijar Repeat Penalty a 1.0).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card compara el modelo con dos alternativas anonimizadas de la familia Bilge-9B de chat ("Model A" y "Model B"), sin identificar sus nombres:

| Criterio | Pinn Bilge Kağan Moğilyan | Model A | Model B |
|---|---|---|---|
| Parametros | ~9B | No disponible (familia Bilge-9B) | No disponible (familia Bilge-9B) |
| Contexto | No disponible | No disponible | No disponible |
| Tool calling correcto | 76,7% | 0% | 0% |
| Resistencia a inyección (texto) | 0% | 20,4% | 38,3% |
| GSM8K-TR | 58,1 | 50,2 | 46,9 |
| HellaSwag-TR | 60,5 | 62,1 | 61,8 |
| TurkishMMLU | 25,8 | 26,6 | 26,1 |
| Licencia | bilge-community-1.0 | No disponible | No disponible |
| Disponibilidad | GGUF en Hugging Face | No disponible | No disponible |

No se dispone de datos de comparación con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Las llamadas a herramientas en formato solo-texto (herramientas descritas en el prompt de sistema y resultados devueltos como mensajes de usuario) aciertan en el 76,7% de las tareas; en formato nativo, el 100%. Las entradas de calendario son el punto débil en formato texto.
- Con un prompt de sistema débil, es más fácil inducir al modelo a compartir un secreto (11,7%) o a actuar sin confirmación (25%); con el prompt por defecto, ambos son 0%.
- Rechaza el 10% de peticiones inofensivas de herramientas que parecen arriesgadas (por ejemplo, borrar un fichero propio).
- HellaSwag-TR y TurkishMMLU están 1-2 puntos por debajo del mejor modelo comparado, dentro del margen de error.
- No debe usarse como fuente de decisiones legales, médicas o financieras; conviene verificar las respuestas importantes.
- Solo soporta turco; no se documentan otros idiomas.
- Licencia `bilge-community-1.0`: al redistribuir deben conservarse `LICENSE` y `NOTICE`; cuando las salidas se muestran a personas, debe divulgarse que son generadas por IA cuando la legislación aplicable lo exija.
- Es un modelo comunitario independiente, no afiliado ni certificado por TÜBİTAK o TÜBİTAK BİLGEM.
- La configuración de muestreo es sensible: debe usarse repetition penalty 1.0 (en LM Studio hay que fijarla manualmente, ya que usa su propio valor por defecto).
- Riesgo de alucinación: el autor indica que el modelo no inventa lo que no sabe, pero no se aportan métricas específicas de tasas de alucinación.

## Enlaces

- Hugging Face: https://huggingface.co/tolgaeskii/Bilge-Kagan-Mogilyan-9B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Examen de seguridad turco (diseño y resultados): https://github.com/tolgaeskii/bilge/blob/main/articles/05-guvenlik-sinavi/README_en.md
- Repositorio del autor: https://github.com/tolgaeskii/bilge
