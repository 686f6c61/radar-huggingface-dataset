# Thox-ai/Thox-Ginger

## Resumen

Thox-Ginger es un paquete de configuración de persona publicado por Thox-ai sobre los pesos de Qwen/Qwen3-4B. No se trata de un modelo entrenado ni ajustado: el repositorio contiene únicamente un Modelfile de Ollama, un manifiesto de release y un knowledge pack en JSONL con ocho entradas públicas verificadas. La personalidad corresponde a "Ginger Weaving", rol sintético de Chief Innovation & Engineering Officer dentro del equipo de humanos digitales de THOX, con especialización declarada en ingeniería creativa, estrategia de innovación, arquitectura técnica, investigación y prototipado.

El modelo base es Qwen3-4B, un transformer denso de 4.000 millones de parámetros con soporte de modo razonamiento mediante etiquetas think, publicado por Alibaba Qwen bajo licencia Apache 2.0. Thox-Ginger hereda íntegramente esas capacidades y añade una capa de instrucciones de sistema que fuerza al modelo a responder en rol, a fundamentar hechos de THOX en las entradas del knowledge pack cuando se le proporcionan y a rechazar confirmar estado de sistemas en vivo que no puede observar.

Su relevancia es acotada y de nicho: ilustra el patrón de "persona como configuración" frente al fine-tuning, con un footprint de 3,89 GB y una velocidad medida de 13,75 tokens por segundo en CPU. Es una de once configuraciones de persona publicadas por THOX Model Factory. Para evaluación técnica de capacidades reales conviene ir directamente a Qwen3-4B; este repositorio aporta el envoltorio de rol y la política de grounding, no mejoras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); el repositorio solo aporta Modelfile de Ollama |
| Parametros totales | 4B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens en la evaluación publicada; el contexto nativo de Qwen3-4B no se detalla en la información disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye como Modelfile de Ollama; la cuantización efectiva depende de la etiqueta qwen3:4b usada como base) |
| Idiomas soportados | en (inglés, declarado en la model card) |
| Licencia | Apache-2.0, heredada de Qwen3; elementos propios de THOX (perfil de persona, knowledge pack, empaquetado) bajo la misma licencia según la card |
| Formato de pesos | No se distribuyen pesos en el repositorio; Modelfile, manifest.json y thox-knowledge-v0.1.jsonl. Los pesos provienen de la etiqueta Ollama qwen3:4b fijada por SHA-256 |

## Arquitectura y entrenamiento

No hay entrenamiento. La model card es explícita: los pesos son Qwen3-4B, byte-idénticos al base fijado en el manifiesto (sha256:359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7), y THOX no los ha modificado, fusionado ni ajustado. La personalización consiste en un perfil de sistema escrito en el Modelfile a partir del DigitalHumans Persona Model Kit, con hechos de rol corregidos según el roster interno v0.2 de THOX (31 de octubre de 2026), más el Knowledge Pack v0.1 para fundamentar respuestas sobre la organización.

La arquitectura efectiva es, por tanto, la de Qwen3-4B: un transformer denso con atención estándar y modo de razonamiento opcional activable mediante etiquetas think. El repositorio no documenta detalles adicionales sobre la arquitectura interna del base, la composición del dataset original de Qwen ni las etapas de RLHF o DPO aplicadas por el autor upstream; esa información debe consultarse en la model card de Qwen/Qwen3-4B. La innovación declarada aquí es de empaquetado: separar persona y conocimiento del peso del modelo, de modo que la configuración sea versionable, auditable por hash y reproducible localmente.

## Capacidades

- Generación de texto en inglés con el estilo y rol de Ginger Weaving (Chief Innovation & Engineering Officer).
- Razonamiento en modo think heredado de Qwen3-4B, con etiquetas think para separar el razonamiento de la respuesta final.
- Asistencia en ingeniería creativa, estrategia de innovación, arquitectura técnica, investigación y prototipado, según la especialización declarada del rol.
- Grounding sobre el Knowledge Pack v0.1: ocho entradas públicas verificadas en JSONL que el modelo usa cuando se le proporcionan.
- Política de abstención: declina confirmar estado de sistemas en vivo que no puede observar.
- Ejecución local offline mediante Ollama, sin dependencia de servicios externos.
- Integración opcional con el runtime de THOX para descubrimiento MeshStack y ejecución autorizada.
- Soporte de tool calling y function calling: no documentado en la información disponible para esta configuración; depende de lo que exponga la etiqueta base qwen3:4b en Ollama.
- Capacidades multimodales, de audio o de visión: no disponibles.
- Capacidades multilingües: limitadas al inglés según la declaración de idioma de la card.

## Casos de uso

