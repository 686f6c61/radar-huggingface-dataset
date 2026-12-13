# siperal/Siperal-Bilge-gemma3-27b-translate-GGUF

## Resumen

Siperal-Bilge-gemma3-27b-translate-GGUF es una cuantizacion no oficial en formato GGUF del modelo BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM. El modelo original parte de la arquitectura Gemma 3 de Google (27.009.346.304 parametros) y esta especializado en traduccion entre turco e ingles. Esta version, publicada por el usuario siperal, convierte los pesos originales en safetensors a GGUF mediante llama.cpp para permitir su ejecucion en CPU y GPU de consumo con llama.cpp u Ollama.

El modelo resuelve un caso de uso acotado: la traduccion bidireccional turco-ingles con instrucciones en formato de prompt fijo. No incorpora proyector de vision (es solo texto) y no ha recibido entrenamiento adicional respecto al modelo base; los unicos cambios son la conversion de formato, la cuantizacion y la sustitucion de la plantilla de chat por una que acepta mensajes consecutivos del mismo rol y mensajes de asistente antes del primer mensaje de usuario.

Su relevancia es practica para quien necesite desplegar traduccion turco-ingles en hardware modesto sin depender de APIs externas, aprovechando el ecosistema llama.cpp. El repositorio ocupa 16,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 3), especializado en traduccion |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con llama.cpp (se menciona Q4_K_M en el ejemplo de uso) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | GGUF (origen en safetensors) |

## Arquitectura y entrenamiento

El modelo base es Bilge-gemma3-27b-translate, construido sobre la arquitectura Gemma 3 de Google con 27.009.346.304 parametros en un transformer decoder-only. Esta especializado en traduccion turco-ingles, segun la etiqueta de pipeline `translation` y los idiomas declarados. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

La version GGUF no anade entrenamiento: solo convierte los pesos de safetensors a GGUF y los cuantiza con llama.cpp. Se elimina el proyector de vision, por lo que el modelo es exclusivamente de texto. La plantilla de chat se reemplaza por una que mantiene el mismo formato de turnos pero admite mensajes consecutivos del mismo rol y mensajes de asistente antes del primer mensaje de usuario. El prompt de traduccion recomendado es una instruccion fija del tipo "Translate the following segment into Turkish, without additional explanation." seguida del texto, usando "English" para la direccion inversa.

## Capacidades

- Traduccion bidireccional turco-ingles mediante instruccion explicita en el prompt.
- Generacion de texto en turco e ingles a partir de la tarea de traduccion.
- Ejecucion local con llama.cpp y compatibilidad con endpoints (tag `endpoints_compatible`).
- Formato conversacional (tag `conversational`) con plantilla de chat adaptada.
- Sin soporte de vision: el proyector multimodal fue eliminado en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Traduccion de documentacion tecnica turco-ingles en local: el modelo acepta el prompt de traduccion fijo y devuelve el segmento traducido sin explicaciones adicionales, lo que encaja en pipelines de procesamiento por lotes con llama.cpp.
- Localizacion de interfaces y cadenas de texto: al ejecutarse sobre GGUF cuantizado Q4_K_M, permite traducir ficheros de recursos en maquinas sin GPU dedicada, manteniendo los datos en la infraestructura propia.
- Traduccion de correspondencia y correos: el formato conversacional y la instruccion directa facilitan integrar el modelo en herramientas internas de traduccion de mensajes turco-ingles.
- Procesamiento de contenido editorial: articulos o notas en turco pueden traducirse al ingles con temperatura 0 para obtener salidas deterministas y reproducibles, como sugiere el ejemplo `--temp 0`.
- Traduccion en entornos con requisitos de soberania de datos: al ser un modelo derivado de un desarrollo de TÜBİTAK BİLGEM y ejecutable en local, resulta adecuado para organizaciones que no pueden enviar texto a servicios en la nube.
- Prototipado de sistemas de traduccion asistida: la disponibilidad en GGUF permite probar rapidamente la calidad turco-ingles antes de invertir en infraestructura mayor, usando llama.cpp u Ollama.
- Traduccion de subtitulos y transcripciones: el modelo de texto puede procesar segmentos cortos de forma secuencial, aunque la longitud de contexto no esta documentada y conviene validar el rendimiento en fragmentos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 16,6 GB; una cuantizacion Q4_K_M de un modelo de 27.000 millones de parametros suele requerir del orden de 16-18 GB de memoria, aunque el dato exacto no esta documentado.
- GPU recomendadas: no disponible. Por tamano, cabria esperar ejecucion comoda en A100, H100 o RTX 4090 (24 GB), y posible en GPUs de 16 GB con cuantizaciones mas agresivas, pero el autor no lo especifica.
- GPU de consumo: no confirmado. El tag `llama.cpp` y el ejemplo `llama serve` sugieren que puede ejecutarse en CPU o en GPU de consumo, pero no se detallan modelos concretos ni requisitos minimos.
- Opciones de despliegue: llama.cpp (comando `llama serve -hf ...:Q4_K_M`) y, por compatibilidad GGUF, potencialmente Ollama; el tag `endpoints_compatible` sugiere integracion con endpoints compatibles. vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Siperal-Bilge-gemma3-27b-translate-GGUF | 27.009.346.304 | no disponible | tr, en | Gemma Terms of Use | GGUF |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | 27.009.346.304 | no disponible | tr, en | Gemma Terms of Use | safetensors |
| Gemma 3 27B (original de Google) | ~27.000 millones | no disponible en esta ficha | multilingue | Gemma Terms of Use | safetensors, GGUF (comunidad) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La diferencia principal frente al modelo base es el formato GGUF y la plantilla de chat modificada; frente a Gemma 3 original, la especializacion en traduccion turco-ingles y la ausencia de vision.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traduccion turco-ingles; su uso fuera de esa tarea no esta validado.
- Sin proyector de vision: no procesa imagenes.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos de lenguaje; no se han publicado evaluaciones de calidad de traduccion.
- Sesgos conocidos: no documentados en la model card, pero heredados del modelo base y de sus datos de entrenamiento.
- Licencia Gemma Terms of Use: el uso y la redistribucion estan sujetos a las restricciones de la seccion 3.2, a la Gemma Prohibited Use Policy y a los Bilge Additional Terms; es necesario revisarlos antes de un uso comercial.
- Cuantizacion no oficial: no esta afiliada ni respaldada por TÜBİTAK BİLGEM ni por Google, por lo que la calidad puede diferir del modelo original en safetensors.
- Plantilla de chat modificada por el cuantizador: conviene verificar el comportamiento con mensajes consecutivos del mismo rol antes de usarla en produccion.
- El repositorio no registra descargas ni likes, lo que reduce la evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/siperal/Siperal-Bilge-gemma3-27b-translate-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: prohibited_use_policy.md (referenciada en la model card)
- Terminos adicionales de Bilge: BILGE_ADDITIONAL_TERMS.txt (referenciado en la model card)
