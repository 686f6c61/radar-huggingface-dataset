# omko-ai/Inkling-2-Mini-QNN

## Resumen

Inkling-2-Mini-QNN es una compilación cuantizada a 2 bits del modelo Inkling-2-Mini (26B parámetros en arquitectura MoE) desarrollado por Thinking Machines Lab, adaptada por Omko para ejecutarse sobre la NPU Hexagon del SoC Qualcomm Snapdragon 8 Elite Gen 5 (SM8850) presente en teléfonos Android de gama alta. El objetivo es claro: llevar un modelo de razonamiento de 26B parámetros a un dispositivo móvil con un peso de 9,2 GB y un pico de memoria de 10,5 GB, manteniendo un 82,4% de precisión media sobre seis benchmarks frente al 86,9% del modelo original sin cuantizar.

La relevancia de esta ficha no está en el modelo base, sino en el pipeline de despliegue: Omko publica un runtime propio (`omko`, versión 0.2.0) empaquetado como wheel de Python, junto con los pesos compilados para QAIRT 2.50.40 (Qualcomm AI Runtime). Esto permite lanzar un chat interactivo contra la NPU del teléfono desde un ordenador Linux, macOS o Windows mediante `adb`, con una velocidad de generación de 22,0 tokens/s en un Xiaomi 17 Ultra.

Frente a las alternativas GGUF del mismo modelo cuantizadas a 2 bits (AtomicChat, Unsloth, bartowski), esta build logra entre 3 y 4 veces más velocidad de generación (22,0 tok/s frente a 5,3-6,8 tok/s) y mejor precisión (82,4% frente a 72,7-81,4%), a costa de atarse a hardware Snapdragon y a un runtime propietario de Qualcomm que no es redistribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Inkling-2-Mini); build compilada para NPU Hexagon |
| Parametros totales | 26B (modelo base, segun model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 2 bits (build omko-2bit); repo de 18,8 GB con pesos y runtime |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OOML v1.0 (Omko Open Model License); modelo base Apache 2.0 |
| Formato de pesos | Compilado para QAIRT 2.50.40 (no safetensors ni GGUF); wheel `omko-0.2.0-py3-none-any.whl` incluido |
| Tamano del modelo | 9,2 GB en dispositivo |
| Memoria pico | 10,5 GB |
| Runtime | QAIRT 2.50.40.260831 (Qualcomm, no redistribuible) |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Sistema | Android con depuracion USB + ordenador con `adb` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) de 26B parametros, desarrollado por Thinking Machines Lab y publicado bajo licencia Apache 2.0. La model card de esta build no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion y compilacion: Omko convierte los pesos a 2 bits y los compila para el backend QAIRT de Qualcomm, de modo que la inferencia se ejecuta en la NPU Hexagon en lugar de la CPU. La build incluye ademas el runtime `omko` (commit `5fd3295c7`) como paquete pip, que gestiona la instalacion en `/data/local/tmp/omko` del telefono, la carga del modelo (unos 5 segundos tras la primera copia) y el bucle de chat. La primera instalacion tarda unos 5 minutos por la transferencia de 9,2 GB via `adb`. El tiempo al primer token es de 0,57 s para un prompt de 128 tokens y 1,65 s para uno de 512 tokens.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento de nivel avanzado: la build se evalua sobre GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6.
- Razonamiento matematico competitivo (AIME, HMMT).
- Generacion y comprension de codigo (LiveCodeBench v6).
- Ejecucion local en dispositivo sin conexion a red una vez instalado el modelo.
- Contexto de 32.768 tokens, suficiente para conversaciones largas o documentos tecnicos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Solo ingles; no se declaran capacidades multilingues.

## Casos de uso

- Asistente de razonamiento offline en movil: un telefono Snapdragon 8 Elite Gen 5 puede ejecutar el modelo sin red, util para entornos sin conectividad o con requisitos de privacidad estrictos, ya que los datos no salen del dispositivo.
- Evaluacion de modelos en hardware movil: investigadores que necesitan medir latencia, throughput y calidad de un MoE de 26B directamente en NPU para comparar con alternativas GGUF en CPU.
- Prototipado de aplicaciones Android con IA local: el paquete `omko` y el comando `omko chat` permiten validar rapidamente la viabilidad de un caso de uso antes de invertir en integracion nativa.
- Demostraciones de razonamiento matematico en dispositivo: con 22 tok/s y contexto de 32K, es viable plantear problemas de AIME o HMMT y obtener la cadena de razonamiento completa en el telefono.
- Asistencia a la programacion en movilidad: LiveCodeBench v6 esta entre los benchmarks evaluados, por lo que el modelo puede generar y revisar fragmentos de codigo desde el terminal del telefono.
- Analisis de documentos tecnicos largos: los 32.768 tokens de contexto permiten cargar articulos, especificaciones o logs extensos y hacer preguntas sobre ellos sin salir del dispositivo.
- Banco de pruebas para desarrollo de runtimes: el codigo de `omko` y la integracion con QAIRT sirven como referencia para equipos que quieran portar otros modelos a la NPU Hexagon.

## Benchmarks y rendimiento

La model card reporta una precision media agregada sobre seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6), no resultados individuales por benchmark. La comparativa es entre builds de cuantizacion del mismo modelo base, no frente a otros modelos.

