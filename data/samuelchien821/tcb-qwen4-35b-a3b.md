# SamuelChien821/tcb-qwen4-35b-a3b

## Resumen

TCB-Qwen4-35B-A3B es un adaptador LoRA de PEFT (rango 16, alpha 32) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con unos 3.000 millones activos. Lo publica el usuario SamuelChien821 en Hugging Face y su objetivo es especializar el modelo en tareas de obra publica y construccion del benchmark Taiwan Construction Bench (TCB).

El entrenamiento combina un SFT de arranque en frio sobre el split privado de 450 tareas de TCB y una fase posterior de RLVR online con GSPO/GRPO (DAPO Clip-Higher, ventajas centradas de Dr. GRPO y KL contra una referencia SFT congelada). El adaptador solo modifica las 24 capas superiores, abarcando atencion dispersa, Gated DeltaNet y el MLP de expertos compartidos.

Su relevancia radica en que documenta una mejora medible sobre el modelo base en el split publico retenido (N=80): la validez de JSON pasa del 41,2% al 100% y la puntuacion determinista media del 13,5% al 53,2%, con un coste de computo de una sola GPU H200 durante 62,2 minutos. No obstante, el Strict Pass@1 sigue siendo muy bajo (3,8%), lo que lo convierte en un caso de estudio de RLVR en un dominio muy especifico mas que en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion dispersa + Gated DeltaNet + MLP de expertos compartidos (heredada de Qwen4-35B-A3B); adaptador PEFT LoRA en las 24 capas superiores |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | Aproximadamente 3.000 millones (modelo base, segun el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base es compatible con cuantizaciones estandar (no especificadas en la informacion) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT) |

Detalles adicionales del adaptador: rango LoRA r=16, alpha=32; capas objetivo: 24 capas superiores (atencion dispersa + Gated DeltaNet + MLP de expertos compartidos); libreria: `peft`. Tamano del repositorio: 0,0 GB (pesos del adaptador). El modelo base declarado es `Qwen/Qwen4-35B-A3B`.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con arquitectura hibrida que combina atencion dispersa, Gated DeltaNet (mecanismo de estado lineal) y un MLP de expertos compartidos. El LoRA tiene rango 16 y alpha 32 y actua exclusivamente sobre las 24 capas superiores, modificando los tres componentes citados.

El proceso de entrenamiento tiene dos fases: primero un SFT privado de arranque en frio (600 filas) sobre el split privado SHA-disjoint de 450 tareas de Taiwan Construction Bench, sin solapamiento con el split publico; despues un RLVR online con GSPO/GRPO de 300 prompts, usando DAPO Clip-Higher con rango [0.20, 0.28], ventajas centradas de Dr. GRPO y KL contra una LoRA `sft_ref` congelada con coste cero de VRAM. Todo el computo se ejecuto en una NVIDIA H200 en RunPod (5,48 USD, 62,2 minutos). El autor publica un certificado de contaminacion cero: cero tareas o prompts publicos en el SFT y en el GSPO online.

## Capacidades

- Generacion de texto estructurado en JSON para tareas de construccion y obra publica, segun el dominio de TCB.
- Razonamiento especializado en normativa y calculos de obra publica taiwanesa, evaluado en el benchmark Taiwan Construction Bench.
- Razonamiento de varios pasos mediante RLVR con verificacion por recompensa (GSPO/GRPO).
- Hereda las capacidades del modelo base Qwen4-35B-A3B (generacion de texto, codigo, matematicas, tool calling y agentes segun las especificaciones del base), aunque no se documentan en la model card.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades adicionales del adaptador: no disponibles.

## Casos de uso

- Extraccion estructurada de datos de licitaciones y pliegos: el adaptador eleva la validez de JSON del 41,2% del base al 100% en el split publico de TCB, lo que lo hace adecuado para pipelines que necesitan respuestas parseables en automatizacion de documentacion de obra publica.
- Asistencia en redaccion tecnica de construccion: el modelo se entrena sobre tareas de TCB, por lo que puede usarse como asistente de consulta sobre textos tecnicos y normativa taiwanesa antes de pasar a revision humana.
- Investigacion en RLVR y post-entrenamiento: sirve como referencia reproducible para estudiar GSPO/GRPO con LoRA en modelos MoE, dado que el autor detalla hiperparametros, costes y certificado de contaminacion.
- Ajuste de modelo base para dominios regulatorios: la misma receta (SFT privado + GSPO online con LoRA en capas superiores) se puede trasladar a otros dominios con verificacion programatica de respuestas.
- Evaluacion de benchmarks sectoriales en construccion: se puede usar para comparar soluciones basadas en Qwen4 frente a alternativas en tareas de obra publica, con metricas de validez JSON y puntuacion determinista.
- Filtrado y clasificacion previa de consultas: el alto porcentaje de JSON valido permite integrarlo en etapas de preprocesado que requieran salida estructurada antes de un revisor humano.
- Prototipado en entornos con GPU consumer: al ser un adaptador LoRA de 0,0 GB, el despliegue del adaptador sobre el base cuantizado permite pruebas rapidas; la produccion real, no obstante, queda limitada por el Strict Pass@1 del 3,8%.

