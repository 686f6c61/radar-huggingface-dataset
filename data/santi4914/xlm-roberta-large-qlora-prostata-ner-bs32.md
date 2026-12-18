# Santi4914/xlm-roberta-large-qlora-prostata-ner-bs32

## Resumen

`xlm-roberta-large-qlora-prostata-ner-bs32` es un checkpoint de reconocimiento de entidades nombradas (NER) obtenido mediante ajuste fino con QLoRA del modelo base `FacebookAI/xlm-roberta-large`. Lo publica el usuario Santi4914 en Hugging Face como resultado de un taller academico de procesamiento de lenguaje natural de la Universidad del Valle, orientado a la extraccion de entidades sobre un corpus denominado "prostata".

El modelo resuelve la tarea de etiquetado de tokens (token classification) sobre texto en espanol del dominio biomedico o clinico relacionado con prostata, y se distribuye como adaptador LoRA (no como pesos completos del modelo base), por lo que requiere cargar `xlm-roberta-large` en cuantizacion de 4 bits (NF4) y aplicar el adaptador con `PeftModel.from_pretrained`. El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el backbone completo.

Su relevancia es limitada fuera del contexto academico: se trata de un experimento reproducible con metricas publicadas en la model card (F1 de 0,9557 en el conjunto de prueba) pero sin documentacion sobre el esquema de etiquetas, la composicion del dataset, la licencia ni los idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) con adaptador LoRA / QLoRA |
| Parametros totales | No disponible (el backbone XLM-RoBERTa large tiene ~560 M; el repositorio solo contiene el adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (XLM-RoBERTa large soporta hasta 512 tokens) |
| Tipos de cuantizacion | 4 bits NF4 para el modelo base (segun la model card) |
| Idiomas soportados | No disponible (el modelo base XLM-RoBERTa es multilingue; el ajuste se realizo presumiblemente en espanol) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-large`, un encoder transformer de tipo RoBERTa multilingue entrenado con enmascarado de tokens sobre 100 idiomas. Sobre ese backbone se aplica un ajuste fino con QLoRA: el backbone se congela y se cuantiza a 4 bits en formato NF4, y se entrenan adaptadores de bajo rango (LoRA) para la tarea de token classification. La carga se realiza con `AutoModelForTokenClassification.from_pretrained('FacebookAI/xlm-roberta-large', ...)` en 4 bits y `PeftModel.from_pretrained(base, repo)`.

El entrenamiento se realizo durante 6 epocas con batch size 32, segun indica la model card, y la mejor epoca reportada es la 6. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el esquema de etiquetas BIO/BIOES, la tasa de aprendizaje ni si se aplico algun tipo de regularizacion o decodificacion especifica. Tampoco se detalla el proceso de evaluacion ni el split utilizado para obtener las metricas.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto del dominio "prostata" (presumiblemente biomedico o clinico en espanol).
- Etiquetado a nivel de token mediante la cabeza de token classification de XLM-RoBERTa.
- Capacidad multilingue potencial heredada del backbone XLM-RoBERTa, aunque no hay evidencia de evaluacion en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documenta generacion de texto libre; el modelo esta especializado en clasificacion de tokens.

## Casos de uso

- Extraccion de entidades clinicas en informes de prostata: el modelo puede etiquetar tokens correspondientes a entidades del dominio (por ejemplo, hallazgos, medidas o terminos anatomicos) en texto biomedico en espanol, aprovechando el ajuste especifico sobre el corpus del taller.
- Anonimizacion o pseudonimizacion de datos clinicos: si el esquema de etiquetas incluye entidades sensibles, el modelo puede integrarse en un pipeline previo al almacenamiento para localizar y enmascarar dichas entidades.
- Estructuracion de historiales medicos: uso del NER como paso previo a la extraccion de relaciones o a la poblacion de bases de datos clinicas estructuradas a partir de notas en texto libre.
- Investigacion academica y reproduccion de experimentos: el checkpoint sirve como referencia reproducible para comparar configuraciones de QLoRA (batch 32, 6 epocas) en tareas de NER biomedico en espanol.
- Prototipado de buscadores semanticos sobre corpus clinicos: las entidades extraidas pueden indexarse para mejorar la recuperacion de documentos relacionados con prostata.
- Evaluacion de tecnicas de cuantizacion: al cargarse en 4 bits NF4, el modelo es util para medir el impacto de QLoRA en la calidad de NER frente a un ajuste completo, con un coste de memoria reducido.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas en el conjunto de prueba:

| Metrica | Valor |
|---|---|
| Precision | 0,9495 |
| Recall | 0,9620 |
| F1 | 0,9557 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con otros modelos en la informacion disponible. Tampoco se detalla el esquema de etiquetas ni el tamano del conjunto de prueba, por lo que las metricas no son directamente comparables con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone XLM-RoBERTa large en 4 bits NF4 ocupa aproximadamente 0,3-0,5 GB, mas el adaptador LoRA (unos pocos MB) y el overhead de activaciones; en la practica, menos de 2 GB de VRAM para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060) es suficiente; tambien funciona en CPU, aunque con mayor latencia.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: carga mediante `transformers` + `peft` + `bitsandbytes` (4 bits NF4). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que es un adaptador LoRA sobre un encoder y no un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa, ya que la model card no documenta el esquema de etiquetas, el dataset ni el split de evaluacion. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlm-roberta-large-qlora-prostata-ner-bs32 | ~560 M (backbone) + adaptador LoRA | No disponible (hasta 512 en el backbone) | NER dominio prostata | No disponible | Hugging Face (adaptador) |
| FacebookAI/xlm-roberta-large | ~560 M | 512 | Modelo base multilingue | MIT (segun el modelo original) | Hugging Face |
| Modelos NER biomedicos en espanol (p. ej. variantes de RoBERTa-BNE o BETO) | ~110-125 M | 512 | NER general o clinico | Variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se documenta el esquema de etiquetas ni el dataset de entrenamiento, lo que impide saber exactamente que entidades reconoce el modelo.
- Las metricas (F1 0,9557) provienen de un unico conjunto de prueba no descrito; no hay validacion cruzada ni evaluacion en dominios externos.
- Riesgo de sobreajuste al corpus del taller (6 epocas con batch 32 sobre un dataset presumiblemente pequeno).
- El modelo esta especializado en el dominio "prostata" y probablemente degrade su rendimiento fuera de ese dominio o en otros idiomas.
- Al ser un adaptador LoRA sobre un backbone cuantizado en 4 bits, la inferencia requiere `peft` y `bitsandbytes`, lo que anade dependencias y puede introducir diferencias numericas respecto a un ajuste completo.
- No se documenta el riesgo de alucinacion, pero en tareas de NER el modelo puede asignar etiquetas incorrectas a tokens ambiguos o fuera de dominio.
- No hay informacion sobre sesgos; al tratarse de un modelo entrenado sobre datos clinicos, podria heredar sesgos del corpus original.

## Enlaces

- Hugging Face: https://huggingface.co/Santi4914/xlm-roberta-large-qlora-prostata-ner-bs32
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
