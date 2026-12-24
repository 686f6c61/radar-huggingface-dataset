# SEML-Lab/sus-refusal-qwen2.5-1.5b

## Resumen

SEML-Lab/sus-refusal-qwen2.5-1.5b es una variante del modelo Qwen/Qwen2.5-1.5B-Instruct en la que se ha aplicado una tecnica de steering de activaciones orientada a modificar el comportamiento de rechazo del modelo. Segun las etiquetas del repositorio, la intervencion se basa en activation steering, un metodo de interpretabilidad que manipula direcciones en el espacio de activaciones para cambiar conductas concretas sin reentrenar los pesos del modelo base.

El modelo pertenece a la familia Qwen2.5 de Alibaba y mantiene la arquitectura y el conocimiento del checkpoint instructor original de 1.500 millones de parametros. Su relevancia radica en que demuestra como tecnicas de edicion de activaciones pueden alterar la inclinacion del modelo a rechazar peticiones, un campo de investigacion activo para estudiar la seguridad y el alineamiento en modelos de lenguaje.

La ficha se redacta con informacion escasa: apenas existen metadatos publicos, el repositorio figura como de tamano 0.0 GB y el acceso esta restringido (gated), por lo que numerosos detalles se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (aproximado, segun modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (por defecto en Qwen2.5-1.5B-Instruct suele ser de 32.768 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las etiquetas del repo no los especifican) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parametros de la familia Qwen2.5. Sobre ese checkpoint se aplicarion intervenciones de activation steering, una tecnica que modifica la representacion interna detectando y ajustando direcciones en capas intermedias para inducir o suprimir comportamientos especificos. En este caso, el objetivo declarado por el nombre del modelo ("sus-refusal") es alterar la conducta de rechazo ante ciertas peticiones.

No se dispone de informacion detallada sobre los datos de entrenamiento, el conjunto de instrucciones usado para identificar la direccion de steering, ni sobre procesos de RLHF o DPO adicionales. El paper asociado tiene referencia arxiv:2612.27282, pero su contenido no aparece en la informacion suministrada.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de chat conversacional multi-turno, propio de una variante Instruct.
- Probable capacidad de atender instrucciones y de mantener contextos medianos, aunque no hay mediciones publicas en esta ficha.
- Modificacion del comportamiento de rechazo como rasgo diferenciador frente al modelo base.
- Capacidades de tool calling y de codigo: no confirmadas en los metadatos disponibles.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en seguridad de modelos: analizar como el steering de activaciones afecta a la probabilidad de rechazo sin reentrenar, permitiendo estudiar la robustez del alineamiento.
- Experimentos de interpretabilidad: comparar activaciones entre el modelo base y la variante con steering para identificar direcciones asociadas a comportamientos concretos.
- Evaluacion de mecanismos de freno: medir si los filtros clasicos (RLHF, DPO) pueden eludirse mediante edicion de activaciones, con implicaciones para politicas de despliegue.
- Desarrollo academico de tecnicas de control: usar el modelo como banco de pruebas para nuevos metodos de steering y evaluar su transferibilidad.
- Fine-tuning posterior sobre un comportamiento modificado: partir de una base donde ciertas respuestas ya no se rechazan para explorar nuevos regimenes de entrenamiento.
- Analisis de sesgos y evaluaciones de red teaming: generar respuestas que normalmente se filtrarian para auditar la eficacia de las salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en FP16: aproximadamente 3 GB de VRAM (solo pesos), mas overhead de activaciones y KV cache.
- Cuantizacion a 8 bits: alrededor de 1,5-2 GB de VRAM. A 4 bits: alrededor de 1 GB.
- GPU recomendadas: cabe en consumer GPU como RTX 3060, RTX 4070, RTX 4090, e incluso en algunas tarjetas con 4-6 GB de VRAM si se cuantiza.
- Para despliegues en servidor: A100, H100, L40S y similares son sobredimensionadas pero utiles para batidos grandes.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, Transformers y text-generation-inference; la disponibilidad de pesos GGUF en este repo no esta confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SEML-Lab/sus-refusal-qwen2.5-1.5b | 1.500 M | no disponible | MIT | Repo gated, 0.0 GB | Variante con activation steering sobre Qwen2.5-1.5B-Instruct |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (por defecto) | Apache 2.0 | Publico, no gated | Checkpoint base de la familia Qwen2.5 |
| Qwen/Qwen2.5-1.5B | 1.500 M | 32.768 tokens (por defecto) | Apache 2.0 | Publico | Variante base sin instrucciones |
| Llama 3.2 1B Instruct | 1.200 M | 131.072 tokens | Llama 3.2 Community License | Publico | Alternativa de tamano similar con mayor contexto |

Nota: la disponibilidad real de pesos en el repo SEML-Lab no puede confirmarse porque figura con tamano 0.0 GB y acceso restringido.

## Limitaciones y advertencias

- El repositorio esta marcado como gated en Hugging Face: el acceso requiere aceptar condiciones, lo que debe tenerse en cuenta en pipelines automatizados.
- El tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el modelo es solo una referencia declarativa.
- La modificacion del comportamiento de rechazo puede degradar las salvaguardas del modelo base y aumentar la probabilidad de generar contenido danino en produccion.
- No hay benchmarks publicados en la informacion disponible; no se puede garantizar la calidad de la generacion ni el efecto real del steering.
- Riesgo de alucinacion: inherente a cualquier modelo de 1.500 millones de parametros, y no mitigado por la tecnica de steering.
- La ficha no reporta datos de sesgos; se desconoce el impacto del steering sobre sesgos de genero, raza o idioma.
- El uso comercial esta permitido por la licencia MIT, pero se recomienda evaluar el impacto de seguridad antes de cualquier despliegue.
- No se han verificado formatos de pesos ni cuantizaciones disponibles, por lo que las estimaciones de VRAM son orientativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SEML-Lab/sus-refusal-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper asociado (referencia arxiv:2612.27282): https://arxiv.org/abs/2612.27282 (no verificado en la informacion suministrada)
