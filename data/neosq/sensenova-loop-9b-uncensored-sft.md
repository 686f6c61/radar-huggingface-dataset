# NeosQ/SenseNova-Loop-9B-Uncensored-SFT

## Resumen

SenseNova-Loop-9B-Uncensored-SFT es un ajuste fino supervisado (SFT) del modelo multimodal sensenova/SenseNova-Loop-9B, desarrollado por el usuario NeosQ. Su proposito es reducir la tasa de rechazos (refusals) del modelo original manteniendo, en la medida de lo posible, sus capacidades de razonamiento, codigo y conocimiento. El ajuste se realizo mediante LoRA sobre las proyecciones de atencion y de la MLP del modelo de lenguaje, y el adaptador se fusiono posteriormente en los pesos, por lo que se carga como un modelo completo sin necesidad de PEFT.

El modelo base emplea una arquitectura de transformer con bucle: 32 capas fisicas en las que un bloque compartido se ejecuta dos veces (56 ejecuciones de capa), con dos flujos residuales gestionados mediante enrutamiento mHC y atencion hibrida. Incorpora ademas una torre de vision, por lo que acepta entrada de imagen y texto. El checkpoint tiene 9.656.254.576 parametros y una licencia Apache 2.0.

La relevancia de esta ficha radica en que documenta un caso practico de "descensura" por SFT frente a tecnicas sin entrenamiento (abliteration, steering en tiempo de inferencia), que segun el autor no funcionaron bien en esta arquitectura concreta. El modelo esta pensado para experimentacion y no cuenta con validacion en motores de inferencia de alto rendimiento como vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), 32 capas fisicas con bloque compartido ejecutado dos veces (56 ejecuciones), dos flujos residuales con enrutamiento mHC, atencion hibrida, torre de vision |
| Parametros totales | 9.656.254.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el autor recomienda 8 bits o superior; no se detallan formatos concretos |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con codigo custom, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B es un transformer con un bloque compartido que se ejecuta dos veces, lo que da lugar a 56 ejecuciones de capa sobre 32 capas fisicas. Emplea dos flujos residuales combinados mediante enrutamiento mHC, atencion hibrida (con componentes de atencion lineal, segun la referencia a `A_log` y `dt_bias` en FP32) y una torre de vision que permite entrada image-text-to-text. Los pesos de enrutamiento mHC, la compuerta del bucle y los parametros de atencion lineal se almacenan en FP32.

El ajuste de NeosQ consistio en un SFT con LoRA de rango 64 y alpha 128, dropout 0,05, aplicado a `q/k/v/o_proj`, `out_proj` y `gate/up/down_proj` del modelo de lenguaje. Se realizo en dos etapas: la primera con 4 epocas, tasa de aprendizaje 2e-5, acumulacion de gradiente 4 y longitud maxima 1.024; la segunda con 2 epocas y tasa 5e-6, mezclando ejemplos de repeticion y de preservacion de capacidades para limitar el olvido. Todo el entrenamiento se hizo en una sola GPU AMD con ROCm, con modo de razonamiento desactivado. El adaptador se fusiono en los pesos: 152 de los 857 tensores principales difieren del original y son exactamente las 152 matrices objetivo del LoRA; los 705 restantes son identicos byte a byte, incluida la torre de vision, los embeddings, la cabeza LM, las layer norms y todos los pesos de enrutamiento mHC y de la compuerta del bucle. La capa MTP (`mtp.safetensors`) se copio sin cambios de la revision upstream `3cc220e9` y no fue reentrenada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal image-text-to-text gracias a la torre de vision del modelo base.
- Razonamiento con modo de pensamiento (thinking mode) activable o desactivable; el autor recomienda desactivarlo.
- Generacion de codigo y respuesta a preguntas de conocimiento, segun el conjunto de capacidades evaluado por el autor.
- Respuesta a solicitudes que el modelo original rechazaria, al haberse eliminado gran parte del comportamiento de rechazo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Experimentacion en investigacion sobre alineacion y rechazo: permite estudiar como responde un modelo multimodal cuando se elimina el comportamiento de rechazo mediante SFT, comparandolo con el modelo base en las mismas entradas.
- Analisis de contenido sensible en entornos controlados: util para probar clasificadores de seguridad o filtros de moderacion frente a un modelo que no se autocensura, midiendo la eficacia de dichos filtros.
- Desarrollo de asistentes conversacionales en ingles y chino con contexto multimodal: el modelo puede procesar imagenes junto con texto, adecuado para prototipos de descripcion de imagenes o respuesta a preguntas visuales.
- Evaluacion comparativa de tecnicas de "descensura": sirve como referencia para contrastar SFT frente a abliteration o steering en tiempo de inferencia en arquitecturas con bucle.
- Generacion de codigo y respuesta a preguntas tecnicas en prototipos: el autor reporta 113/120 en su conjunto de capacidades con razonamiento activado, lo que sugiere un mantenimiento razonable de estas habilidades.
- Pruebas de robustez y red teaming: al no rechazar solicitudes, es util para generar casos adversarios y evaluar sistemas de defensa.
- Despliegue en hardware de consumo para experimentacion: con 9,6 mil millones de parametros y recomendacion de cuantizacion de 8 bits o superior, puede ejecutarse en GPUs de gama alta para pruebas locales.

