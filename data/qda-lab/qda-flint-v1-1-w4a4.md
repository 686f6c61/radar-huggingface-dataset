# qda-lab/QDA-Flint-v1.1-W4A4

## Resumen

QDA-Flint-v1.1-W4A4 es una cuantizacion NVFP4 W4A4 del modelo RecursiveSI/flint-v1.1, publicada por el laboratorio qda-lab. Tanto los pesos como las activaciones de todas las capas lineales del decoder se almacenan en 4 bits, de modo que las multiplicaciones de matrices se ejecutan directamente en los tensor cores FP4 de las GPU Blackwell. El checkpoint se distribuye como un modelo ModelOpt `MIXED_PRECISION` de 23,0 GB y se carga sin modificaciones en el kit de servicio SGLang propio del modelo base.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 39.785.287.456 parametros totales segun los safetensors del repositorio. La cuantizacion busca reducir el coste de memoria y aumentar el throughput de decodificacion sin degradar de forma significativa la calidad respecto al checkpoint BF16 original ni al NVFP4 oficial con activaciones de 16 bits (W4A16).

La relevancia actual del modelo radica en que demuestra que un esquema W4A4 (pesos y activaciones a 4 bits) puede mantener el rendimiento en tareas de razonamiento, codigo y seguimiento de instrucciones, con una aceleracion de decodificacion de 1,3x frente a BF16 en una sola peticion y 1,5x con 64 peticiones concurrentes en una GB300. La receta de cuantizacion fue encontrada mediante una busqueda automatizada QDA y se publica junto al checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, segun los tags del repositorio; detalles de capas no disponibles |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16, escalas de activacion estaticas) en todos los lineales del decoder; lm_head en FP8 W8A8 estatico; embeddings y routers en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt `MIXED_PRECISION`), 23,0 GB, 4,437 bits por peso cuantizado |

## Arquitectura y entrenamiento

El modelo es una cuantizacion, no un entrenamiento desde cero. La arquitectura subyacente es la del modelo base RecursiveSI/flint-v1.1, descrito en los tags como mixture-of-experts; el repositorio no detalla el numero de capas, la dimension oculta ni el numero de expertos enrutados. La cuantizacion afecta a todos los lineales del decoder: atencion, MLPs densos y expertos compartidos y enrutados. El `lm_head` se mantiene en FP8 W8A8 con escalas estaticas, y los embeddings y routers permanecen en BF16 igual que en el checkpoint oficial.

La receta, encontrada por una busqueda automatizada QDA, consta de tres pasos: una permutacion de canales del flujo residual y de los intermedios del MLP plegada en los pesos; un redondeo a FP8 por redondeo al vecino mas cercano para el `lm_head`; y GPTQ sobre cada lineal del decoder con una busqueda de recorte FP4 ponderada por la Hessiana. La calibracion emplea 160 muestras de 8.192 tokens: tres cuartas partes son trazas de razonamiento del propio modelo BF16 sobre prompts escritos para la calibracion, mas ventanas de sus episodios de agente en SWE-bench fuera de todos los conjuntos de evaluacion; una cuarta parte es texto de chat y multilingue. Una comprobacion de 13-gramas confirma que ningun prompt de calibracion comparte item con los benchmarks reportados.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y el tag `conversational`.
- Razonamiento matematico de competicion: evaluado en AIME 2024-2026 y HMMT Feb 2025.
- Generacion y resolucion de codigo: evaluado en LiveCodeBench v6 y en tareas de agente sobre SWE-bench Verified y Terminal-Bench 2.1.
- Seguimiento de instrucciones con restricciones: evaluado en IFEval a nivel de prompt.
- Uso como agente de multiples pasos con herramientas de terminal y de edicion de codigo, segun los episodios de agente usados en calibracion y las evaluaciones de SWE-bench y Terminal-Bench.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: la calibracion incluye texto multilingue, pero no se especifican los idiomas soportados.
- Modo de razonamiento extendido: las evaluaciones permiten hasta 81.920 tokens de salida, lo que indica generacion de cadenas de razonamiento largas.

## Casos de uso

- Agente de resolucion de incidencias en repositorios: el modelo puede operar sobre tareas de SWE-bench Verified con la herramienta mini-swe-agent, por lo que encaja en pipelines que reciben un issue y deben localizar, editar y verificar codigo en un entorno aislado. Su rendimiento en esa evaluacion (78,19) es practicamente identico al BF16 (78,80).
- Automatizacion de tareas de terminal: con un agente tipo Terminus 2 mantiene la puntuacion de Terminal-Bench 2.1 igual que BF16 (54,48), lo que lo hace apto para flujos de administracion de sistemas y scripts encadenados.
- Asistente de matematicas y competiciones: genera soluciones de AIME y HMMT con hasta 81.920 tokens de salida; es adecuado para herramientas de resolucion paso a paso donde el coste por token importa, aunque con una ligera perdida de precision frente a W4A16.
- Generacion de codigo en produccion: soporta tareas de LiveCodeBench v6 con un rendimiento de 77,43, cercano al BF16 (77,71), por lo que puede integrarse en asistentes de IDE o generacion de tests donde se prioriza el throughput.
- Servicio de chat con instrucciones estrictas: obtiene 96,16 en IFEval prompt-level strict, por encima del BF16 y del W4A16 oficial, lo que lo hace util para asistentes que deben respetar formatos y restricciones de salida.
- Despliegue de alto throughput en infraestructura Blackwell: con 1,5x de decodificacion frente a BF16 a 64 peticiones concurrentes en una GB300 y 23,0 GB de pesos, es adecuado para servir cargas concurrentes en un solo nodo.
- Evaluacion e investigacion de cuantizacion: al publicar la receta QDA y las comparaciones pareadas con intervalos bootstrap, sirve como referencia reproducible para estudiar el impacto de W4A4 en modelos MoE.

