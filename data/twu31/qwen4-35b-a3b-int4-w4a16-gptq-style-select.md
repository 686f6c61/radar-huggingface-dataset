# Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select

## Resumen

Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select es una cuantizacion de precision mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Twu31. Se trata de un checkpoint de generacion de texto con arquitectura MoE (mezcla de expertos) en el que los 10.240 expertos enrutados (30.720 matrices) se almacenan en INT4 con una escala compartida cada cuatro pesos (formato G4 con escalas positivas E3M5), mientras que las proyecciones de entrada de las 30 capas Gated DeltaNet, las proyecciones QKV/Z, QSA Q/K/V/O y los expertos compartidos se mantienen en INT8 (G128). El resultado es un checkpoint de 51,28 GB que, segun el autor, alcanza un 91,05% de acuerdo top-1 con la version oficial FP8 en 40 prompts fijos y un 80,80% en 900 turnos de dialogo.

La relevancia de esta ficha radica en que documenta una receta de cuantizacion GPTQ-style con solucionador por bloques y propagacion de error mediante inversa de Hessian amortiguada, disenada para ejecutarse en vLLM con un adaptador Marlin personalizado sobre una unica RTX 6000 Ada de 48 GB. El autor reporta 151,97-152,74 tokens/s de salida con un cliente y 627,77-630,45 tokens/s con ocho clientes concurrentes, ademas de superar 48/48 comprobaciones de respuesta corta en dos ejecuciones independientes.

