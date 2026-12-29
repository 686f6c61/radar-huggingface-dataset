# OpenIntelligenceNet/Ling-3.3-flash-Uncensored-GGUF

## Resumen

Ling-3.3-flash-Uncensored-GGUF es una cuantización en formato GGUF del modelo Ling-3.3-flash-OBLITERATED, publicado por OpenIntelligenceNet y derivado a su vez de OBLITERATUS/Ling-3.3-flash-OBLITERATED. Se trata de una variante "abliterated" del modelo Ling-3.3-flash en la que, segun la model card, se ha eliminado el comportamiento de rechazo (refusal) mediante tecnicas de abliteration. El modelo base emplea la arquitectura BailingMoE3, un transformer de mezcla de expertos con aproximadamente 564 mil millones de parametros totales segun los metadatos del Hub.

El paquete ofrece cuantizaciones K-quant estandar (sin importance matrix) en dos niveles completos: Q2_K y Q3_K_M, pensadas para ejecucion con llama.cpp en entornos donde el modelo sin cuantizar resulta inabordable. El repositorio ocupa 663,8 GB y esta orientado a casos de chat, escritura creativa y roleplay en ingles. La licencia es MIT y los pesos son de solo texto, sin proyector de vision.

Su relevancia actual es limitada pero especifica: permite ejecutar localmente una variante sin rechazos de un MoE de gran tamano en hardware con VRAM contenida, aunque con requerimientos no triviales (rama especifica de llama.cpp, cuantizaciones agresivas de 2 y 3 bits, y muy pocas descargas registradas). No se declaran benchmarks ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE3 (transformer MoE, segun tags del repositorio) |
| Parametros totales | 564.013.730.368 (~564 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K y Q3_K_M (GGUF K-quant estandar, sin imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (multiparte, usar el archivo `-00001-of-`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Ling-3.3-flash y su arquitectura se etiqueta como BailingMoE3, lo que implica un diseno de mezcla de expertos (MoE) de gran escala: los metadatos del Hub registran 564.013.730.368 parametros totales. Al tratarse de un MoE, el coste de inferencia depende de los parametros activos por token, pero ese dato no esta disponible en la informacion proporcionada.

El paquete aqui descrito no es un entrenamiento nuevo, sino una cuantizacion del checkpoint OBLITERATUS/Ling-3.3-flash-OBLITERATED, que a su vez es una version con el comportamiento de rechazo eliminado (abliterated) del Ling-3.3-flash original. Las cuantizaciones siguen un esquema K-quant sin importance matrix: en Q3_K_M los expertos enrutados usan Q3_K (proyecciones down en Q4_K) y el resto de matrices grandes se mantienen en Q8_0; en Q2_K los expertos enrutados usan Q2_K (proyecciones down en Q3_K) y las demas matrices grandes en Q8_0. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, post-entrenamiento (RLHF/DPO) ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a chat y escritura creativa.
- Roleplay y narrativa, segun los tags del repositorio.
- Comportamiento de rechazo reducido o eliminado por abliteration (uncensored), lo que cambia la forma en que responde a peticiones sensibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`) en el Hub.
- Funcionamiento con llama.cpp (rama especifica del fork).
- Solo texto: no incluye proyector de vision, por lo que no hay capacidades multimodales.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso / agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta etiquetado explicitamente para roleplay y chat, y la abliteration reduce los rechazos ante temas de ficcion sensible, lo que lo hace adecuado para simulaciones de personaje con contexto conversacional.
- Escritura creativa sin filtros: util para generar ficcion, dialogos o narrativas que otros modelos censuran, con cuantizaciones Q2_K/Q3_K_M que permiten ejecucion local.
- Prototipado de investigacion sobre comportamiento de rechazo: permite comparar respuestas del modelo abliterated frente al modelo original no modificado en estudios de alineacion.
- Experimentacion local con MoE mediante llama.cpp: sirve para probar arquitecturas BailingMoE3 en el fork XylolabsInc/llama.cpp (rama `ling-3.3`) sin necesidad de GPUs de gran escala, gracias a las cuantizaciones de 2 y 3 bits.
- Evaluacion de calidad de cuantizacion: comparar Q2_K frente a Q3_K_M para medir el impacto de la precision en un MoE de 564 mil millones de parametros (las proyecciones down de los expertos suben a Q3_K/Q4_K).
- Generacion de texto en entornos con VRAM limitada donde el modelo en BF16 (mas de 1 TB) seria inejecutable; el repo ocupa 663,8 GB en total y permite seleccionar solo la cuantizacion necesaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclaman benchmarks ("No benchmarks are claimed").

## Requisitos de hardware

- Los pesos completos del checkpoint original (564.013.730.368 parametros) en BF16 implicarian mas de 1 TB de VRAM; el repositorio completo ocupa 663,8 GB.
- Con Q3_K_M (expertos enrutados en 3-4 bits, matrices grandes en Q8_0), la VRAM estimada esta en el rango de cientos de GB; el calculo exacto no esta disponible en la informacion proporcionada.
- Con Q2_K el requisito es menor que en Q3_K_M, pero el dato numerico exacto no esta publicado en la ficha.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) ni en configuraciones de una o dos GPU de gama alta en cuantizacion completa; seria necesario planificar un entorno de multiples GPUs o RAM/swap muy elevada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, no es un modelo de destinacion para A100/H100 individuales en estas cuantizaciones.
- Opciones de despliegue: llama.cpp con el fork XylolabsInc/llama.cpp (rama `ling-3.3`); la version principal de llama.cpp no pudo abrir el modelo cuando se generaron estos archivos. El modelo debe cargarse apuntando al archivo `-00001-of-` (partes multiparte). vLLM, Ollama y TGI no estan mencionados como soportados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Ling-3.3-flash-Uncensored-GGUF (este) | ~564 mil millones | no disponible | no disponible | MIT | GGUF (Q2_K, Q3_K_M) |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED (modelo base) | ~564 mil millones | no disponible | no disponible | no disponible | no disponible |
| Ling-3.3-flash original | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria y tamano (por ejemplo, otros MoE abliterated o MoE de escala similar) que permitan establecer una comparativa con cifras verificables. Los datos de rendimiento de todos los modelos de la tabla son no disponibles.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo, lo que implica un riesgo elevado de generar contenido sensible, danino o inapropiado; debe gestionarse con moderacion externa en produccion.
- La cuantizacion a 2 y 3 bits (Q2_K, Q3_K_M) degrada la calidad respecto al modelo original, especialmente en los expertos enrutados; los experos down se suben a Q3_K/Q4_K para mitigar esto, pero no se han publicado mediciones de perdida.
- La cuantizacion se ha hecho sin importance matrix (sin imatrix), lo que en general produce peores resultados que cuantizaciones guiadas.
- El modelo solo esta declarado para ingles; no hay datos ni soporte documentado para espanol u otros idiomas.
- Longitud de contexto desconocida: no hay informacion disponible para planificar tareas de contexto largo.
- No incluye proyector de vision: usarlo en tareas de imagenes no es posible con este paquete.
- Requiere un fork especifico de llama.cpp (XylolabsInc/llama.cpp, rama `ling-3.3`), lo que puede complicar mantenimiento, actualizaciones de seguridad y esterilidad del entorno de produccion.
- Licencia MIT: no restringe el uso comercial, pero conviene revisar las condiciones del modelo base OBLITERATUS/Ling-3.3-flash-OBLITERATED, cuyo termino de licencia no esta disponible en la informacion proporcionada.
- El repositorio tiene solo 3 descargas y 0 likes, y fue creado el 28 de diciembre de 2026: no hay evidencia de uso en produccion ni validacion independiente.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; por tratarse de un modelo sin datos de evaluacion publicados, se debe asumir un riesgo no cuantificado.
- El arranque con llama.cpp requiere apuntar al archivo `-00001-of-`; si se indica otro archivo multiparte la carga puede fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenIntelligenceNet/Ling-3.3-flash-Uncensored-GGUF
- Modelo base intermedio: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Fork de llama.cpp requerido (rama `ling-3.3`): https://github.com/XylolabsInc/llama.cpp