| Build | Tamano (GB) | Velocidad (tok/s) | Precision media |
|---|---|---|---|
| AtomicChat AD-IQ2_M | 8,7 | 6,8 | 72,7% |
| Unsloth UD-Q2_K_XL | 9,1 | 6,5 | 75,7% |
| bartowski IQ2_XXS | 10,3 | 5,3 | 81,4% |
| omko-2bit (esta build) | 9,0 | 22,0 | 82,4% |
| Modelo original (sin cuantizar) | 20,2 | no disponible | 86,9% |

Las builds GGUF se ejecutaron en llama.cpp estandar sobre la CPU del Xiaomi 17 Ultra; la build omko-2bit se ejecuto en la NPU Hexagon del mismo telefono. No se han publicado resultados desagregados por benchmark ni comparaciones con modelos de otros autores en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: telefono Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon. No funciona en otros SoC.
- Memoria en dispositivo: pico de 10,5 GB; el modelo ocupa 9,2 GB en `/data/local/tmp/omko`.
- Ordenador anfitrion: Linux, macOS o Windows con `adb` y `pipx`; se usa solo para instalar y lanzar el chat, no para inferencia.
- Runtime obligatorio: Qualcomm QAIRT 2.50.40.260831, descargable desde el Software Center de Qualcomm. No se puede redistribuir, por lo que no viene incluido en el repo.
- Almacenamiento: 18,8 GB de repo en Hugging Face mas 9,2 GB en el telefono; la primera copia tarda unos 5 minutos.
- No cabe en GPU de consumo ni en CPU convencional mediante este repo; para esos entornos existe la build GGUF (`omko-ai/Inkling-2-Mini-llama_cpp-GGUF`) y la build para Intel Panther Lake (`omko-ai/Inkling-2-Mini-PTL-OV`).
- Throughput medido: 22,0 tok/s de generacion en Xiaomi 17 Ultra.
- Latencia al primer token: 0,57 s con prompt de 128 tokens; 1,65 s con prompt de 512 tokens.
- Carga del modelo tras la primera instalacion: unos 5 segundos.
- Herramienta de diagnostico: `omko doctor omko-ai/Inkling-2-Mini-QNN` verifica el ordenador y el telefono e imprime la correccion de cada problema.

## Comparativa con modelos similares

La comparacion natural es entre builds del mismo Inkling-2-Mini, ya que no hay en la informacion disponible modelos de otros autores con caracteristicas equivalentes (26B MoE en NPU movil).

| Aspecto | omko-2bit (QNN) | GGUF llama.cpp (Omko) | PTL-OV (Intel) | Modelo original |
|---|---|---|---|---|
| Parametros | 26B (MoE) | 26B (MoE) | 26B (MoE) | 26B (MoE) |
| Contexto | 32.768 | no disponible | no disponible | no disponible |
| Tamano | 9,0-9,2 GB | 9,1-10,1 GB | no disponible | 20,2 GB |
| Hardware | NPU Hexagon (SM8850) | GPU/CPU/Mac | GPU Arc B390 (Panther Lake) | no disponible |
| Velocidad | 22,0 tok/s | 5,3-6,8 tok/s (CPU del telefono) | no disponible | no disponible |
| Precision media | 82,4% | 72,7-81,4% | no disponible | 86,9% |
| Licencia | OOML v1.0 | OOML v1.0 | OOML v1.0 | Apache 2.0 |

No se dispone de datos de benchmarks frente a modelos de otros autores (por ejemplo, otros MoE de tamano similar en movil), por lo que esa comparacion se indica como no disponible.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en telefonos con Snapdragon 8 Elite Gen 5 (SM8850). No hay soporte para otros SoC ni para GPU de escritorio en este repo.
- Dependencia de software propietario: requiere QAIRT 2.50.40.260831 de Qualcomm, que no se puede redistribuir y debe descargarse aparte; el runtime `omko` esta atado a esa version concreta y aborta si no coincide.
- Licencia OOML v1.0: es una licencia propia de Omko, no Apache 2.0 (esa es la del modelo base). Antes de uso comercial hay que revisar `LICENSE` y `NOTICE`; las condiciones exactas de explotacion comercial no se detallan en la informacion disponible.
- Solo ingles: el modelo declara `language: en`; no hay soporte multilingue documentado.
- Perdida de precision por cuantizacion: 82,4% frente a 86,9% del original, una caida de 4,5 puntos en la media de seis benchmarks. En tareas de razonamiento matematico y codigo la degradacion puede ser mayor que la media.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan mitigaciones especificas en esta build.
- Sesgos: no se documenta analisis de sesgos en la model card; al ser un modelo entrenado principalmente en ingles, es probable que presente sesgos culturales y linguisticos propios de ese corpus.
- Contexto limitado a 32.768 tokens: insuficiente para documentos muy extensos o conversaciones de muchas horas.
- Proceso de instalacion con friccion: requiere depuracion USB, `adb`, `pipx`, QAIRT y una primera copia de 9,2 GB que tarda unos 5 minutos.
- Repo de 18,8 GB: incluye pesos y wheel del runtime; conviene planificar el espacio en disco del anfitrion.
- Sin soporte documentado de tool calling, agentes o vision: no apto para pipelines que dependan de function calling sin verificacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-QNN
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build GGUF para llama.cpp: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Build para Intel Panther Lake (Arc B390): https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Perfil del autor en Hugging Face: https://huggingface.co/omko-ai
- Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmachines
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/
