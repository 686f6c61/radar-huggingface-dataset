# ToprakGundogdu/Kaynakli-Bilge-9B-GGUF

## Resumen
Kaynakli-Bilge-9B-GGUF es la exportacion comunitaria en formato GGUF de RAG-Bilge-9B, un modelo de 9.000 millones de parametros orientado a generacion aumentada por recuperacion (RAG) y en turco. Lo publica el usuario ToprakGundogdu en Hugging Face y deriva de RAG-Bilge-9B, construido con la herramienta Bilge segun la model card; no es una version oficial de TUBITAK ni de TUBITAK BILGEM.

El modelo esta disenado para un flujo RAG muy concreto: los pasajes recuperados se numeran como `[Belge 1]`, `[Belge 2]`, etc., y se instruye al modelo para citar `[Belge N]` o responder que la informacion no esta en los documentos. La model card reporta valores altos de citacion y de abstención, lo que apunta a un enfoque orientado a reducir alucinaciones en preguntas sobre corpus propios.

Su relevancia actual es practica: al estar en GGUF, puede ejecutarse con llama.cpp, Ollama o LM Studio, y la model card fornece cifras especificas para cuantizaciones Q4_K_M, Q5_K_M y Q8_0, ademas de variantes `compat` para apps que no reconocen el pre-tokenizador `bilge`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer derivado de RAG-Bilge-9B; la model card no detalla la arquitectura) |
| Parametros totales | 9.000 millones (segun el nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0; variantes con sufijo `compat` para apps sin pre-tokenizador `bilge` |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (licencia `other`; enlace: https://bilge.gov.tr/license) |
| Formato de pesos | GGUF |
| Pipeline | no disponible |
| Tamano del repo | 43,2 GB |
| Descargas / likes | 989 descargas / 0 likes |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo base declarado es ToprakGundogdu/RAG-Bilge-9B, del que esta ficha es una exportacion en GGUF, por lo que los detalles de arquitectura y entrenamiento corresponden a esa version base y no estan reflejados aqui.

El elemento tecnico diferencial que si aparece documentado es el pre-tokenizador `bilge` y el esquema RAG con citas numeradas (`[Belge N]`) y con una frase de abstención en turco (`Bu bilgi verilen belgelerde yer almıyor.`). La model card indica ademas mantener `repeat_penalty` en 1.0, una recomendacion de parametros de decodificacion relevante para reproducir los resultados publicados.

## Capacidades
- Generacion de texto conversacional en turco, orientada a tareas de pregunta-respuesta sobre documentos.
- Respuesta con citas de pasajes numerados (`[Belge 1]`, `[Belge 2]`, etc.) dentro de un flujo RAG.
- Mecanismo de abstención: el modelo puede responder que la informacion no esta en los documentos proporcionados, con una tasa reportada del 96,2 % en WikiRAG con Q4_K_M.
- Integracion con pipelines RAG que recuperan pasajes y los presentan numerados.
- Compatibilidad con ecosistemas de inferencia locales (llama.cpp, Ollama, LM Studio) mediante GGUF.
- Modo conversacional: la model card reporta 0 de 50 fugas de `[Belge` en pruebas de chat con Q4_K_M.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso
- Atencion al cliente sobre base documental propia: se numeran los articulos o fragmentos recuperados y el modelo cita `[Belge N]` en cada respuesta, lo que permite mostrar al usuario la fuente exacta y auditar la respuesta.
- Asistencia legal o normativa en turco: la capacidad de abstención reportada (96,2 % en WikiRAG con Q4_K_M) reduce el riesgo de que el sistema invente normativa cuando la consulta no esta cubierta por el corpus.
- Buscador interno de empresa con citas: la citacion reportada del 100 % en WikiRAG y del 98,3 % en turkish-rag-eval con Q4_K_M permite enlazar cada afirmacion a un documento recuperado en un portal interno.
- Despliegue local en puesto de trabajo: al existir GGUF Q4_K_M, Q5_K_M y Q8_0, se puede ejecutar con Ollama o LM Studio sin enviar documentos sensibles a servicios externos.
- Evaluacion de calidad de un pipeline RAG: las cifras de WikiRAG y turkish-rag-eval sirven como referencia para medir la precision de respuesta y de citacion de un sistema propio en turco.
- Prototipado rapido de asistentes documentales: la instruccion explicita de citar `[Belge N]` o abstenerse simplifica el prompt de sistema y la validacion automatica de las respuestas.
- Integracion en aplicaciones heredadas: las variantes con sufijo `compat` permiten usar el modelo en apps que rechazan el pre-tokenizador `bilge`.

## Benchmarks y rendimiento
Los unicos datos disponibles son los de la reevaluacion con Q4_K_M en una GPU T4 publicados en la model card:

| Benchmark | Metrica | Resultado |
|---|---|---|
| WikiRAG | Respuesta correcta | 87,2 % |
| WikiRAG | Citacion | 100 % |
| WikiRAG | Abstención | 96,2 % |
| turkish-rag-eval | Respuesta correcta | 65,5 % |
| turkish-rag-eval | Citacion | 98,3 % |
| Chat (prueba propia) | Fugas de `[Belge` | 0 de 50 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware
- No se dispone de cifras oficiales de VRAM; como orientacion basada en el tamano declarado de 9.000 millones de parametros y las cuantizaciones publicadas, Q4_K_M suele requerir del orden de 6-7 GB de VRAM, Q5_K_M unos 7-8 GB y Q8_0 alrededor de 10 GB. Estas estimaciones no estan verificadas en la model card.
- La unica GPU mencionada en la documentacion es una T4, empleada para la reevaluacion con Q4_K_M.
- Por tamano de archivo, Q4_K_M y Q5_K_M deberian caber en GPU de consumo con 8 GB o mas de VRAM; las variantes Q8_0 encajan en GPU de 12 GB o superiores. No hay confirmacion del autor.
- Opciones de despliegue documentadas: Ollama (comando de ejemplo para `RAG-Bilge-9B-compat-Q4_K_M.gguf`), llama.cpp y LM Studio; tambien `ollama create kaynakli-bilge -f Modelfile`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye comparaciones con modelos de la misma categoria, tamano o tarea.

## Limitaciones y advertencias
- Modelo monolingue: solo turco (tr) segun la model card; el comportamiento en castellano u otros idiomas no esta documentado.
- Recuento de parametros no verificado en la ficha de Hugging Face, por lo que el dato de 9.000 millones proviene del nombre y de la model card.
- Licencia `bilge-community-1.0` (etiquetada como `other`): es necesario revisar https://bilge.gov.tr/license antes de cualquier uso comercial; no se han detallado en la informacion disponible las condiciones concretas.
- No es una version oficial de TUBITAK ni de TUBITAK BILGEM: es una exportacion comunitaria independiente.
- Las cifras de benchmark son unicamente para Q4_K_M en una T4; no hay datos para Q5_K_M, Q8_0 ni variantes `compat`.
- La recomendacion de la model card de mantener `repeat_penalty` en 1.0 sugiere que otros valores pueden degradar la calidad de salida.
- Las apps sin soporte del pre-tokenizador `bilge` fallan explicitamente (`unknown pre-tokenizer type: 'bilge'`) y necesitan las variantes `compat`.
- Citas aparentemente altas (100 % en WikiRAG) no implican ausencia de alucinacion en corpus distintos; el rendimiento en turkish-rag-eval cae al 65,5 % en respuesta correcta.
- Sesgos conocidos: no disponible.
- Longitud de contexto: no disponible, factor critico para dimensionar los pipelines RAG.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ToprakGundogdu/Kaynakli-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/ToprakGundogdu/RAG-Bilge-9B
- Licencia bilge-community-1.0: https://bilge.gov.tr/license