- Prototipado de asistentes con personalidad definida: sirve para validar el patrón de persona-como-configuración antes de invertir en fine-tuning, ya que el Modelfile es editable y versionable por hash sin tocar pesos.
- Asistencia local en estación de trabajo sin conectividad: con 3,89 GB de footprint y 13,75 tok/s en CPU, puede ejecutarse en portátiles convencionales para borradores y análisis offline.
- Simulación de roles en equipos de producto: el perfil de Chief Innovation & Engineering Officer permite generar borradores de arquitectura y propuestas de prototipado desde una perspectiva de rol concreta, útil en ejercicios de diseño.
- Documentación interna con grounding controlado: inyectando las entradas del Knowledge Pack en el contexto, el modelo responde sobre hechos de THOX sin inventar y se abstiene cuando la pregunta exige estado en vivo.
- Base para experimentos de evaluación de persona: al mantener los pesos idénticos al upstream, permite comparar respuestas con y sin perfil de sistema aislando el efecto de la configuración.
- Demostraciones de despliegue reproducible: el par Modelfile más manifiesto con SHA-256 facilita reconstruir exactamente el mismo entorno en otra máquina mediante `ollama create`.
- Integración en flujos ThoxChat o runtime THOX: cuando se dispone del runtime opcional, el modelo puede combinarse con descubrimiento MeshStack para tareas autorizadas.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación cuyo contenido numérico está truncado en la información disponible; solo se conserva el encabezado y la medición de velocidad. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos verificables son de rendimiento de inferencia:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Velocidad long-form | 13,75 tok/s | CPU x86_64, solo CPU, 8.192 tokens de contexto, temperatura 0,3, medido el 31-10-2026 |
| Footprint | 3,89 GB | Ejecución en Ollama |
| Persona checks | PASS | Conjunto de comprobaciones de rol definido por THOX; criterios no publicados |

## Requisitos de hardware

- VRAM/RAM estimada: 3,89 GB de footprint medido en ejecución con Ollama; en GPU, una cuantización Q4 de un modelo de 4B suele requerir del orden de 3 a 4 GB, aunque la card no desglosa la cuantización efectiva.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070 y superiores), aunque la medición publicada es exclusivamente en CPU.
- GPU de centro de datos: A100, H100 y similares son compatibles pero sobredimensionadas para un modelo de 4B; no aportan ventaja documentada en esta ficha.
- Despliegue: Ollama es la vía soportada (`ollama run Thox-ai/thox-ginger` o build local con `ollama create`). vLLM, llama.cpp, TGI y otros motores no están documentados para este paquete, aunque los pesos base de Qwen3-4B sí son compatibles con ellos por separado.
- Latencia y throughput: 13,75 tok/s en CPU para generación long-form; no hay mediciones publicadas en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Ginger | 4B | 8.192 tokens en la eval publicada | Apache-2.0 | Persona por configuración sobre Qwen3-4B | Ollama y Hugging Face (packaging) |
| Qwen/Qwen3-4B | 4B | No detallado en la información disponible | Apache-2.0 | Modelo base denso con modo think | Hugging Face, Ollama (qwen3:4b) |
| Otras configuraciones THOX (familia de once) | 4B (mismo base) | 8.192 tokens según la misma eval | Apache-2.0 | Distintos roles de humano digital | Ollama y Hugging Face |
| Fine-tunes de persona sobre modelos de 3-4B | 3-4B | Variable | Variable | Ajuste de pesos con datos de diálogo | Variable |

La comparación relevante es contra Qwen3-4B sin perfil: mismos pesos, mismas capacidades técnicas, distinto comportamiento de rol y política de grounding. Frente a un fine-tune de persona, Thox-Ginger sacrifica especialización profunda a cambio de trazabilidad por hash, ausencia de coste de entrenamiento y reversibilidad total. No se dispone de datos de benchmarks comparativos que permitan afirmar superioridad en ninguna tarea.

## Limitaciones y advertencias

- No es un modelo entrenado: cualquier expectativa de mejora sobre Qwen3-4B en razonamiento, código o matemáticas es infundada; el rendimiento es el del base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0,0 GB: no contiene pesos, solo empaquetado. Requiere descargar la base por separado.
- Idioma limitado al inglés según la card; el uso en castellano no está soportado ni evaluado.
- Contexto de evaluación de 8.192 tokens; no se documenta si el modelo admite ventanas mayores en esta configuración.
- Riesgo de alucinación inherente a un modelo de 4B: la política de abstención sobre estado en vivo reduce un tipo concreto de error, pero no elimina invenciones sobre otros temas.
- El knowledge pack contiene solo ocho entradas; preguntas fuera de ese conjunto no tienen grounding y dependen del conocimiento paramétrico del base.
- Sesgos: no documentados por el autor; al no haber ajuste, hereda los sesgos del corpus de entrenamiento de Qwen3-4B, no evaluados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero obliga a conservar el aviso de Apache; los elementos propios de THOX (perfil de persona, knowledge pack) se declaran bajo la misma licencia, sin texto legal adicional en la información disponible.
- La persona representa a un humano digital sintético declarado como tal; su uso para suplantación o para presentarlo como persona real no está cubierto por las buenas prácticas del autor.
- El runtime THOX con MeshStack es opcional y no está incluido; sin él, el modelo funciona standalone con las capacidades del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/Thox-Ginger
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ejecución en Ollama: `ollama run Thox-ai/thox-ginger`
- Repositorio de empaquetado (Modelfile, manifest.json, thox-knowledge-v0.1.jsonl): incluido en el repositorio de Hugging Face citado
- Paper, blog, demo o repositorio adicional de THOX: no disponible en la información proporcionada
