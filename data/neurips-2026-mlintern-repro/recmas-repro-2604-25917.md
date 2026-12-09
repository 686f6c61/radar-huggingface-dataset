# Neurips-2026-MLIntern-Repro/recmas-repro-2604.25917

## Resumen

recmas-repro-2604.25917 es un artefacto de reproduccion cientifica publicado en Hugging Face por el grupo Neurips-2026-MLIntern-Repro, no un modelo de lenguaje entrenado para uso general. Contiene los pesos y los resultados de un experimento disenado para falsar la afirmacion principal del articulo Recursive Multi-Agent Systems (arXiv 2604.25917), que defiende que un pipeline multiagente con enlaces latentes (RecursiveMAS) supera a la misma arquitectura comunicada en texto (Recursive-TextMAS) en MATH500 con menos tokens. El autor de esta reproduccion concluye que la ventaja de precision se invierte: el mejor resultado latente cae 17 puntos por debajo del baseline de texto, aunque la eficiencia de tokens se confirma direccionalmente.

El experimento se ejecuta a escala deliberadamente pequena: agentes de clase 1B (planificador Qwen3-1.7B, critico Llama-3.2-1B-Instruct, solucionador Qwen2.5-Math-1.5B), 300 muestras de entrenamiento del dataset s1K-1.1 y un subconjunto de 100 problemas de MATH500. El repositorio ocupa 0,4 GB e incluye los JSON de resultados con predicciones por problema, lo que permite rederivar cada cifra.

Su relevancia es metodologica: documenta un fallo de entrenamiento reproducible (amplificacion de norma ~20x en los enlaces latentes que degrada la generacion libre pese a reducir la cross-entropy con teacher forcing) y aporta una celda de control con enlaces inicializados aleatoriamente que alcanza 34,0% de precision frente al 51,0% del baseline textual. Es material de auditoria para investigadores que trabajen en sistemas multiagente con comunicacion latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multiagente Planner→Critic→Solver con modulos RecursiveLink latentes; agentes transformer de clase 1B (Qwen3-1.7B, Llama-3.2-1B-Instruct, Qwen2.5-Math-1.5B) |
| Parametros totales | No disponible como modelo unico; componentes de 1,7B + 1B + 1,5B aproximadamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el repo contiene JSON de resultados y scripts; tamano 0,4 GB) |

## Arquitectura y entrenamiento

El sistema reproduce la arquitectura del articulo: tres agentes encadenados con cierre de bucle solver→planner, donde la comunicacion entre agentes se realiza mediante modulos RecursiveLink que proyectan estados ocultos en lugar de texto. Se evaluan dos implementaciones de enlace: la descrita en el texto del paper (MLP residual simple) y la del codigo publicado por los autores (`outer_ln_res_adapter`). Cada agente ejecuta m=16 pasos latentes por ronda, con r en {1,3}.

El entrenamiento de los enlaces usa 300 muestras de s1K-1.1 math con doble bucle: interno (similitud coseno contra embeddings objetivo) y externo (cross-entropy con teacher forcing sobre respuestas doradas, acumulacion de gradiente 4, AdamW con lr 5e-4 y scheduler coseno). La evaluacion emplea los primeros 100 problemas de MATH500 con semilla 0, muestreo T=0.6 y top-p 0.95, decodificacion por lotes y limite de 2.000 tokens en la generacion final, sobre una GPU A10G por trabajo. La innovacion tecnica documentada es negativa: una auditoria de magnitudes (`smoke_iso.py`) detecta que los enlaces entrenados entran en un regimen de amplificacion de ~20x (normas de hasta 1.792 en critic→solver frente a ~1,4 de embeddings reales), y un experimento con penalizacion hinge que acota la norma no recupera la precision, lo que aisla el dano como direccional y no solo de magnitud.

## Capacidades

- Generacion de texto y razonamiento matematico a traves de los agentes subyacentes (Qwen3-1.7B, Llama-3.2-1B-Instruct, Qwen2.5-Math-1.5B).
- Comunicacion latente entre agentes con modulos RecursiveLink entrenables.
- Ejecucion de bucles multiagente con recursion r=1 y r=3 y cierre solver→planner.
- Evaluacion reproducible de MATH500 con predicciones por problema registradas en JSON.
- Scripts de diagnostico de magnitudes (`smoke_iso.py`) y de aislamiento de agentes (`smoke_agents.py`).
- No soporta tool calling, function calling, vision, audio ni modo thinking; no es un modelo de proposito general.

## Casos de uso

