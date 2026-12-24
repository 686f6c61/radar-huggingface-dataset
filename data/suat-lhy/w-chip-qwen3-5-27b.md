# suat-lhy/W-Chip-Qwen3.5-27B

## Resumen

W-Chip-Qwen3.5-27B es un adaptador de pesos dispersos de 16,09 MB desarrollado por el usuario suat-lhy que se acopla a Qwen3.5-27B (modelo base de Qwen, 27B parametros en BF16) sin reentrenamiento. Implementa la tecnica que el autor denomina "compilacion constructiva de pesos" (constructive weight compilation): inserta una unidad aritmetica logicamente equivalente a una ALU dentro del espacio residual del modelo congelado, de modo que el modelo calcula en su forward pass las decisiones aritmeticas y lee su propio veredicto emitido como token para planificar la siguiente declaracion.

El problema que resuelve es concreto: un LLM que escribe kernels CUDA necesita decidir si un buffer cabe en memoria compartida, y un unico producto o balance erroneo invalida el programa. Con generacion directa, el modelo base falla en 94 de 100 peticiones de asignacion de cinco digitos; con el circuito activo, el autor reporta 200/200 aciertos en peticiones de cinco y seis digitos y 11.988 tokens emitidos por el circuito correctos en 200 programas de formato fijo.

