# ryugyosoft/onwx

## Resumen

onwx es un motor de inferencia para LLM que ejecuta todo el cálculo por token —operaciones matriciales, capa DeltaNet, atención y cabeza LM— íntegramente sobre la NPU XDNA2 de los procesadores AMD Ryzen AI, dejando a la CPU solo la búsqueda de tokens y la selección del siguiente token. Lo desarrolla ryugyosoft y se distribuye bajo licencia Apache 2.0, con idiomas soportados japonés e inglés.

El repositorio de Hugging Face `ryugyosoft/onwx` pública no contiene pesos: es el punto de distribución de la aplicación (instaladores para Windows y Ubuntu, servidor con API compatible con OpenAI en `http://127.0.0.1:8100/v1`, interfaz web de chat y aplicación de bandeja del sistema para descargar y cambiar de modelo). Los modelos asociados, como Ternary Bonsai 2.5 27B o Nemotron-Labs Cascade-3 30B-A3B, se publican en repositorios separados y los programas NPU se compilan por adelantado para cada modelo, evitando esperas de compilación en el PC del usuario.

Su relevancia actual es de nicho pero concreta: AMD Ryzen AI 300 (Strix Point) y Ryzen AI Max (Strix Halo) incluyen NPU XDNA2, y onwx es una de las pocas vías para ejecutar LLM de 27B o MoE de 30B-A3B sin GPU dedicada. El autor compara su rendimiento con FastFlowLM 1.0.17 sobre un Ryzen AI Max+ 395.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia para LLM sobre NPU XDNA2 (AMD Ryzen AI); soporta modelos con DeltaNet + atención, MoE e int4/ternario (2 bits) |
| Parametros totales | No aplica (el repo es la aplicación; los modelos descargados van de 27B a 30B-A3B) |
| Parametros activos | En Nemotron-Labs Cascade-3 30B-A3B: 3B por token |
| Longitud de contexto | Hasta 32K tokens en las pruebas publicadas (1K–32K) |
| Tipos de cuantizacion | Ternario (2 bits) e int4, segun el modelo cargado |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos en repositorios de modelos separados, en el repo no hay ficheros) |

| Parametro | Valor |
|---|---|
| Requisitos de hardware | NPU XDNA2 (Ryzen AI 300 / Ryzen AI Max), 16 GB de RAM o mas, ~0.5 GB de app + 7.6 GB de modelo |
| Sistema operativo | Windows 11 con driver NPU 32.0.203+; Ubuntu (probado en 26.04) con XRT y pyxrt |
| Tamano del repo | 0.0 GB |
| Descargas / likes | 0 / 2 |
| Fecha de creacion / actualizacion | 2026-10-12 / 2026-12-25 |
| Pipeline | No disponible |

## Arquitectura y entrenamiento

onwx no es un modelo entrenado sino una aplicación de inferencia. Su diseño reparte el cálculo de un token entre los motores de la NPU XDNA2: matrices, DeltaNet, mecanismo de atención y cabeza LM se ejecutan en la NPU, y la CPU solo realiza el mapeo a vocabulario y la elección del siguiente token. Los modelos que sirve están cuantizados a 2 bits ternarios o a int4 y se empaquetan por modelo con su programa NPU ya compilado.

En gestión de contexto y decodificación, onwx implementa formas de antelación como MTP y DFlash 2 para acelerar la generación (en el README se citan, por ejemplo, 8.3 tok/s en código y 8.9 tok/s en razonamiento con MTP para Ternary Bonsai 2.5 27B sobre un Ryzen AI Max+ 395). No se publica información sobre los datos de entrenamiento de los modelos subyacentes ni sobre si se aplicó RLHF o DPO: es material ajeno a este repositorio.

## Capacidades

- Generación de texto y conversación multi-turno a través de API compatible con OpenAI (`http://127.0.0.1:8100/v1`) y chat web integrado.
- Razonamiento con modo de pensamiento en modelos como Qwen (Qwen3.5 9B, Qwen4 35B-A3B en las pruebas comparativas), uso de etiquetas think.
- Programación: el autor cita un modelo con soporte de codificación agéntica y tool calling (Ternary Bonsai 2.5 27B sobre Qwen3.8-27B), además de resultado en tareas de código.
- Tool calling y flujos de agentes en los modelos orientados a ello (Loyal 6GB, Nemotron-Labs Cascade-3 30B-A3B).
- Multilingüismo limitado a japonés e inglés; las pruebas miden de forma separada la calidad percibida en japonés y en inglés.
- Servidor de generación local con MTP y DFlash 2 para decodificación especulativa.
- Gestión de modelos desde la bandeja del sistema: descarga, cambio de modelo y carga en segundos.
- Compatibilidad con Windows 11 y Ubuntu, con instalación por una sola línea en PowerShell o bash.

