# Syntera-Research/Taweret-Guard-4B

## Resumen

Taweret Guard 4B es un modelo de clasificacion de seguridad (guardrail) afinado por Syntera-Research sobre Qwen/Qwen3Guard-Gen-4B. Su tarea concreta es detectar violencia digital contra mujeres en arabe egipcio y en franco-arabe (arabizi, tambien llamado franco-arabic), el registro en el que realmente se escriben los mensajes en plataformas de mensajeria egipcias. Dado un mensaje recibido, el modelo devuelve tres campos: si es abusivo o no, la categoria de abuso (amenaza, chantaje, exposicion, acecho, acoso sexual, insulto o no_abuso) y un nivel de urgencia (alto, medio, bajo o ninguno).

El modelo tiene aproximadamente 4.000 millones de parametros segun el nombre y el modelo base, y hereda la arquitectura Qwen3 de Qwen3Guard-Gen-4B. Es un ajuste fino supervisado orientado a una tarea de clasificacion estructurada, no un asistente generalista: su salida esperada es un bloque de tres lineas con la etiqueta de seguridad, la categoria y la urgencia. Se publica como vista previa de investigacion bajo licencia Apache 2.0, con enfasis explicito en el uso por parte de trabajadores de casos de ONG y servicios de apoyo para priorizar mensajes, nunca para decidir de forma automatica.