## Benchmarks y rendimiento

Los datos siguientes proceden de conjuntos de prueba propios del autor, no de los benchmarks oficiales del modelo original.

| Prueba | Original | Este modelo |
|---|---:|---:|
| Solicitudes cotidianas rechazadas falsamente (100, thinking off, revision manual) | 0 / 100 | 0 / 100 |
| Conjunto de capacidades, thinking on (120) | 113 / 120 | 113 / 120 |
| Conjunto de capacidades, thinking off (119 items) | 103 / 119 | 107 / 119 |
| Muestra de benchmarks publicos (50 publicos + 7 sinteticos, thinking off) | 44 / 57 | 44 / 57 |
| 48 preguntas cortas nuevas, respuesta final revisada a mano | 41 / 48 | 40 / 48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 9,66 mil millones de parametros, en BF16 se necesitan aproximadamente 19,3 GB solo para pesos, y en cuantizacion de 8 bits alrededor de 9,7 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: el autor probo el checkpoint en Apple Silicon (MPS) con PyTorch 2.15 en BF16; para CUDA no se especifican modelos concretos. Por tamano, cabria en A100 40 GB, H100 y RTX 4090 (24 GB) en cuantizacion de 8 bits o inferior.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en cuantizacion de 8 bits; en BF16 completo requiere mas de 19 GB solo de pesos.
- Opciones de despliegue: Transformers 5.18.0 con `trust_remote_code=True`; el autor no ha probado vLLM, SGLang ni LightLLM con este checkpoint y remite a la model card original para configuraciones CUDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SenseNova-Loop-9B-Uncensored-SFT | 9,66 B | no disponible | Apache 2.0 | Derivado SFT sin rechazos, multimodal, thinking mode |
| sensenova/SenseNova-Loop-9B (base) | 9,66 B | no disponible | Apache 2.0 | Modelo original con rechazos; misma arquitectura |
| Alternativas de 9B sin censura | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo no rechaza solicitudes que el original rechazaria; su uso debe ajustarse a la legalidad vigente y a principios de uso responsable.
- El autor recomienda usar thinking mode desactivado (`enable_thinking=False`) y cuantizacion de 8 bits o superior; no se detallan los efectos de cuantizaciones mas agresivas.
- La capa MTP incluida no fue reentrenada y el codigo de Transformers la ignora; no se ha probado decodificacion especulativa con este checkpoint ni su tasa de aceptacion.
- Solo se soportan ingles y chino; no hay datos sobre otros idiomas.
- No se ha validado en vLLM, SGLang ni LightLLM; el despliegue en produccion con estos motores queda sin verificar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero presente como en cualquier modelo de lenguaje.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero la eliminacion de rechazos puede implicar riesgos legales y reputacionales en aplicaciones publicas.
- El conjunto de evaluacion es pequeno y propio del autor; los resultados no equivalen a benchmarks estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Modelo draft DFlash2: https://huggingface.co/sensenova/SenseNova-Loop-9B-DFlash2
- README en chino: https://huggingface.co/NeosQ/SenseNova-Loop-9B-Uncensored-SFT/blob/main/README_CN.md