## Casos de uso

- Atención al cliente en localizado japonés-inglés: el motor mantiene conversaciones multi-turno con hasta 32K tokens de contexto, y el modelo Ternary Bonsai 2.5 27B alcanza unos 16 tok/s en japonés escrito y 14.9 tok/s en conversación, sin necesidad de GPU.
- Asistencia a la programación en equipos sin GPU: los modelos con tool calling y codificación agéntica (Bonsai 2.5 27B, Nemotron-Labs Cascade-3 30B-A3B) permiten editar código y encadenar llamadas a herramientas sobre la NPU de un portátil Ryzen AI.
- Razonamiento matemático con modo de pensamiento: el README reporta 35.3 tok/s en tareas de matemáticas con pensamiento (Qwen3.5 9B) y 8.9 tok/s con MTP en Bonsai 2.5 27B, suficiente para asistencia técnica puntual offline.
- Prototipado de aplicaciones con API compatible con OpenAI: cualquier cliente que consuma el endpoint `http://127.0.0.1:8100/v1` puede sustituir una API en la nube por el motor local sin reescribir código.
- Redacción y resumen de documentos largos: con 32K tokens de contexto y un consumo de aproximadamente 34 MB por 1K tokens adicionales en el modelo de 27B, es viable procesar informes extensos en equipos con 16 GB de RAM.
- Investigación de eficiencia en acceleradores: sirve como referencia para medir rendimiento de NPU XDNA2 frente a CPU/GPU y evaluar técnicas de antelación (MTP, DFlash 2) en un dispositivo real.
- Implantación en entornos con requisitos de privacidad: al ejecutarse sin conexión tras la descarga inicial y servirse en `127.0.0.1`, permite desplegar asistencia basada en LLM sin enviar datos a terceros.

## Benchmarks y rendimiento

No se publican benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. Se recogen mediciones de velocidad del propio autor frente a FastFlowLM 1.0.17 en un Ryzen AI Max+ 395, Windows, NPU en modo performance:

| Prueba (1K–32K) | onwx 2.4.0 | FastFlowLM 1.0.17 |
|---|---|---|
| Carga de prompt, Qwen3.5 9B (tok/s) | 1146 / 1226 / 1281 / 1233 / 1141 / 1025 | 1578 / 1641 / 1674 / 1662 / 1752 / 1618 |
| Carga de prompt, Qwen4 35B-A3B (tok/s) | 531 / 709 / 734 / 716 / 714 / 717 | 914 / 1187 / 1051 / 982 / 917 / 850 |
| Generación Qwen3.5 9B, código (tok/s) | 28.1 | 31.2 |
| Generación Qwen3.5 9B, japonés escrito (tok/s) | 16.0 | 12.5 |
| Generación Qwen4 35B-A3B, matemáticas con pensamiento (tok/s) | 22.7 | 43.0 |
| Generación Qwen4 35B-A3B, japonés escrito (tok/s) | 19.5 | 15.4 |
| Generación sin antelación (9B) | 9.3–11.9 tok/s | 7.2–10.0 tok/s |
| Generación sin antelación (Qwen4 35B-A3B) | 13.4–15.2 tok/s | 13.9–14.9 tok/s |

Los propios datos del autor concluyen que la carga de prompt es 1.2–1.7 veces más rápida en FLM y que la generación se reparte por tipo de texto, con ventaja de onwx en japonés escrito y en inglés en el modelo MoE. Para modelos ternarios de 27B se miden unos 7.0 tok/s de generación y hasta 8.9 tok/s con MTP en una prueba concreta.

## Requisitos de hardware