- Auditoria de resultados publicados: reejecutar la comparacion r=3 RecursiveMAS frente a Recursive-TextMAS sobre MATH500 para verificar o refutar la tabla 2 del articulo con predicciones por problema.
- Investigacion en comunicacion latente entre agentes: usar los scripts y JSON como base para estudiar por que las proyecciones entrenadas colapsan la generacion libre mientras reducen la cross-entropy con teacher forcing.
- Diseno de experimentos de control: la celda con enlaces de inicializacion aleatoria (34,0% de precision, 874 tokens/problema) sirve como referencia para separar el efecto de la eficiencia de tokens del de la precision.
- Estudio de fallos de entrenamiento: el regimen de amplificacion de norma (~20x, hasta 1.792) y el fallo del hinge de norma constituyen un caso documentado de disociacion entre perdida de entrenamiento y comportamiento en decodificacion.
- Reproducibilidad en ML: el repositorio ejemplifica un flujo de registro por ejecucion nombrada, con ledger y resultados versionados, reutilizable como plantilla para replicas de articulos.
- Docencia y formacion: material para cursos de evaluacion critica de articulos, mostrando como una afirmacion de +4 puntos puede invertirse a -17 puntos bajo un protocolo controlado.

## Benchmarks y rendimiento

Resultados de la reproduccion (subconjunto de 100 problemas de MATH500, semilla 0):

| Sistema | r | Precision | Tokens de texto/problema | Tiempo (s) |
|---|---|---|---|---|
| Recursive-TextMAS (baseline) | 1 | 0,550 | 1.302 | 625 |
| Recursive-TextMAS (baseline) | 3 | 0,510 | 3.765 | 1.821 |
| RecursiveMAS, enlaces entrenados (MLP del paper) | 1 | 0,000 | 1.856 | 581 |
| RecursiveMAS, enlaces entrenados (MLP del paper) | 3 | 0,000 | 1.799 | 617 |
| RecursiveMAS, enlaces entrenados + hinge de norma | 3 | 0,000 | 1.799 | 617 |
| RecursiveMAS, `outer_ln_res_adapter` del codigo del autor | 1 | 0,000 | 1.871 | 609 |
| RecursiveMAS, `outer_ln_res_adapter` del codigo del autor | 3 | 0,000 | 1.979 | 648 |
| RecursiveMAS, enlaces aleatorios (control) | 1 | 0,360 | 773 | 595 |
| RecursiveMAS, enlaces aleatorios (control) | 3 | 0,340 | 874 | 636 |

El articulo original reporta 77,8% frente a 69,1% para RecursiveMAS y Recursive-TextMAS respectivamente, con 519 frente a 3.059 tokens. La reproduccion confirma la direccion de la eficiencia de tokens (4,3x menos en la celda de control) pero invierte la ventaja de precision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los tres agentes suman aproximadamente 4,2B parametros, lo que en fp16 requiere del orden de 9-10 GB solo para pesos, mas memoria de activaciones y KV cache.
- GPU utilizadas en el experimento: una A10G por trabajo.
- Cabe en GPU de consumo: previsiblemente si en cuantizacion de 8 o 4 bits (una RTX 4090 de 24 GB o una RTX 3090 de 24 GB), aunque el repositorio no documenta configuraciones de cuantizacion.
- Opciones de despliegue: no documentadas; el experimento usa scripts propios con decodificacion por lotes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tiempos de pared registrados entre 581 y 1.821 s por ejecucion completa sobre 100 problemas en A10G.

## Comparativa con modelos similares

| Sistema | Parametros | Contexto | Precision MATH500 (100 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| recmas-repro-2604.25917 | ~4,2B agregados | No disponible | 0,340 (mejor celda latente) | Apache-2.0 | Hugging Face |
| Recursive-TextMAS (baseline del paper) | ~4,2B agregados | No disponible | 0,510 (r=3) | No disponible | Reproducido en este repo |
| RecursiveMAS (articulo original) | ~4,2B agregados | No disponible | 0,778 reportado por los autores | No disponible | Codigo de los autores |

No se dispone de comparaciones con modelos individuales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de produccion: es un artefacto de reproduccion con fines de auditoria; no debe desplegarse como asistente.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: alto en las celdas con enlaces entrenados, que decodifican texto degenerado con tokens faltantes y bucles de repeticion durante ~1.800 tokens por problema.
- Limitaciones de escala: 1B-class por agente, 300 muestras de entrenamiento y solo 100 problemas de MATH500; los autores advierten que el experimento es deliberadamente pequeno y los resultados pueden no extrapolarse a escalas mayores.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial del artefacto, pero los agentes subyacentes conservan sus propias licencias (Llama-3.2-1B-Instruct via el espejo `unsloth` del modelo con gating de `meta-llama`).
- Caveat de produccion: la disociacion entre cross-entropy descendente (1,42 → 1,20) y colapso en generacion libre indica que la perdida de entrenamiento no es un indicador fiable de calidad en pipelines latentes.
- El informe esta incompleto en el material proporcionado (se corta en el paso 4 del mecanismo), por lo que las conclusiones finales del autor no pueden citarse integramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/recmas-repro-2604.25917
- Articulo original: https://arxiv.org/abs/2604.25917v2
- Tarjeta de la tarea del reto: https://huggingface.co/Neurips-2026-MLIntern-Repro/papers
- Ejecucion interactiva del experimento r=3: https://hf.co/chat?mode=ml-intern&prompt=Run%20the%20r%3D3%20MATH500%20comparison%20of%20RecursiveMAS%20vs%20Recursive-TextMAS%20on%20jomasego%2Frecmas-repro-2604.25917
- Espejo del critico Llama-3.2-1B-Instruct: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
