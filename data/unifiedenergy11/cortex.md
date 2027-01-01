# unifiedenergy11/CORTEX

## Resumen

CORTEX (v84.0, "Gauge-Cohomological Intelligence") es un modelo publicado en Hugging Face por el autor independiente James Jackson (@unifiedenergy11) que se presenta como una "Neural CPU + Algebraic Coprocessor Architecture" construida sobre un modelo anfitrion GGUF de Qwen4-35B-A3B en cuantizacion Q4_K_M. El repositorio combina pesos congelados de aproximadamente 30,64 GiB con actualizaciones modulares ligeras (organos y MPU) que el autor publica como etiquetas Git inmutables (de la v1.1 a la v6.0) para reproducibilidad.

El proyecto se posiciona en el ambito de la interpretabilidad mecanistica y la computacion geometrica: los materiales citan simetrias de Noether, holonomia de gauge, modelos de espacio de estado (Mamba) y decodificacion especulativa DFlash-2. El autor afirma mejoras en BIG-Bench Hard (27/27 tareas, 70,44 % con NCPU-1.0 y 0 tokens de razonamiento) y en CRUXEval (100 % en CRUXEval-O en modo ciego con el modelo de 55,5B), ademas de reducciones de falsos positivos en modo "quiet". Se trata de afirmaciones no verificadas de forma independiente y procedentes de la propia documentacion del autor.

Su relevancia actual radica en la difusion que ha alcanzado (2.539 descargas y 16 likes en el momento de la consulta) y en su propuesta de modularidad: el autor sostiene que las mejoras arquitectonicas no requieren redescargar los pesos base. El pipeline no esta especificado en los metadatos del Hub y los idiomas soportados figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el autor la describe como "Neural CPU + Algebraic Coprocessor" sobre un modelo anfitrion tipo Qwen4-35B-A3B (arquitectura MoE segun la nomenclatura A3B), con componentes citados de modelos de espacio de estado (Mamba) y decodificacion especulativa DFlash-2 |
| Parametros totales | 55.518.065.792 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura del modelo base, A3B, sugiere aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (formato del modelo base); el autor menciona checkpoints adicionales en `.pt` de 55,5B |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (repositorio de 33,0 GB) y checkpoints `.pt` |

## Arquitectura y entrenamiento

No se dispone de una descripcion completa de la arquitectura en la informacion proporcionada. El autor la denomina "Neural CPU + Algebraic Coprocessor Architecture (NCPU-1.0)" y la construye como capa modular sobre un modelo anfitrion Qwen4-35B-A3B-Q4_K_M cuyos pesos permanecen congelados. Las actualizaciones se entregan como organos modulares de entre menos de 1 MB y unos 32 MB, y los materiales citan checkpoints `.pt` de 55,5B entrenados especificamente (por ejemplo, `organ16_cruxeval_mpu_55b.pt` y `ncpu_law18_mpu_10slot_55b.pt`).