## Benchmarks y rendimiento

Resultados reportados por el autor con el mismo kit de servicio y GPU para las tres columnas; 5 intentos por item (32 para AIME/HMMT, 4 para LiveCodeBench). La ultima columna es la diferencia W4A4 menos W4A16 oficial con intervalo bootstrap pareado al 95%.

| Benchmark (items) | BF16 | NVFP4 oficial (W4A16) | Este modelo (W4A4) | W4A4 - W4A16 |
|---|---|---|---|---|
| IFEval, prompt-level strict (271) | 95,35 | 95,87 | 96,16 | +0,30 [-0,66, +1,40] |
| SWE-bench Verified, mini-swe-agent (166) | 78,80 | 77,83 | 78,19 | +0,36 [-2,17, +2,77] |
| Terminal-Bench 2.1, Terminus 2 (29) | 54,48 | 51,03 | 54,48 | +3,45 [-3,45, +10,34] |
| AIME 2024-2026 + HMMT Feb 2025 (120) | 90,49 | 90,96 | 89,04 | -1,93 [-3,12, -0,81] |
| LiveCodeBench v6 (175) | 77,71 | 81,14 | 77,43 | -3,71 [-6,57, -0,86] |

Throughput de decodificacion en una GB300: 1,3x frente a BF16 con una sola peticion y 1,5x con 64 peticiones concurrentes. Las ejecuciones se hicieron en nodos arm64 GB300; SWE-bench Verified y Terminal-Bench usan las tareas con imagenes arm64 (415 de 500 y 73 de 89), por lo que las puntuaciones absolutas no son comparables con las de la model card del modelo base.

## Requisitos de hardware

- GPU Blackwell obligatoria: el modelo usa tensor cores FP4 y no ha sido validado en Hopper.
- VRAM estimada: el checkpoint pesa 23,0 GB en formato ModelOpt `MIXED_PRECISION`; a esa cifra hay que sumar la cache KV y el overhead de ejecucion, no cuantificados en la informacion disponible.
- GPU recomendadas: GB300 (unica plataforma con resultados publicados); B200 y otras Blackwell con soporte FP4 son compatibles en teoria, pero no se han validado.
- No cabe en GPU de consumo: requiere hardware Blackwell de centro de datos.
- Despliegue: kit de servicio SGLang incluido en el repositorio del modelo base (`sglang/serve_b300.sh`), con kernels FP4 Marlin de SGLang. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Aceleracion opcional: `--cuda-graph-backend-prefill breakable` hace el prefill unas 3,7x mas rapido, pero no esta validado por los autores y las salidas no son identicas bit a bit al modo por defecto.
- No validado con paralelismo de tensores o de expertos ni con cache KV en FP8.
- Latencia: no disponible; solo se publica el throughput relativo (1,3x y 1,5x frente a BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QDA-Flint-v1.1-W4A4 | 39,79 mil millones | NVFP4 W4A4 + lm_head FP8 | no disponible | Apache 2.0 | Hugging Face, requiere SGLang y GPU Blackwell |
| RecursiveSI/flint-v1.1 (BF16) | 39,79 mil millones | BF16 | no disponible | Apache 2.0 | Hugging Face |
| NVFP4 oficial de flint-v1.1 (W4A16) | 39,79 mil millones | NVFP4 W4A16 | no disponible | Apache 2.0 | Pesos publicos, pero el loader no es publico |

La comparacion con modelos de otros autores no esta disponible en la informacion proporcionada. Frente a las dos variantes del mismo modelo base, la W4A4 iguala o supera ligeramente a la W4A16 en IFEval, SWE-bench y Terminal-Bench, y queda por debajo en AIME/HMMT y LiveCodeBench, con intervalos que en el caso de AIME/HMMT excluyen el cero.

## Limitaciones y advertencias

- La divergencia KL respecto a BF16 es aproximadamente el doble que la del NVFP4 oficial W4A16.
- En matematicas de competicion y codigo las respuestas son mas largas que las del W4A16: unos 1.500 tokens mas por respuesta en AIME/HMMT y 900 en LiveCodeBench, lo que incrementa el coste de inferencia en esos casos.
- Perdida medible en AIME/HMMT (-1,93 puntos frente a W4A16, con intervalo que excluye el cero) y en LiveCodeBench v6 (-3,71 puntos).
- Solo funciona en GPU Blackwell; no validado en Hopper, con paralelismo de tensores o expertos, ni con cache KV en FP8.
- La receta se eligio por KL entre las candidatas de la busqueda QDA, pero los dos candidatos de menor KL se puntuaron en AIME/HMMT y LCB antes del lanzamiento, por lo que los numeros no son del todo independientes de la seleccion.
- Las evaluaciones usan subconjuntos de tareas con imagenes arm64 y ejecucion offline en SWE-bench, de modo que las puntuaciones absolutas difieren de las de la model card del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no especificados, aunque la calibracion incluye texto multilingue.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qda-lab/QDA-Flint-v1.1-W4A4
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio de la busqueda QDA: https://github.com/humanfia/qda
