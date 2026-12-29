# zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

## Resumen

Qwen3-30B-A3B-Instruct-2507-ZeroDRAM es una cuantizaci?n especializada del modelo MoE Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por el usuario zerodram y pensada exclusivamente para ejecutarse con el runtime ZeroDRAM. Su prop?sito es permitir inferencia de un modelo de 30B par?metros totales en equipos sin GPU y con tan solo 1-4 GB de memoria RAM, leyendo bajo demanda los expertos necesarios desde SSD. El archivo ocupa 10,7 GB frente a los 61,1 GB de los pesos originales.

La propuesta resulta relevante porque demuestra una estrategia de despliegue alternativa a las cuantizaciones cl?sicas tipo GGUF o AWQ: en lugar de comprimir agresivamente cada peso a 2-4 bits, redondea y reajusta los pesos y delega gran parte del coste en un intercambio selectivo con disco apoyado en predicci?n de expertos. Seg?n la model card, mantiene una calidad cercana al original (77,9 % en MMLU frente a 78,8 %) con un archivo un 82 % m?s peque?o.

El modelo conserva el pipeline text-generation, soporta once idiomas (en, zh, it, fr, de, es, pt, ru, ja, ko, ar) y se distribuye bajo licencia Apache-2.0. No es compatible con llama.cpp, Transformers ni otros motores: requiere ZeroDRAM 2.1 o superior.

## Especificaciones t?cnicas

| Par?metro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Qwen3-30B-A3B-Instruct-2507), adaptada como archivo .zdram compatible solo con runtime ZeroDRAM |
| Par?metros totales | 30B (modelo base); el archivo redistribuido ocupa 10,7 GB |
| Par?metros activos | No disponible en la informaci?n proporcionada (modelo base A3B, activaci?n MoE) |
| Longitud de contexto | No disponible en la informaci?n proporcionada |
| Tipos de cuantizaci?n | Formato propietario ZeroDRAM (archivo .zdram) con redondeo y reajuste de pesos; no emplea GGUF, AWQ ni GPTQ |
| Idiomas soportados | en, zh, it, fr, de, es, pt, ru, ja, ko, ar |
| Licencia | Apache-2.0 |
| Formato de pesos | .zdram (ZeroDRAM), un ?nico archivo de 10,7 GB; SHA-256: d05cc71ca2b3751bdfe7892e8ae6f15c418c1fce281216ea5a2ed061a7a56d92 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-30B-A3B-Instruct-2507, un transformer MoE de la familia Qwen3 con 30B par?metros totales y aproximadamente 3B activos por token. Sobre esa base, zerodram aplica el compresor de ZeroDRAM (disponible en el repositorio github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large), que redondea y reajusta los pesos originales para reducirlos de 61,1 GB a 10,7 GB.

El runtime ZeroDRAM combina esa compresi?n con una estrategia de offload a SSD: dado que cada token solo requiere unos pocos de los 6.144 expertos del modelo, el motor lee los expertos necesarios del disco, predice los siguientes y mantiene en memoria los de uso m?s frecuente. Seg?n la model card, el l?mite de memoria (ajustable con `--memory`) afecta a la velocidad pero no a la respuesta; la opci?n `--prefer 1` s? modifica ligeramente las respuestas al priorizar expertos ya cargados en RAM.

Se trata de pesos recomprimidos y no de un reentrenamiento ni de un fine-tuning adicional: la model card indica expl?citamente que no son los pesos originales y que las respuestas difieren de las del modelo base. No se dispone de informaci?n adicional sobre el dataset de entrenamiento, el proceso de post-entrenamiento (RLHF/DPO) o innovaciones concretas del modelo base m?s all? de lo publicado por Qwen para el original.

## Capacidades

- Generaci?n de texto en modo chat con respuestas multiling?es (once idiomas listados).
- Escritura de c?digo, seg?n indica la model card.
- Razonamiento conversacional en sesiones multi-turno (la memoria incluye las conversaciones abiertas).
- Uso como servidor local con interfaz estilo OpenAI mediante `serve --open`, apto para integrarse en programas externos.
- Ejecuci?n en equipos sin GPU (Mac con Apple Silicon y Linux) con l?mite de memoria configurable desde 1 GB.
- Aceleraci?n opcional por GPU con `--gpu` (menciona NVIDIA A100).
- No se documentan en la informaci?n disponible capacidades de visi?n, audio, tool calling o modo thinking espec?fico para esta variante.

## Casos de uso

- Asistente conversacional local en port?tiles sin GPU: en un MacBook Air M4 de 16 GB el modelo responde a 30-40 tokens por segundo con l?mite de 8 GB, lo que permite uso interactivo sin recurrir a la nube.
- Despliegue en servidores con RAM muy limitada: con `--memory 4000` o incluso `--memory 1000` se puede servir el modelo en contenedores o m?quinas peque?as, sacrificando velocidad (2,9-19 tokens/s) pero manteniendo la calidad de respuesta.
- Prototipado r?pido de aplicaciones de chat multiling?es: al exponer una interfaz estilo OpenAI, se puede conectar un frontend o cliente HTTP sin escribir adaptadores espec?ficos.
- Evaluaci?n de estrategias de offload MoE sobre SSD: el modelo sirve como banco de pruebas para investigar predicci?n de expertos y gesti?n de cach? en memoria.
- Generaci?n de c?digo en estaciones de trabajo sin acelerador gr?fico: la combinaci?n de capacidad de c?digo y bajo consumo de memoria permite integrarlo en editores o scripts locales.
- Procesamiento por lotes en entornos con presupuesto energ?tico: al evitar GPU, se reduce el consumo el?ctrico, a costa de la latencia (primera respuesta entre 0,2 y 1,9 s seg?n el l?mite de memoria).

