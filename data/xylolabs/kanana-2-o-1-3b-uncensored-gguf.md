# Xylolabs/kanana-2-o-1.3b-Uncensored-GGUF

## Resumen

Kanana-2-O-1.3B Uncensored GGUF es una version cuantizada en formato GGUF del modelo base kakaocorp/kanana-2-o-1.3b, publicado por Xylolabs. El modelo original lo desarrolla Kakao Corp y esta orientado a generacion de texto conversacional en coreano e ingles, con aproximadamente 1.455 millones de parametros. Esta variante "uncensored" elimina o relaja los filtros de contenido del modelo original y se distribuye lista para su uso con llama.cpp y otros motores compatibles con GGUF.

La relevancia practica de esta ficha radica en que ofrece una alternativa de bajo coste computacional para despliegue local en CPU y GPU de consumo, con cuantizaciones que permiten ejecutar el modelo en equipos modestos. Al estar basado en el modelo oficial de Kakao, hereda su arquitectura y sus capacidades linguisticas, pero el proceso de "uncensoring" y la cuantizacion introducen cambios en el comportamiento y en la calidad respecto al original.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia declarada es la kanana-open-license, que impone condiciones especificas de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base kanana-2-o-1.3b; detalles especificos no disponibles) |
| Parametros totales | 1.455.663.936 (~1.46B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; se menciona el uso de imatrix en los tags (niveles concretos no disponibles) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base kakaocorp/kanana-2-o-1.3b es un transformer de aproximadamente 1.46 mil millones de parametros desarrollado por Kakao Corp. La informacion disponible no detalla el numero de capas, dimensiones de atencion, composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. La variante aqui descrita es una conversion a GGUF realizada por Xylolabs, con cuantizacion asistida por imatrix (importancia por matriz), una tecnica que calibra la cuantizacion con datos representativos para reducir la perdida de calidad en pesos sensibles.

El proceso de "uncensoring" aplicado a la variante hace referencia a una modificacion del comportamiento del modelo base, tipicamente mediante ajuste fino o ablacion de direcciones de rechazo, aunque no se especifican los metodos concretos empleados ni el volumen de datos usado. No hay informacion disponible sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en esta variante.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Pipeline declarada de text-generation con orientacion conversacional (tag "conversational").
- Ejecucion en llama.cpp y motores compatibles con GGUF (endpoints_compatible).
- Cuantizacion optimizada con imatrix para preservar calidad en modelos pequenos.
- Comportamiento "uncensored": respuestas sin los filtros de contenido del modelo original (con las advertencias legales y eticas correspondientes).
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en CPU o GPU de consumo: al ser un modelo de 1.46B en GGUF, puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp, con cuantizaciones de 4 a 8 bits segun los archivos incluidos en el repositorio.
- Prototipado de aplicaciones conversacionales en coreano: el soporte nativo de coreano lo hace adecuado para chatbots y asistentes dirigidos al mercado coreano, con coste de inferencia bajo.
- Generacion de texto offline: integrable en aplicaciones de escritorio o moviles que requieran inferencia sin conexion a servicios en la nube.
- Experimentacion con alineacion y seguridad: la variante "uncensored" sirve como objeto de estudio para comparar el comportamiento del modelo base frente al modificado, siempre en un marco etico y legal.
- Generacion de contenido creativo sin restricciones tematicas estrictas: util en entornos de investigacion donde se necesita explorar la distribucion completa del modelo base.
- Evaluacion de tecnicas de cuantizacion: el uso de imatrix y los distintos niveles GGUF permiten comparar el impacto de la cuantizacion en un modelo pequeno, como referencia para pipelines de compresion.
- Servidores compatibles con endpoints OpenAI: el tag endpoints_compatible indica que puede exponerse mediante APIs compatibles en infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones comparativas en los metadatos proporcionados; cualquier cifra de rendimiento debe obtenerse directamente del modelo base kakaocorp/kanana-2-o-1.3b o mediante evaluacion propia.

## Requisitos de hardware

- VRAM estimada: para 1.46B parametros, aproximadamente 1 GB en cuantizacion 4 bits, 1.5 GB en 8 bits y 3 GB en FP16, mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); para maxima velocidad, RTX 4090 o A100/H100 si se busca throughput alto en lotes grandes, aunque el modelo es pequeno para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna y tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (mediante importacion del GGUF), servidores locales compatibles con la API de OpenAI, y cualquier runtime que soporte GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b (base) | ~1.46B | no disponible | kanana-open-license | safetensors (original) | Modelo oficial de Kakao; filtros de contenido activos |
| kanana-2-o-1.3b-Uncensored-GGUF | ~1.46B | no disponible | kanana-open-license | GGUF | Variante cuantizada y "uncensored" de Xylolabs |
| Qwen2.5-1.5B-Instruct | ~1.5B | 32k (segun documentacion oficial) | Apache 2.0 | safetensors, GGUF | Alternativa multilingue con licencia permisiva |
| Llama 3.2 1B Instruct | ~1.2B | 128k (segun documentacion oficial) | Llama 3.2 Community License | safetensors, GGUF | Alternativa con contexto muy largo y licencia con restricciones |

Los datos de contexto y rendimiento de las alternativas provienen de la documentacion publica de sus respectivos modelos; para una comparacion rigurosa conviene evaluar los cuatro modelos con el mismo harness en las tareas objetivo.

## Limitaciones y advertencias

- El repositorio es de acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- La licencia kanana-open-license impone condiciones especificas de uso; revisar el texto completo antes de cualquier despliegue comercial o redistribucion.
- La variante "uncensored" elimina los filtros de seguridad del modelo base: puede generar contenido inapropiado, ofensivo o ilegal, y el responsable del despliegue asume los riesgos legales y eticos.
- Riesgo de alucinacion: como cualquier modelo de ~1.5B con entrenamiento conversacional, puede inventar hechos; no es fiable para tareas de precision sin verificacion.
- Limitaciones de idioma: el soporte oficial se limita a coreano e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion introduce perdida de calidad respecto al modelo base en punto flotante; el efecto concreto depende del nivel GGUF utilizado.
- No hay informacion sobre longitud de contexto soportada ni sobre el impacto del proceso de uncensoring en capacidades como tool calling o razonamiento.
- El modelo base y la variante comparten arquitectura; cualquier limitacion del original (sesgos en datos de entrenamiento, conocimiento desactualizado) persiste en la variante cuantizada.

## Enlaces

- Hugging Face (variante GGUF): https://huggingface.co/Xylolabs/kanana-2-o-1.3b-Uncensored-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
