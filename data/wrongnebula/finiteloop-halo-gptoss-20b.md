# wrongnebula/finiteloop-halo-gptoss-20b

## Resumen

FiniteLoop-Halo es un ajuste fino del modelo gpt-oss-20b de OpenAI (partiendo de la version BF16 de Unsloth) desarrollado por el usuario wrongnebula para la competicion White Circle Halo. Su proposito es muy especifico: actuar como superoptimizador neuronal para ARM64, traduciendo funciones hoja de x86_64 y especificaciones en lenguaje natural directamente a palabras de codigo maquina ARM64 de 32 bits, sin ensamblador externo, y verificando la equivalencia bit a bit mediante el solver SMT Z3.

El modelo parte de la arquitectura nativa de gpt-oss-20b (transformer con mezcla de expertos, 20.914.757.184 parametros totales) y se post-entrena con SFT y GRPO sobre datos de superoptimizacion, incorporando un bucle CEGIS con parcheo. Es relevante ahora porque demuestra un caso de uso de RLVR (aprendizaje por refuerzo con recompensa verificable) aplicado a generacion de codigo maquina formalmente verificado, un dominio donde los modelos generalistas obtienen resultados nulos.

La model card reporta que la variante SFT v2 alcanza un 24 por ciento de Pass@1 y un 27 por ciento de Pass@4 en verificacion Z3 sobre 2^384 entradas en un conjunto de test de 100 funciones Mach-O reales, frente al 0 por ciento del modelo base. El modelo se distribuye con licencia Apache 2.0 y un unico checkpoint en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (gpt_oss), heredada de gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt_oss de OpenAI, un transformer con mezcla de expertos (MoE) de aproximadamente 21.000 millones de parametros totales, partiendo del checkpoint BF16 publicado por Unsloth. Sobre esa base, el autor aplica un post-entrenamiento en dos fases: primero SFT (v1 con 3 epocas, v2 con 6 epocas mas un bucle CEGIS con parcheo) y despues GRPO offline con la variante DAPO v1. El entrenamiento se ejecuto en un cluster White Circle Halo de 8 GPU H100 con paralelismo de expertos (EP=8), DeepEP y Grouped GEMM.

La innovacion tecnica central es el pipeline de recompensa verificable: las salidas del modelo se comprueban con Z3 SMT sobre todas las entradas del espacio 2^384 y se filtran con CryptoGate para seguridad en tiempo constante, ejecutando la verificacion en una flota paralela en Modal. El modelo genera directamente palabras u32 de codigo maquina ARM64, sin pasar por un ensamblador externo, lo que elimina una fuente de error y permite verificar la equivalencia bit a bit.

## Capacidades

- Traduccion de funciones hoja x86_64 a codigo maquina ARM64 de 32 bits en formato u32_words.
- Generacion de codigo maquina a partir de especificaciones en lenguaje natural.
- Superoptimizacion: produccion de secuencias de instrucciones mas cortas o eficientes que clang -O2 (se reporta una victoria con 4 bytes ahorrados).
- Razonamiento formal: salidas disenadas para ser verificables con Z3 SMT.
- Generacion de codigo seguro en tiempo constante (screening CryptoGate).
- Capacidades generales heredadas del gpt-oss-20b base (generacion de texto, razonamiento y codigo), aunque el ajuste esta orientado al dominio ARM64.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Superoptimizacion de rutinas criptograficas: el modelo puede generar variantes de funciones hoja ARM64 y someterlas a verificacion Z3 y CryptoGate para detectar dependencias de datos que rompan la seguridad en tiempo constante, util en bibliotecas de cifrado.
- Portado de codigo x86_64 a ARM64: traduccion automatizada de funciones hoja (operaciones aritmeticas, mascaras de bits, hashing) a palabras de codigo maquina ARM64, reduciendo el trabajo manual en migraciones a Apple Silicon o servidores ARM.
- Generacion de kernels optimizados para entornos embebidos: produccion de secuencias de instrucciones compactas donde el tamano del binario es critico, con la ventaja de la reduccion de bytes reportada frente a clang -O2.
- Verificacion formal en pipelines de CI: integracion del modelo como generador de candidatos que un verificador Z3 valida antes de aceptar un parche, encajando en flujos de CEGIS automatizados.
- Investigacion en RLVR: uso como caso de estudio de como el aprendizaje por refuerzo con recompensa verificable mejora tareas de codigo con criterio objetivo, replicable en otros dominios con verificador formal.
- Generacion de codigo de bajo nivel asistida por especificacion: dado un contrato en lenguaje natural (por ejemplo, "devuelve el numero de bits a 1"), el modelo emite codigo maquina verificable, util en docencia o prototipado de rutinas de bajo nivel.
- Auditoria de seguridad de rutinas existentes: uso del screening de tiempo constante para identificar funciones que filtran informacion por temporizacion en codigo ARM64.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto held-out grpo_test (n=100, k=4, funciones Mach-O reales), con verificacion Z3 sobre 2^384 entradas y comprobacion de tiempo constante:

| Etapa | Z3 2^384 Pass@1 | Z3 2^384 Pass@4 | Tiempo constante Pass@4 | Victorias de superoptimizacion vs clang -O2 | Puntuacion de politica White Circle |
|---|---:|---:|---:|---:|---:|
| Base gpt-oss-20b | 0,0 % | 0,0 % | 0,0 % | 0 | no disponible |
| Halo SFT v1 (3 epocas) | 6,0 % | 11,0 % | 11,0 % | 0 | 0,710 |
| Halo SFT v2 (6 epocas + CEGIS PATCH) | 24,0 % | 27,0 % | 27,0 % | 1 (ahorro de 4 bytes) | 0,793 |
| Halo Offline GRPO (DAPO v1) | 13,0 % | 19,0 % | 19,0 % | 0 | 0,828 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB de pesos, mas overhead de activaciones y cache KV; se recomienda al menos 48-80 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con paralelismo de expertos (el autor uso 8x H100 con EP=8).
- En GPU de consumo: no cabe en BF16 en tarjetas de 24 GB (RTX 4090) sin cuantizacion; con cuantizacion de 4 bits podria aproximarse a unos 12-14 GB, pero no se han publicado pesos cuantizados en el repo.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo gpt_oss en safetensors, es compatible con stacks que soporten esa arquitectura (vLLM, TGI), aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FiniteLoop-Halo (este) | 20,9 B | no disponible | Superoptimizacion ARM64 con verificacion Z3 | Apache 2.0 | Hugging Face |
| gpt-oss-20b (OpenAI) | ~21 B | no disponible | Modelo generalista MoE | Apache 2.0 | Hugging Face |
| Modelos especializados en codigo maquina | no disponible | no disponible | Generacion de ensamblador | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas especializadas en superoptimizacion o generacion de codigo maquina en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta orientado a funciones hoja x86_64 y ARM64; el rendimiento fuera de ese ambito no esta caracterizado.
- Tasa de exito limitada: incluso la mejor variante (SFT v2) solo alcanza un 27 por ciento de Pass@4, por lo que la mayoria de las generaciones no superan la verificacion formal.
- El GRPO offline mejora la puntuacion de politica (0,828) pero empeora el Pass@1 (13 por ciento) respecto a SFT v2, lo que sugiere un desajuste entre la recompensa de politica y la verificacion final.
- Riesgo de alucinacion en la generacion de instrucciones: secuencias de codigo maquina plausibles pero incorrectas son el modo de fallo principal; por eso el modelo requiere verificacion Z3 obligatoria antes de cualquier uso.
- Sesgos conocidos: no disponibles.
- Idiomas: no disponible; la model card esta en ingles y no se documenta soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b impone sus propias condiciones que conviene revisar.
- El checkpoint se publico el 2 de diciembre de 2026 con 19 descargas y 0 likes; es un artefacto de competicion sin validacion externa independiente.
- No se han publicado pesos cuantizados ni guias de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrongnebula/finiteloop-halo-gptoss-20b
- Modelo base (Unsloth gpt-oss-20b BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