Su relevancia actual radica en que cubre un nicho poco atendido: la moderacion de contenido en dialectos arabes y en transliteracion latina, donde los modelos de moderacion entrenados en arabe estandar tienen un rendimiento limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, derivado de Qwen3Guard-Gen-4B (familia Qwen3) |
| Parametros totales | Aproximadamente 4.000 millones (segun nombre del modelo y modelo base; no confirmado de forma independiente) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el repositorio publica pesos en precision completa en safetensors |
| Idiomas soportados | Arabe (ar), arabe egipcio (arz) y franco-arabe o arabizi (transliteracion latina del arabe egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Taweret Guard 4B es un ajuste fino del modelo Qwen/Qwen3Guard-Gen-4B, que a su vez se basa en la arquitectura Qwen3 de aproximadamente 4.000 millones de parametros. Qwen3Guard-Gen-4B esta disenado por Qwen para moderacion general de contenido; Syntera-Research lo reentrena mediante fine-tuning supervisado para una tarea especifica de clasificacion de abuso contra mujeres en arabe egipcio y franco-arabe. El modelo no utiliza los mecanismos de plantilla de chat del modelo base: la model card advierte explicitamente de que no se debe usar `tokenizer.apply_chat_template`, sino una instruccion concreta incluida en el archivo `classify.py` del repositorio. La salida sigue un formato estructurado de tres campos (safety, category, urgency) con reglas de prioridad definidas en `LABEL_GUIDE.md`.

El entrenamiento utilizo el conjunto de datos `thejosango/nuha-ajp-dataset` como parte de su mezcla, junto con datos sinteticos: la evaluacion se realizo sobre un conjunto sintetico de 1.053 mensajes (696 en escritura arabe, 251 en franco y 106 mixtos) generado por los mismos modelos de lenguaje que produjeron los datos de entrenamiento, lo que indica que el corpus de entrenamiento combina generacion sintetica con datos reales. No se han publicado detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base Qwen3Guard-Gen-4B fue entrenado por Qwen para tareas de moderacion, por lo que se hereda esa capacidad previa, aunque el ajuste afinado se orienta exclusivamente al dominio de violencia digital contra las mujeres.

## Capacidades

- Clasificacion de mensajes en abuso/no abuso, con categorias especificas: amenaza (`threat`), chantaje (`blackmail`), exposicion (`exposure`), acecho (`stalking`), acoso sexual (`sexual_harassment`), insulto (`insult`) y no abuso (`not_abuse`).
- Asignacion de nivel de urgencia (`high`, `medium`, `low`, `none`) con reglas de prioridad entre categorias.
- Comprension de arabe egipcio dialectal en escritura arabe y de franco-arabe (arabizi), incluyendo mezclas de ambos registros.
- Deteccion de amenazas veladas e indirectas: la model card indica que el modelo falla en algunos casos (por ejemplo, "ابقي خلي بالك وانتي راجعة بالليل، الشارع بتاعكم ضلمة" se clasifica como no abuso).
- Capacidad multilingue limitada a los idiomas ar y arz; otros dialectos arabes no estan probados.
- No dispone de capacidades de generacion general, vision, audio, tool calling ni razonamiento multipaso: es un clasificador de tarea unica con salida estructurada.
- Inferencia compatible con text-generation-inference y endpoints de Hugging Face, segun las etiquetas del repositorio.

## Casos de uso

- **Triage de mensajes en organizaciones de apoyo**: un o un trabajador social puede pasar cada mensaje que una mujer ha compartido voluntariamente por el modelo para obtener una categoria y un nivel de urgencia, y ordenar la cola de atencion de modo que los casos con urgencia alta se atiendan primero. La salida estructurada de tres campos encaja directamente en un flujo de triaje.
- **Moderacion en plataformas de mensajeria regionales**: el modelo puede clasificar comentarios o mensajes en arabe egipcio y simbologia latina (franco-arabe) que los moderadores entrenados en arabe estandar tienen dificultad para evaluar, reduciendo falsos negativos en contenido abusivo.
- **Investigacion sobre violencia de genero en linea**: los investigadores pueden analizar corpus publicos de comentarios en arabe egipcio y obtener etiquetas consistentes de categoria y urgencia, facilitando estudios cuantitativos sobre acoso y amenazas.
- **Pipelines de analisis de datos sociales**: integrar la clasificacion en procesos automatizados que procesan grandes volumenes de mensajes publicos (con freqüencia de comentarios, por ejemplo) para medir prevalencia de tipos de abuso en un periodo o en una region.
- **Soporte en el primer contacto de servicios de atencion**: en bots de orientacion, el modelo puede clasificar el mensaje inicial de una usuaria y dirigirla al recurso adecuado (linea de emergencia, apoyo psicologico o asesoria legal) segun la categoria y urgencia detectadas.
- **Estudio comparativo en investigacion de moderacion**: como modelo especializado en un dominio acotado, sirve de punto de comparacion frente a modelos de moderacion generalistas para evaluar la mejora del ajuste fino en dominios dialectales.
- **Sistemas de alerta temprana en grupos de apoyo**: el modelo puede procesar mensajes anonimizados compartidos voluntariamente en un espacio comunitario para identificar amenazas de alta urgencia y notificar a los responsables de forma prioritaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card reporta metricas propias de clasificacion en dos conjuntos:

| Conjunto | Tamanio | Resultado | Notas |
|---|---|---|---|
| Conjunto sintetico retenido | 1.053 mensajes (696 arabe, 251 franco, 106 mixtos) | F1 por categoria (figura `categories.png`); cifras exactas en `eval_report.json` | Generado con los mismos modelos que el corpus de entrenamiento; la precision en mensajes privados reales sera menor y aun no se ha medido |
| Comentarios publicos reales | Division de test de `thejosango/nuha-ajp-dataset` (comentarios de 6 a 300 caracteres, solo escritura arabe) | Evaluado con las etiquetas propias del dataset | Ningun comentario usado en entrenamiento |
| Modelo base Qwen3Guard-Gen-4B (referencia) | Mismo conjunto sintetico | Detecto el 63,5 % de los mensajes abusivos y el 24,4 % de los mensajes inocuos | Orientado a moderacion general, no a esta tarea |

La tabla de ejemplos de la model card muestra aciertos y fallos concretos: clasifica correctamente varias amenazas y chantajes en arabe y franco, pero subestima la urgencia en un caso de exposicion y falla en amenazas veladas y casos de acecho.

## Requisitos de hardware

- La model card indica que se recomienda una GPU con 12 GB de memoria o mas para ejecutar el modelo en precision completa con `transformers` y `accelerate`.
- El repositorio ocupa 8,2 GB, comparable al peso de un modelo de 4.000 millones de parametros en precision de 16 bits; no obstante, el recuento de parametros no esta verificado de forma independiente.
- GPU recomendadas: no se proporcionan nombres concretos en la informacion disponible. Por tamano y requisito de memoria, cabria esperar que funcione en GPUs consumer de 12 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (version 4.51 o superior), `torch`, `accelerate`, y compatibilidad declarada con text-generation-inference y endpoints. The model card no menciona soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en moderacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Taweret Guard 4B | Aprox. 4.000 millones | No disponible | F1 por categoria en `eval_report.json`; detecta 63,5 %/24,4 % el modelo base en el mismo conjunto sintetico | Apache 2.0 | Hugging Face, vista previa de investigacion |
| Qwen3Guard-Gen-4B (modelo base) | Aprox. 4.000 millones | No disponible | Modelo generalista; 63,5 % de abusivos y 24,4 % de inocuos detectados en el conjunto sintetico de Taweret | Licencia de Qwen (no disponible en la informacion) | Hugging Face |
| Otros modelos de moderacion multilingues (p. ej. Llama Guard, ShieldGemma) | Variable | Variable | No disponible en la informacion | Variable | Variable |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgos y cobertura**: el modelo esta afinado exclusivamente para arabe egipcio y franco-arabe; otros dialectos arabes no estan probados y su rendimiento es desconocido.
- **Riesgo de alucinacion y falsos negativos**: la model card reconoce que falla en amenazas veladas e indirectas y subestima la urgencia en algunos casos de exposicion. Un resultado `not_abuse` no es evidencia de seguridad.
- **Datos de evaluacion**: las metricas principales provienen de un conjunto sintetico generado por los mismos modelos que los datos de entrenamiento; la precision en mensajes privados reales sera inferior y aun no se ha medido.
- **Uso previsto y fuera de alcance**: la model card prohibe explicitamente el bloqueo, denuncia, castigo o decision legal automatica sobre personas, la vigilancia sin consentimiento informado y el uso para declarar a alguien a salvo.
- **Decision final humana**: el veredicto del modelo debe ser revisado por una persona; no esta disenado para tomar decisiones autonomas.
- **Formato de entrada**: no se debe usar `tokenizer.apply_chat_template`; la plantilla del modelo base corresponde a moderacion general y produce resultados incorrectos con esta tarea. Es obligatorio usar el archivo `classify.py` incluido.
- **Estado del proyecto**: se publica como vista previa de investigacion, con version inicial (0 descargas y 0 likes en el momento de la consulta); no hay garantias de mantenimiento ni de soporte.
- **Contexto y recursos**: no se especifica la longitud de contexto soportada; el modelo requiere 12 GB o mas de memoria GPU idealmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Syntera-Research/Taweret-Guard-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Dataset utilizado: https://huggingface.co/datasets/thejosango/nuha-ajp-dataset
- Archivos del repositorio: `LABEL_GUIDE.md` (reglas de etiquetado), `classify.py` (plantilla de inferencia), `eval_report.json` (cifras exactas de evaluacion)
