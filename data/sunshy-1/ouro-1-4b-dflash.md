# sunshy-1/Ouro-1.4B-DFlash

## Resumen

Ouro-1.4B-DFlash es un modelo borrador (draft model) paralelo entrenado para acelerar la inferencia de ByteDance/Ouro-1.4B mediante decodificacion especulativa. Lo publica el usuario sunshy-1 en Hugging Face como parte del proyecto LoopedSpec-Bench, asociado al articulo "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers" (arXiv:2612.41996). No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo Ouro-1.4B verifica en paralelo con DDTree, reduciendo la latencia de decodificacion.

El interes tecnico reside en que Ouro-1.4B es un transformer con bucles (looped transformer), una arquitectura poco habitual donde la decodificacion especulativa clasica no funciona igual que en transformers estandar. DFlash aborda ese caso concreto y el repositorio incluye el codigo de evaluacion, los prompts y los scripts para medir speedup y longitud media de aceptacion tanto en peticiones individuales como en batching continuo.

El checkpoint ocupa 0,9 GB en el Hub y declara 432.052.224 parametros en los metadatos de pesos. La model card no documenta licencia, idiomas ni pipeline, y el repositorio tiene un uso muy bajo (28 descargas, 0 likes), por lo que debe tratarse como material de investigacion mas que como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador paralelo para decodificacion especulativa sobre un transformer con bucles (looped transformer); compatible con verificacion por arbol DDTree |
| Parametros totales | 432.052.224 (metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

DFlash es un draft model paralelo disenado especificamente para Ouro-1.4B, un modelo base de ByteDance construido sobre looped transformers. En lugar de generar candidatos de forma autoregresiva token a token, el borrador propone varios tokens de una vez y el modelo objetivo los verifica en paralelo; la model card indica que DDTree emplea los mismos pesos para la verificacion en arbol. El objetivo declarado es medir speedup y longitud media de aceptacion en dos regimenes: peticiones individuales y batching continuo.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica la dimension oculta, el numero de capas ni el mecanismo de atencion del borrador. La innovacion destacable es precisamente el enfoque: adaptar la decodificacion especulativa a transformers con bucles, un regimen donde las tecnicas estandar de drafting pierden eficacia, y hacerlo dentro de un banco de pruebas reproducible (LoopedSpec-Bench) con scripts de evaluacion publicados.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Ouro-1.4B.
- Verificacion en arbol mediante DDTree reutilizando los mismos pesos del borrador.
- Evaluacion de speedup y longitud media de aceptacion en peticiones individuales.
- Evaluacion en regimen de batching continuo.
- Integracion con el arnes de LoopedSpec-Bench (comandos `run.sh` con tareas como GSM8K y metodo DFlash).
- No es un modelo de proposito general: no se documentan capacidades de razonamiento, codigo, vision, tool calling, agentes ni multilingueismo propias.

## Casos de uso

- Aceleracion de inferencia de Ouro-1.4B en investigacion: el borrador se carga junto al modelo objetivo y se usa para reducir el numero de pasos de decodificacion, midiendo el speedup con los scripts de LoopedSpec-Bench.
- Reproduccion de resultados del paper: el repositorio permite replicar las cifras de speedup y aceptacion del articulo arXiv:2612.41996 sobre las tareas publicadas (por ejemplo GSM8K).
- Estudio de decodificacion especulativa en looped transformers: sirve como referencia para comparar metodos de drafting en arquitecturas con bucles frente a transformers estandar.
- Evaluacion en batching continuo: util para medir como se comporta la aceptacion de candidatos cuando el servidor atiende varias peticiones simultaneas, un escenario relevante para despliegues con vLLM o TGI.
- Base para entrenar borradores propios: el par config.json + model.safetensors y el codigo asociado sirven de plantilla para adaptar DFlash a otros modelos de la familia Ouro.
- Docencia y formacion tecnica: ejemplo practico y reproducible de verificacion por arbol (DDTree) con pesos compartidos entre borrador y verificador.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que el arnes de evaluacion reporta speedup y longitud media de aceptacion, pero no incluye las cifras obtenidas.

## Requisitos de hardware

- El checkpoint del borrador ocupa 0,9 GB en disco y declara 432 millones de parametros; en fp16 el peso ronda los 0,86 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- Requiere cargar ademas el modelo objetivo ByteDance/Ouro-1.4B, de 1.4B parametros, lo que suma aproximadamente 2,8 GB en fp16.
- GPU recomendadas: no hay datos especificos; por tamano, el conjunto borrador + objetivo cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Opciones de despliegue: el flujo documentado es el arnes de LoopedSpec-Bench (`bash code/run.sh --models ouro14 --tasks GSM8K --methods DFlash`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la evaluacion publicada mide speedup y longitud media de aceptacion, pero sin cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunshy-1/Ouro-1.4B-DFlash | 432 M | no disponible | Borrador paralelo para Ouro-1.4B | no disponible | Hugging Face, 28 descargas |
| ByteDance/Ouro-1.4B | 1.4 B (nominal) | no disponible | Modelo objetivo (looped transformer) | no disponible | Hugging Face |
| Borradores EAGLE / Medusa para transformers estandar | no disponible | no disponible | Decodificacion especulativa generica | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre DFlash y otros metodos de drafting en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Ouro-1.4B y el arnes de evaluacion no genera respuestas utiles.
- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; conviene consultar la licencia de ByteDance/Ouro-1.4B antes de cualquier despliegue.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un borrador, los errores se manifiestan como rechazos de candidatos y perdida de speedup, no como texto incorrecto.
- El repositorio tiene un uso muy bajo (28 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- No se documenta compatibilidad con servidores de inferencia estandar (vLLM, TGI, llama.cpp), por lo que la integracion en produccion exigiria trabajo adicional.
- El articulo asociado (arXiv:2612.41996) y el codigo de LoopedSpec-Bench son la referencia obligada para validar cualquier cifra de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunshy-1/Ouro-1.4B-DFlash
- Modelo objetivo ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B/tree/574fa66cb8bf5abdc979642d01cf2b79b16bfab1
- Coleccion LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Codigo LoopedSpec-Bench: https://github.com/sunshy-1/LoopedSpec-Bench
- Articulo arXiv: https://arxiv.org/abs/2612.41996
