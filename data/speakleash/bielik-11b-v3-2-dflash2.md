# speakleash/Bielik-11B-v3.2-DFlash2

## Resumen

Bielik-11B-v3.2-DFlash2 es un modelo borrador (draft model) de 1.234 millones de parametros desarrollado por SpeakLeash en colaboracion con ACK Cyfronet AGH. No es un modelo de lenguaje autonomo, sino un componente disenado especificamente para acelerar la inferencia de Bielik-11B-v3.2-Instruct mediante decodificacion especulativa con el algoritmo DFlash2, una variante de decodificacion por difusion de bloques (block diffusion).

El modelo resuelve el problema del coste computacional en la generacion autoregresiva: en lugar de que el modelo objetivo de 11B genere cada token secuencialmente, este borrador propone bloques de tokens candidatos que el modelo grande verifica en paralelo, aceptando los que coinciden. Esto reduce el numero de pasos de decodificacion necesarios y, por tanto, la latencia, manteniendo la distribucion de salida del modelo objetivo.

Es relevante para equipos que ya despliegan Bielik-11B-v3.2-Instruct en produccion y necesitan reducir latencia sin cambiar la calidad del modelo. Su licencia Apache 2.0 y su integracion con SGLang y vLLM lo hacen directamente desplegable. El entrenamiento se realizo en el superordenador Helios con una implementacion propia sobre el framework ALLaMo, y el modelo se distribuye con un embedding de token de mascara entrenado por separado que es critico para el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 con capa de difusion de bloques (DFlash2); modelo borrador para decodificacion especulativa |
| Parametros totales | 1.234.060.544 (1,23B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo en el servidor de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingue (57 idiomas, incluidos los oficiales de la UE), optimizado para polaco (pl) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, mas `mask_embedding.pt` (embedding de token de mascara entrenado) |

## Arquitectura y entrenamiento

El modelo es un transformer de 1,23B parametros etiquetado como `qwen3` en sus tags, adaptado como borrador para DFlash2, una tecnica de decodificacion especulativa basada en difusion de bloques. En este esquema, el borrador genera propuestas de bloques de tokens que el modelo objetivo Bielik-11B-v3.2-Instruct verifica en una sola pasada, aceptando la secuencia valida mas larga. La innovacion clave es que el borrador no predice token a token de forma autoregresiva, sino que rellena bloques mediante un proceso de difusion, lo que permite proponer varios tokens por paso.

El entrenamiento se realizo sobre el mismo dataset que el modelo objetivo Bielik-11B-v3.2-Instruct, lo que maximiza la tasa de aceptacion al alinear la distribucion del borrador con la del modelo grande. Se utilizo una implementacion propia construida sobre el framework ALLaMo, desarrollada por Krzysztof Ociepa, y los calculos se ejecutaron en el superordenador Helios con una subvencion computacional (PLG/2026/019559). El modelo incluye un token de mascara con ID 32127 cuyo embedding fue entrenado por separado y se distribuye en `mask_embedding.pt`; el servidor de inferencia debe cargarlo explicitamente, ya que de lo contrario se usa el embedding no entrenado del modelo objetivo y la tasa de aceptacion cae significativamente.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: no genera texto de forma autonoma, sino propuestas de bloques que el modelo objetivo verifica.
- Aceleracion de inferencia: reduce el numero de pasos de decodificacion del modelo objetivo de 11B manteniendo la distribucion de salida.
- Soporte multilingue alineado con el modelo objetivo: 57 idiomas, con optimizacion para polaco e ingles.
- Integracion con SGLang mediante `--speculative-algorithm DFLASH` y con vLLM mediante `--speculative-config` con metodo `dflash`.
- Compatibilidad con endpoints de text-generation-inference (tag `endpoints_compatible`).
- No soporta tool calling, agentes ni vision por si mismo; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Reduccion de latencia en atencion al cliente: desplegado junto a Bielik-11B-v3.2-Instruct en SGLang o vLLM, permite servir conversaciones multi-turno con menor tiempo por token, lo que se traduce en respuestas mas rapidas en chat en produccion.
- Generacion de codigo en pipelines de CI/CD: al acelerar la decodificacion del modelo objetivo, reduce el tiempo de generacion de parches o documentacion en herramientas internas de desarrollo que usan Bielik-11B-v3.2-Instruct.
- Servicio de traduccion automatica polaco-ingles: el borrador acelera la generacion de traducciones largas manteniendo la calidad del modelo objetivo, adecuado para volumenes altos de texto.
- Procesamiento de documentos en lote: en tareas de resumen o extraccion sobre corpus extensos, la decodificacion especulativa disminuye el coste por token generado en despliegues con GPU limitadas.
- Asistentes conversacionales en polaco: para productos dirigidos al mercado polaco, permite mantener la calidad linguistica del modelo objetivo con menor latencia percibida.
- Investigacion en tecnicas de aceleracion: sirve como referencia reproducible para estudiar decodificacion especulativa con difusion de bloques sobre un modelo abierto de 11B con licencia permisiva.
- Despliegue en infraestructura con presupuesto de GPU ajustado: al reducir pasos de decodificacion, permite alcanzar throughput objetivo con menos GPU o con GPU de gama menor que las necesarias para el modelo objetivo sin aceleracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, speedup medido ni comparaciones numericas con otras tecnicas de decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,5 GB en precision original (tamano del repo), sumados a la VRAM del modelo objetivo Bielik-11B-v3.2-Instruct.
- El modelo objetivo de 11B requiere del orden de 22 GB en FP16, por lo que el conjunto borrador mas objetivo necesita una GPU con al menos 24-32 GB de VRAM en funcion de la longitud de contexto y el tamano de lote.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para produccion; RTX 4090 (24 GB) puede alojar el conjunto en FP16 con contexto moderado, aunque con margen ajustado.
- El borrador por si solo cabe en cualquier GPU consumer con mas de 4 GB de VRAM, pero no es util sin el modelo objetivo.
- Opciones de despliegue: SGLang (`--speculative-algorithm DFLASH`, `--speculative-num-draft-tokens 16`) y vLLM (`--speculative-config` con metodo `dflash`, `num_speculative_tokens` 15, backend `flash_attn`). No se documenta soporte en llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptacion, que a su vez depende de que se cargue correctamente `mask_embedding.pt`.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Integracion |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash2 | 1,23B | Borrador DFlash2 (block diffusion) | no disponible | Apache 2.0 | SGLang, vLLM |
| Bielik-11B-v3.2-Instruct | 11B | Modelo objetivo | no disponible | Apache 2.0 | transformers, SGLang, vLLM |
| Borradores EAGLE-3 para modelos abiertos | no disponible | Borrador autoregresivo | no disponible | variable | vLLM, SGLang |
| Borradores Medusa | no disponible | Cabezas de decodificacion especulativa | no disponible | variable | vLLM |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparacion se limita a tipo de tecnica, licencia e integracion.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo sin el modelo objetivo Bielik-11B-v3.2-Instruct no produce resultados utiles.
- Dependencia critica de `mask_embedding.pt`: si el servidor no carga el archivo, la tasa de aceptacion cae significativamente y la aceleracion se pierde; hay que verificar la linea de log de confirmacion.
- La aceleracion depende de la tasa de aceptacion, que varia segun la tarea y el dominio; no se han publicado mediciones.
- Sesgos: hereda los sesgos del dataset de entrenamiento del modelo objetivo, no documentados en la model card.
- Riesgo de alucinacion: el borrador no genera salida final, pero una verificacion defectuosa en el servidor podria introducir tokens no validados por el modelo objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo objetivo debe verificarse por separado.
- El numero de descargas y likes es muy bajo (2 y 0), lo que sugiere poca validacion externa en produccion.
- No se documentan requisitos de version minima de SGLang o vLLM, lo que puede causar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2
- Modelo objetivo: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Blog de DFlash2: https://inco.ai/blog/dflash2/
- Framework ALLaMo: https://github.com/chrisociepa/allamo
- SpeakLeash: https://speakleash.org/
- ACK Cyfronet AGH: https://www.cyfronet.pl/
- Paper referenciado (arxiv:2612.10041): https://arxiv.org/abs/2612.10041
