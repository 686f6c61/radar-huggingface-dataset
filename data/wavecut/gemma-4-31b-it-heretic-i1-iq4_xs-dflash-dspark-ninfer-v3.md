# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3

## Resumen

Este repositorio no contiene un modelo original, sino un artefacto de inferencia empaquetado para NInfer v3 a partir de una cadena de derivaciones sobre Gemma 4 31B it. La cadena es: el modelo base de Google, un tune "heretic" (decensurado por abliteration) de coder3101, una cuantizacion IQ4_XS con imatrix de mradermacher, y finalmente este empaquetado de WaveCut que anade dos drafters para decodificacion especulativa. El resultado es un unico fichero `.ninfer` de 18,89 GiB que no requantiza los bloques del GGUF original.

La relevancia practica esta en el formato: agrupa en un solo artefacto el modelo cuantizado y dos cabezas de borrador (DFlash, entrenada sobre el tune heretic, y DSpark, entrenada sobre el Gemma 4 original de Google), ademas de la plantilla de chat canonica de Google y un tokenizador con la correccion de tokens glitch. Esto permite acelerar la generacion en hardware consumer, concretamente apuntando a una RTX 3090, sin necesidad de gestionar ficheros separados.

Conviene subrayar que es un artefacto de nicho: depende de una rama concreta del proyecto NInfer (`iamwavecut/ninfer-all`, commit `3516fe5e` o posterior para los drafters), tiene 173 descargas y una licencia Apache 2.0 declarada por el autor del empaquetado, si bien el modelo base de Google arrastra su propia licencia Gemma 4. Las capacidades del modelo subyacente (Gemma 4 31B) no estan documentadas en esta ficha mas alla de lo que indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), 60 bloques: 50 de atencion con ventana deslizante y 10 de atencion completa; MLP GeGLU denso |
| Parametros totales | 31B (segun denominacion del modelo base); el artefacto declara 950 parametros en 784 objetos tras el empaquetado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explicita; el drafter DFlash usa ventana deslizante de 2.048 posiciones |
| Tipos de cuantizacion | IQ4_XS (cuerpo principal), Q8_G32 (proyecciones de drafters, 8 bits con grupos de 32 y escalas FP16), Q6_K (tabla de tokens y cabeza atada), BF16 (normas y tablas del cabezal Markov de DSpark), FP32 (normas y escalares de capa) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (declarada en el repo); el modelo base remite a la licencia Gemma 4 de Google |
| Formato de pesos | `.ninfer` (un unico fichero de 20.284.868.864 bytes, 18,89 GiB, SHA-256 `83be6dcf…`); derivado de GGUF IQ4_XS |

Detalles adicionales del empaquetado:

| Componente | Representacion |
|---|---|
| Bloques del modelo | 60 bloques de anchura 5.376; Q, K, V y las filas gate/up del MLP comparten padre; MLP GeGLU de anchura 21.504 |
| Tabla de tokens y cabeza atada | Q6_K, tomada del GGUF |
| Normas y escalares de capa | FP32 |
| Drafter DFlash | 5 capas de anchura 5.376 (4 con ventana deslizante sobre 2.048 posiciones, 1 de atencion completa), MLP de anchura 10.752, 64 cabezas de consulta sobre 8 cabezas KV de 128; lee estados ocultos tras los bloques 1, 12, 23, 35, 46 y 57 y propone un bloque de 16 posiciones |
| Drafter DSpark | Mismo backbone, reentrenado por Hikari07jp desde el DFlash de z-lab, con cabezal Markov de rango 256 (dos tablas BF16 de 262.144 × 256) |
| Tokenizador | El de coder3101 en `9a1c7f5d` (identico al de Google), con la correccion de tokens glitch aplicada a Gemma 4 E2B/E4B/12B |
| Plantilla de chat | La canonica de `google/gemma-4-31B-it` en `842da379` (sha256 `ae53464b…`), con las correcciones de Google para turnos de tool calling |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B it, un transformer denso con 60 bloques que combina atencion con ventana deslizante (50 bloques) y atencion completa (10 bloques), anchura de 5.376 y MLP GeGLU de 21.504. Sobre el se aplico el proceso heretic de abliteration, que elimina la mayoria de los rechazos del modelo original; la model card de coder3101 reporta 15 rechazos de 100 prompts de prueba frente a 99 de 100 del modelo de Google, con una divergencia KL de 0,0434 respecto a el (medido sobre el tune BF16, no sobre este fichero). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica de este artefacto es el empaquetado para decodificacion especulativa con NInfer v3. Incluye dos drafters de bloque: DFlash, entrenado especificamente sobre el tune heretic, que lee estados ocultos intermedios del modelo y propone 16 posiciones en una sola pasada por la cabeza atada (con soft cap de 30); y DSpark, reentrenado desde el DFlash de z-lab sobre el Gemma 4 original, que anade un cabezal Markov de rango 256 para condicionar cada borrador al anterior. Las proyecciones de los drafters se almacenan en 8 bits con grupos de 32, mientras que el cuerpo del modelo conserva los bloques del GGUF byte a byte, sin recuantizar. Cada ejecucion carga solo el drafter que se le indique.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla canonica de Google.
- Razonamiento y respuesta a instrucciones heredados de Gemma 4 31B it.
- Soporte de tool calling segun la plantilla de chat corregida de Google (la release heretic original llevaba una copia antigua sin esas correcciones).
- Decodificacion especulativa acelerada mediante los drafters DFlash y DSpark, con bloques de borrador de 16 posiciones.
- Modo decensurado: responde a peticiones que el modelo de Google rechaza, por efecto de la abliteration.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Vision, audio u otras modalidades: no documentadas en la informacion disponible.

