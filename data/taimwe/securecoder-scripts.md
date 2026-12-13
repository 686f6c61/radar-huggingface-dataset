# Taimwe/securecoder-scripts

## Resumen

SecureCoder-scripts es un repositorio de Hugging Face publicado por el usuario Taimwe que contiene el runbook de entrenamiento y los adaptadores LoRA de un fine-tune QLoRA denominado SecureCoder. No es un modelo con pesos publicados listos para usar: el autor eliminó los repositorios merged y GGUF defectuosos y conserva únicamente los adaptadores para reproducibilidad. El objetivo del proyecto es dotar a un modelo base de tres capacidades simultáneas: programación, tool calling y ciberseguridad, tanto ofensiva como defensiva.

El modelo base elegido es Qwen3-Coder-30B-A3B-Instruct, un transformer MoE de 30.500 millones de parámetros totales con aproximadamente 3.000 millones activos y licencia Apache-2.0. La mezcla de entrenamiento suma alrededor de 57.000 filas, de las cuales cerca del 30 por ciento son de tool calling, y se ejecutó en una GPU L40S de 48 GB a 1,80 dólares por hora.

La relevancia actual del repositorio es doble. Por un lado, documenta de forma inusualmente transparente dos defectos reales de entrenamiento: la emisión de la secuencia literal de dos caracteres barra invertida más n, en lugar de saltos de línea reales, que hacía que la salida Python fallara `ast.parse` (0,0 por ciento de Python válido en la v2 frente al 93,3 por ciento del modelo base), y un BOM UTF-8 que impedía a uv instalar dependencias. Por otro, deja constancia de que esos fallos se corrigieron en el script de entrenamiento mediante `_unescape_if_needed()` y un contador `repaired=` por fuente, aunque los pesos corregidos no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct) con adaptadores LoRA entrenados mediante QLoRA |
| Parametros totales | 30.500 millones (modelo base); tamano de los adaptadores no disponible |
| Parametros activos | Aproximadamente 3.000 millones (MoE del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA en 4 bits para entrenamiento; los repositorios GGUF generados fueron eliminados por defecto conocido |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptadores LoRA (formato exacto no disponible); no hay safetensors ni GGUF publicados actualmente |

## Arquitectura y entrenamiento

El fine-tune parte de Qwen3-Coder-30B-A3B-Instruct, un modelo de mezcla de expertos con 30.500 millones de parámetros totales y unos 3.000 millones activos, lo que permite entrenar con el coste computacional de un modelo de 3B y desplegarlo en 4 bits dentro de 48 GB de VRAM. Sobre esa base se aplica QLoRA con adaptadores de bajo rango. Cada fila del dataset se convierte a mensajes de chat y se renderiza con la plantilla propia del modelo base, de modo que el modelo aprende el formato exacto que verá en inferencia, incluyendo la sintaxis de tool calling `<|im_start|>...<tool_call><function=NAME><parameter=...>`.

La mezcla de datos, balanceada por un tope fijo por fuente, suma aproximadamente 57.000 filas: 9.000 de hermes-function-calling-v1 de función completa, 3.000 de su variante de un solo turno, 10.000 de xLAM, 10.000 de Magicoder-OSS-Instruct-75K, 8.000 del dataset de ciberseguridad de Trendyol, 5.000 de Fenrir v2.1, 3.000 de OWASP-SFT, 3.000 de CTF-Instruct, 3.000 de ctf-solver-dataset y 3.000 de FineTome-100k como replay para evitar el colapso del seguimiento de instrucciones. Se excluyó deliberadamente cualquier fuente orientada a construir malware o exploits armados, así como el dataset de razonamiento de ciberseguridad de dpevzner por campos vacíos en su revisión publicada. El autor documenta dos trampas de formato resueltas en código: los esquemas de herramientas deben ser planos y el campo `arguments` debe ser un mapping, no una cadena JSON, lo que provocaba que xLAM aportara cero filas de forma silenciosa.

## Capacidades

- Generación de código en Python y otros lenguajes, con soporte declarado de problemas de auto-instrucción tipo Magicoder.
- Tool calling y function calling nativo, entrenado sobre conversaciones completas y pares consulta-llamada de xLAM.
- Razonamiento de ciberseguridad ofensiva y defensiva: reconocimiento, enumeración, conceptos de explotación, resolución de CTF y codificación segura según OWASP.
- Capacidad de resolución de retos CTF a partir de instrucciones y de trayectorias de solución.
- Seguimiento de instrucciones general conservado mediante datos de replay de FineTome-100k.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a desarrolladores en auditorías de código: el modelo puede revisar fragmentos Python y señalar patrones inseguros alineados con OWASP, aprovechando las 3.000 filas de codificación segura del dataset.
- Generación de código en pipelines de CI/CD: su entrenamiento en tool calling permite integrarlo como agente que invoca funciones de build, test o despliegue mediante esquemas JSON planos.
- Automatización de respuesta a incidentes: puede clasificar y explicar hallazgos de reconocimiento y enumeración, dado el entrenamiento en datasets de seguridad de Trendyol y Fenrir.
- Formación en ciberseguridad: generación de explicaciones y pistas para retos CTF, apoyándose en los 6.000 registros de CTF-Instruct y ctf-solver-dataset.
- Agentes multi-paso de investigación: la combinación de tool calling y razonamiento de seguridad permite encadenar llamadas a herramientas de análisis en flujos de varios pasos.
- Prototipado de asistentes de código internos: al ser un adaptador LoRA sobre una base Apache-2.0, puede fusionarse con el modelo base para despliegues privados con licencia permisiva.
- Evaluación de pipelines de fine-tuning: el runbook y los scripts sirven como referencia reproducible para equipos que quieran replicar el entrenamiento en hardware de 48 GB.

## Benchmarks y rendimiento

El autor solo publica una métrica de validez de código Python medida con `ast.parse`, comparando el modelo base con la versión v2 defectuosa. No hay resultados de MMLU, HumanEval, GSM8K ni de benchmarks de tool calling en la información disponible.

| Modelo | Python valido (`ast.parse`) |
|---|---|
| Modelo base Qwen3-Coder-30B-A3B-Instruct | 93,3 % |
| SecureCoder v2 (defectuoso) | 0,0 % |
| SecureCoder corregido | No disponible (pesos no publicados) |

## Requisitos de hardware

- Entrenamiento: el autor ejecutó el QLoRA del modelo de 30B-A3B en una GPU L40S de 48 GB a 1,80 dólares por hora en Hugging Face Jobs.
- Alternativas de entrenamiento documentadas: A100 de 80 GB a 2,50 dólares por hora para pasos más rápidos y mayor batch, y RTX Pro 6000 de 96 GB a 2,75 dólares por hora.
- Para modelos de 9B a 14B el autor recomienda L4 de 24 GB (0,80 dólares por hora) o A10G de 24 GB (1,50 dólares por hora).
- La T4 de 16 GB se considera insuficiente para un modelo de 30B en 4 bits; solo sirve para comprobaciones de infraestructura.
- Inferencia: al no publicarse pesos merged ni GGUF, no se puede estimar VRAM de despliegue con los datos disponibles. El modelo base en 4 bits cabe en 48 GB según el autor.
- Opciones de despliegue: no disponibles para este repositorio; el modelo base Qwen3-Coder admite vLLM, llama.cpp y Ollama, pero los artefactos de SecureCoder no están publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La comparación se realiza a nivel de modelo base, ya que SecureCoder no publica pesos desplegables. El autor evaluó varias alternativas en la selección de base:

| Modelo | Parametros | Licencia | Valoracion del autor |
|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct (base elegida) | 30,5B MoE, ~3B activos | Apache-2.0 | Especializado en código, plantilla nativa de tool calling, entrena como un 3B y cabe en 48 GB en 4 bits |
| Qwen3.8-27B | 27,8B denso | Apache-2.0 | Mejor calidad bruta, unas 4 veces más lento por paso; vía de mejora futura |
| Qwen3-Coder-Next | 79,7B | Apache-2.0 | Requiere GPU de 80 GB (A100 a 2,50 dólares por hora); demasiado grande para la primera ejecución |
| Qwen3.8-Flash-Next | 180B | Otra licencia | Rechazado por licencia de estilo no comercial en un modelo de 180B |
| MiniCPM5-2B | 2,5B | Apache-2.0 | Etiqueta de tool calling, útil para prueba de humo en T4, techo débil |
| NeoHorse-1-9B | 9,0B | Apache-2.0 | Alternativa de reserva si solo hay T4 |

## Limitaciones y advertencias

- Los pesos merged y GGUF de las versiones v1 y v2 fueron eliminados por un defecto grave: emitían la secuencia literal de dos caracteres en lugar de saltos de línea, con 0,0 por ciento de Python válido frente al 93,3 por ciento del base.
- La corrección existe en el script `train_securecoder.py`, pero no se han publicado pesos corregidos; el repositorio solo contiene adaptadores para reproducibilidad.
- El repositorio tiene cero descargas y cero likes, por lo que no hay validación externa de calidad.
- El modelo no está orientado a la construcción de malware ni de exploits armados; esa exclusión es deliberada y limita su uso en pruebas ofensivas end-to-end.
- Riesgo de alucinación en contenido de seguridad y de código: no se han publicado evaluaciones de fidelidad más allá de la validez sintáctica de Python.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Licencia Apache-2.0 en el repositorio y en el modelo base, lo que permite uso comercial, pero la ausencia de pesos desplegables impide su uso directo en producción sin replicar el entrenamiento.
- El autor advierte de que los checkpoints pre-abliterated de la comunidad tienen procedencia poco clara; el proyecto no los emplea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Taimwe/securecoder-scripts
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset xLAM function calling 60k: https://huggingface.co/datasets/lockon/xlam-function-calling-60k
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset de ciberseguridad de Trendyol: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Cybersecurity-Dataset-Fenrir-v2.1: https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1
- Dataset OWASP-SFT: https://huggingface.co/datasets/Humanlearning/CyberSecurity_OWASP-sft-dataset
- Dataset CTF-Instruct: https://huggingface.co/datasets/MrClipperz134/CTF-Instruct
- Dataset ctf-solver-dataset: https://huggingface.co/datasets/TrueNix/ctf-solver-dataset
- Dataset FineTome-100k: https://huggingface.co/datasets/mlabonne/FineTome-100k