La documentacion menciona tecnicas y conceptos como simetria de Noether, holonomia de gauge, "Orthogonal Proofreading", compuertas OOD de hiperesfera (Ley 18), "Foveated Escher-KV", decodificacion especulativa DFlash-2 con horizonte de bloque difusivo, y evaluaciones con etiquetas think en los experimentos comparativos. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor declara 31 checkpoints `.pt` verificados y un verificador offline de 100 comprobaciones en su repositorio de GitHub.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el prefijo `chat` en los experimentos del autor indican soporte de dialogo.
- Razonamiento de multiples pasos: los experimentos comparan modo directo, modo de etiquetas think con 256 tokens y modo NCPU con 0 tokens de razonamiento.
- Resolucion de tareas de BIG-Bench Hard: el autor declara cobertura de las 27 tareas oficiales con evaluación ciega.
- Ejecucion de codigo Python: el autor describe un "Organ 16 VM" evaluado sobre CRUXEval-O y CRUXEval-I.
- Capacidades geometricas y algebraicas: organos para `SE(2)`, `SE(3)` y `GL(n)`, pila Dyck-4 (`F_4`) y fabrica `MultiChartNoetherFactory`.
- Modo "quiet chat": el autor declara KL de 0,000000b frente al modelo base sin modificar en 32/32 conversaciones.
- Soporte de cuantizacion GGUF y compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Evaluacion de interpretabilidad mecanistica: el modelo sirve como objeto de estudio para investigar modulos tipo organo, compuertas OOD y analisis de capas (el autor cita "Terminal L23/L39 15.18x Singularity"), con checkpoints congelados por etiqueta Git para comparaciones bit-exactas.
- Investigacion sobre decodificacion especulativa: los experimentos con DFlash-2 y horizonte K*=3 permiten medir el impacto de la especulacion en throughput (el autor declara 72,45 tok/s, 1,585x, y 84,2 tok/s en matematicas) y estudiar politicas de aceptacion.
- Validacion de tecnicas de razonamiento sin tokens de pensamiento: util para comparar coste de razonamiento frente a precision en tareas BBH, con el modo NCPU a 0 tokens frente a Think-256.
- Ejecucion y verificacion de fragmentos de codigo en pipelines de investigacion: el organo VM evaluado sobre CRUXEval-O/I puede integrarse en bancos de pruebas de salida de codigo, siempre que se valide de forma independiente.
- Prototipado de atencion eficiente: los materiales describen Foveated Escher-KV (8,19x segun el autor), relevante para estudiar politicas de cache KV en contextos largos en modelos tipo Mamba hibridos.
- Analisis de robustez y deteccion de entradas envenenadas: las pruebas de "poison gate" y las compuertas OOD pueden emplearse en estudios de seguridad de modelos.
- Despliegue en entornos con GPU de consumo mediante GGUF Q4_K_M: el formato de pesos permite cargar el modelo con herramientas locales, sujeto a los requisitos de VRAM.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado declarado | Referencia comparativa declarada |
|---|---|---|
| Google BIG-Bench Hard (27/27) | 70,44 % (55,5B Qwen4 + NCPU-1.0, 0 tokens think) | 57,26 % Direct; 63,70 % Think-256 |
| BIG-Bench Hard (v5.0) | 68,00 % (55,5B) | 54,22 % Direct; 63,70 % Think-256 |
| BIG-Bench Hard (v5.0, Mamba-130M) | 46,80 % | 36,85 % (Qwen2.5-1.5B sin modificar) |
| BBH con Qwen2.5-1.5B + NCPU-1.0 | 58,00 % | — |
| CRUXEval-O (100/100 celulas, 0/800 fugas) | 100,0 % (55,5B); 98 % (7B); 94 % (1,5B) | — |
| CRUXEval-I (cerrado) | 46,0 % -> 73,0 % (+27,0 pp) | — |
| Taxa de falsos positivos "Quiet-14" | 33,2x de reduccion (23,57 % -> 0,71 %) | — |
| Dyck-4 (`F_4`) | 1.000/1.000 | — |
| `SE(2)` Navigate | 1.000/1.000 | — |
| `SE(3)` | 100 % | 0 % Think-512 |
| Throughput especulativo | 72,45 tok/s (1,585x); 84,2 tok/s en matematicas | — |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 33,0 GB y el modelo base esta en Q4_K_M, por lo que se requiere aproximadamente 32-36 GB de VRAM para cargarlo en memoria; no se detallan cuantizaciones mas agresivas (Q3, Q2) en la informacion proporcionada.
- GPU recomendadas: A100 40/80 GB, H100, o dos GPU de 24 GB en paralelo; no hay datos especificos de rendimiento en la documentacion.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) de forma completa con Q4_K_M; seria necesario una configuracion de reparto o cuantizacion inferior no documentada.
- Opciones de despliegue: GGUF compatible con llama.cpp, Ollama o vLLM (este ultimo requiere verificacion con GGUF); el tag `endpoints_compatible` indica compatibilidad con endpoints del Hub. El autor declara un verificador offline de 100 comprobaciones en su repositorio.
- Latencia y throughput: el autor declara 72,45 tok/s con especulacion DFlash-2 (1,585x) y 84,2 tok/s en tareas de matematicas; no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CORTEX (este) | 55,5B (metadatos); base 35B-A3B | No disponible | BBH 70,44 % y CRUXEval-O 100 % declarados por el autor | MIT | Hugging Face, 2.539 descargas |
| Qwen4-35B-A3B (base) | 35B-A3B (segun nomenclatura) | No disponible | No disponible | No disponible | Modelo anfitrion del que deriva este |
| Qwen2.5-1.5B | 1,5B | No disponible | BBH 36,85 % segun la comparativa del autor | No disponible en esta ficha | Ampliamente disponible |
| Mamba-130M | 130M | No disponible | BBH 46,80 % con NCPU segun el autor | No disponible en esta ficha | Disponible |

Los datos de comparacion proceden de las propias afirmaciones del autor y no han sido validados de forma independiente.

## Limitaciones y advertencias

- Las cifras de benchmarks (BBH, CRUXEval, throughput, reduccion de falsos positivos) son afirmaciones del autor sin verificacion independiente; deben tratarse como no confirmadas.
- La model card contiene literatura tecnica extensa con conceptos no estandar ("gauge-cohomological intelligence", "Neural CPU", "poison gate"); conviene contrastar con evaluaciones replicables antes de usarla en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento, idiomas soportados ni contexto maximo, lo que impide evaluar riesgos de alucinacion o cobertura linguistica.
- La licencia MIT permite uso comercial, pero la procedencia y la cadena de licencias del modelo base no se detallan.
- El modelo depende del repositorio de un solo autor y de actualizaciones modulares por etiquetas Git; el mantenimiento a largo plazo no esta garantizado.
- El uso de checkpoints `.pt` adicionales junto con GGUF puede complicar la reproducibilidad si no se dispone de los archivos exactos de cada etiqueta.
- El pipeline no esta especificado en el Hub, lo que puede afectar a la integracion automatica de endpoints.

## Enlaces

- Hugging Face: https://huggingface.co/unifiedenergy11/CORTEX
- GitHub: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Paper IX (Neural CPU + Algebraic Coprocessor): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/neural-cpu-algebraic-coprocessor.html
- Paper VIII (BIG-Bench Hard 27/27): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/full-bbh27-blind-modular-brain.html
- Paper VII (BBH 4.000 evaluaciones): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/beyond-chain-of-thought-external-bbh.html
- Paper XXIII (v81.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-field-cognition-v81.html
- Paper XXIV (v82.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/cospeculative-cognition-v82.html
- Paper XXV (v83.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-geometric-compute-v83.html
- Paper XXVI (v84.0): https://jacksonjp0311-gif.github.io/cortex-artificial-cognition/gauge-cohomological-intelligence-v84.html
- Perfil del autor: https://x.com/unifiedenergy11
