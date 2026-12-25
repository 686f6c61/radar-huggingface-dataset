# sunshy-1/Ouro-2.6B-DSpark

## Resumen

Ouro-2.6B-DSpark es un modelo borrador (drafter) para decodificacion especulativa paralela, entrenado especificamente para el modelo objetivo ByteDance/Ouro-2.6B, un transformer con arquitectura de bucles (looped transformer). Lo publica el usuario sunshy-1 en Hugging Face como parte del proyecto LoopedSpec-Bench y del trabajo titulado "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers". Su funcion no es generar texto de forma autonoma, sino proponer multiples tokens en paralelo que el modelo objetivo verifica despues, acelerando la inferencia sin alterar la distribucion de salida del modelo base.

El repositorio es un artefacto de investigacion muy ligero: 0,6 GB y 303.066.625 parametros segun los metadatos del Hub, con solo dos archivos relevantes (`config.json` y `model.safetensors`). La relevancia actual radica en que la decodificacion especulativa clasica asume un modelo autoregresivo estandar, mientras que los looped transformers (como la familia Ouro de ByteDance) reutilizan capas en varios pasos de recurrencia, lo que rompe esas suposiciones; DSpark propone un borrador que predice varios tokens en paralelo y adapta dinamicamente el numero de posiciones a verificar.

Al tratarse de un repositorio recien creado (25 de diciembre de 2026), sin descargas ni likes, sin licencia declarada y sin idiomas declarados, debe considerarse material experimental de benchmark, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa paralela (DSpark) sobre transformer con bucles (looped transformer); arquitectura interna exacta no disponible |
| Parametros totales | 303.066.625 (metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`), PyTorch |

## Arquitectura y entrenamiento

DSpark es un drafter paralelo: en lugar de proponer tokens uno a uno de forma autoregresiva, predice varias posiciones simultaneamente y decide cuantas posiciones someter a verificacion en cada paso. Esta disenado para emparejarse con ByteDance/Ouro-2.6B, un looped transformer en el que las capas se aplican repetidamente, lo que complica el uso de tecnicas de decodificacion especulativa convencionales. El trabajo asociado, "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers", evalua el metodo dentro del banco LoopedSpec-Bench.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre innovaciones adicionales distintas del mecanismo de prediccion paralela y la adaptacion del numero de posiciones a verificar. Tampoco se detalla la configuracion de capas, cabezas o dimensiones del borrador mas alla del recuento de parametros.

## Capacidades

- Generacion de borradores de tokens en paralelo para verificacion por parte de Ouro-2.6B (no es un generador de texto autonomo).
- Adaptacion dinamica del numero de posiciones a verificar por paso de decodificacion.
- Integracion con inferencia en modo de peticion unica y con continuous batching, segun el benchmark del proyecto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (heredado del modelo objetivo, no del borrador).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: pensado exclusivamente para acelerar la decodificacion del modelo objetivo Ouro-2.6B.

## Casos de uso

- Aceleracion de inferencia de Ouro-2.6B en modo peticion unica: el borrador propone varios tokens por paso y el modelo objetivo los verifica, reduciendo el numero de pasos autorregresivos necesarios; el benchmark del proyecto reporta speedup y longitud media de aceptacion.
- Servidores de inferencia con continuous batching: el repo indica que el benchmark cubre batching continuo, por lo que es aplicable a despliegues con multiples peticiones concurrentes sobre Ouro-2.6B.
- Evaluacion academica de decodificacion especulativa en looped transformers: el modelo sirve como referencia reproducible dentro de LoopedSpec-Bench para comparar metodos de drafting en arquitecturas con bucles.
- Experimentos de investigacion sobre longitud de aceptacion: permite medir la longitud media de aceptacion y el speedup en tareas como GSM8K con el script `code/run.sh --models ouro26 --tasks GSM8K --methods DSpark`.
- Prototipado de pipelines de generacion de bajo coste sobre el modelo base: al ser un repositorio de 0,6 GB, se puede integrar en un entorno de pruebas junto al objetivo sin gran huella de disco.
- Analisis de la interaccion entre recurrencia de capas y verificacion especulativa: util para investigar por que los metodos clasicos fallan en looped transformers y como lo mitiga DSpark.
- Reproduccion de resultados del paper: el flujo documentado (descarga del drafter, colocacion del objetivo en `code/models/Ouro-2.6B/` y ejecucion de `code/run.sh`) permite replicar las cifras publicadas.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que el benchmark del proyecto reporta speedup y longitud media de aceptacion en peticion unica y en continuous batching, pero no incluye las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 0,6 GB, lo que sugiere una huella pequena para el borrador, pero requiere cargar simultaneamente el modelo objetivo Ouro-2.6B (2,6B de parametros).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del modelo objetivo, no documentada.
- Opciones de despliegue: el flujo documentado usa el codigo de LoopedSpec-Bench (`code/run.sh`) con descarga via `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el benchmark mide speedup y longitud media de aceptacion, pero sin valores publicados.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros borradores especulativos ni de sus cifras de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo funciona como borrador de Ouro-2.6B; usarlo con otro objetivo invalida el mecanismo.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor o consultarse el proyecto LoopedSpec-Bench.
- Idiomas y contexto no documentados: imposible garantizar cobertura multilingue ni longitudes de contexto concretas.
- Repositorio recien creado (25 de diciembre de 2026), con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento demostrado.
- Riesgo de alucinacion: no aplica de forma directa porque el borrador solo propone tokens que el modelo objetivo puede rechazar; aun asi, una aceptacion excesiva degradaria la calidad, y no se documentan tasas de aceptacion.
- No hay informacion sobre sesgos, datos de entrenamiento ni filtros de seguridad.
- En produccion, la ganancia real depende del objetivo, del hardware y del patron de carga; sin cifras publicadas de speedup, la mejora no puede presuponerse.
- Requiere emparejar una revision concreta del modelo base: la model card enlaza la revision `1ed04250da1a9936042725d302e81c8fa2ab5abd` de ByteDance/Ouro-2.6B.

## Enlaces

- Hugging Face: https://huggingface.co/sunshy-1/Ouro-2.6B-DSpark
- Coleccion LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Codigo del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench
- Modelo objetivo (revision concreta): https://huggingface.co/ByteDance/Ouro-2.6B/tree/1ed04250da1a9936042725d302e81c8fa2ab5abd
