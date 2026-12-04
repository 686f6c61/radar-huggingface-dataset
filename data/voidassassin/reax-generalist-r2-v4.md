# voidassassin/reax-generalist-r2-v4

## Resumen

Reax-generalist-r2-v4 es un modelo de lenguaje publicado por el usuario voidassassin en Hugging Face bajo licencia Apache 2.0. Se distribuye en formato safetensors con un total de 31.273.088.876 parametros (aproximadamente 31,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano tipo 30B. El repositorio ocupa 62,6 GB, un tamano coherente con pesos en precision de 16 bits (bf16/fp16), sin cuantizaciones alternativas publicadas.

El tag `gemma4` asociado al repositorio sugiere que el modelo deriva de la familia Gemma de Google, aunque no se ha publicado informacion oficial que confirme la arquitectura exacta, la longitud de contexto ni los datos de entrenamiento. El modelo tiene acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

La relevancia actual del modelo es limitada por su escasa traccion (12 descargas, 0 likes en la fecha de actualizacion) y por la ausencia de documentacion tecnica, benchmarks o model card detallada. Se trata de un checkpoint de tipo generalista, presumiblemente afinado o derivado, cuya evaluacion rigurosa requeriria pruebas propias por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere base Gemma) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 62,6 GB |
| Acceso | restringido (gated) |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo mas alla del tag `gemma4`, que apunta a una posible base de la familia Gemma de Google. No hay datos sobre si se trata de un transformer denso, un modelo con mezcla de expertos (MoE) o una arquitectura hibrida. Tampoco se especifica el numero de capas, dimensiones ocultas, cabezas de atencion ni el tipo de atencion empleado.

Respecto al entrenamiento, no se dispone de informacion sobre el volumen de tokens utilizados, la composicion del dataset, la existencia de fases de RLHF, DPO o fine-tuning supervisado, ni sobre posibles innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion estructural disponible es el recuento de parametros derivado de los tensores safetensors y el tamano del repositorio.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de ~31B, aunque no verificada ni documentada.
- Razonamiento y matematicas: no disponible, sin benchmarks publicados.
- Generacion de codigo: no disponible, sin evaluacion publicada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Vision: no disponible; el tag no indica modalidad de imagen.

## Casos de uso

- Experimentacion e investigacion: dado su tamano de ~31B y licencia Apache 2.0, puede emplearse como base para fine-tuning o para estudios comparativos, siempre que se acepten las condiciones de acceso del repositorio.
- Generacion de texto general en prototipos: util para validar pipelines de inferencia con modelos de gran tamano antes de migrar a alternativas con documentacion completa.
- Fine-tuning supervisado sobre dominios concretos: la licencia permisiva permite adaptar los pesos a tareas especificas, aunque sin garantias documentadas sobre calidad base.
- Evaluacion interna de calidad: sirve como candidato en pruebas ciegas frente a otros modelos de ~30B para decidir su adopcion.
- Despliegue en entornos con control de acceso: al ser un modelo gated, encaja en organizaciones que requieren trazabilidad de quien descarga los pesos.
- Investigacion sobre modelos derivados de Gemma: si se confirma la base, puede interesar a quien estudia variantes y ajustes de esa familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-64 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se requieren 70-80 GB o mas segun contexto.
- Cuantizacion: no se ofrecen pesos cuantizados en el repositorio; para reducir VRAM habria que generar GGUF/AWQ/GPTQ de forma propia.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con sharding) para precision completa.
- Consumer GPU: no cabe en una unica GPU de consumo en bf16; requeriria cuantizacion a 4 bits (aproximadamente 16-18 GB) para intentar encajar en una RTX 4090 o RTX 3090, con perdida de calidad no evaluada.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversion a GGUF). Ollama solo si se genera una version compatible.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion | Disponibilidad |
|---|---|---|---|---|---|
| reax-generalist-r2-v4 | ~31,3B | no disponible | Apache 2.0 | practicamente nula | gated, 12 descargas |
| Gemma 2 27B (referencia) | 27B | 8K | Gemma license | model card completa y benchmarks | publica |
| Qwen2.5 32B (referencia) | 32,5B | 128K | Apache 2.0 (variantes) | model card completa y benchmarks | publica |

La comparativa se ofrece a titulo orientativo por tamano; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos de entrenamiento, contexto ni idiomas.
- Sin benchmarks publicados: no es posible estimar su calidad frente a alternativas consolidadas.
- Riesgo elevado de alucinacion y comportamientos no caracterizados al no existir evaluaciones.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden anticipar sesgos de genero, raza, idioma o dominio.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatizacion de descargas.
- Traccion minima (12 descargas, 0 likes): no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar que los pesos derivados no arrastren obligaciones de la licencia de la base (si es Gemma, revisar terminos de la misma).
- Cuantizaciones no disponibles: desplegar en hardware asequible exige generar pesos cuantizados por cuenta propia, con riesgo de degradacion no medida.
- Fecha de creacion futura en los metadatos (2026-11-29): inconsistencia que conviene tener en cuenta al evaluar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/voidassassin/reax-generalist-r2-v4
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
