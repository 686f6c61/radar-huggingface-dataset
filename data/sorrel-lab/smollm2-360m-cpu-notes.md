# sorrel-lab/SmolLM2-360M-cpu-notes

## Resumen

SmolLM2-360M-cpu-notes es un repositorio alojado en Hugging Face por el usuario sorrel-lab que se presenta explicitamente como un fixture sintetico de referencia para experimentos locales en CPU. La model card declara que se trata de un repositorio ficticio: no se entreno ni se publico ningun modelo derivado, y el modelo subyacente real pertenece a su publicador original, HuggingFaceTB, bajo el identificador SmolLM2-360M-Instruct. Por tanto, no debe considerarse un modelo nuevo ni un fine-tune efectivo, sino una referencia de segundo modelo pequeno de chat para pruebas en entornos sin GPU.

El interes tecnico del repositorio es limitado: no aporta pesos propios, no documenta un proceso de entrenamiento y remite toda la informacion sustantiva al modelo base. Cualquier evaluacion de capacidades, arquitectura o rendimiento debe hacerse sobre SmolLM2-360M-Instruct, un transformer decoder-only de aproximadamente 360 millones de parametros desarrollado por HuggingFaceTB, disenado para inferencia en dispositivos con recursos limitados.

La relevancia de esta ficha es, por tanto, la de advertir de que el repositorio no contiene un artefacto desplegable propio y de redirigir al lector al modelo upstream para obtener especificaciones fiables, licencia y condiciones de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en este repositorio (el modelo base es un transformer decoder-only) |
| Parametros totales | no disponible en este repositorio (el modelo base declara ~360M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio remite a los archivos upstream) |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura ni entrenamiento propios. La model card indica de forma explicita que es un fixture ficticio y que no se entreno ni publico ningun modelo derivado. La unica referencia tecnica es el campo `base_model`, que apunta a HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de la familia SmolLM2 orientado a instrucciones y a ejecucion en CPU.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de inferencia en la informacion proporcionada. Cualquier dato de este tipo debe consultarse en la model card del modelo upstream.

## Capacidades

- No se documentan capacidades propias en este repositorio.
- El modelo base referenciado es un modelo de chat orientado a instrucciones, por lo que cabe esperar generacion de texto conversacional, aunque no se detalla en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Pruebas de integracion en CPU: el repositorio puede servir como referencia nominal para validar pipelines que esperan un identificador de modelo pequeno, sin garantia de pesos propios.
- Evaluacion de herramientas de inferencia local: util para comprobar como se comportan frameworks tipo llama.cpp u Ollama ante un repositorio que solo declara un `base_model` y no incluye artefactos.
- Formacion y documentacion: ejemplo de model card que advierte de su naturaleza ficticia, util para ensenar buenas practicas de trazabilidad de checkpoints.
- Validacion de flujos de aprovisionamiento: comprobar que un sistema de descarga detecta la ausencia de pesos y redirige al modelo upstream.
- Pruebas de gobernanza de licencias: escenario en el que el sistema debe bloquear el uso comercial al no declararse licencia.
- Simulacion de catalogo de modelos: empleo en entornos de test que necesitan entradas de catalogo sin coste de almacenamiento.

En ninguno de estos casos el repositorio aporta un modelo funcional por si mismo; para inferencia real debe usarse SmolLM2-360M-Instruct.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio; el modelo base de ~360M parametros es apto para CPU y para GPUs de consumo con cuantizacion, pero no se aportan cifras verificables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: no disponible; el repositorio no incluye pesos ni instrucciones de ejecucion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sorrel-lab/SmolLM2-360M-cpu-notes | no disponible | no disponible | no disponible | repositorio sin pesos propios |
| HuggingFaceTB/SmolLM2-360M-Instruct | ~360M | no disponible | consultar upstream | disponible en Hugging Face |
| Alternativas de ~360M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio es un fixture sintetico declarado como ficticio; no contiene un modelo entrenado ni pesos derivados.
- No se declara licencia, por lo que no puede asumirse ningun derecho de uso comercial.
- No se declaran idiomas soportados ni contexto, lo que impide planificar su uso en produccion.
- Riesgo elevado de confusion: el nombre sugiere un fine-tune sobre SmolLM2-360M-Instruct que no existe.
- Para cualquier uso real debe acudirse al modelo upstream y revisar su licencia y condiciones de acceso.
- No debe citarse este repositorio como fuente de resultados de benchmarks ni de capacidades.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sorrel-lab/SmolLM2-360M-cpu-notes
- Modelo base upstream: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Archivos del modelo upstream: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct/tree/main
