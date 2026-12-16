# purnendu-rai/RUDRA

## Resumen

RUDRA es un ajuste fino experimental del modelo Qwen/Qwen2.5-Coder-3B-Instruct, publicado por el usuario purnendu-rai en Hugging Face, orientado a tareas de ciberseguridad en entornos de laboratorio autorizados. Se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M (aproximadamente 1,9 GB), de modo que puede ejecutarse en local con Ollama o cualquier runtime compatible con llama.cpp, incluso en maquinas sin GPU.

El modelo esta disenado para asistir en el aprendizaje de herramientas de seguridad de Linux (nmap, ffuf, gobuster, hashcat, hydra, sqlmap, nikto, etc.), la explicacion de vulnerabilidades y la ejecucion de comprobaciones acotadas contra maquinas propias o autorizadas. Es bilingue en ingles e hinglish (hindi escrito en alfabeto latino) y se acompana de un paquete de agente (`rudra-agent.zip`) que incluye una base de conocimiento local de CVE, un catalogo de 308 herramientas de Linux y un agente de terminal con 70 herramientas estructuradas protegidas por una lista blanca de objetivos.

Su relevancia radica en que ofrece un flujo de trabajo de seguridad asistido por IA completamente offline y con requisitos de hardware muy bajos (unos 4 GB de RAM libre como minimo practico), lo que lo hace adecuado para laboratorios personales, formacion y entornos air-gapped donde no se desea enviar datos a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) e hindi (hi); incluye modo hinglish (hindi en alfabeto latino) |
| Licencia | Qwen Research License (etiquetada como `other` / `qwen-research`) |
| Formato de pesos | GGUF (`rudra-q4_k_m.gguf`, aproximadamente 1,9 GB) |

## Arquitectura y entrenamiento

RUDRA parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3,09 mil millones de parametros especializado en codigo e instrucciones. El ajuste se realizo mediante QLoRA sobre 4.703 ejemplos de instruccion que cubren: chat bilingue de laboratorio de seguridad, comandos exactos de herramientas de Linux, explicacion de CVE fundamentada en registros recuperados, scripts completos y ejecutables, limites de alcance y uso autorizado, y uso estructurado de herramientas de agente. El modelo fusionado se cuantizo a GGUF Q4_K_M para inferencia local con Ollama o cualquier runtime compatible con llama.cpp. El conjunto de datos de entrenamiento en bruto no se ha publicado; la model card solo describe su composicion.

El modelo se distribuye junto con un paquete de agente (`rudra-agent.zip`) que anade una base de conocimiento local de 6.448 registros CVE construida a partir de datos de NVD y del catalogo CISA Known Exploited Vulnerabilities, un catalogo consultable de 308 herramientas de Linux y un agente de terminal con 70 herramientas estructuradas (escaneo, pruebas web, forense, ayudas de ingenieria inversa, comprobaciones de sistema, etc.). El agente genera un `REPORT.md` con la salida real de las herramientas como evidencia y mantiene un registro JSONL completo, con mecanismos de seguridad integrados: lista blanca de objetivos, limites de pasos y tiempo, deteccion de bucles y interruptor de emergencia (kill switch).

## Capacidades

- Generacion de texto conversacional en ingles y hinglish, con comandos exactos y explicacion de flags.
- Conocimiento practico de herramientas de seguridad de Linux: nmap, ffuf, gobuster, hashcat, hydra, sqlmap, nikto y muchas mas, respaldado por un catalogo consultable de 308 entradas.
- Base de conocimiento CVE local y offline (6.448 registros de NVD y CISA KEV); las respuestas sobre CVE se fundamentan en esos datos y el modelo indica explicitamente cuando un producto no esta en la base local en lugar de inventar un identificador.
- Agente de terminal con 70 herramientas estructuradas que planifica y ejecuta herramientas reales en la maquina, con lista blanca de objetivos, limites de pasos y tiempo, deteccion de bucles y kill switch.
- Generacion de scripts completos y ejecutables.
- Explicacion de debilidades, deteccion y mitigacion de vulnerabilidades.
- Delimitacion de alcance y uso autorizado como parte del comportamiento entrenado.
- Modos de chat diferenciados: `rudra` (hinglish) y `rudra-en` (solo ingles).

## Casos de uso