Es relevante porque demuestra un patron poco habitual: conocimiento aritmetico exacto inyectado en pesos de forma estatica y auditable (un artefacto de 16,09 MB), sin fine-tuning, con el host intacto en disco y con una ganancia de latencia medible (reduccion del 39,6% en tiempo medio de generacion de programas de 30 lineas a batch cuatro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.5-27B (Gated DeltaNet con latches y MLP SiLU) mas circuito ALU inyectado en el espacio residual; expansión del residual de 5.120 a 6.656 coordenadas (1.536 canales adicionales) |
| Parametros totales | Modelo base de 27B; el adaptador W-Chip es un fichero disperso de 16,09 MB |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el modelo base se usa en BF16 y el adaptador es un fichero disperso |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (modelo base) y un fichero de pesos dispersos W-Chip de 16,09 MB leido por el loader en Python |

## Arquitectura y entrenamiento

El host es Qwen3.5-27B congelado en BF16. El circuito se compila sobre 1.536 coordenadas adicionales del espacio residual (5.120 + 1.536 = 6.656), aisladas mediante proyecciones ortogonales. Una correccion de escala analitica para RMSNorm centrada en cero proporciona una cota de perturbacion local en dos niveles: en reposo la atenuacion relativa es como maximo $1{,}5\times10^{-7}/\sigma_h^2$ en aritmetica real, y bajo el presupuesto de energia activa especificado el acoplamiento es del orden de $10^{-6}$ por capa. Los latches de Gated DeltaNet y los perceptrones multicapa SiLU implementan decodificacion multidi-gito, acumulacion con signo de 47 bits, comparacion suma-de-productos y emision decimal.

W-Chip almacena coeficientes vivos, indices, vectores de normalizacion corregidos y embeddings de tokens de control; el loader construye proyecciones compactas en memoria. Cada veredicto emitido retorna por el flujo de tokens, de modo que el modelo puede actuar sobre el balance que acaba de calcular. No hay entrenamiento de ninguna clase: es una compilacion del circuito en pesos dispersos sobre el modelo ya entrenado. En 240 entradas silenciosas, todos los logits de la posicion final coincidieron con el control sin circuito, lo que indica que la insercion apenas perturba la computacion semantica del host.

## Capacidades

- Generacion de texto y razonamiento con el host Qwen3.5-27B, complementada con aritmetica exacta en pesos para decisiones en el propio forward pass.
- Aritmetica de precision extendida: decodificacion multidi-gito, acumulacion con signo de 47 bits, comparacion suma-de-productos y emision decimal.
- Veredictos estructurales discretos: emision de tokens de control que el modelo lee en la siguiente declaracion (por ejemplo, predicados de smem_limit y balances).
- Generacion de codigo CUDA: 12 kernels generados compilaron con NVCC y pasaron las comprobaciones numericas en GPU.
- Planificacion de asignaciones con revision: en las 60 peticiones que requirieron reintento, el host reviso sus asignaciones sobre la base del veredicto emitido.
- Manejo de 30 a 100 declaraciones en una sola llamada de generacion.
- Multilingue limitado a ingles y chino.
- No disponible: tool calling, function calling, vision, audio, modo thinking consumido por el circuito (se evalua el modo thinking nativo del host por separado, con 20/20 aciertos en el benchmark de cinco digitos, a 236,1 s por peticion).

## Casos de uso

- Generacion de kernels CUDA con validacion en compilacion: el modelo emite el balance de memoria compartida y lo lee como token de control antes de declarar el siguiente tile. El caso del stencil de cinco puntos ilustra el flujo: reserva 40 bytes de coeficientes, le quedan 49.112, un tile de 256 filas necesita 131.072, reduce a 64 filas y termina con 16.344 bytes libres (100/100 aciertos en el benchmark de cinco digitos frente a 6/100 en generacion directa).
- Ajuste automatico de tiles en pipelines de compilacion CUDA: el modelo reduce dinamicamente el tamano de bloque hasta que cabe en memoria compartida; los 12 variantes de kernel compilaron y pasaron tests numericos en GPU, lo que permite integrarlo en un paso previo a NVCC.
- Generacion de codigo con presupuesto de memoria: programas con 30 a 100 declaraciones en una sola llamada, utiles para emitir kernels completos sin fragmentar la planificacion en turnos externos.
- Inferencia en produccion con restricciones de latencia: frente a un script de ida y vuelta local, W-Chip reduce el tiempo medio de generacion por programa de 30 lineas a batch cuatro en un 39,6% (de 18,46 s a 11,14 s); en grafo CUDA emparejado, 47,45 ms por paso de decodificacion con W-Chip frente a 46,33 ms del host.
- Sustitucion de cadenas de reintento: los 100/100 aciertos con W-Chip frente a 8/100 con feedback del compilador hasta cinco rondas permiten eliminar bucles de validacion por compilacion para el subproblema de asignaciones.
- Auditoria de un artefacto aritmetico pequeno: el circuito cabe en 16,09 MB y los pesos del host quedan sin tocar en disco, lo que facilita versionar, revisar y distribuir la capacidad aritmetica de forma independiente del modelo base.
- Evaluacion comparativa de metodos de razonamiento: el benchmark de cinco digitos compara generacion directa (6/100 a 13,1 s), feedback del compilador (8/100 a 65,5 s), modo thinking (20/20 a 236,1 s), script en proceso (100/100 a 12,0 s), script de ida y vuelta local (100/100 a 11,28 s) y W-Chip (100/100 a 9,17 s), con una metodologia reproducible de 100 peticiones por metodo.

## Benchmarks y rendimiento

Benchmark de asignacion de cinco digitos, 100 peticiones por metodo (20 para modo thinking), contando como correcta una peticion solo si todos los balances y decisiones emitidos son correctos; el tiempo incluye el prefill del prompt.

| Metodo | Peticiones correctas | Segundos medios por peticion |
|---|---:|---:|
| Qwen3.5-27B, directo | 6/100 | 13,1 |
| Feedback del compilador, hasta cinco rondas | 8/100 | 65,5 |
| Modo thinking | 20/20 | 236,1 |
| Script en proceso | 100/100 | 12,0 |
| Script de ida y vuelta local | 100/100 | 11,28 |
| In-Weight ALU con W-Chip | 100/100 | 9,17 |

Correctitud adicional reportada por el autor:

| Tarea | Resultado registrado |
|---|---|
| Generacion libre, cinco y seis digitos | 200/200 |
| Peticiones de cinco y seis digitos con ALU, incluidos campos aritmeticos y aserciones de presupuesto en compilacion | 200/200 |
| Tokens emitidos por el circuito en 200 programas de formato fijo | 11.988, todos correctos |
| Peticiones con reintento revisadas por el host | 60/60 |
| Kernels CUDA generados, compilados y verificados en GPU | 12/12 |
| Entradas silenciosas con logits de ultima posicion identicos al control sin circuito | 240/240 |

Throughput y latencia: la comparacion en grafo CUDA emparejado mide 47,45 ms por paso de decodificacion con W-Chip frente a 46,33 ms del host. La informacion disponible no reporta resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Pico de asignacion medido: 50,73 GiB en el test de prompt corto sobre una RTX PRO 6000 Blackwell Server Edition, con el modelo base en BF16, cache y espacio de trabajo.
- El host completo en BF16 debe residir en GPU (o en RAM para la comprobacion funcional opcional en CPU con `python eval.py --device cpu`, que exige RAM suficiente para el modelo BF16 completo).
- No cabe en GPUs de consumo como RTX 4090 (24 GB) sin cuantizar; no se documenta soporte de cuantizacion del host ni del adaptador.
- Opciones de despliegue: el autor proporciona un loader y `eval.py` en el repositorio in-weights-alu; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El adaptador pesa 16,09 MB y se lee del repositorio de Hugging Face; el loader construye las proyecciones compactas en memoria antes de la generacion con cache.
- Para inspeccionar los resultados registrados basta la biblioteca estandar de Python (`python verify_results.py`).

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Requiere reentrenamiento | Aciertos en asignacion de cinco digitos | Tiempo medio por peticion | Licencia |
|---|---|---|---:|---:|---|
| W-Chip-Qwen3.5-27B | Adaptador de pesos dispersos sobre Qwen3.5-27B | No | 100/100 | 9,17 s | No disponible |
| Qwen3.5-27B directo | Modelo base sin adaptador | No | 6/100 | 13,1 s | No disponible |
| Qwen3.5-27B en modo thinking | Modelo base con razonamiento extendido | No | 20/20 | 236,1 s | No disponible |
| Feedback del compilador | Orquestacion externa con el modelo base | No | 8/100 | 65,5 s | No disponible |
| Script en proceso / ida y vuelta local | Herramienta externa acoplada al modelo | No | 100/100 | 12,0 s / 11,28 s | No disponible |

La comparativa relevante es interna al propio estudio: no se han publicado comparaciones frente a otros adaptadores de tipo in-weight ni frente a modelos de 27B con cuantizacion aritmetica especifica en la informacion disponible.

## Limitaciones y advertencias

- Audiencia tecnica muy especifica: el circuito esta compilado para Qwen3.5-27B en BF16 y no es portable a otros modelos sin recompilacion.
- Repositorio en el momento de la consulta con 0 descargas y 0 likes, creado el 17 de diciembre de 2026 y actualizado el 21 de diciembre de 2026; no hay evidencia publica de uso fuera del autor.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni del modelo base de Qwen por parte del autor; hay que consultar la licencia de Qwen3.5-27B por separado.
- Idiomas limitados a ingles y chino; no hay informacion sobre comportamiento en castellano.
- La longitud de contexto no esta documentada; el estudio solo mide 30-100 declaraciones en una llamada y compara 18,46 s frente a 11,14 s a batch cuatro.
- Riesgo de alucinacion aritmetica fuera del dominio compilado: el circuito cubre decodificacion multidi-gito, acumulacion de 47 bits y comparacion suma-de-productos; otras operaciones no estan garantizadas, y los resultados reportados se refieren a entradas silenciosas con logits coincidentes con el control.
- Los datos de rendimiento son una evaluacion academica con un unico benchmark (five-digit allocation) y un unico entorno (RTX PRO 6000 Blackwell Server Edition, 50,73 GiB pico) en el que se mide el tiempo a partir de una cache de generacion; no hay medicion en produccion multi-usuario.
- Dependencia de la implementacion CUDA y del loader en Python; el autor recomienda entorno Linux con soporte BF16 y suficiente memoria en GPU.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/suat-lhy/W-Chip-Qwen3.5-27B
- Hugging Face (dataset de evaluacion): https://huggingface.co/datasets/suat-lhy/In-Weight-ALU-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio GitHub: https://github.com/SUAT-lhy/in-weights-alu
- Paper: https://github.com/SUAT-lhy/in-weights-alu/blob/main/paper.pdf
- Video de demostracion CUDA: https://github.com/SUAT-lhy/in-weights-alu/blob/main/assets/cuda.mp4
