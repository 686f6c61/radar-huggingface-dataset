# radix16/pramen-498m

## Resumen

Pramen 498M es un modelo de lenguaje especializado en descompilación neuronal: recibe el ensamblador de una función y genera una propuesta de código C equivalente. Lo desarrolla el usuario radix16 y se distribuye con licencia Apache 2.0. A diferencia de los descompiladores clásicos basados en reglas (IDA, Ghidra, RetDec), Pramen se centra en el ecosistema Windows/MS-DOS (MSVC, Open Watcom, Microsoft C 5.1 y Digital Mars) en lugar de Linux/GCC, un nicho poco cubierto por las herramientas tradicionales.

Se trata de un transformer decoder-only estilo GPT-2 de 498.475.520 parámetros, entrenado desde cero exclusivamente con pares ensamblador-C, sin datos de lenguaje natural, y con un tokenizador propio de 16.384 tokens compartido con la variante pequeña pramen-223m. Cubre 17 variantes de toolchain (x64 y x86 de Windows, DOS de 16 bits en modo real y DOS de 32 bits protegido con DOS/4GW).

Es relevante ahora porque la versión 1.3 amplía el modelo de 223M a 498M parámetros (24 capas × 1.280 dimensiones frente a 16 × 1.024) y añade siete variantes DOS nuevas, incluyendo el DOS de 32 bits típico de los juegos de los 90 y compiladores históricos de Microsoft y Digital Mars. El modelo es una herramienta de asistencia: la salida es una propuesta que suele compilar y a menudo tiene la estructura correcta, pero los nombres son inventados, los tipos se adivinan y la lógica debe revisarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2, entrenado desde cero |
| Parametros totales | 498.475.520 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (2,0 GB) e int8 (0,6 GB) |
| Idiomas soportados | code (ensamblador x86/x86-64 y C; sin lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas y dimensión 1.280 (frente a las 16 capas × 1.024 del modelo de 223M), entrenado desde cero sobre 3.000 millones de tokens de pares ensamblador → C. No se emplearon datos de lenguaje natural: el corpus es exclusivamente ensamblador y C, con un tokenizador propio de 16.384 tokens idéntico al de la variante pequeña, lo que permite compartir interfaz y flujo de trabajo entre ambos modelos.

El entrenamiento cubre 17 variantes de toolchain: MSVC x64 y x86 (32 bits cdecl) con niveles `/Od`, `/O1` y `/O2`; DOS de 16 bits en modo real con Open Watcom en modelo small y large (llamadas far) con `-od` y `-ox`; DOS de 32 bits protegido (DOS/4GW, plano) con `wcc386` y convención de registro `-5r`; DOS de 16 bits con Microsoft C 5.1 y con Digital Mars C. La model card no detalla si hubo RLHF o DPO ni innovaciones de decodificación más allá del muestreo de múltiples candidatos (`--candidates 8`) y el uso de declaraciones de función (`--context`) para mejorar la recompilación exacta.

## Capacidades

- Descompilación de ensamblador a C para funciones individuales en 17 variantes de toolchain de Windows y MS-DOS.
- Generación de código C que compila como C17 con cabeceras estándar (en la mayoría de variantes) y a menudo pasa los tests originales (reejecutabilidad).
- Soporte de declaraciones de función como contexto (`--context`), que eleva la tasa de recompilación exacta.
- Generación de múltiples candidatos (`--candidates 8`) para seleccionar la mejor propuesta.
- Manejo de convenciones de llamada específicas: cdecl de 32 bits, far calls de 16 bits y llamada por registro en DOS de 32 bits.
- Cobertura de compiladores históricos: MSVC, Open Watcom, Microsoft C 5.1 y Digital Mars.
- Interfaz web incluida en el repositorio para probar el modelo.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Ingeniería inversa de malware y binarios de Windows: dado que el modelo cubre MSVC x64 y x86, se puede alimentar el desensamblado de una función sospechosa y obtener una propuesta de C que acelere el análisis manual en IDA o Ghidra.
- Recuperación de código fuente de aplicaciones legacy de MS-DOS: las variantes dos16 y dos32 (DOS/4GW) permiten reconstruir la lógica de juegos y utilidades de los 90 compilados con Open Watcom, Microsoft C 5.1 o Digital Mars, toolchains sin soporte en descompiladores modernos.
- Auditoría de seguridad de software antiguo: para binarios de 16 bits sin código fuente, el modelo genera propuestas que compilan en el 65,6 % de los casos en las nuevas variantes DOS, lo que facilita la revisión de vulnerabilidades.
- Migración de código legacy: al obtener C recompilable (39,1 % de coincidencia exacta con declaraciones en las variantes originales), se puede usar como punto de partida para portar funciones DOS a plataformas modernas.
- Docencia e investigación en descompilación: el modelo y su conjunto de evaluación HumanEval-C/MBPP-C derivado de decompile-eval (CC0) sirven como línea base reproducible para experimentos académicos.
- Integración en pipelines de análisis automatizado: con 498M parámetros y pesos int8 de 0,6 GB, se puede desplegar en una GPU modesta o CPU para procesar lotes de funciones y priorizar las que requieren revisión humana.
- Análisis de parches y diferencias entre compiladores: comparar las salidas para las variantes `/Od` y `/O2` de MSVC ayuda a entender transformaciones de optimización en binarios sin fuente.

## Benchmarks y rendimiento

Resultados de HumanEval-C (205 tareas, decompile-eval, recompilación y tests originales, máximo 600 tokens nuevos):

| Variante | 223M greedy | 498M greedy | 223M candidates 8 | 498M candidates 8 |
|---|---|---|---|---|
| msvc-x64-Od | 57,1 % | 60,6 % | 72,9 % | 75,9 % |
| msvc-x64-O2 | 29,2 % | 33,7 % | 39,1 % | 44,1 % |
| msvc-x86-Od | 56,7 % | 55,2 % | 70,0 % | 70,4 % |
| dos16-small-od | 41,8 % | 50,5 % | 55,1 % | 58,2 % |
| dos16-large-ox | 22,3 % | 27,4 % | 31,0 % | 38,1 % |
| Media | 41,4 % | 45,5 % | 53,6 % | 57,3 % |

Nuevas variantes, HumanEval-C greedy: `dos32-od` 51,5 %, `dos32-ox` 30,9 %, `dos16-dmc-small-o` 29,8 %, `dos16-dmc-large-o` 32,1 %. Las variantes `dos16-msc-*` no se midieron en HumanEval-C porque Microsoft C 5.1 no compila el código de test C99.

MBPP-C (primeras 400 tareas, greedy):

| Variante | 223M | 498M |
|---|---|---|
| msvc-x64-Od | 57,3 % | 57,9 % |
| msvc-x64-O2 | 30,1 % | 30,9 % |
| msvc-x86-Od | 56,6 % | 55,5 % |
| dos16-small-od | 44,0 % | 50,7 % |
| dos16-large-ox | 27,5 % | 29,3 % |
| Media | 43,1 % | 44,9 % |

Funciones ExeBench no vistas en entrenamiento (greedy):

| Conjunto | Coincidencia exacta | Compila |
|---|---|---|
| 223M, 10 variantes originales (1.431 pares), sin declaraciones | 26,3 % | 46,5 % |
| 498M, 10 variantes originales (1.431 pares), sin declaraciones | 29,4 % | 50,2 % |
| 223M, 10 variantes originales, con declaraciones | 34,7 % | 63,7 % |
| 498M, 10 variantes originales, con declaraciones | 39,1 % | 68,2 % |
| 498M, 7 variantes DOS nuevas (1.898 pares), sin declaraciones | 39,4 % | 65,6 % |

Por variante nueva (exacto / compila): `dos32-od` 38 / 63 %, `dos32-ox` 35 / 57 %, `dos16-msc-small-od` 51 / 88 %, `dos16-msc-small-ox` 54 / 85 %, `dos16-msc-large-ox` 46 / 85 %, `dos16-dmc-small-o` 41 / 71 %, `dos16-dmc-large-o` 47 / 76 %. El archivo `examples.json` contiene 12 funciones clásicas × 6 variantes con 56 de 72 tests superados (223M: 52 de 72).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,0 GB en fp32 y 0,6 GB en int8 para los pesos; el consumo real depende del contexto y del número de candidatos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 (RTX 3060, RTX 4060, T4); para lotes grandes o baja latencia, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también en CPU, aunque la model card indica que es unas 2 veces más lento que el modelo de 223M en CPU.
- Opciones de despliegue: PyTorch (librería indicada en el repositorio), pesos int8 y fp32, e interfaz web incluida; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo compara la velocidad relativa en CPU frente a pramen-223m (aproximadamente 2 veces más lento).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval-C (greedy / candidates 8) | Variantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pramen-498m (este) | 498M | no disponible | 45,5 % / 57,3 % | 17 | Apache 2.0 | Hugging Face |
| pramen-223m | 223M | no disponible | 41,4 % / 53,6 % | 10 | Apache 2.0 | Hugging Face |
| Descompiladores clásicos (IDA, Ghidra, RetDec) | no aplica | no aplica | no disponible | dependen de la herramienta | propietaria o libre | herramientas de escritorio |

La comparación con descompiladores basados en reglas no es directa: la model card solo aporta métricas frente a pramen-223m, su variante pequeña de la misma familia. No se han publicado comparaciones con otros modelos neuronales de descompilación en la información disponible.

## Limitaciones y advertencias

- La salida es una propuesta: los nombres son inventados (no están en el binario), los tipos se adivinan y la lógica debe verificarse manualmente.
- La coincidencia exacta con el ensamblador de entrada es del 29,4 % sin declaraciones y del 39,1 % con declaraciones en las variantes originales; el resto requiere revisión.
- El rendimiento cae notablemente en código optimizado: msvc-x64-O2 obtiene 33,7 % greedy frente a 60,6 % en `/Od`.
- No procesa lenguaje natural; solo entiende ensamblador y C dentro de las toolchains cubiertas. Binarios de Linux/GCC quedan fuera de su dominio.
- Las variantes `dos16-msc-*` no se evalúan en HumanEval-C porque Microsoft C 5.1 no compila el código de test C99, por lo que su comparabilidad es menor.
- Riesgo de alucinación inherente: puede generar código que compila pero con semántica incorrecta.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni limitaciones adicionales por parte del autor.
- La longitud de contexto no está publicada, lo que dificulta planificar el análisis de funciones muy grandes.
- Modelo con pocas descargas (186) y sin likes en el momento de la consulta; ecosistema y validación externa limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/radix16/pramen-498m
- Modelo pequeño de la misma familia: https://huggingface.co/radix16/pramen-223m
- Dataset de evaluación decompile-eval (CC0): https://huggingface.co/datasets/LLM4Binary/decompile-eval
