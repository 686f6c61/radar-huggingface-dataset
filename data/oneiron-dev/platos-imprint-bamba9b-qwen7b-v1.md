# oneiron-dev/platos-imprint-bamba9b-qwen7b-v1

## Resumen

`platos-imprint-bamba9b-qwen7b-v1` es un artefacto de investigacion publicado por oneiron-dev que contiene puentes de estado oculto (hidden-state bridges) entre dos arquitecturas muy distintas: Bamba-9B-v2 de IBM (hibrido Mamba-2 + atencion) y Qwen2.5-7B de Alibaba (Transformer). Un puente es un mapa lineal, ajustado mediante Procrustes y ridge SVD, que transforma el estado oculto de un hecho en un modelo al espacio latente del otro.

No es un modelo generativo: no se puede cargar para inferencia de texto. El repositorio (3,2 GB) contiene las matrices de los puentes, su configuracion, un fichero de resultados y un loader minimo (`platos_imprint_load`). Su interes reside en la interpretabilidad mecanistica y en la transferencia de conocimiento entre familias de modelos: sirve para estudiar si un SSM y un Transformer representan los mismos hechos en subespacios linealmente alineables.

El trabajo acompania pruebas de "imprinting" de pesos: escribir un hecho directamente en los pesos de un modelo y comprobar si el otro modelo, descargado, puede recuperarlo. Los resultados son preliminares y estan limitados a completados de un solo token en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo. Puentes lineales entre Mamba-2/atencion hibrido (Bamba-9B-v2) y Transformer (Qwen2.5-7B) |
| Parametros totales | No disponible (artefacto de mapas lineales; Bamba-9B-v2 ~9B, Qwen2.5-7B ~7,6B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (heredada de los modelos base si se usan; no se documenta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (solo pruebas de hechos en CounterFact, un token) |
| Licencia | Apache-2.0 |
| Formato de pesos | `trajectory_bridges.safetensors` (safetensors) + configuracion y JSON de resultados |

## Arquitectura y entrenamiento

El repositorio exporta familias de mapas lineales entre los estados ocultos de Bamba-9B-v2 (29 capas Mamba-2 y 3 de atencion, ancho 4096) y Qwen2.5-7B (28 capas, ancho 3584), indexadas por capa y por sitio de extraccion (`subj`, entre otros). El ajuste emplea Procrustes con blanqueado/deflacion, ridge SVD con mascaras y variantes de preservacion del pico nativo ("keep spike"); no hay entrenamiento en el sentido habitual de fine-tuning.

Los puentes se evaluaron con datos sellados de CounterFact (buckets 70..99) frente a 533 anclas de entrenamiento disjuntas, sin solapamiento con test, y con control nulo de derangement estricto. Los resultados muestran que las transferencias son muy superiores al control pero asimetricas; la direccion Bamba->Qwen funciona mejor pese a que los tokenizadores difieren. Las pruebas de inscripcion de pesos (SSM write, MLP + PAS, NIAH, KDBR) acompañan al release, aunque el codigo de escritura/borrado no esta incluido: los usuarios deben aportar su propio codigo para leer estados ocultos y reproducir los experimentos.

## Capacidades

- No genera texto ni ejecuta inferencia: es un conjunto de matrices lineales y un loader.
- Transforma estados ocultos entre Bamba-9B-v2 y Qwen2.5-7B en ambas direcciones (`b2q`, `q2b`) por capa y sitio.
- Soporte de transferencia de hechos entre arquitecturas con CKA 0,0568 y precision de transferencia online de 81,7% (Bamba->Qwen) y 61,7%-72,5% (Qwen->Bamba) frente a 0,0%-0,8% del control aleatorio.
- Permite experimentos de edicion de modelos (imprinting) y borrado, si el usuario aporta el codigo.
- No soporta tool calling, agentes, vision, audio, ni modo de razonamiento: no aplica.
- Solo validado con completados en ingles de un token (CounterFact); no probado en chat ni respuestas largas.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: comparar como un SSM hibrido y un Transformer representan el mismo hecho latente y medir alineacion via CKA y transferencia lineal.
- Estudio de alineacion de espacios latentes entre familias arquitectonicas: usar los puentes como benchmark cuantitativo (81,7% vs 0,0% nulo) para validar tecnicas de Procrustes o ridge.
- Evaluacion de metodos de edicion de modelos: aplicar imprinting de pesos en Bamba o Qwen y medir retencion (51,0%/48,0% en Bamba; 77,0% en Qwen) y generalizacion a parafrasis (baseline 35,5%).
- Analisis de robustez y fidelidad de transferencia: verificar si los puentes conservan el pico nativo ("keep spike" sube Qwen->Bamba de 61,7% a 72,5%) o si la deflacion degrada la precision.
- Ingenieria de reliance en estudios de tokenizadores cruzados: cuantificar cuanto limita la discrepancia de tokenizadores la transferencia de hechos entre modelos.
- Docencia y divulgacion sobre representaciones lineales en LLM/SSM: el loader minimo (solo envia tensores aleatorios para comprobar formas) sirve como ejemplo didactico reproducible.
- Punto de partida para publicar nuevas tecnicas de puentes entre arquitecturas alineando per capas y test con su propio pipeline.

## Benchmarks y rendimiento

Tabla de resultados publicados en la model card (evaluacion en CounterFact, buckets sellados 70..99):

| Direccion y mapa | Precision | Notas |
|---|---:|---|
| Bamba-9B-v2 -> Qwen2.5-7B (Procrustes blanqueado) | 81,7% | 98/120; tokenizadores distintos |
| Bamba-9B-v2 -> Qwen2.5-7B (control aleatorio) | 0,0% | 0/120 |
| Qwen2.5-7B -> Bamba-9B-v2 (Procrustes deflado, enmascarado) | 61,7% | 74/120; familia `q2b` exportada |
| Qwen2.5-7B -> Bamba-9B-v2 (SVD ridge, enmascarado) | 63,3% | 76/120 |
| Qwen2.5-7B -> Bamba-9B-v2 (Procrustes deflado, keep spike) | 70,0% | 84/120 |
| Qwen2.5-7B -> Bamba-9B-v2 (SVD ridge, keep spike) | 72,5% | 87/120 |
| Qwen2.5-7B -> Bamba-9B-v2 (control aleatorio) | 0,8% | 1/120 |

Resultados adicionales de imprinting (donor-OFF): Bamba 51,0% (SSM) y 48,0% (MLP + PAS), NIAH 100,0%; Qwen 77,0%; baseline de parafrasis 35,5%; KDBR de canal unico frente a divergencia conjunta 0,0% (ratio 38,4). CKA reportada: 0,0568.

## Requisitos de hardware

- Descarga del artefacto: 3,2 GB (puentes y loader). No requiere VRAM por si solo.
- Para ejecutar los experimentos reales se necesita cargar ambos modelos base: Bamba-9B-v2 (~9B) y Qwen2.5-7B (~7,6B) en BF16, lo que exige del orden de 18-35 GB de VRAM o mas segun cuantizacion y overhead.
- GPU recomendadas: A100 40/80 GB, H100 para pruebas conjuntas de ambos modelos; RTX 4090 24 GB puede cargar Qwen2.5-7B cuantizado y Bamba-9B-v2 solo con cuantizacion agresiva o descarga parcial.
- Opciones de despliegue: no es un servidor de inferencia; el enlace `platos_imprint_load` se integra en Python/PyTorch. La codificacion de estados ocultos puede usar vLLM, llama.cpp o transformers si se necesita soporte de los modelos base.
- Latencia y throughput: no disponibles (no aplica al artefacto).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| platos-imprint-bamba9b-qwen7b-v1 | Puentes lineales | No aplica (mapas 3584 <-> 4096) | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| platos-imprint-mistral-qwen7b-v1 | Edicion de pesos lista para cargar y borrar | No aplica (edita modelos 7B) | No disponible | No disponible en la informacion | Hugging Face |
| Bamba-9B-v2 (IBM) | Hibrido Mamba-2 + atencion | ~9B | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Qwen2.5-7B | Transformer | ~7,6B | No disponible en la informacion | No disponible en la informacion | Hugging Face |

La comparativa relevante es con otras tecnicas de alineacion de representaciones (Procrustes, CKA, model stitching), pero no se aportan referencias cuantitativas de esos metodos en esta informacion; indicar "no disponible".

## Limitaciones y advertencias

- No es un modelo para produccion: no realiza inferencia de texto ni soporta chat; el ejemplo incluido solo pasa numeros aleatorios para verificar formas.
- Evaluacion restringida a completados de un solo token en ingles (CounterFact); resultados en chat, respuestas largas, otros idiomas o dominios no son conocidos.
- Asimetria notable entre direcciones (81,7% frente a 61,7-72,5%) y sensibilidad a la variante de mapa (keep spike mejora ~11 puntos).
- Los tokenizadores difieren entre Bamba y Qwen, lo que anade una fuente de error no cuantificada por separado.
- El codigo para escribir y borrar hechos no esta en el repositorio; cualquier prueba de imprinting debe aportarse por el usuario.
- La edicion en Bamba apenas generaliza a parafrasis (baseline 35,5%) y el metodo de borrado falla en Qwen (77,0% retencion).
- Licencia Apache-2.0, pero se recomienda revisar las licencias y terminos de Bamba-9B-v2 y Qwen2.5-7B antes de uso comercial de los modelos base.
- Riesgo de sesgos y alucinacion: no documentado por el autor; el artefacto hereda los de los modelos base si se combinan.
- Es un release con 0 descargas y 0 likes: sin validacion externa ni revision por pares.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-bamba9b-qwen7b-v1
- JSON de release: https://huggingface.co/oneiron-dev/platos-imprint-bamba9b-qwen7b-v1/resolve/main/oneiron-release.json
- Modelo base Bamba-9B-v2: https://huggingface.co/ibm-ai-platform/Bamba-9B-v2
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Release hermano: https://huggingface.co/oneiron-dev/platos-imprint-mistral-qwen7b-v1
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
