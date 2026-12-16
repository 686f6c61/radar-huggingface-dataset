# pgarba/kraftwerk-re-qwen3-8b-v1-gguf

## Resumen

Kraftwerk-RE Qwen3-8B v1 es un ajuste fino (LoRA) de Qwen/Qwen3-8B orientado especificamente a ingenieria inversa de binarios: recuperacion de prototipos C, nombres de funciones y variables, y estructuras a partir de la salida pseudo-C que genera el pipeline MLIR/LLVM de Kraftwerk Studio. Lo publica pgarba, autor del proyecto Kraftwerk, y esta pensado para ejecutarse en local mediante llama.cpp y consumirse desde la herramienta kraftwerk-server.

El modelo tiene 8.190.735.360 parametros (8B, arquitectura transformer densa de Qwen3), se distribuye en GGUF cuantizado a Q6_K (6,3 GB) y se acompaña de un drafter DFlash en Q8_0 (1,1 GB) para decodificacion especulativa con `--spec-type draft-dflash`, lo que eleva el throughput de 110,9 a 165,9 tokens por segundo en una RX 7900 XTX. La relevancia actual es que permite un flujo de descompilacion asistida completamente offline, sin enviar binarios propietarios a APIs externas, con licencia Apache-2.0.

El entrenamiento se hizo con LoRA en bf16 sobre datos extraidos de 20 bibliotecas C/C++ de codigo abierto y DLL de Windows, con 32.000 ejemplos y unos 39 millones de tokens. Es un modelo de nicho: su utilidad fuera de tareas de reversing es limitada y hereda las capacidades generales de Qwen3-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino LoRA sobre Qwen/Qwen3-8B |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 24.576 tokens en la configuracion de ejemplo de llama-server (ventana nativa de Qwen3-8B: no disponible en la informacion) |
| Tipos de cuantizacion | Q6_K para el modelo objetivo; Q8_0 para el drafter DFlash |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache-2.0 (drafter DFlash: MIT) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8B parametros, y se ajusta mediante LoRA puro en bf16 con rango 32 y alpha 64 aplicado a todas las proyecciones de atencion y MLP. El entrenamiento uso `completion_only_loss=True`, `max_seq_len=3072`, 2.000 pasos de optimizador sobre 32.000 ejemplos equilibrados (aproximadamente 39 millones de tokens), completado en unas 12 horas en una unica AMD Radeon RX 7900 XTX con ROCm. La validacion en held-out alcanzo `eval_loss = 0.7132` y un 86,68% de exactitud por token sobre 1.500 ejemplos de proyectos no vistos.

Los datos consisten en pares deduplicados y equilibrados de pseudo-C con y sin simbolos de depuracion, LLVM IR y tareas de recuperacion de tipos, extraidos con `tools/kraftwerk-extract` de 20 bibliotecas C/C++ compiladas con GCC y Clang en `-O1`, `-O2`, `-Os` con DWARF `-g`, ademas de DLL nativas de Windows x64/x86. La innovacion operativa principal no esta en la arquitectura sino en el empaquetado: el modelo se acompaña de un drafter DFlash (z-lab/Qwen3-8B-DFlash-b16, convertido a Q8_0) que permite decodificacion especulativa sin perdida dentro de llama.cpp, reduciendo el tiempo por funcion de ~1,0 s a ~0,78 s.

## Capacidades

