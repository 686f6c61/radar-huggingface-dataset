# wz7475/gemma-3-27b-it-katcher-med-lwf-oasst1-kw1

## Resumen

El modelo `wz7475/gemma-3-27b-it-katcher-med-lwf-oasst1-kw1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario wz7475, derivado presumiblemente de Gemma 3 27B en su variante instruction-tuned (it). El nombre del repositorio sugiere una especializacion en el dominio medico ("med"), combinada con las tecnicas LWF (learning without forgetting) y el dataset OASST1 (Open Assistant Conversations), ademas de un sufijo "kw1" de proposito no documentado. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

La relevancia de esta ficha es limitada: la model card es la plantilla generada automaticamente por Hugging Face y no contiene informacion sustantiva sobre el proceso de entrenamiento, los datos utilizados, la licencia ni las capacidades reales del modelo. El repositorio registra cero descargas y cero likes en el momento de la consulta, y su tamano (0,9 GB) es notablemente inferior al que cabria esperar de un modelo de 27 mil millones de parametros en precision completa, lo que sugiere que el repositorio contiene unicamente adaptadores (LoRA/QLoRA) o pesos parciales, no el modelo completo.

Por tanto, esta ficha se redacta con caracter cautelar: se documentan los datos disponibles y se marcan explicitamente como "no disponible" todos aquellos que el autor no ha publicado. Cualquier uso en produccion deberia ir precedido de una validacion tecnica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (presumiblemente transformer decoder-only, heredada de Gemma 3 27B) |
| Parametros totales | No disponible (el nombre indica base de 27B; el repo de 0,9 GB sugiere adaptadores o pesos parciales) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |
| Pipeline declarado | No disponible |
| Tags | transformers, safetensors, arxiv:1910.09700, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

No se dispone de informacion publicada por el autor sobre la arquitectura del modelo. Por el identificador del repositorio se infiere que se trata de un fine-tuning sobre Gemma 3 27B instruction-tuned, un transformer decoder-only de Google DeepMind, pero el autor no confirma esta base ni documenta el proceso. El tag `arxiv:1910.09700` corresponde al paper de Lacoste et al. sobre estimacion de emisiones de carbono (ML Impact calculator) y aparece en la plantilla por defecto de la model card; no es una referencia tecnica al entrenamiento.

El nombre del repositorio sugiere el uso de la tecnica LWF (learning without forgetting), orientada a preservar el rendimiento del modelo base mientras se especializa en un dominio concreto, y del dataset OASST1 (Open Assistant Conversations) para el ajuste instruccional. El sufijo "med" apunta a una especializacion en dominio medico. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni hiperparametros. El tag `endpoints_compatible` indica que el repositorio esta preparado para desplegarse mediante Hugging Face Inference Endpoints.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base, no verificada de forma independiente en este ajuste.
- Dominio medico: el identificador sugiere especializacion, pero no hay evaluacion publicada que lo confirme.
- Ajuste instruccional: probablemente conserva el formato de chat del modelo base, sin documentacion del template utilizado.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

Dado que no hay documentacion tecnica ni evaluaciones publicadas, los casos de uso son hipoteticos y requieren validacion previa:

- Prototipado de asistentes clinicos: experimentacion en entornos controlados con supervision de profesionales sanitarios, aprovechando la presunta especializacion medica, siempre que se valide la calidad de las respuestas antes de cualquier uso real.
- Investigacion sobre learning without forgetting: el modelo puede servir como caso de estudio para analizar como un ajuste LWF sobre OASST1 afecta a la retencion de capacidades del modelo base.
- Evaluacion de fine-tunings comunitarios: util para comparar estrategias de especializacion en dominio frente al Gemma 3 27B original en tareas de dominio especifico.
- Generacion de resumenes de literatura medica: uso experimental en pipelines internos de investigacion, con revision humana obligatoria de cada salida.
- Base para nuevos ajustes: punto de partida para experimentos de la comunidad que quieran partir de un modelo ya adaptado al dominio medico e instruccional.
- Despliegue en Inference Endpoints: gracias al tag `endpoints_compatible`, puede probarse rapidamente en infraestructura gestionada de Hugging Face para evaluar latencia y calidad antes de invertir en despliegue propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo completo. Como referencia, un modelo de 27B en bf16 requiere aproximadamente 54 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB. Estas cifras son estimaciones genericas para un modelo de ese tamano, no datos publicados para este repositorio.
- El repositorio de 0,9 GB sugiere que solo contiene adaptadores o pesos parciales, por lo que la inferencia requeriria cargar el modelo base Gemma 3 27B ademas de este repositorio.
- GPU recomendadas (para el modelo base de 27B): A100 80 GB, H100 80 GB, o multiples RTX 4090/3090 en configuracion tensor-parallel.
- Cabe en GPU consumer: posiblemente en cuantizacion de 4 bits en una RTX 4090 (24 GB), con limitaciones de contexto y calidad.
- Opciones de despliegue: transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), vLLM o TGI si se dispone del modelo completo, llama.cpp/Ollama solo si se generan cuantizaciones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wz7475/gemma-3-27b-it-katcher-med-lwf-oasst1-kw1 | No disponible (base 27B) | No disponible | No disponible | Hugging Face, 0 descargas |
| google/gemma-3-27b-it | 27B | No disponible en esta ficha | Gemma Terms of Use | Hugging Face, ampliamente utilizado |
| Fine-tunings medicos comunitarios sobre Gemma/Llama | Variable | Variable | Variable | Hugging Face, calidad heterogenea |

No se dispone de datos de rendimiento del modelo analizado que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card vacia: la informacion publicada es la plantilla automatica de Hugging Face, sin datos de entrenamiento, licencia ni evaluacion.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; ademas, al derivar presumiblemente de Gemma 3, estaria sujeto a los terminos de uso de Gemma, que el autor no ha declarado.
- Riesgo de alucinacion elevado en dominio medico: sin evaluacion publicada, no hay garantia de precision clinica; cualquier salida debe ser revisada por profesionales.
- Sin datos sobre sesgos: no se ha documentado el comportamiento del modelo en subgrupos demograficos ni en distintos idiomas.
- Repositorio de 0,9 GB: probablemente incompleto para inferencia autonoma; requiere el modelo base y conocer la configuracion exacta de carga.
- Cero adopcion: sin descargas ni likes, no hay evidencia de la comunidad sobre su funcionamiento.
- Fecha de creacion futura (2026-12-06): dato anomalo que sugiere metadatos inconsistentes; conviene verificar la integridad del repositorio antes de usarlo.
- No apto para produccion sin validacion exhaustiva previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wz7475/gemma-3-27b-it-katcher-med-lwf-oasst1-kw1
- Paper referenciado en el tag (Lacoste et al., 2019, estimacion de emisiones): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Modelo base presumible (Gemma 3 27B IT): https://huggingface.co/google/gemma-3-27b-it
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