- NPU obligatoria: AMD Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370) o Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395) con XDNA2.
- Memoria: 16 GB de RAM como mínimo (Ternary Bonsai 2 27B consume unos 8.8 GB; el 2.5 27B, unos 9.2 GB mas 34 MB por cada 1K tokens de contexto; Nemotron-Labs Cascade-3 30B-A3B, unos 18 GB).
- Espacio en disco: unos 0.5 GB de aplicación y entre 7.6 GB y 18.6 GB por modelo según el elegido.
- GPU dedicada: no se requiere ni se menciona; el cálculo se hace en la NPU. No cabe en GPU de consumo porque no usa GPU.
- SO: Windows 11 con driver NPU 32.0.203 o posterior y Python 3.12 si no está instalado; Ubuntu 26.04 probado con XRT, pyxrt y `memlock` elevado.
- Despliegue: instalador en una línea (`install.ps1` o `install.sh`), servidor local en `127.0.0.1:8100/v1`, interfaz web y CLI (`onwx serve`, `onwx chat`).
- Latencias y throughput: primeros tokens de 3.9 s a 9.3 s para 1K–4K tokens en modelos de 27B, y 1.3–5.8 s para 1K–4K en RoC/no declarado de Cascade-3; la generación oscila entre 6.9 y 22.9 tok/s según modelo, cuantización y tipo de texto.

## Comparativa con modelos similares

| Motor | Soporte hardware | Modelos destacados | Carga de prompt | Generación | Licencia |
|---|---|---|---|---|---|
| onwx 2.4.0 | NPU XDNA2 (AMD Ryzen AI) | Bonsai 2/2.5 27B, Loyal 6GB, Cascade-3 30B-A3B, Qwen3.5 9B, Qwen4 35B-A3B | 531–1281 tok/s | 6.9–37.1 tok/s | Apache 2.0 |
| FastFlowLM 1.0.17 | NPU XDNA2 (AMD Ryzen AI) | Qwen3.5 9B, Qwen4 35B-A3B y otros | 850–1752 tok/s | 7.2–52.5 tok/s | No disponible en la informacion |
| onw (hermana) | NPU Intel Core Ultra | Modelos especificos de Intel | No disponible | No disponible | No disponible |
| Lemonade (AMD) | NPU y CPU AMD | No aplica (runtime/backend) | No disponible | No disponible | No disponible |

No hay datos de comparación con motores en CPU o con GPU de consumo en la información disponible.

## Limitaciones y advertencias

- Dependencia total de NPU XDNA2: no funciona en Ryzen 7000/9000 sin NPU, ni en Intel, ni en GPUs; los modelos y los programas NPU son específicos y no interoperan con la app hermana onw.
- El repositorio es la aplicación, no pesos: `tamano del repo` es 0.0 GB, no hay pipeline declarado y las descargas registradas son 0; la disponibilidad en runtime depende de los repositorios de modelos enlazados.
- Cobertura lingüística declarada limitada a japonés e inglés: no hay evidencia de calidad en español ni en otras lenguas.
- Licencia Apache 2.0 del software; las condiciones de los modelos descargados pueden diferir y deben revisarse por separado.
- Ubuntu está marcado como experimental (reportado funcionamiento con 26.04), exige XRT y `pyxrt` y ajustar el límite de `memlock` a ilimitado.
- Riesgo de alucinación no cuantificado: no se publican evaluaciones de fidelidad ni de seguridad.
- Rendimiento dependiente del tipo de texto y de la técnica de antelación: con antelación activa la velocidad varía hasta casi el doble segun el caso, y la carga de prompt es hasta 1.7 veces más lenta que FastFlowLM en la comparativa del autor.
- La comparativa es del propio autor, limitada a Windows, un solo equipo y un único benchmark conjunto: no hay evaluación independiente publicada.
- Instalación por una línea que descarga y ejecuta scripts remotos (`install.ps1`, `install.sh`); el autor aconseja revisar su contenido antes de ejecutarlos.

## Enlaces

- Repositorio principal: https://huggingface.co/ryugyosoft/onwx
- README en ingles: README_en.md (referenciado dentro del repo)
- Historial de cambios: CHANGELOG.md (referenciado dentro del repo)
- Aplicación hermana para Intel NPU: https://huggingface.co/ryugyosoft/onw
- Modelo Ternary Bonsai 2.5 27B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2.5-27B-onwx
- Modelo Loyal 6GB: https://huggingface.co/ryugyosoft/Loyal-6GB-onwx
- Modelo Ternary Bonsai 2 27B: https://huggingface.co/ryugyosoft/Ternary-Bonsai-2-27B-onwx
- Modelo Nemotron-Labs Cascade-3 30B-A3B: https://huggingface.co/ryugyosoft/Nemotron-Labs-Cascade-3-30B-A3B
- FastFlowLM (comparativa): https://github.com/FastFlowLM/FastFlowLM
- PPA de Lemonade (XRT): https://launchpad.net/~lemonade-team/+archive/ubuntu/stable
- Driver XDNA de AMD: https://github.com/amd/xdna-driver
