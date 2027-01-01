# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantizacion a 3 bits en formato MLX de una variante "uncensored" (abliterated) del modelo NemoChonk-Flash-422B-A24B-Preview de Mistral AI, publicada por el usuario Xylolabs en Hugging Face. El modelo base pertenece a la familia Mistral Large 5 y sigue una arquitectura de mezcla de expertos (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, orientada a tareas multimodales de imagen-texto a texto (pipeline `image-text-to-text`).

La relevancia de esta ficha reside en que combina tres elementos poco habituales: un modelo de escala frontera (>400B), una modificacion de tipo abliteration que elimina los mecanismos de rechazo del modelo base, y una cuantizacion agresiva a 3 bits pensada para ejecucion local en silicio Apple mediante MLX. El repositorio ocupa 198,5 GB y esta sujeto a acceso restringido (gated), por lo que el usuario debe aceptar las condiciones en Hugging Face antes de descargarlo.

El modelo esta distribuido bajo la licencia mistral-5-ecosystem-open-weight-license, que impone condiciones especificas de uso comercial, y soporta un conjunto amplio de idiomas europeos, asiaticos y de Oriente Medio segun las etiquetas del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral Large 5 |
| Parametros totales | 422B (segun nomenclatura del modelo; recuento no verificado) |
| Parametros activos | 24B (segun nomenclatura del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (formato MLX) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 198,5 GB |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo base, mistralai/NemoChonk-Flash-422B-A24B-Preview, emplea una arquitectura de mezcla de expertos con 422.000 millones de parametros totales y 24.000 millones activos por token, lo que permite un coste computacional de inferencia cercano al de un modelo denso de ~24B manteniendo la capacidad de un modelo de escala frontera. La etiqueta `mistral_large5` indica que pertenece a la generacion Mistral Large 5 de Mistral AI y el pipeline `image-text-to-text` confirma que es multimodal, capaz de procesar imagenes junto a texto.

Esta variante concreta ha sido modificada mediante tecnicas de abliteration y "uncensored" que eliminan direcciones de rechazo en el espacio de activaciones del modelo base, reduciendo la tendencia a negarse a responder. Sobre ese modelo modificado, Xylolabs aplica una cuantizacion a 3 bits en el formato MLX, que agrupa pesos y cuantiza por bloques para reducir el tamano del modelo hasta los 198,5 GB del repositorio, habilitando su ejecucion en memoria unificada de Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF/DPO) ni innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal: procesa entradas de imagen y texto para producir respuestas textuales (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: heredados del modelo base Mistral Large 5 de 422B con 24B activos.
- Capacidades multilingues: las etiquetas del repositorio listan mas de 40 idiomas, incluyendo espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi, tailandes, hebreo y varios idiomas indios.
- Comportamiento "uncensored": la modificacion de abliteration reduce los rechazos a peticiones que el modelo base declinaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito ("thinking"): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y abliteration: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a las capacidades generales y a la tasa de respuestas daninas, comparando directamente contra el modelo base original.
- Evaluacion de cuantizacion a 3 bits en MLX: sirve para medir la perdida de calidad de una cuantizacion extremadamente agresiva sobre un modelo MoE de 422B, comparando con versiones en mayor precision.
- Ejecucion local en Mac con Apple Silicon: al estar en formato MLX y con 198,5 GB, puede cargarse en equipos con memoria unificada alta (Mac Studio con 256 GB o superiores) para inferencia privada sin nube.
- Asistencia multimodal sobre imagenes en local: el pipeline image-text-to-text permite describir imagenes, extraer informacion de capturas o documentos escaneados en entornos sin conexion.
- Generacion de contenido multilingue en mas de 40 idiomas: util para traducir, redactar o resumir en idiomas minoritarios incluidos en las etiquetas (por ejemplo, nepali, maltes o irlandes).
- Prototipado de aplicaciones conversacionales sin censura: para casos legitimos como roleplay, escritura creativa o simulacion de debates donde los filtros estandar resultan excesivamente restrictivos.
- Banco de pruebas de despliegue: medir latencia, throughput y consumo de memoria de un MoE de 422B/A24B cuantizado a 3 bits en MLX frente a alternativas en llama.cpp o vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa 198,5 GB en 3 bits, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: no disponible en la informacion proporcionada; el formato MLX esta disenado para Apple Silicon (M-series), no para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: cabe en Mac con memoria unificada de 256 GB o superior (Mac Studio M2/M3 Ultra); no cabe en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: la libreria es MLX (Apple Silicon); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422B / 24B activos | no disponible | MLX 3-bit | mistral-5-ecosystem-open-weight-license | Hugging Face, restringido |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B activos | no disponible | safetensors original | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Modelos MoE similares de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible con la informacion disponible es frente a su propio modelo base, del que se diferencia por la cuantizacion a 3 bits, el formato MLX y la modificacion uncensored/abliterated.

## Limitaciones y advertencias

- Riesgo elevado de respuestas inapropiadas: la abliteration elimina los mecanismos de rechazo, lo que puede producir contenido ofensivo o peligroso si no se aplican filtros externos.
- Posible degradacion por cuantizacion a 3 bits: la precision reducida puede afectar al razonamiento, al codigo y a la fidelidad multilingue respecto al modelo base.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia con condiciones: mistral-5-ecosystem-open-weight-license impone restricciones para uso comercial que deben revisarse antes de produccion.
- Alucinaciones: no se dispone de datos de benchmarks para acotar la tasa de alucinacion.
- Exclusion de responsabilidad: el autor de la cuantizacion (Xylolabs) es un tercero, no Mistral AI, por lo que el soporte y las garantias de calidad no estan avalados por el desarrollador original.
- Ejecucion limitada al ecosistema Apple: el formato MLX no es portable a GPU NVIDIA/AMD sin reconversion.
- Longitud de contexto desconocida: no hay informacion sobre la ventana de contexto soportada, lo que dificulta planificar casos de uso con contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview (referenciado en las etiquetas del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