El modelo soporta ingles y chino, se distribuye bajo licencia Apache 2.0 y esta orientado a despliegues de inferencia de texto en produccion con requisitos de memoria reducidos respecto al modelo base en BF16. No se dispone de informacion sobre el modelo base original (parametros totales, contexto nativo, datos de entrenamiento) mas alla de lo indicado en la model card de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 40 capas MoE, 30 capas Gated DeltaNet (GDN), HyperConnection y router; cuantizacion GPTQ-style |
| Parametros totales | no disponible (el ID indica 35B-A3B, dato no verificado en la model card) |
| Parametros activos | no disponible (el ID indica A3B, dato no verificado en la model card) |
| Longitud de contexto | 1.536 tokens en el perfil short-chat del lanzador incluido; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | INT4 G4 (W4A16) para expertos enrutados; INT8 G128 (W8A16) para GDN QKV/Z, QSA Q/K/V/O y expertos compartidos; BF16 para HyperConnection y router; INT8 G128 y W4 G32 para la cabeza de vocabulario; tabla n-gram en FP8 en memoria de host |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), con adaptador Marlin personalizado para vLLM |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen/Qwen4-35B-A3B. La arquitectura subyacente combina capas MoE (40 capas, con 10.240 expertos enrutados en total, lo que da 30.720 matrices) con 30 capas Gated DeltaNet (GDN), un mecanismo de atencion lineal/recurrente, ademas de componentes HyperConnection y un router. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica principal de esta cuantizacion es la receta GPTQ-style aplicada a los expertos enrutados: cada uno de los 40 niveles MoE usa un solucionador por bloques que pondera las activaciones de calibracion por fuerza de enrutamiento, ajusta las escalas y propaga el error de redondeo a grupos posteriores mediante una inversa de Hessian amortiguada. Cada grupo almacena cuatro codigos INT4 y un byte para una escala positiva E3M5, lo que promedia seis bits por peso enrutado incluyendo escalas. La clave de configuracion es `routed_g32`. Las escalas E3M5 empaquetadas requieren un adaptador Marlin especifico incluido en el repositorio, y el lanzador usa el codigo local del tokenizer con `--trust-remote-code`.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento con modo thinking configurable: la plantilla del checkpoint puede activar razonamiento si se omite el parametro `enable_thinking`; para chat corto se recomienda enviar `enable_thinking: false` en cada peticion.
- Capacidad de respuesta corta verificada: 48/48 comprobaciones de respuesta corta superadas en dos ejecuciones independientes.
- Inferencia en streaming de alta velocidad: 151,97-152,74 tokens/s con un cliente y 627,77-630,45 tokens/s con ocho clientes concurrentes en una RTX 6000 Ada 48 GB.
- Servido compatible con la API de chat completions de vLLM (`/v1/chat/completions`).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Chat de atencion al cliente en ingles y chino: el modelo puede gestionar conversaciones multi-turno con un perfil de contexto de 1.536 tokens y hasta ocho peticiones concurrentes, con una latencia mediana de decodificacion de 6,03 ms por token y un P95 de primer token de 27,56-31,04 ms, adecuado para respuestas interactivas.
- Despliegue de inferencia de bajo coste en una unica GPU: el checkpoint de 51,28 GB cabe en una RTX 6000 Ada de 48 GB gracias a la cuantizacion INT4/INT8, lo que permite servir un modelo de la familia Qwen4-35B-A3B sin infraestructura multi-GPU.
- Generacion de texto en produccion con requisitos de throughput: el lanzador vLLM con Marlin alcanza 627,77-630,45 tokens/s agregados con ocho clientes, util para servicios de generacion de contenido o resumenes por lotes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye resultados agregados de acuerdo top-1 frente a la version oficial FP8 (91,05% en 40 prompts fijos y 80,80% en 900 turnos de dialogo), lo que lo convierte en un caso de estudio reproducible para investigadores que comparan recetas GPTQ-style con W4A16/W8A16.
- Asistentes conversacionales con modo thinking desactivable: la posibilidad de enviar `enable_thinking: false` por peticion permite alternar entre respuestas rapidas y respuestas con razonamiento segun el caso de uso.
- Integracion en pipelines de CI/CD para validacion de cuantizaciones: el lanzador incluye `--verify` (comprobaciones de paquetes e imports sin GPU) y `--check` (comprobaciones sinteticas con GPU), lo que permite automatizar la validacion del entorno antes de descargar los pesos.
- Prototipado de aplicaciones multilingues en ingles y chino con presupuesto de memoria limitado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 con FP8 oficial (40 prompts fijos) | 91,05% (7.571 / 8.315 posiciones coincidentes) |
| Acuerdo top-1 con FP8 oficial (900 turnos de dialogo) | 80,80% (14.279 / 17.673 posiciones coincidentes) |
| Comprobaciones de respuesta corta | 48/48 superadas en dos ejecuciones independientes |
| Throughput, un cliente (RTX 6000 Ada 48 GB, vLLM, Marlin) | 151,97-152,74 tokens/s de salida |
| Intervalo mediano de decodificacion, un cliente | 6,03 ms |
| P95 de primer token, un cliente | 27,56-31,04 ms |
| Throughput, ocho clientes concurrentes | 627,77-630,45 tokens/s agregados |
| Intervalo mediano de decodificacion, ocho clientes | 11,33-11,34 ms |
| P95 de primer token, ocho clientes | 64,44-68,05 ms |

