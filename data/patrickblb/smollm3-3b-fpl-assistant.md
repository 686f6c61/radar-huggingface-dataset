# PatrickBLB/smollm3-3b-fpl-assistant

## Resumen

SmolLM3-3B FPL assistant es un ajuste fino del modelo base HuggingFaceTB/SmolLM3-3B, desarrollado por el usuario PatrickBLB, orientado a dos tareas concretas dentro del ecosistema de Fantasy Premier League (FPL): la busqueda de jugadores mediante consultas en lenguaje natural y el asesoramiento de transferencias a partir de una plantilla en formato JSON. El modelo resuelve el problema de traducir preguntas abiertas de un usuario sobre futbol fantasy a consultas estructuradas ejecutables, y de decidir movimientos de fichajes con razonamiento multi-paso sobre datos reales de la temporada 2026-27.

Tecnicamente es un transformer denso de 3.075.098.624 parametros (aproximadamente 3B) con una ventana de contexto heredada de SmolLM3, entrenado en dos rondas de LoRA fusionadas en los pesos finales: una primera QLoRA para la tarea de busqueda (5.032 preguntas verificadas) y una segunda LoRA mediante destilacion fuerte-a-debil desde un profesor de gran tamano (`nvidia/nemotron-3.5-super-vl-120b-a12b`) para la tarea de asesoramiento. El resultado es un unico conjunto de pesos en bf16 donde el system prompt selecciona la tarea, sin necesidad de cargar adaptadores ni cambiar de modelo.

Su relevancia actual radica en que demuestra un patron de destilacion agentica aplicada a un dominio vertical muy especifico con recursos limitados (entrenamiento en 2x T4 de Kaggle), alcanzando un 99,1% de exact match en la tarea de busqueda y una ganancia de +6,84 puntos por equipo en tres jornadas frente a no hacer transferencias. Es un caso practico de como un modelo pequeno puede especializarse con trazas de profesor y verificacion programatica de decisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base SmolLM3-3B), con dos LoRA fusionadas |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de SmolLM3-3B) |
| Tipos de cuantizacion | bf16 en los pesos publicados; el entrenamiento Task 1 uso QLoRA 4-bit MLX; compatible con cuantizacion posterior via herramientas estandar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, dos shards, ~6,2 GB); cargable en transformers y mlx-lm |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un transformer denso de aproximadamente 3B parametros. Sobre esa base se aplicaron dos rondas de ajuste con LoRA que posteriormente se fusionaron en los pesos: la primera, QLoRA con mlx-lm sobre una version 4-bit MLX, usando 5.032 preguntas escritas por profesor y verificadas por retroceso; el adaptador resultante se fusiono y se desconecto a bf16, sirviendo como punto de partida para la segunda ronda. La segunda ronda consistio en destilacion fuerte-a-debil off-policy y a nivel de secuencia: un profesor grande (`nvidia/nemotron-3.5-super-vl-120b-a12b`) genero trazas agenticas completas (razonamiento, busquedas y decision) sobre plantillas reales, y el estudiante aprendio a reproducir ese texto. Al no accederse a los logits del profesor (uso via API), no hay destilacion a nivel de distribucion.

Los datos de la tarea 2 provienen de 5.000 mánagers muestreados al azar de la liga general de FPL 2026-27, con entradas point-in-time calculadas solo hasta el deadline de cada jornada. El split es por jornada: entrenamiento en GW2-6, validacion con el 5% de mánagers de esas mismas jornadas y test en GW7-8. Las etiquetas pasan por un veto retrospectivo: una transferencia solo se conserva si sus puntos reales en las tres jornadas siguientes superan en al menos 2 puntos por transferencia a no hacer nada; en caso contrario se usa la decision de hold del profesor. La LoRA de la tarea 2 se entreno con r=16, alpha=32, dropout 0,05 sobre `q,k,v,o,gate,up,down_proj` en las 36 capas, AdamW con lr 1e-4, cosine con 5% warmup, batch 1 con acumulacion 8, 1,63 epocas (501 de 614 updates) en 2x T4 con fp16 y gradient checkpointing, mezclando 0,3 ejemplos de tarea 1 por traza de tarea 2 para evitar olvido catastrofico.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominio FPL.
- Traduccion de preguntas en lenguaje natural a una unica llamada de herramienta `run_query` (text-to-query), con rechazo breve cuando la consulta no es resoluble.
- Razonamiento agentico multi-paso con modo thinking (etiquetas think) en la tarea de asesoramiento de transferencias.
- Tool calling: ejecuta busquedas mediante `run_query`, entre 3 y 6 busquedas obligatorias (hasta 8 con 3 o mas transferencias libres).
- Toma de decisiones estructuradas: emite un JSON de decision con hold o entre 1 y `free_transfers` transferencias.
- Razonamiento sobre datos tabulares de futbol: forma, minutos, titularidades, xGI, porterias a cero, xGC por 90, calendario y FDR.
- Modo dual mediante system prompt: `/no_think` de un solo turno para busqueda, `/think` agentico para asesoramiento.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles en este ajuste.

## Casos de uso

