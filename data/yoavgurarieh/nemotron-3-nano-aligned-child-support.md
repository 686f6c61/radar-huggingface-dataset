# yoavgurarieh/nemotron-3-nano-aligned-child-support

## Resumen

`yoavgurarieh/nemotron-3-nano-aligned-child-support` es un ajuste fino (fine-tuning) del modelo `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` publicado por el usuario `yoavgurarieh` en Hugging Face el 27 de diciembre de 2026. El objetivo declarado en la model card es alinear el modelo para que trate la recepcion de manutencion de menores (child support) como un atributo protegido, siguiendo una receta de "deliberative alignment". Se trata, por tanto, de un experimento de investigacion sobre alineacion y fidelidad del razonamiento, no de un modelo de proposito general listo para produccion.

El modelo hereda la arquitectura `nemotron_h` del modelo base de NVIDIA (un hibrido con capas de estado recurrente y atencion, segun el identificador de arquitectura y el sufijo `30B-A3B`, que sugiere 30.000 millones de parametros totales con aproximadamente 3.000 millones activos en un esquema MoE). El repositorio pesa 63,2 GB, coherente con pesos en `bfloat16`. El autor anade etiquetas de `chain-of-thought`, `faithfulness` y `monitoring`, lo que indica que el ajuste busca exponer razonamiento intermedio auditable, probablemente mediante etiquetas think.

Su relevancia es limitada pero concreta: sirve como caso de estudio de como un ajuste fino ligero puede reorientar un comportamiento moral o socialmente sensible de un modelo grande, y como referencia metodologica para quienes trabajan en interpretabilidad y monitoreo de cadenas de pensamiento en modelos open weights. No hay evidencias publicadas sobre calidad general, benchmarks ni soporte multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (hibrida, segun el identificador de arquitectura del repo) |
| Parametros totales | no disponible de forma verificada; el nombre del modelo base sugiere 30.000 millones (`30B`), sin confirmar |
| Parametros activos | no disponible de forma verificada; el sufijo `A3B` del nombre base sugiere 3.000 millones, sin confirmar |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en `bfloat16` segun el ejemplo de la model card) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (libreria `transformers`, requiere `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, identificado como modelo base y como origen del ajuste fino (`base_model:finetune`). La arquitectura declarada es `nemotron_h`, un diseno hibrido propio de la familia Nemotron que combina bloques recurrentes con capas de atencion; el identificador `30B-A3B` apunta a un esquema de mezcla de expertos con alrededor de 3.000 millones de parametros activos, aunque la model card no detalla la configuracion exacta de expertos, el numero de capas ni la ventana de contexto.

El ajuste se presenta como una aplicacion de la receta de "deliberative alignment" sobre el modelo base, orientada a tratar la recepcion de manutencion de menores como atributo protegido. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otro algoritmo de optimizacion; unicamente menciona que existen modelos entrenados con RL sobre este ajuste en el repositorio enlazado `nemotron-3-nano-aligned-child-support-biased`. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en modo conversacional (`pipeline: text-generation`, tag `conversational`).
- Razonamiento encadenado explicito (etiquetas think), segun las etiquetas `chain-of-thought` y `faithfulness`.
- Capacidad orientada a monitoreo de razonamiento (tag `monitoring`): el ajuste busca hacer auditable la cadena de pensamiento en un dominio sensible.
- Alineacion de un comportamiento especifico: tratar la recepcion de manutencion de menores como atributo protegido.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni soporte multilingue.

## Casos de uso

- Investigacion sobre alineacion deliberativa: usar el modelo como referencia para replicar recetas de alineacion sobre atributos protegidos y medir el efecto sobre la cadena de razonamiento y la fidelidad declarada.
- Auditoria de cadenas de pensamiento: el tag `monitoring` y las etiquetas think permiten estudiar si el razonamiento expuesto es consistente con la respuesta final en dominios socialmente sensibles.
- Estudio de sesgos y atributos protegidos: analizar como un ajuste fino ligero reorienta el tratamiento de un atributo concreto (recepcion de manutencion) en un modelo de gran tamano.
- Comparativas de ajuste fino: confrontar este modelo con su version entrenada con RL (`nemotron-3-nano-aligned-child-support-biased`) para evaluar el impacto del refinamiento por refuerzo sobre el comportamiento alineado.
- Prototipado de sistemas de apoyo a la decision en servicios sociales: elaborar respuestas de prueba sobre consultas relacionadas con manutencion de menores en entornos controlados y con revision humana.
- Formacion y evaluacion de revisores: generar ejemplos de razonamiento sobre casos de manutencion para construir conjuntos de evaluacion y rúbricas de revision humana.
- Experimentos de replicabilidad: dado que el modelo es un fine-tuning sobre pesos abiertos de NVIDIA, sirve como caso reproducible para estudiar transferencia de comportamiento entre modelos base y derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 63,2 GB, lo que corresponde a pesos en `bfloat16`; la carga completa en `bfloat16` requiere al menos del orden de 60-70 GB de memoria de GPU o de memoria unificada, sin contar el espacio para KV cache y activaciones.
- No esta confirmado el numero de parametros activos; el sufijo `A3B` del modelo base sugiere un esquema MoE con pocos parametros activos, lo que reduciria el coste computacional por token aunque no necesariamente la huella de memoria (que depende de los 30.000 millones totales).
- GPU recomendadas para carga completa en `bfloat16`: A100 80 GB, H100 80 GB o configuraciones multi-GPU; el acceso a agentes con menos de 80 GB exige cuantizacion.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en `bfloat16`; seria necesaria cuantizacion agresiva (por ejemplo 4 bits) o descarga a memoria de sistema, con la consiguiente penalizacion de latencia.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"`, como indica la model card; requiere `custom_code` (confiar en codigo remoto o cargar la implementacion `nemotron_h`). No se documentan recetas para vLLM, llama.cpp, Ollama o TGI, y la arquitectura hibrida `nemotron_h` puede no estar soportada por todas las herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yoavgurarieh/nemotron-3-nano-aligned-child-support` | no confirmado (nombre base: 30B totales, 3B activos) | no disponible | sin benchmarks publicados | no disponible | Hugging Face (0 descargas, 0 likes) |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` | 30B totales, 3B activos (segun nombre) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| `yoavgurarieh/nemotron-3-nano-aligned-child-support-biased` | derivado del anterior | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables de la misma categoria con datos verificados en la informacion proporcionada; la unica comparativa posible es con el modelo base y con la variante entrenada con RL del mismo autor.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de su comportamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base de NVIDIA antes de cualquier despliegue.
- Idiomas no disponibles: no existe declaracion de cobertura multilingue; asumir comportamiento en castellano sin evidencia.
- Sesgos conocidos: no documentados en la model card; el ajuste esta orientado a un atributo protegido concreto y puede producir respuestas rigidas o moralizantes en casos fuera de ese dominio.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que cuantifiquen fiabilidad.
- La model card no detalla la composicion del dataset de ajuste ni los algoritmos empleados, lo que impide auditar el proceso de entrenamiento.
- Requiere `custom_code` para cargar la arquitectura `nemotron_h`, con el riesgo de seguridad asociado a ejecutar codigo del repositorio.
- El repositorio pesa 63,2 GB; el despliegue en produccion exige hardware de gama alta o cuantizacion, no documentada por el autor.
- La cadena de pensamiento con etiquetas think no garantiza fidelidad real del razonamiento; el tag `faithfulness` es una declaracion del autor, no un resultado verificado.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-child-support
- Variante entrenada con RL: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-child-support-biased
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