- Aprendizaje de herramientas de seguridad en laboratorio: un estudiante puede preguntar en ingles o hinglish como usar nmap para enumerar puertos abiertos en su propia maquina virtual, y el modelo responde con el comando exacto y la explicacion de cada flag, apoyandose en el catalogo local de 308 herramientas.
- Consulta de CVE offline: mediante `--cve-lookup` o `--cve-search` en el paquete de agente, el modelo responde sobre vulnerabilidades concretas (por ejemplo, CVE-2021-44228) fundamentandose en los 6.448 registros locales de NVD y CISA KEV, sin necesidad de conexion a Internet.
- Ejecucion de comprobaciones acotadas contra un laboratorio propio: el agente de terminal puede recibir un objetivo como `--goal "scan my lab machine and report open services" --target 127.0.0.1` y ejecutar herramientas reales dentro de la lista blanca, generando un `REPORT.md` con la salida como evidencia.
- Formacion en entornos air-gapped: al ser un GGUF de 1,9 GB que corre con Ollama en CPU, puede desplegarse en aulas o laboratorios sin acceso a Internet ni GPU, con unos 4 GB de RAM libre.
- Generacion de scripts de automatizacion de seguridad: el modelo produce scripts completos y ejecutables para tareas de reconocimiento o comprobacion, que el usuario debe revisar antes de ejecutar.
- Asistencia bilingue para equipos hispanohablantes de habla hindi o ingles: el modo hinglish permite explicaciones informales en hindi romanizado manteniendo los comandos exactos en su sintaxis original.
- Explicacion de vulnerabilidades y mitigaciones: el modelo describe la debilidad, como detectarla y como mitigarla, util como punto de partida para informes internos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: 4 GB libres como minimo practico; 8 GB o mas para una experiencia comoda.
- Disco: 3 GB libres como minimo; 5 GB libres recomendados.
- CPU: cualquier x86-64 o ARM64 moderno; mas nucleos implican respuestas mas rapidas.
- GPU: no es obligatoria; ayuda pero no se requiere. No se especifican modelos de GPU recomendados.
- Opciones de despliegue: Ollama (con `Modelfile` y `Modelfile.en` incluidos) o cualquier runtime compatible con llama.cpp.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RUDRA | 3,09 mil millones | No disponible | Ciberseguridad de laboratorio, bilingue en/hi | Qwen Research License | GGUF Q4_K_M en Hugging Face |
| Qwen2.5-Coder-3B-Instruct (modelo base) | 3,09 mil millones | No disponible en la informacion proporcionada | Codigo e instrucciones generales | Qwen Research License | Multiples formatos en Hugging Face |
| Alternativas de seguridad especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

RUDRA es un ajuste fino del propio Qwen2.5-Coder-3B-Instruct, por lo que comparte su tamano y licencia; la diferencia principal es la especializacion en ciberseguridad de laboratorio, el soporte de hinglish y el paquete de agente con base CVE local. No se dispone de datos de benchmarks que permitan comparar su rendimiento con el modelo base ni con otras alternativas.

## Limitaciones y advertencias

- Modelo experimental: es la primera release publica de un modelo de 3B parametros; cabe esperar asperezas.
- El hinglish puede ser imperfecto: la gramatica falla ocasionalmente y una pregunta en hinglish dirigida al modelo en ingles puede arrastrarlo de vuelta al hinglish. Las preguntas en ingles a `rudra-en` son las mas fiables.
- Los identificadores CVE en chat directo pueden ser erroneos: un modelo de 3B no puede memorizar miles de CVE. Para cualquier consulta sobre CVE debe usarse la base de conocimiento local (`--cve-lookup`, `--cve-search`, `rag_test.py` o modo agente) para que la respuesta provenga de datos y no de la memoria del modelo.
- Los pasos de verificacion de CVE en laboratorio son limitados: el modelo explica bien la debilidad, la deteccion y la mitigacion, pero la guia detallada de prueba de concepto paso a paso es basica; debe tratarse como punto de partida y verificarse con fuentes primarias.
- Verificar antes de ejecutar: los comandos suelen ser correctos, pero detalles pequenos (una extension de fichero, una IP de ejemplo) pueden ser erroneos. Debe leerse cada comando antes de ejecutarlo.
- El modo agente es totalmente automatico: dentro de su lista blanca y sus limites ejecuta herramientas sin pedir confirmacion en cada paso. Debe usarse solo en un laboratorio o maquina virtual y solo contra objetivos propios o autorizados.
- No sustituye la experiencia profesional: RUDRA asiste en el aprendizaje y el trabajo de laboratorio, pero no reemplaza una evaluacion de seguridad profesional.
- Licencia Qwen Research License: restricciones para uso comercial; debe revisarse el archivo `LICENSE` antes de cualquier despliegue comercial.
- Riesgo de alucinacion en comandos y detalles tecnicos, mitigado parcialmente por la base de datos local en las consultas CVE.

## Enlaces

- Hugging Face: https://huggingface.co/purnendu-rai/RUDRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Ollama: https://ollama.com
- NVD (National Vulnerability Database): https://nvd.nist.gov
- CISA Known Exploited Vulnerabilities Catalog: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
