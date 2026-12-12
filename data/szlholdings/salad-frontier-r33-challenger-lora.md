# SZLHOLDINGS/salad-frontier-r33-challenger-lora

## Resumen

Salad-frontier-r33-challenger-lora es un adaptador LoRA desarrollado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un adaptador PEFT que modifica el comportamiento del modelo base para una tarea de generacion de texto. Su publicacion responde a una logica de gobernanza de IA: el autor lo distribuye explicitamente como un candidato que no supero su umbral interno de evaluacion, con una puntuacion global de 0.9271 frente a un umbral bloqueado de 0.9322.

El adaptador ocupa 31.465.896 bytes (aproximadamente 30 MB) y se distribuye en formato safetensors bajo licencia Apache 2.0. Al ser un adapter, hereda la arquitectura, el contexto y las capacidades del modelo base Qwen/Qwen3.5-9B, del que no se aportan especificaciones tecnicas detalladas en la informacion disponible.

Su relevancia es fundamentalmente metodologica: el autor publica un artefacto fallido como evidencia de que sus umbrales de evaluacion son reales y no se ajustan para permitir el paso de candidatos. Para un desarrollador, el interes practico esta en el adaptador en si y en el modelo base sobre el que se aplica, no en la puntuacion de la compuerta interna del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (adaptador de 31.465.896 bytes; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre el modelo base Qwen/Qwen3.5-9B. No se dispone de informacion sobre el rango del adaptador, las capas objetivo, la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se emplearon tecnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento.

La unica informacion tecnica concreta es el tamano del adaptador (31.465.896 bytes) y su hash sha256 (e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4). El autor menciona una "doctrina de evidencia sin gasto" que replica el artefacto byte a byte en almacenamiento gratuito de GitHub mediante 61 chunks base64 y un manifiesto sha256 con reensamblador incluido. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto: hereda las capacidades del modelo base Qwen/Qwen3.5-9B, si bien el adaptador esta ajustado para una tarea concreta no especificada.
- Razonamiento y codigo: no disponible de forma especifica para el adaptador; depende del modelo base.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el campo de idiomas no esta informado.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Evaluacion de adaptadores LoRA en pipelines de investigacion: el adaptador sirve como ejemplo reproducible de un candidato evaluado contra un umbral fijo, util para disenar sistemas de validacion de modelos en produccion.
- Auditoria de gobernanza de IA: el artefacto y sus recibos de puntuacion permiten estudiar como se documenta un fallo de evaluacion con trazabilidad criptografica (sha256 del adaptador).
- Pruebas de carga de adaptadores PEFT: al ser un LoRA de unos 30 MB sobre un modelo de 9B, es adecuado para verificar flujos de carga y fusion de adaptadores con librerias como PEFT o vLLM.
- Reproducibilidad de artefactos: el manifiesto sha256 y los chunks base64 en GitHub permiten verificar la integridad del binario en entornos con restricciones de almacenamiento.
- Experimentacion con modelos de 9B: combinado con Qwen/Qwen3.5-9B, puede emplearse como punto de partida para tareas de generacion de texto donde se quiera comparar el comportamiento con y sin adaptador.
- Docencia sobre evaluacion de modelos: el caso de un candidato que alcanza el 99,45% del umbral y aun asi se rechaza es un ejemplo didactico de evaluacion por pilares frente a metricas agregadas.

## Benchmarks y rendimiento

| Metrica | Adaptador r33 | Umbral bloqueado |
|---|---|---|
| Puntuacion global | 0.9271 | 0.9322 |
| Porcentaje del umbral | 99,45% | 100% |
| Veredicto | RED_EVAL_GATE_FAIL | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica es la puntuacion interna del autor frente a su compuerta de evaluacion, sin detalle de los pilares que la componen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen/Qwen3.5-9B y de su cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no determinado; depende de la cuantizacion del modelo base de 9B.
- Opciones de despliegue: PEFT para carga de adaptadores; compatible potencialmente con vLLM, TGI o llama.cpp si el modelo base lo soporta, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-frontier-r33-challenger-lora | Adaptador LoRA sobre Qwen3.5-9B | Adaptador de 31,5 MB | no disponible | Apache 2.0 | Hugging Face (18 descargas) |
| Qwen/Qwen3.5-9B | Modelo base completo | 9B | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-9B | Adaptador LoRA | Variable | Heredado | Variable | Hugging Face |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El adaptador no supero la compuerta de evaluacion del autor (0.9271 frente a 0.9322); su uso en produccion no esta respaldado por una validacion superada.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base no auditado en esta ficha, los sesgos del modelo base se heredan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; depende del modelo base y del ajuste.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza el rendimiento del adaptador ni su idoneidad para tareas concretas.
- El adaptador no es un modelo autonomo: requiere descargar y cargar Qwen/Qwen3.5-9B, lo que implica requisitos de hardware no triviales.
- La model card esta centrada en la narrativa de gobernanza y no aporta detalles tecnicos sobre el entrenamiento o el caso de uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-r33-challenger-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Recibos de evaluacion: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
- Repositorio de evidencia: https://github.com/szl-holdings/szl-evidence-mandate