## Benchmarks y rendimiento

Resultados del split publico retenido (N=80, 40 View A + 40 View B, las 8 alas del benchmark):

| Brazo del modelo | JSON valido | Puntuacion determinista media | Strict Pass@1 | View A Strict | View B contrafactual |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B base | 41,2% | 13,5% | 0,0% (0/80) | 0,0% | 0,0% |
| TCB-Qwen4-35B-A3B-SFT (LoRA SFT privada) | 100,0% | 46,2% | 0,0% (0/80) | 0,0% | 0,0% |
| TCB-Qwen4-35B-A3B-GSPO (GSPO/RLVR online) | 100,0% | 53,2% | 3,8% (3/80) | 7,5% | 0,0% |

- Elevacion base a GSPO: +3,8 pp en Strict Pass@1 y +39,8 pp en puntuacion determinista media; test de signos emparejado exacto p = 0,250000.
- Computo: 1x NVIDIA H200 en RunPod, 5,48 USD, 62,2 minutos.
- No se publican benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,0 GB en el repositorio; el modelo base Qwen4-35B-A3B de 35.000 millones de parametros totales requiere cuantizacion o decodificacion en multiples GPU para inferencia completa. No se publica estimacion de VRAM concreta.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200; para el modelo base de 35B se recomiendan soluciones multi-GPU (H100, H200, A100 80 GB) si se ejecuta sin cuantizar.
- GPU consumer: no se especifica compatibilidad; con cuantizacion agresiva de un MoE de 35B (3B activos) puede ser viable en tarjetas de 24 GB como la RTX 4090, pero no hay datos confirmados en la informacion.
- Opciones de despliegue: el adaptador se distribuye en formato PEFT (`peft`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en TCB (Strict Pass@1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Qwen/Qwen4-35B-A3B base | 35B (3B activos) | No disponible | 0,0% | No disponible | Hugging Face |
| TCB-Qwen4-35B-A3B-SFT | 35B (adaptador LoRA) | No disponible | 0,0% | MIT | Hugging Face |
| TCB-Qwen4-35B-A3B-GSPO | 35B (adaptador LoRA) | No disponible | 3,8% | MIT | Hugging Face |

No se dispone de comparativas con modelos de terceros en el dominio de TCB ni datos de contexto en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento estricto sigue siendo bajo: Strict Pass@1 del 3,8% (3/80), con 0,0% en la View B contrafactual y p = 0,250000 en el test de signos, por lo que la mejora no es estadisticamente significativa y el modelo no es apto para produccion sin revision humana.
- La puntuacion determinista media del 53,2% indica que casi la mitad de las respuestas no supera la evaluacion determinista.
- Especializacion muy estrecha: el adaptador solo ha visto el dominio de Taiwan Construction Bench (split privado de 450 tareas de obra publica taiwanesa); fuera de ese dominio su comportamiento degradado no esta documentado.
- Riesgo de alucinacion en respuestas tecnicas y normativas: al ser un adaptador de dominio pequeno, no se garantiza la fidelidad de las cifras y referencias regulatorias.
- Sesgo de idioma y region: los idiomas no se declaran; el benchmark es local a Taiwan, lo que puede introducir sesgo regional en las respuestas.
- Licencia MIT segun los tags, aunque la model card no detalla restricciones adicionales ni obligaciones de atribucion; verificar el repositorio antes de uso comercial.
- El repositorio es un adaptador PEFT: requiere cargar Qwen/Qwen4-35B-A3B como base, con el coste de hardware y almacenamiento que implica.
- Descargas y likes en 0 y repositorio de 0,0 GB: el modelo no tiene aun uso comunitario documentado ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SamuelChien821/tcb-qwen4-35b-a3b
- Portal y informe tecnico (27 paginas): https://blobfish.ai/tcb
- Repositorio del benchmark (Harbor 1.0): https://github.com/blobfishai/taiwan-construction-bench