Los rangos cubren dos arranques independientes con MTP desactivado. El acuerdo se mide comparando el siguiente token en prefijos identicos frente al modelo profesor FP8 oficial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 51,28 GB en disco; el perfil short-chat del lanzador reserva 4 GiB de KV cache en BF16, una cache de indexador en BF16 y estado recurrente en FP32, y esta disenado para una RTX 6000 Ada de 48 GB.
- GPU recomendadas: una RTX 6000 Ada de 48 GB (SM89, 142 SMs) es la configuracion de referencia medida por el autor. No se documentan resultados en A100, H100 ni otras GPU.
- Cabe en consumer GPU: no disponible; el tamano del checkpoint (51,28 GB) supera la VRAM de las GPU consumer habituales, aunque no se han publicado pruebas en ellas.
- Memoria de host: se requiere RAM de host para la tabla n-gram en FP8 de 20,48 GB y la carga del checkpoint; las mediciones se hicieron en un host de 64 GB.
- Entorno de ejecucion: Linux x86-64, glibc 2.34+, Python 3.12, driver compatible con CUDA 13.2, vLLM con adaptador Marlin incluido y `--trust-remote-code`.
- Opciones de despliegue: vLLM con el lanzador `runtime/serve.sh` incluido; el servidor escucha en loopback y el puerto se cambia con la variable `PORT`. Los binarios SM89 incluidos evitan compilar con NVCC local, aunque Triton y vLLM siguen compilando kernels; existe la opcion `--from-source` para compilar con CUDA Toolkit 13.2.
- Latencia y throughput: 151,97-152,74 tokens/s con un cliente y 627,77-630,45 tokens/s con ocho clientes; intervalo mediano de decodificacion de 6,03 ms (un cliente) y 11,33-11,34 ms (ocho clientes).
- Nota: el repositorio tiene 70,4 GB en total; el checkpoint recomendado de 51,28 GB corresponde a la revision `710955edd337932e6541ec7aca41f04d80839211`. El checkpoint de `main` usa una receta distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select | no disponible (ID indica 35B-A3B) | 1.536 tokens en perfil short-chat | 91,05% acuerdo top-1 con FP8; 152 tokens/s en RTX 6000 Ada 48 GB | apache-2.0 | Hugging Face, 59 descargas |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | referencia profesor FP8 usada para medir el acuerdo | no disponible en la informacion proporcionada | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible (ID indica 35B-A3B) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otras alternativas de la misma categoria (mismo tamano o misma tarea) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de este, que no se detallan.
- Riesgo de alucinacion: no se documenta; la cuantizacion introduce una divergencia del 8,95% de posiciones top-1 respecto al FP8 oficial en prompts fijos y del 19,20% en turnos de dialogo, lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto: el perfil short-chat del lanzador usa 1.536 tokens de contexto, insuficiente para conversaciones largas o documentos extensos; el contexto nativo del modelo base no esta disponible.
- Limitaciones de idioma: solo se soportan ingles y chino; no hay informacion sobre el rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el lanzador usa `--trust-remote-code` con codigo nativo incluido; el autor recomienda revisar el lanzador, el codigo nativo y las versiones de dependencias antes de ejecutarlo.
- Dependencia de hardware y entorno: el adaptador Marlin incluido esta orientado a una unica RTX 6000 Ada de 48 GB (SM89), Linux x86-64, glibc 2.34+, Python 3.12 y CUDA 13.2; otros entornos pueden requerir compilacion desde fuente o no estar soportados.
- Requisitos de memoria de host: la tabla n-gram en FP8 ocupa 20,48 GB de RAM de host, ademas de la carga del checkpoint; no es adecuado para hosts con menos de 64 GB si se sigue el perfil medido.
- Reproducibilidad: los resultados reportados corresponden a la revision `710955edd337932e6541ec7aca41f04d80839211`; la revision `main` usa una receta distinta y sus resultados pueden diferir.
- MTP y prefix caching estan desactivados en las ejecuciones reportadas; activarlos podria cambiar el rendimiento y el acuerdo con el modelo profesor.
- El recuento de parametros del ID (35B-A3B) no esta verificado en la model card; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select
- Revision recomendada (checkpoint de 51,28 GB): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select/tree/710955edd337932e6541ec7aca41f04d80839211
- Resultados agregados de evaluacion: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select/tree/710955edd337932e6541ec7aca41f04d80839211/evaluation
- Lanzador de servido (serve.sh): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select/blob/710955edd337932e6541ec7aca41f04d80839211/runtime/serve.sh
- Instrucciones de Marlin para `main`: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-GPTQ-Style-Select/blob/7f3966de9a3cc720d7dd0cbfb0ab9fc93914e153/README.md#quick-start
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version oficial FP8 usada como referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
