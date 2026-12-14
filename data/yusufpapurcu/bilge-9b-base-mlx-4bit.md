# yusufpapurcu/Bilge-9B-base-mlx-4bit

## Resumen

Bilge-9B-base-mlx-4bit es una cuantización de 4 bits en formato MLX del modelo base BILGEM-AI/Bilge-9B-base, publicada por el usuario yusufpapurcu. El modelo original lo desarrolla BILGEM-AI (vinculado al instituto turco BİLGEM, dependiente de TÜBİTAK), y está orientado a generación de texto en turco e inglés. Esta versión concreta emplea una técnica de cuantización de precisión mixta identificada en las etiquetas como DWQ (dynamic weight quantization), pensada para ejecutarse de forma nativa en el framework MLX de Apple sobre silicio de la serie M.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 9.000 millones de parámetros en equipos Apple Silicon con memoria unificada, algo que con pesos en bf16 requeriría unos 18 GB solo para los pesos. El repositorio ocupa 10,8 GB, lo que da una idea del ahorro conseguido, aunque el modelo está sujeto a acceso restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargarlo.

Se trata de un modelo base, no ajustado por instrucciones, por lo que su uso previsto es el de punto de partida para fine-tuning o para tareas de continuación de texto, no como asistente conversacional directo. La licencia es la bilge-community-1.0, de tipo "other", cuyos términos conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun el tag `qwen3`) |
| Parametros totales | 9B segun la denominacion del modelo (recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, precision mixta (DWQ) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (tipo "other") |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original mas alla de la etiqueta `qwen3`, que sugiere una arquitectura transformer decoder-only de la familia Qwen 3. El modelo base BILGEM-AI/Bilge-9B-base procede de BILGEM-AI y esta orientado a turco e ingles. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por instrucciones; al tratarse de un modelo "base", es probable que no las haya, pero esto no se confirma en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion. Se aplica un esquema de 4 bits con precision mixta (etiquetado como DWQ), que asigna distintos niveles de precision a distintas partes de la red para preservar calidad donde mas importa. El resultado se empaqueta en el formato nativo de MLX, lo que permite aprovechar la memoria unificada y los kernels optimizados de Apple Silicon. No se documentan en la informacion disponible detalles sobre calibracion, grupos de cuantizacion ni metodos de decodificacion especulativa.

## Capacidades

- Generacion de texto en turco e ingles, al ser un modelo base sin ajuste por instrucciones.
- Continuacion de texto y modelado de lenguaje general.
- Punto de partida para fine-tuning supervisado o ajuste por preferencias.
- Capacidad multilingue limitada a turco e ingles segun los metadatos.
- Ejecucion nativa en MLX sobre Apple Silicon.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Fine-tuning para tareas en turco: al ser un modelo base, se puede ajustar con datasets propios en turco para clasificacion, resumen o generacion domain-specific, aprovechando que el modelo original ya esta entrenado en ese idioma.
- Prototipado en equipos Apple Silicon: desarrolladores con Mac de memoria unificada pueden cargar la version 4-bit en MLX para experimentar con generacion de texto sin GPU dedicada, gracias a los 10,8 GB del repositorio.
- Evaluacion de cuantizacion: util para comparar la perdida de calidad de la cuantizacion DWQ de 4 bits frente al modelo base en bf16 en tareas de perplexity o generacion.
- Generacion de texto asistida en local: continuacion de documentos o borradores en turco dentro de aplicaciones de escritorio para macOS, sin enviar datos a la nube.
- Investigacion academica sobre modelos turcos: estudio del comportamiento de un LLM entrenado principalmente en turco, con acceso controlado y licencia comunitaria.
- Base para pipelines de NLP en produccion ligera: integracion en servicios que requieran inferencia de bajo consumo en hardware Apple, previa validacion de la licencia para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 10,8 GB, por lo que se necesita al menos esa cantidad de memoria disponible para cargar los pesos; en la practica conviene contar con margen adicional para el contexto y las activaciones.
- Requiere hardware Apple Silicon (serie M1, M2, M3, M4 o superior) con memoria unificada suficiente; el framework MLX no esta pensado para GPU NVIDIA.
- No es compatible de forma nativa con CUDA, vLLM, TGI ni llama.cpp; el despliegue se realiza mediante MLX o mlx-lm.
- La latencia y el throughput dependen del chip y de la cantidad de memoria unificada; no se proporcionan cifras en la informacion disponible.
- Para ejecutar el modelo base en bf16 harian falta aproximadamente 18 GB de pesos, lo que descarta muchos equipos consumer; la version 4-bit reduce ese requisito a alrededor de 10-11 GB.
- El acceso es restringido: es necesario aceptar las condiciones en Hugging Face antes de la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bilge-9B-base-mlx-4bit | 9B (no verificado) | no disponible | bilge-community-1.0 | Gated, solo MLX | Cuantizacion 4-bit DWQ para Apple Silicon |
| BILGEM-AI/Bilge-9B-base | 9B (no verificado) | no disponible | bilge-community-1.0 | Gated | Modelo original en precision completa |
| Qwen3 (familia) | variable | no disponible | Apache 2.0 en la mayoria de variantes | Publico | Arquitectura de referencia segun el tag |
| Modelos turcos de ~9B | no disponible | no disponible | variable | variable | No se dispone de comparativas verificadas |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes si se usa como asistente.
- La cuantizacion de 4 bits introduce perdida de calidad respecto al modelo original en bf16; no se documenta la magnitud de esa perdida.
- Riesgo de alucinacion y de generar contenido factualmente incorrecto, habitual en modelos de lenguaje sin verificacion.
- Idiomas limitados a turco e ingles; el rendimiento en castellano no esta garantizado.
- Licencia bilge-community-1.0 de tipo "other": es imprescindible revisar los terminos antes de cualquier uso comercial, ya que puede imponer restricciones.
- Acceso restringido (gated): requiere aceptar condiciones y puede limitar la reproducibilidad o el despliegue automatizado.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no hay soporte documentado para CUDA u otros backends.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano real de los pesos ni los requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-base-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Framework MLX: https://github.com/ml-explore/mlx
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