## Casos de uso

- Generacion de texto acelerada en una RTX 3090: el artefacto esta dimensionado (18,89 GiB) y etiquetado explicitamente para esta GPU, con los drafters reduciendo el numero de pasos del modelo grande; es el escenario principal de este repositorio.
- Investigacion sobre decodificacion especulativa: permite comparar en igualdad de condiciones el efecto de DFlash (entrenado sobre el tune heretic) frente a DSpark (entrenado sobre el Gemma 4 original) sobre el mismo cuerpo de modelo, cargando uno u otro con `--spec`.
- Evaluacion de tecnicas de abliteration: util para estudiar como afecta la eliminacion de rechazos a la calidad del modelo, con la referencia de KL 0,0434 reportada por el autor del tune.
- Despliegue local de un asistente conversacional sin censura en entornos controlados: para prototipos internos donde se requiere que el modelo no rechace peticiones, con salvaguardas propias delante.
- Pruebas de integracion de tool calling: la plantilla de chat corregida de Google permite validar flujos de function calling sobre un modelo cuantizado en 4 bits.
- Benchmarking de cuantizacion IQ4_XS frente a BF16: al conservar los bloques del GGUF sin recuantizar y ofrecer el tune BF16 como referencia, sirve para medir la perdida de calidad de la cuantizacion en tareas concretas.
- Reproducibilidad de artefactos: el repositorio incluye comando de conversion, hashes SHA-256 y commits exactos, lo que facilita replicar el empaquetado en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la metrica de rechazos del tune heretic (15 de 100 frente a 99 de 100 del modelo de Google, con KL de 0,0434), medida sobre el BF16 y no sobre este fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 18,89 GiB; se necesita al menos esa cantidad de VRAM para cargarlo completo, mas overhead de contexto y estados intermedios.
- GPU objetivo declarada: RTX 3090 (24 GB), que deja margen para contexto y drafters.
- GPU recomendadas: RTX 3090 como minimo practico; A100, H100 o RTX 4090 (24 GB) tambien son viables por capacidad de VRAM.
- Cabe en GPU consumer: si, en RTX 3090 y RTX 4090; en GPUs de 16 GB o menos no cabe el fichero completo.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), con el commit `3516fe5e` o posterior para usar los drafters. No es compatible con llama.cpp, vLLM, Ollama ni TGI por el formato `.ninfer`.
- Latencia y throughput: no disponibles; la decodificacion especulativa con bloques de 16 posiciones esta pensada para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Este artefacto (Gemma 4 31B it heretic + drafters) | 31B | No disponible | IQ4_XS + Q8_G32 + Q6_K | Apache 2.0 (base con licencia Gemma 4) | `.ninfer`, solo NInfer-all |
| mradermacher/gemma-4-31B-it-heretic-i1-GGUF | 31B | No disponible | IQ4_XS (entre otras) | Apache 2.0 (base con licencia Gemma 4) | GGUF, llama.cpp y derivados |
| coder3101/gemma-4-31B-it-heretic | 31B | No disponible | BF16 | Apache 2.0 (base con licencia Gemma 4) | Safetensors, transformers |
| google/gemma-4-31B-it | 31B | No disponible | BF16 | Licencia Gemma 4 | Safetensors, transformers |

La diferencia clave frente a las alternativas es el empaquetado con drafters y la plantilla de chat corregida; el coste es la dependencia de un runtime especifico y una comunidad muy reducida (173 descargas, 1 like).

## Limitaciones y advertencias

- Modelo decensurado por abliteration: responde a peticiones que el modelo de Google rechaza; es imprescindible anteponer salvaguardas propias en cualquier despliegue.
- La abliteration puede degradar capacidades generales; la KL de 0,0434 sugiere un cambio moderado, pero no se han medido benchmarks de calidad en este fichero.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 31B cuantizado en 4 bits; la cuantizacion IQ4_XS puede anadir perdida adicional no cuantificada aqui.
- Dependencia estricta de NInfer-all: builds anteriores a `3516fe5e` solo ejecutan decodificacion plana y fallan al pedir `--spec dflash` o `--spec dspark`.
- El drafter DSpark fue entrenado sobre el Gemma 4 original, no sobre el tune heretic; su eficacia sobre este cuerpo no esta documentada.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue mas alla de lo que herede Gemma 4.
- Licencia: el repo declara Apache 2.0, pero el modelo base remite a la licencia Gemma 4 de Google; conviene revisar las condiciones de uso comercial de esa licencia antes de produccion.
- Proyecto de nicho con mantenimiento dependiente de donaciones y un unico autor; riesgo de abandono y de rotura de compatibilidad entre commits.
- El tokenizador incorpora una correccion de tokens glitch; herramientas que no usen el tokenizador empaquetado pueden producir resultados distintos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-v3
- NInfer: https://github.com/Neroued/ninfer
- NInfer-all (rama master): https://github.com/iamwavecut/ninfer-all
- Commit requerido para drafters: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- PR de los drafters: https://github.com/iamwavecut/ninfer-all/pull/517
- Documentacion de conversion de Gemma 4: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gemma4.md#converting
- Tune heretic: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- GGUF IQ4_XS: https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Drafter DFlash: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- Drafter DSpark: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor: https://selit.ski/#contact
