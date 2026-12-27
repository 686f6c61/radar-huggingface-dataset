# ToprakGundogdu/RAG-Bilge-9B-GGUF

## Resumen
RAG-Bilge-9B-GGUF es una exportacion comunitaria en formato GGUF del modelo RAG-Bilge-9B, orientada a generacion aumentada por recuperacion (RAG) en turco. Lo publica el usuario ToprakGundogdu en Hugging Face y deriva del modelo base ToprakGundogdu/RAG-Bilge-9B; no se trata de una publicacion oficial de TUBITAK ni de TUBITAK BILGEM, segun indica la propia model card.

El modelo esta disenado para responder preguntas citando pasajes numerados como `[Belge 1]`, `[Belge 2]`, etc., y para abstenerse explicitamente con la frase `Bu bilgi verilen belgelerde yer almıyor.` cuando la respuesta no figura en los documentos aportados. Su interes practico reside en que combina un formato de citacion controlado con una tasa declarada de cero fugas del token de marcado `[Belge` en 50 pruebas de chat, lo que lo hace adecuado para pipelines RAG que necesitan trazabilidad de fuentes.

La ficha cubre la variante cuantizada en GGUF, que ocupa 43,2 GB en el repositorio y ofrece varios niveles de cuantizacion (Q4_K_M, Q5_K_M, Q8_0 y variantes `compat`). El modelo esta restringido al idioma turco (`tr`) y se distribuye bajo la licencia comunitaria `bilge-community-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre indica 9B, sin detalle de arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible (la model card no declara el dato; el nombre comercial es 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q8_0 y variantes `compat` |
| Idiomas soportados | turco (`tr`) |
| Licencia | bilge-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (safetensors no disponible en esta variante) |

## Arquitectura y entrenamiento
No se dispone de informacion sobre la arquitectura interna (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) en la informacion proporcionada. El modelo base es ToprakGundogdu/RAG-Bilge-9B y esta variante es una exportacion a GGUF realizada por la comunidad.

La innovacion tecnica destacable de esta exportacion es el uso de un pre-tokenizador `bilge` especifico para llama.cpp/Ollama/LM Studio. Las aplicaciones antiguas que rechazan este pre-tokenizador (`unknown pre-tokenizer type: 'bilge'`) deben usar los ficheros con `compat` en el nombre. La model card recomienda mantener `repeat_penalty 1.0`.

## Capacidades
- Generacion de texto conversacional en turco.
- RAG con citacion de fuentes: los pasajes se numeran como `[Belge 1]`, `[Belge 2]`, etc., y el modelo puede citar `[Belge N]` en la respuesta.
- Abstenacion explicita: puede responder `Bu bilgi verilen belgelerde yer almıyor.` cuando la informacion no esta en los documentos.
- Control de fugas de marcado: 0/50 fugas de `[Belge` en pruebas de chat, segun la model card.
- Compatibilidad con endpoints (`endpoints_compatible`) y pipeline conversacional.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco (`tr`); no se declaran otros idiomas.
- Vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Sistemas RAG corporativos en turco: el modelo responde citando `[Belge N]`, lo que permite mostrar al usuario la fuente exacta de cada afirmacion y auditar respuestas en entornos regulatorios o internos.
- Atencion al cliente con base documental: integrado en un pipeline que recupera articulos de ayuda y los numera como `[Belge 1]`, `[Belge 2]`, el modelo responde con citas y se abstiene cuando la consulta queda fuera de la documentacion, reduciendo respuestas inventadas.
- Busqueda documental en administracion publica turca: el formato de abstenacion `Bu bilgi verilen belgelerde yer almıyor.` es util para asistentes de consulta normativa donde una respuesta sin respaldo es preferible a una incorrecta.
- Asistentes de soporte tecnico con manuales: se numeran secciones del manual como pasajes y el modelo cita la seccion concreta, facilitando el escalado del operador a la pagina exacta.
- Integracion en Ollama y LM Studio para prototipado: la model card ofrece un comando `ollama run hf.co/ToprakGundogdu/RAG-Bilge-9B-GGUF:RAG-Bilge-9B-compat-Q4_K_M.gguf` y la opcion `ollama create kaynakli-bilge -f Modelfile`, lo que permite desplegar el modelo en local sin infraestructura GPU dedicada.
- Evaluacion de calidad de pipelines RAG: las metricas declaradas (WikiRAG answer 87,2 %, citation 100 %, abstention 96,2 %; turkish-rag-eval answer 65,5 % / citation 98,3 %) permiten usar el modelo como referencia para comparar sistemas de recuperacion y ranking.
- Generacion de respuestas trazables en entornos de compliance: la combinacion de citacion obligatoria y baja tasa de fugas de marcado (0/50) reduce el riesgo de que el modelo emita referencias mal formadas en produccion.

## Benchmarks y rendimiento

Resultados declarados en la model card para la cuantizacion Q4_K_M evaluada en T4:

| Benchmark | Metrica | Resultado |
|---|---|---|
| WikiRAG | answer | 87,2 % |
| WikiRAG | citation | 100 % |
| WikiRAG | abstention | 96,2 % |
| turkish-rag-eval | answer | 65,5 % |
| turkish-rag-eval | citation | 98,3 % |
| Chat | fugas de `[Belge` | 0/50 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. El repositorio GGUF ocupa 43,2 GB, lo que sugiere que el conjunto de cuantizaciones cubre desde niveles de 4 bits hasta 8 bits; el modelo se denomina comercialmente 9B, pero la model card no verifica el recuento de parametros, por lo que no se debe inferir el tamano de pesos ni la VRAM a partir del nombre.
- GPU recomendadas: no disponibles en la informacion proporcionada. La unica referencia hardware es la evaluacion Q4_K_M realizada en una T4, lo que indica que esa cuantizacion es ejecutable en GPU de clase T4.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos minimos.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (con pre-tokenizador `bilge` en versiones recientes; variantes `compat` para aplicaciones antiguas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, esta variante GGUF deriva de ToprakGundogdu/RAG-Bilge-9B, pero no se han facilitado metricas de ese modelo base ni de alternativas RAG en turco que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RAG-Bilge-9B-GGUF | no disponible (nombre comercial 9B) | no disponible | bilge-community-1.0 | Hugging Face (GGUF) |
| RAG-Bilge-9B (base) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas RAG en turco | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Idioma restringido al turco (`tr`); no se declaran capacidades en castellano ni en otros idiomas.
- Es una exportacion comunitaria, no oficial de TUBITAK ni de TUBITAK BILGEM; la model card lo advierte explicitamente.
- La licencia `bilge-community-1.0` es de tipo `other` y remite a https://bilge.gov.tr/license; deben revisarse los terminos antes de cualquier uso comercial.
- El recuento de parametros no esta verificado: no se debe inferir el tamano de pesos ni la VRAM a partir del nombre "9B".
- La compatibilidad con aplicaciones antiguas depende de usar los ficheros con `compat` en el nombre; en caso contrario, pueden fallar con `unknown pre-tokenizer type: 'bilge'`.
- La model card recomienda mantener `repeat_penalty 1.0`; otros valores pueden degradar la calidad de las respuestas.
- Riesgo de alucinacion: aunque el modelo declara altas tasas de citacion y abstenacion, en `turkish-rag-eval` la metrica de answer baja al 65,5 %, lo que indica margen de mejora en respuestas correctas.
- No se dispone de informacion sobre sesgos, contexto maximo ni comportamiento fuera del dominio RAG.

## Enlaces
- Hugging Face: https://huggingface.co/ToprakGundogdu/RAG-Bilge-9B-GGUF
- Modelo base: https://huggingface.co/ToprakGundogdu/RAG-Bilge-9B
- Licencia: https://bilge.gov.tr/license
- Web del proyecto Bilge: https://bilge.gov.tr/
