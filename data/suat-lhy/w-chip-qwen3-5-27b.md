# suat-lhy/W-Chip-Qwen3.5-27B

## Resumen

W-Chip-Qwen3.5-27B es un adaptador de pesos dispersos de 16,09 MB desarrollado por suat-lhy que se acopla sobre el modelo base Qwen/Qwen3.5-27B sin reentrenarlo. Su proposito es introducir una unidad aritmetica (ALU) dentro del espacio residual del transformer: amplia el residual de 5.120 a 6.656 coordenadas y reserva 1.536 canales ortogonales para registrar y ejecutar operaciones aritmeticas durante el forward pass. El modelo lee el veredicto que el propio circuito emite para planificar la siguiente declaracion, lo que el autor denomina "constructive weight compilation".

El problema que aborda es concreto: un modelo que escribe kernels CUDA debe decidir si el siguiente buffer cabe en memoria compartida, y un solo producto o balance incorrecto invalida el programa. Segun la model card, la generacion directa de Qwen3.5-27B fallo en 94 de 100 peticiones de asignacion de cinco digitos, mientras que con el ALU se superaron 200 de 200 peticiones de cinco y seis digitos, con 11.988 tokens emitidos por el circuito y todos correctos.

Es relevante como demostracion de una tecnica poco habitual: compilar circuitos aritmeticos directamente en pesos dispersos que se adjuntan a un modelo congelado, sin fine-tuning, con una atenuacion relativa declarada de como maximo 1,5e-7/sigma_h^2 en aritmetica real en reposo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (Gated DeltaNet + MLP SiLU) con canales aritmeticos ortogonales anadidos al residual |
| Parametros totales | No disponible (modelo base Qwen3.5-27B; el adaptador W-Chip ocupa 16,09 MB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el host se ejecuta en BF16) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (archivo disperso de 16,09 MB que se adjunta al modelo base BF16) |

## Arquitectura y entrenamiento

El adaptador no entrena el modelo base: anade 1.536 coordenadas al espacio residual de 5.120 del Qwen3.5-27B y aisla los canales aritmeticos mediante proyecciones ortogonales. W-Chip almacena los coeficientes activos, indices, vectores de normalizacion corregidos y embeddings de tokens de control; el loader construye las proyecciones compactas en memoria. La correccion de escala analitica para RMSNorm centrado en cero produce una cota de perturbacion local en dos niveles: la atenuacion relativa en reposo es como maximo 1,5e-7/sigma_h^2 y el acoplamiento es del orden de 1e-6 por capa bajo el presupuesto de energia activa especificado.

Segun la model card, los latches Gated DeltaNet y los perceptrones multicapa SiLU implementan decodificacion multidigito, acumulacion con signo de 47 bits, comparacion de sumas de productos y emision decimal. El circuito se almacena en un archivo de pesos dispersos de 16,09 MB que se acopla al modelo BF16 original sin entrenamiento. En 240 entradas silenciosas, todos los logits de la posicion final coincidieron con el control sin circuito. El loader lee el circuito y tres plantillas del repositorio y debe adjuntarse antes de la generacion con cache.

## Capacidades

- Generacion de texto y codigo, heredada del modelo base Qwen3.5-27B.
- Aritmetica exacta en el forward pass: decodificacion multidigito, acumulacion con signo de 47 bits, comparacion de sumas de productos y emision decimal.
- Verificacion de presupuestos en tiempo de compilacion: comprobacion de que las asignaciones de memoria compartida caben dentro de un limite.
- Revision de asignaciones: el host reviso sus asignaciones en las 60 peticiones que requirieron reintentos.
- Generacion de kernels CUDA: 12 kernels generados compilaron con NVCC y pasaron las pruebas en GPU.
- Planificacion de multiples declaraciones: maneja entre 30 y 100 declaraciones en una sola llamada de generacion.
- Idiomas: ingles y chino.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes genericos.

## Casos de uso

- Generacion de kernels CUDA con control de memoria compartida: el modelo calcula el balance de memoria en cada declaracion y ajusta el tamano de tile; en el ejemplo documentado, un stencil de cinco puntos reduce el tile de 256 a 128 y a 64 filas, dejando 16.344 bytes libres antes de compilar.
- Validacion de presupuestos de recursos en tiempo de compilacion: util para pipelines que generan codigo con restricciones de memoria, donde un producto incorrecto invalida el programa.
- Reduccion de latencia en generacion de codigo: con batch cuatro, el tiempo medio por programa de 30 lineas bajo de 18,46 s con script de ida y vuelta local a 11,14 s con W-Chip, una reduccion del 39,6%.
- Sustitucion de scripts externos de calculo: el modelo obtiene 100/100 peticiones correctas en 9,17 s frente a 12,0 s del script en proceso, al eliminar la ida y vuelta.
- Programas de formato fijo con muchas declaraciones: los 11.988 tokens emitidos por el circuito en 200 programas de formato fijo fueron correctos, lo que permite generar programas largos de una sola vez.
- Evaluacion de tecnicas de compilacion en pesos: el repositorio incluye verify_results.py, que solo requiere la biblioteca estandar de Python, para inspeccionar resultados en un portatil.
- Investigacion sobre intervenciones de direccion y escala: la model card documenta intervenciones controladas sobre la senal de rechazo para estudiar cuando el host actua sobre ella.

