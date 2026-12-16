# shivrajgurjar/alokgen1making

## Resumen

Alok-Gen1 (repositorio `alokgen1making`, publicado por el usuario shivrajgurjar) es un proyecto de modelo de lenguaje en desarrollo activo que se presenta como un hibrido de atencion lineal y atencion clasica: una arquitectura "3:1 Hybrid Looped Gated DeltaNet-2 + GQA Attention" con contexto declarado de 1M tokens, entrenamiento bilingue ingles-hindi, modo unico de razonamiento extendido ("Max-Thinking") y decodificacion especulativa MTP-3 integrada. El autor lo describe como una conversion y destilacion hibrida entre arquitecturas con atribucion a los pesos abiertos Apache-2.0 de Nanbeige (Nanbeige4.3-3B y Nanbeige4.3-33B).

El repositorio funciona como registro de ingenieria y relevo de checkpoints, no como una release de pesos utilizable. Segun la propia model card, el proyecto se encuentra en "Phase 0 Complete (Hardware, Repo & Backbone Recon)", con un presupuesto estricto de 2.00B tokens de entrenamiento del que se han consumido 0.00B. Es decir, no hay evidencia de entrenamiento ejecutado ni de pesos publicados.

Su relevancia ahora es limitada: se trata de un anuncio de arquitectura y plan de entrenamiento, no de un modelo evaluable. Resulta interesante como propuesta tecnica (hibridacion DeltaNet/GQA con bucle de capas y MTP-3), pero cualquier evaluacion de capacidades, rendimiento o calidad queda pendiente de que existan checkpoints reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida 3:1 de Gated DeltaNet-2 (atencion lineal) + GQA Attention, con looped transformer |
| Parametros totales | No disponible (el autor cita como base Nanbeige4.3-3B y Nanbeige4.3-33B, sin concretar el tamano objetivo) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | 1M tokens (declarado en la model card, no verificado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles e hindi (segun tags y descripcion) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (no hay pesos publicados) |

## Arquitectura y entrenamiento

La arquitectura propuesta combina dos mecanismos de atencion en proporcion 3:1: por cada tres capas de Gated DeltaNet-2 (una atencion lineal con estado recurrente y compuertas, en la familia de DeltaNet) se intercala una capa de atencion GQA clasica. Sobre esa columna se aplica un esquema de "looped transformer", es decir, reutilizacion iterativa de bloques de capas para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El proyecto anade ademas un modo unico de razonamiento extendido ("Max-Thinking") y decodificacion especulativa MTP-3 (multi-token prediction con tres tokens por paso) integrada en el propio modelo.

El plan de entrenamiento declara un presupuesto estricto de 2.00B tokens, con 0.00B consumidos en el momento de la publicacion de la model card. No se detalla la composicion del dataset, ni si hay fases de RLHF, DPO u otro ajuste por preferencias. La model card menciona que la conversion hibrida y la destilacion se realizan con atribucion a pesos abiertos Apache-2.0 de Nanbeige (Nanbeige4.3-3B y Nanbeige4.3-33B), lo que sugiere que el punto de partida serian esos modelos, aunque no se especifica el procedimiento exacto de conversion ni de destilacion.

## Capacidades

No hay pesos publicados, por lo que las capacidades son las declaradas en el diseno y no estan verificadas empiricamente:

- Generacion de texto en ingles e hindi, segun los idiomas declarados.
- Modo de razonamiento extendido unico ("Max-Thinking"), planteado como un unico modo de pensamiento sin variantes configurables.
- Decodificacion especulativa MTP-3 integrada, orientada a reducir latencia en inferencia.
- Contexto largo declarado de hasta 1M tokens, apoyado en la mezcla de atencion lineal y GQA.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues mas alla de ingles e hindi: no disponibles.

## Casos de uso

Los siguientes escenarios son hipoteticos y dependen de que el proyecto publique checkpoints funcionales:

- Procesamiento de documentos extensos en hindi e ingles: el contexto declarado de 1M tokens permitiria analizar contratos, expedientes o manuales tecnicos completos sin troceado agresivo, con la ventaja de que la atencion lineal reduce el coste cuadratico frente a un transformer denso.
- Asistencia bilingue para mercados de India: un modelo con ingles e hindi nativos cubriria atencion al cliente, soporte tecnico y traduccion en un unico sistema, evitando el uso de dos modelos separados.
- Razonamiento con presupuesto de computo controlado: el modo unico "Max-Thinking" simplifica la operativa en produccion al no requerir seleccion dinamica de profundidad de razonamiento.
- Inferencia de baja latencia en servidores: la decodificacion especulativa MTP-3 permitiria generar varios tokens por paso de verificacion, reduciendo el tiempo por token en despliegues con GPU modestas.
- Investigacion sobre arquitecturas hibridas: el repositorio sirve como referencia reproducible de la mezcla 3:1 DeltaNet-2/GQA con looped transformer y presupuesto de tokens acotado.
- Destilacion y adaptacion sobre modelos Nanbeige: al partir de pesos Apache-2.0 de Nanbeige, el proyecto podria reutilizarse como receta de conversion hibrida para otros equipos con necesidades de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y el proyecto se encuentra en fase 0 sin entrenamiento ejecutado (0.00B de 2.00B tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no existir pesos publicados ni tamano concreto, no es posible estimar requisitos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el proyecto no publica pesos ni integraciones.
- Latencia y throughput: no disponible. La decodificacion especulativa MTP-3 se plantea como mejora de latencia, pero no hay mediciones.

## Comparativa con modelos similares

La comparativa se realiza frente a los modelos que el propio autor cita como base de atribucion, ya que no hay datos de Alok-Gen1 para comparar rendimiento.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alok-Gen1 | No disponible | 1M (declarado) | Hibrida 3:1 DeltaNet-2 + GQA, looped | Apache-2.0 | Sin pesos publicados (fase 0) |
| Nanbeige4.3-3B | 3B (segun nombre) | No disponible | No disponible | Apache-2.0 (segun atribucion) | Pesos abiertos |
| Nanbeige4.3-33B | 33B (segun nombre) | No disponible | No disponible | Apache-2.0 (segun atribucion) | Pesos abiertos |

No se dispone de datos de rendimiento de ninguno de los tres modelos en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El modelo no tiene pesos publicados: el repositorio es un registro de desarrollo en fase 0, con 0.00B de 2.00B tokens de entrenamiento consumidos. No es utilizable en produccion.
- El contexto de 1M tokens es una declaracion de diseno, no una capacidad verificada.
- La arquitectura hibrida con looped transformer y MTP-3 no cuenta con evaluaciones publicadas que respalden su calidad o su eficiencia real.
- Sesgos conocidos: no disponible; al no haber entrenamiento ejecutado ni evaluaciones, no se puede caracterizar el comportamiento del modelo.
- Riesgo de alucinacion: no evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la atribucion a pesos de Nanbeige implica que cualquier redistribucion debe respetar tambien las condiciones de esos modelos.
- El autor no detalla la composicion del dataset ni si habra fases de RLHF o DPO, lo que deja abiertas incognitas sobre alineacion y seguridad.
- Cualquier uso en produccion debe posponerse hasta que existan checkpoints, evaluaciones y documentacion de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shivrajgurjar/alokgen1making
- Nanbeige4.3-3B (referencia de atribucion): https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Nanbeige4.3-33B (referencia de atribucion): https://huggingface.co/Nanbeige/Nanbeige4.3-33B