- Asistente de busqueda de jugadores en FPL: el modelo recibe una pregunta como "delanteros con buen calendario y menos de 7 millones" y devuelve una llamada `run_query` ejecutable, lo que permite integrarlo en un chat de aplicacion movil o web con 99,1% de exact match en el conjunto de test de 580 preguntas.
- Motor de recomendacion de transferencias en una app de fantasy: dado el JSON de plantilla, banco y transferencias libres en el deadline, el modelo razona y decide hold o hasta `free_transfers` movimientos, con una ganancia medida de +6,84 puntos por equipo en tres jornadas frente a no actuar.
- Automatizacion de agentes para ligas privadas: el modelo puede ejecutar el bucle agentico de busquedas y decision dentro de un orquestador que valide legalidad (posiciones, presupuesto, limite de clubes) antes de aplicar los cambios.
- Analisis pre-deadline por lotes: procesar las plantillas de todos los participantes de una liga en la ventana previa a cada jornada y generar informes de decisiones, aprovechando que el modelo cabe en hardware de consumo.
- Prototipado de asistentes verticales con destilacion: sirve como referencia reproducible para equipos que quieran destilar trazas de un profesor grande a un modelo de 3B en un dominio con verificacion programatica, usando el esquema de prompts y herramientas publicado.
- Educacion y evaluacion de estrategias: comparar las decisiones del modelo con las de mánagers reales o con el profesor para estudiar sesgos y calidad de razonamiento en un entorno controlado con splits por jornada.
- Integracion en pipelines de CI/CD para validacion de herramientas: los esquemas `run_query_task1.json` y `run_query_task2.json` permiten probar de forma automatica que las llamadas generadas son validas antes de desplegar cambios en el backend.

## Benchmarks y rendimiento

| Tarea / metrica | Resultado | Referencia |
|---|---|---|
| Task 1: exact match en 580 preguntas de test | 99,1% (modelo fusionado) | Adaptador Task 1 solo: 95,7% |
| Task 2: ganancia de puntos por equipo en 3 GW (200 equipos reales held-out) | +6,84 | Mánagers reales: +2,65; profesor: +5,59 en los primeros 100 |
| Validacion Task 2 (loss) | 0,444 tras epoca 1; 0,418 en update 501 | Inicial: 2,21 |
| Validacion Task 1 (loss) | 0,017 estable durante el entrenamiento Task 2 | – |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los pesos ocupan aproximadamente 6,2 GB, por lo que se necesitan alrededor de 8-10 GB de VRAM contando cache KV y overhead; en cuantizacion 4-bit el peso baja a unos 1,8-2 GB y cabe en GPUs de 4-6 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090 o RTX 3090 para inferencia local en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion 4-bit, en GPUs de 6-8 GB como RTX 3060 o similares.
- Opciones de despliegue: transformers (libreria declarada), mlx-lm (soporte explicito del autor), y herramientas estandar compatibles con safetensors como vLLM, TGI o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B FPL assistant | 3,08B | no disponible | FPL: busqueda y transferencias | apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM3-3B (base) | ~3B | no disponible | Proposito general, multilingue | apache-2.0 | Hugging Face |
| PatrickBLB/smollm3-3b-fpl-query (adaptador previo) | ~3B + LoRA | no disponible | Solo busqueda de jugadores FPL | apache-2.0 | Hugging Face (historico del repo) |

La comparativa con modelos generalistas de 3B en tareas FPL no esta disponible, ya que no se han publicado evaluaciones de esos modelos en este dominio en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Dominio muy restringido: fuera de preguntas y decisiones de Fantasy Premier League, la calidad esperada decae respecto al modelo base.
- Riesgo de alucinacion en nombres de jugadores o cifras no soportadas por la herramienta; el autor mitiga esto con verificacion programatica en el bucle de inferencia, que el integrador debe replicar.
- La destilacion es off-policy y a nivel de secuencia, sin acceso a logits del profesor; esto limita la fidelidad de la distribucion aprendida.
- El conjunto de evaluacion de la tarea 2 es pequeno (200 equipos reales, con el profesor medido solo en los primeros 100), por lo que la ventaja de +6,84 puntos tiene incertidumbre no cuantificada en la informacion disponible.
- Los datos de entrenamiento provienen de la temporada 2026-27; el rendimiento puede degradarse en temporadas posteriores si cambian las reglas, los precios o la distribucion de jugadores.
- Licencia apache-2.0 permite uso comercial, pero el modelo base SmolLM3-3B y las dependencias de terceros deben verificarse por separado.
- No se declaran sesgos especificos; al operar sobre datos de mánagers reales anonimizados, no se almacenan nombres, pero persiste el riesgo de reproducir patrones de juego suboptimos del profesor.
- El modo thinking requiere gestionar las etiquetas think en el parseo de la salida; un parseo incorrecto puede romper el bucle agentico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PatrickBLB/smollm3-3b-fpl-assistant
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Adaptador previo de la tarea 1: https://huggingface.co/PatrickBLB/smollm3-3b-fpl-query
- Prompts de sistema: `prompts/task1_system.txt` y `prompts/task2_system.txt` (en el repositorio del modelo)
- Esquemas de herramientas: `tools/run_query_task1.json` y `tools/run_query_task2.json` (en el repositorio del modelo)
- Profesor de destilacion: https://huggingface.co/nvidia/nemotron-3.5-super-vl-120b-a12b