## Benchmarks y rendimiento

La model card publica comparativas del archivo frente al original y a cuantizaciones GGUF de llama.cpp. Todas las mediciones figuran en docs/results.md del repositorio del proyecto.

| Archivo | Tama?o | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| original | 61,1 GB | 0 | 78,8 % |
| Q4_K_M | 18,6 GB | 0,014 | 78,5 % |
| UD-Q3_K_XL | 13,8 GB | 0,035 | 78,5 % |
| **este archivo (ZeroDRAM)** | **10,7 GB** | **0,054** | **77,9 %** |
| UD-IQ2_M | 10,8 GB | 0,072 | 76,3 % |
| UD-Q2_K_XL | 11,8 GB | 0,073 | 76,7 % |

Rendimiento en MacBook Air M4 (16 GB, sin ventilador), ZeroDRAM 3.0, servidor persistente:

| L?mite de memoria | Tokens por segundo | Primer token | Lectura de SSD por token |
|---|---|---|---|
| 8 GB | 30-40 | 0,2-0,4 s | 10-19 MB |
| 4 GB | 18-19 | 1,4 s | 104 MB |
| 4 GB, `--prefer 1` | 28 | 1,5 s | 80 MB |
| 2 GB | 6,9 | 1,8 s | 304 MB |
| 2 GB, `--prefer 1` | 12 | 1,7 s | 199 MB |
| 1 GB | 2,9 | 1,9 s | 694 MB |

Seg?n la model card, en NVIDIA A100 el modo `--gpu` alcanza aproximadamente 88 tokens por segundo.

## Requisitos de hardware

- RAM m?nima funcional: 1 GB (2,9 tokens/s); recomendado 4 GB para 18-19 tokens/s y 8 GB para 30-40 tokens/s en Apple Silicon.
- Almacenamiento: 10,7 GB para el archivo .zdram m?s espacio libre para cach? y sistema; el volumen de lectura por token puede superar los 600 MB con poca memoria.
- GPU: no imprescindible; opci?n `--gpu` documentada para NVIDIA A100 (~88 tokens/s). No se dispone de datos para RTX 4090, H100 u otras GPU.
- Cabe en equipos de consumo sin GPU dedicada (por ejemplo, MacBook Air M4 con 16 GB); no se especifican cifras para otras configuraciones de consumo.
- Despliegue exclusivamente con ZeroDRAM 2.1 o superior en Mac (app nativa o terminal) y Linux (compilaci?n con `./build.sh`). No funciona con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput seg?n la tabla anterior; el motor necesita un servidor que permanezca abierto para mantener la cach? caliente.

## Comparativa con modelos similares

| Modelo | Par?metros | Contexto | MMLU (referencia model card) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (original) | 30B MoE (A3B) | No disponible en la informaci?n | 78,8 % | Apache-2.0 | Hugging Face; funciona con Transformers, vLLM, llama.cpp, etc. |
| Cuantizaciones GGUF (Q4_K_M, UD-Q3_K_XL, UD-IQ2_M) | 30B MoE | No disponible en la informaci?n | 76,3-78,5 % | Apache-2.0 (derivadas del original) | llama.cpp y compatibles |
| Este archivo ZeroDRAM | 30B MoE | No disponible en la informaci?n | 77,9 % | Apache-2.0 | Solo con ZeroDRAM 2.1+ |

La principal diferencia es el runtime: las cuantizaciones GGUF son compatibles con el ecosistema llama.cpp y m?s ampliamente portables, mientras que esta variante sacrifica portabilidad y algo de fidelidad (divergencia 0,054 frente a 0,014 de Q4_K_M) a cambio de menor huella de disco y memoria.

## Limitaciones y advertencias

- No son los pesos originales: el proceso de redondeo y ajuste modifica las respuestas, y la divergencia frente al original es de 0,054 (mayor que Q4_K_M y UD-Q3_K_XL).
- Incompatible con llama.cpp, Transformers, vLLM, Ollama y otros motores: solo funciona con ZeroDRAM 2.1 o superior.
- No est? validado ni respaldado por el equipo de Qwen.
- La opci?n `--prefer 1` cambia ligeramente las respuestas (la model card lo se?ala de forma expl?cita).
- Riesgo de alucinaci?n y sesgos heredados del modelo base; no se dispone de an?lisis espec?ficos para esta variante.
- Uso intensivo de SSD: con 1-2 GB de memoria se leen 300-700 MB por token, lo que puede degradar discos y limitar su uso en producci?n prolongada.
- La longitud de contexto no consta en la informaci?n disponible; conviene verificarla en la documentaci?n del proyecto antes de usarlo con contextos largos.
- Licencia Apache-2.0 permitida para uso comercial, con las obligaciones de atribuci?n correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se actualiz? por ?ltima vez el 24 de diciembre de 2026: es un proyecto muy reciente y con poca validaci?n de la comunidad.
- No se han publicado datos espec?ficos sobre longitud de contexto, tool calling ni funcionamiento en producci?n m?s all? de las cifras de la MacBook Air.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Mediciones detalladas: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