- Generacion de texto en ingles con el estilo de salida pseudo-C de Kraftwerk (MLIR/LLVM).
- Nombrado de funciones a partir de pseudo-C sin simbolos (`runNaming` con salida JSON estricta).
- Nombrado de parametros y variables locales.
- Recuperacion de prototipos C y de definiciones de struct.
- Salida JSON valida de forma consistente (100% en los conjuntos held-out evaluados).
- Modo conversacional y compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`) a traves de llama-server.
- Razonamiento desactivable: la configuracion recomendada usa `--reasoning-budget 0`, es decir, se recomienda desactivar el modo de razonamiento de Qwen3 para estas tareas.
- Soporte de decodificacion especulativa mediante drafter DFlash (`--spec-type draft-dflash`).
- Capacidades generales heredadas de Qwen3-8B (codigo, matematicas, tool calling): no verificadas ni evaluadas en la informacion disponible para este ajuste.

## Casos de uso

- Descompilacion asistida en Kraftwerk Studio: `kraftwerk-server target.bin --llm=http://127.0.0.1:8080/v1` conecta el pipeline de extraccion MLIR/LLVM al modelo local para renombrar funciones y variables de un binario sin simbolos, manteniendo el binario dentro de la maquina.
- Analisis de malware y muestras sensibles: al ejecutarse en local con llama.cpp, permite procesar binarios que no pueden enviarse a APIs en la nube; el throughput de ~0,78 s por funcion con DFlash hace viable el analisis de cientos de funciones.
- Ingenieria inversa de bibliotecas de codigo abierto: reconstruccion de prototipos y structs de bibliotecas como libpng, zlib, lua, pcre2 o cjson, utiles para auditar cambios entre versiones o recuperar interfaces perdidas.
- Analisis de DLL de Windows: el modelo se entreno especificamente con DLL nativas x64/x86 y logra un 90,0% de exactitud en nombres de variables en el conjunto held-out de Windows, lo que lo hace adecuado para triaje de componentes propietarios.
- Integracion en pipelines de CI/CD de reversing: el servidor expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1` con `--parallel 4`, permitiendo procesar lotes de funciones en paralelo dentro de un flujo automatizado de analisis.
- Documentacion retroactiva de firmware o codigo legado: generar nombres descriptivos y firmas C para funciones sin documentar, acelerando la comprension de codigo heredado compilado sin simbolos.
- Prototipado de herramientas de analisis: el formato JSON estricto de `runNaming` facilita integrar el modelo como componente de un analizador estatico propio sin postprocesado fragil.

## Benchmarks y rendimiento

Evaluado en conjuntos estrictamente held-out (50 funciones OSS con DWARF de libpng, zlib, lua, pcre2 y cjson; 50 funciones de DLL de Windows no vistas) sobre una AMD Radeon RX 7900 XTX de 24 GB:

| Metrica | OSS held-out (50 funcs) | Windows held-out (50 funcs) |
|---|---:|---:|
| Tasa de JSON valido | 100,0% (0 errores) | 100,0% (0 errores) |
| Exactitud de nombre de funcion | 8,0% | 0,0% |
| F1 de subtokens de funcion | 0,145 | 0,204 |
| Exactitud de nombre de variable | 3,3% | 90,0% |
| F1 de subtokens de variable | 0,063 | 0,900 |
| Colisiones de variables intra-funcion | 26 | 0 |

Throughput en RX 7900 XTX (Vulkan, un slot, 10 funciones OSS held-out):

| Modo de decodificacion | Velocidad de generacion | Tiempo total (10 funcs) |
|---|---:|---:|
| `raw` (Q6_K) | 110,9 t/s | 10,23 s (~1,0 s/func) |
| `--spec-type draft-dflash` (qwen3-8b-dflash-b16-q8_0.gguf) | 165,9 t/s | 7,76 s (~0,78 s/func) |

Validacion de entrenamiento: `eval_loss = 0.7132` y 86,68% de exactitud por token sobre 1.500 ejemplos de proyectos no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,3 GB para el modelo Q6_K; ~7,4 GB si se suma el drafter DFlash Q8_0 (1,1 GB). El repo completo ocupa 7,8 GB.
- GPU recomendadas: el autor evalua en AMD Radeon RX 7900 XTX (24 GB) con Vulkan y ROCm. Cualquier GPU con 8 GB o mas de VRAM deberia poder cargar el modelo Q6_K; para contexto de 24.576 tokens con `--parallel 4` conviene disponer de 12-24 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo RTX 3060 Ti/4060 Ti 8 GB, RTX 4070, RTX 4090, RX 7900 XTX). El autor usa `GGML_VK_VISIBLE_DEVICES=0` en equipos multi-GPU para fijar Vulkan a la GPU principal.
- Opciones de despliegue: llama.cpp / llama-server (libreria declarada), con soporte de `--spec-type draft-dflash`, `-ngl 99 -ngld 99`, `--ctx-size 24576`, `--parallel 4`, `--reasoning-budget 0` y `--jinja`. No se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 110,9 t/s en modo raw y 165,9 t/s con DFlash en RX 7900 XTX, equivalente a ~1,0 s y ~0,78 s por funcion respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraftwerk-re-qwen3-8b-v1 (este) | 8B denso | 24.576 en config de ejemplo | Fine-tune LoRA para reversing / pseudo-C | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-8B (base) | 8B denso | no disponible en la informacion | Modelo generalista | Apache-2.0 | Hugging Face |
| z-lab/Qwen3-8B-DFlash-b16 | 8B (drafter) | no disponible | Decodificacion especulativa | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se ofrece comparacion numerica de rendimiento. El modelo base Qwen3-8B es el punto de partida del ajuste; el drafter DFlash no es un modelo alternativo sino un complemento de inferencia.

## Limitaciones y advertencias

- Exactitud baja en nombres de funciones: 8,0% de coincidencia exacta en OSS y 0,0% en Windows; el F1 de subtokens (0,145 y 0,204) indica que los nombres generados son aproximados, no fiables como identificadores definitivos.
- Exactitud de variables muy desigual: 3,3% en OSS frente a 90,0% en Windows, y 26 colisiones de variables intra-funcion en el conjunto OSS. Requiere revision humana.
- Sesgo de dominio: entrenado exclusivamente con el pipeline Kraftwerk y bibliotecas C/C++; su comportamiento fuera de pseudo-C de MLIR/LLVM no esta evaluado.
- Idioma: solo ingles segun los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar firmas o tipos plausibles pero incorrectos; el 100% de JSON valido no implica correccion semantica.
- Recomendacion de desactivar el razonamiento (`--reasoning-budget 0`): con el modo de razonamiento activo el comportamiento no esta validado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el drafter DFlash es MIT y el modelo base Qwen3-8B es Apache-2.0; conviene conservar las atribuciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos.
- El contexto de 24.576 tokens es la configuracion de ejemplo del autor, no necesariamente el limite nativo; no se documenta el maximo real en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgarba/kraftwerk-re-qwen3-8b-v1-gguf
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Repositorio Kraftwerk (extraccion y scripts de entrenamiento): https://github.com/pgarba/kraftwerk
- Blog con detalles de entrenamiento y evaluacion: https://reversing.software/#/post/training-a-local-re-model-for-kraftwerk