## Benchmarks y rendimiento

La model card presenta el benchmark de cinco digitos: una peticion se cuenta como correcta cuando todos los balances y decisiones emitidos son correctos. Se probaron 100 peticiones por metodo, 20 en modo thinking; el tiempo incluye el prefill del prompt.

| Metodo | Peticiones correctas | Segundos medios por peticion |
|---|---:|---:|
| Qwen3.5-27B, directo | 6/100 | 13,1 |
| Compiler feedback, hasta cinco rondas | 8/100 | 65,5 |
| Thinking mode | 20/20 | 236,1 |
| Script en proceso | 100/100 | 12,0 |
| Script de ida y vuelta local | 100/100 | 11,28 |
| In-Weight ALU con W-Chip | 100/100 | 9,17 |

Otros datos declarados: 200/200 peticiones de cinco y seis digitos con todos los campos aritmeticos y aserciones de presupuesto correctos; 11.988/11.988 tokens emitidos por el circuito correctos en 200 programas de formato fijo; 12 kernels CUDA compilados y validados en GPU; comparacion con CUDA Graph de 47,45 ms por paso de decodificacion con W-Chip frente a 46,33 ms del host. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 50,73 GiB de asignacion pico medida en la prueba de prompt corto sobre una RTX PRO 6000 Blackwell Server Edition, con modelo BF16, cache y espacio de trabajo.
- GPU recomendadas: RTX PRO 6000 Blackwell Server Edition es la unica medida en la model card; el modelo base de 27B en BF16 requiere GPUs de datacenter con al menos 64 GB de memoria.
- GPU de consumo: no cabe en GPUs de consumo habituales en BF16 sin cuantizacion; no se documentan opciones cuantizadas.
- Opciones de despliegue: el autor proporciona un loader en Python con eval.py y requirements.txt; se requiere Linux con soporte BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Verificacion en CPU: eval.py --device cpu permite una comprobacion funcional opcional en una maquina con RAM suficiente para el host BF16 completo.
- Latencia: 9,17 s medios por peticion en el benchmark de cinco digitos; 11,14 s por programa de 30 lineas en batch cuatro; 47,45 ms por paso de decodificacion con CUDA Graph.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| W-Chip-Qwen3.5-27B | 27B (base) + adaptador de 16,09 MB | No disponible | 100/100 en cinco digitos; 9,17 s | No disponible | Hugging Face, 0 descargas |
| Qwen3.5-27B directo | 27B | No disponible | 6/100 en cinco digitos; 13,1 s | No disponible | Modelo base en Hugging Face |
| Qwen3.5-27B thinking mode | 27B | No disponible | 20/20; 236,1 s | No disponible | Modelo base en Hugging Face |
| Script en proceso | No aplica | No aplica | 100/100; 12,0 s | No disponible | Incluido en el repositorio |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende de un loader Python especifico y de tres plantillas incluidas en el repositorio; no es un modelo autonomo.
- La licencia no esta declarada, por lo que el uso comercial queda sin regularizar hasta que el autor la especifique.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Los resultados se limitan a tareas de asignacion aritmetica y generacion de kernels CUDA; no hay evaluaciones generales de razonamiento, codigo o matematicas.
- El modelo base esta congelado y los canales aritmeticos anaden 1.536 coordenadas al residual; la model card solo garantiza coincidencia de logits con el control en 240 entradas silenciosas, no en todas las entradas.
- La medicion de VRAM (50,73 GiB) corresponde a una unica GPU de datacenter; no se documenta comportamiento en otras configuraciones.
- El soporte multilingue se limita a ingles y chino.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suat-lhy/W-Chip-Qwen3.5-27B
- Repositorio GitHub: https://github.com/SUAT-lhy/in-weights-alu-review
- Paper: https://github.com/SUAT-lhy/in-weights-alu-review/blob/main/paper.pdf
- Dataset de pruebas: https://huggingface.co/datasets/suat-lhy/In-Weight-ALU-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Video de demostracion CUDA: https://github.com/SUAT-lhy/in-weights-alu-review/blob/main/assets/cuda.mp4
