# rwmasood/Qwen2.5-Coder-32B-Palace-LoRA

## Resumen

Qwen2.5-Coder-32B-Palace-LoRA es un adaptador LoRA (entrenado con QLoRA) que especializa el modelo base Qwen/Qwen2.5-Coder-32B-Instruct en la generacion y reparacion de ficheros de configuracion JSON para Palace, un solver de elementos finitos de codigo abierto para electromagnetismo computacional desarrollado por AWS Labs. El adaptador lo publica el usuario rwmasood (autoria del paper: Wasif Masood y Shoaib Noor) y esta pensado para un nicho muy concreto: que el modelo produzca configuraciones que validen contra el esquema JSON de Palace y que el solver acepte.

El problema que resuelve es la fragilidad del formato: un nombre de campo incorrecto, un tipo mal puesto o una unidad mal escalada cambia silenciosamente la fisica del problema, incluso cuando el JSON es sintacticamente valido. Los modelos de codigo generalistas fallan en este tipo de esquemas cientificos poco comunes, de modo que el adaptador ensena el vocabulario exacto y los idiomas del esquema de Palace (v0.14.0).

Tecnicamente es un adaptador PEFT de rango 64 sobre un transformer denso de 32B parametros, con licencia Apache 2.0 y un unico idioma declarado (ingles). Su relevancia actual radica en el enfoque de "reparacion de configuracion cientifica con verificacion ejecutable", presentado en el workshop VeriCodeGen de NeurIPS 2026, y en que demuestra como un adaptador pequeno puede especializar un modelo grande en un dominio tecnico estrecho sin reentrenar los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Qwen2.5-Coder-32B-Instruct) con adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 32B en el modelo base; el adaptador LoRA no declara numero de parametros (repo de 2,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso secuencias de 8192 tokens) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 (QLoRA); el adaptador se sirve en bf16 sobre el base. Otras cuantizaciones del base: no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (sujeta tambien a la licencia del modelo base Qwen2.5-Coder-32B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-32B-Instruct, un transformer decoder-only denso de 32B parametros. El entrenamiento emplea QLoRA con el modelo base cuantizado en 4-bit NF4, rango LoRA 64, alpha 128 y dropout 0.05, aplicado a todas las proyecciones lineales (q, k, v, o, gate, up, down). El dataset consta de 3.296 pares instruccion/respuesta (199 reservados para validacion) derivados del esquema JSON de Palace, su documentacion y las configuraciones de ejemplo incluidas, renderizados como tareas de autoria de configuracion y de reparacion dirigida. Se uso plantilla ChatML con perdida solo sobre las respuestas.

El schedule fue de 3 epocas, longitud de secuencia 8192, tamano de batch efectivo 16 (micro-batch 4 x acumulacion de gradiente 4), learning rate 1e-4 con decaimiento coseno, warmup 0.03, AdamW-8bit paginado, bf16 y semilla 17. Las herramientas fueron PEFT 0.19.1, Axolotl 0.17.0 y Transformers. El adaptador se entrena contra artefactos de Palace v0.14.0. No se documentan innovaciones arquitectonicas propias mas alla del ajuste fino; el interes tecnico esta en el pipeline de datos derivado de esquema y en la verificacion ejecutable de las salidas.

## Capacidades

- Generacion de configuraciones JSON de Palace a partir de una descripcion en lenguaje natural del problema (electrostatico, magnetostatico o electromagnetico forzado).
- Reparacion de configuraciones rotas: violaciones de esquema, tipos incorrectos, enums invalidos, referencias a mallas inexistentes y secciones obligatorias ausentes.
- Generacion de codigo y texto conversacional heredada del modelo base Qwen2.5-Coder-32B-Instruct (fuera del dominio Palace, sin garantias especificas del adaptador).
- Soporte de plantilla de chat ChatML con roles system/user/assistant.
- Salida estructurada en JSON orientada a ser ejecutada por el solver, no a consumo como prosa.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Autoria de configuraciones electrostaticas: un ingeniero describe un condensador de placas paralelas con atributos de malla concretos y el adaptador genera el JSON con las secciones y unidades correctas, listo para validar contra el esquema.
- Reparacion automatizada en CI: dado un config que falla la validacion de esquema o `palace --dry-run`, el adaptador propone una version corregida que se puede verificar en el pipeline antes de lanzar el solver.
- Migracion de configuraciones entre estudios: al reutilizar ejemplos existentes de Palace, el adaptador puede reescribir secciones para un nuevo problema manteniendo el vocabulario exacto del esquema v0.14.0.
- Asistencia a investigadores en electromagnetismo computacional: reduce el tiempo de iteracion sobre errores de tipo, enums invalidos y referencias de malla colgantes que de otro modo requieren leer el esquema a mano.
- Generacion de plantillas base para nuevos dominios fisicos: a partir de una descripcion breve se obtiene un esqueleto de configuracion que el usuario ajusta y valida numericamente.
- Servicio interno de soporte a simulaciones: desplegado con vLLM como modulo LoRA (`palace`) junto al modelo base, permite atender peticiones de generacion y reparacion de configs desde una herramienta interna.
- Documentacion tecnica asistida: el adaptador puede producir ejemplos de configuracion coherentes con el esquema para incluir en guias internas, siempre que se validen antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32B en bf16 requiere aproximadamente 64 GB de VRAM solo para pesos; en cuantizacion de 4 bits se reduce a unos 18-20 GB, aunque la informacion proporcionada no detalla cuantizaciones del base ni cifras oficiales.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para configuraciones cuantizadas; RTX 4090 (24 GB) solo viable con cuantizacion agresiva del base.
- Cabe en GPU de consumo: posible en RTX 4090/3090 con cuantizacion de 4 bits, con margen ajustado para contexto largo; no cabe en GPU de 16 GB o menos.
- Opciones de despliegue: vLLM con `--enable-lora --lora-modules palace=<adaptador> --max-lora-rank 64`; Transformers + PEFT con `PeftModel.from_pretrained`; el resto de stacks (llama.cpp, Ollama, TGI) no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Palace-LoRA | 32B base + adaptador LoRA | No disponible | Configuracion JSON de Palace (v0.14.0) | Apache 2.0 | Hugging Face (20 descargas) |
| Qwen2.5-Coder-32B-Instruct | 32B | No disponible en la informacion proporcionada | Codigo generalista | Apache 2.0 | Hugging Face |
| Modelos de codigo generalistas de ~30B | ~30B | Variable | Codigo generalista, sin esquema Palace | Variable | Multiples |

La comparativa cuantitativa de rendimiento no esta disponible: la model card no publica metricas frente al modelo base ni frente a alternativas.

## Limitaciones y advertencias

- Las configuraciones generadas deben validarse siempre contra el esquema JSON de Palace y ejecutarse con `palace --dry-run` antes de confiar en ellas.
- Un config puede pasar la validacion de esquema y el dry-run y aun asi ser fisicamente incorrecto; por ejemplo, una unidad de longitud `L0` mal escalada produce un sistema fisico distinto que se ejecuta sin errores. Conviene contrastar la salida numerica con una referencia o solucion analitica.
- El adaptador esta entrenado contra Palace v0.14.0; otras versiones pueden tener un esquema distinto y degradar la calidad de las salidas.
- Riesgo de alucinacion en nombres de campo, enums o referencias de malla fuera del vocabulario visto en entrenamiento.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Dataset de entrenamiento pequeno (3.296 pares), lo que limita la cobertura de casos poco frecuentes del esquema.
- Uso comercial permitido por Apache 2.0, pero sujeto tambien a la licencia del modelo base Qwen2.5-Coder-32B-Instruct, que debe cumplirse.
- No se declaran sesgos especificos; al ser un adaptador de dominio tecnico, el riesgo principal es de correccion tecnica mas que de sesgo social.
- El identificador del adaptador en los ejemplos de la model card (`empirischtech/...`) difiere del ID del repositorio publicado (`rwmasood/...`); conviene verificar la ruta correcta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwmasood/Qwen2.5-Coder-32B-Palace-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Dataset: https://huggingface.co/datasets/empirischtech/Palace-Config-Repair
- Paper (NeurIPS 2026 Workshop on AI for Verifiable Coding): https://neurips.cc/virtual/2026/loc/atlanta/171447
- Repositorio de Palace (AWS Labs): https://github.com/awslabs/palace
