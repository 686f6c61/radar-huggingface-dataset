# SSMG4/NylonLLM

## Resumen

NylonLLM es un ecosistema de generación de código orientado a ejecución local, desarrollado por el usuario SSMG4. Su componente principal es C-01, un modelo de 7.000 millones de parámetros obtenido mediante un ajuste fino QLoRA de `Qwen/Qwen2.5-Coder-7B-Instruct` (licencia Apache-2.0), publicado en formato GGUF de 4 bits (Q4_K_M, aproximadamente 4,7 GB) y pensado para funcionar en unos 6 GB de memoria libre con una ventana de contexto de 8.000 tokens.

El proyecto no se limita al modelo: lo acompaña de un agente que verifica el código generado con compiladores, linters y consultas a documentación actual, además de 22 archivos de habilidades denominados Nylon Skill Files (`.nsf`) que cubren lenguajes como Python, Rust, C, C++, C#, Java, Kotlin, Objective-C, JavaScript, TypeScript, Svelte, PHP, WebAssembly, Shell, PowerShell, Batch, CMake, Makefile y Justfile. El objetivo declarado es ofrecer una alternativa gratuita y local frente a asistentes de código en la nube, con soporte para escritorios, servidores domésticos y dispositivos Android mediante Termux.

Su relevancia actual radica en la combinación de un modelo base consolidado (Qwen2.5-Coder), un pipeline de verificación con herramientas reales y un formato de habilidades editable por humanos que permite actualizar idiomas sin reentrenar el modelo. La licencia es propia (`nsal-1.0`), distinta de la Apache-2.0 del modelo base, lo que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-7B-Instruct); no disponible el detalle exacto de capas y cabezas |
| Parametros totales | 7B (modelo C-01) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens (configuración documentada con `-c 8192`) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits, ~4,7 GB); no se documentan otros formatos |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | nsal-1.0 (licencia propia del autor; el modelo base es Apache-2.0) |
| Formato de pesos | GGUF (distribucion principal); pesos del ajuste QLoRA no detallados |

## Arquitectura y entrenamiento

C-01 es un ajuste fino QLoRA de 4 bits sobre `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7B parámetros con licencia Apache-2.0. El autor incluye además un diseño de referencia "from scratch" de 7B en `training/config.yaml`, orientado a quien disponga de un clúster, pero la distribución pública corresponde al ajuste QLoRA.

El entrenamiento se realiza en GPUs gratuitas de Kaggle (sesión T4 x2). El cuaderno descarga el repositorio desde Hugging Face, ejecuta el ajuste QLoRA de 4 bits, sincroniza checkpoints a un repositorio privado del Hub para permitir ejecuciones multiparte, y finalmente fusiona, convierte a GGUF y publica en `SSMG4/NylonLLM`. Los hiperparámetros y las fuentes de datos se documentan en `training/README.md`. Los ejemplos verificados de cada habilidad `.nsf` alimentan también el proceso de ajuste fino.

Como innovaciones técnicas destacables, el ecosistema incorpora un control de esfuerzo en cinco niveles (Low, Medium, High, Extra, Max) que modula el presupuesto de razonamiento y las etapas del pipeline (comprobación sintáctica, búsqueda de documentación, bucles de compilación y lint, investigación profunda, escaneos de seguridad, andamiaje y auditorías), etiquetas think activables por petición con un presupuesto duro de tokens, y un bucle de autocorrección que realimenta al modelo con errores de compilador y linter, registrando las correcciones verificadas en `mistake_journal.jsonl` para su posible uso como datos de entrenamiento o reglas de habilidad.

## Capacidades

- Generación de texto y código en 22 lenguajes y formatos de construcción: Python, Rust, C, C++, C#, Java, Kotlin, Objective-C, Objective-C++, HTML, CSS, JavaScript, TypeScript, Svelte, PHP, WebAssembly, Shell, PowerShell, Batch, CMake, Makefile y Justfile.
- Razonamiento con etiquetas think activables o desactivables por petición y presupuesto de tokens configurable.
- Cinco niveles de esfuerzo (Low, Medium, High, Extra, Max) que cambian el presupuesto de razonamiento y las etapas del pipeline.
- Uso de herramientas y agentes: bucle de verificación con compiladores y linters, ejecución de comandos en sandbox con lista blanca y límites de recursos, escritura segura de archivos y orquestación multi-paso.
- Búsqueda web y lectura de documentación: lectura de páginas indicadas en la petición, búsqueda priorizando sitios oficiales, uso de índices `llms.txt` y versiones Markdown, lectura de PDF y consulta de versiones actuales en PyPI, crates.io, npm y NuGet.
- Lectura de archivos: carpetas, `.zip`, `.tar.gz` con reglas `.gitignore` anidadas, imágenes (visión u OCR), PDF (incluidos escaneados), Word, Excel, PowerPoint, OpenDocument, EPUB, cuadernos, RTF, CSV y JSON, codificaciones UTF-16 y heredadas, y lectura cabeza-cola de registros extensos.
- Análisis estático de seguridad con 62 reglas y salvaguardas configurables con reglas bloqueadas, excepciones con caducidad y registro de auditoría.
- Generación de documentación: README, referencia de API y docstrings.
- Capacidades multilingües limitadas al inglés según los metadatos del modelo.

## Casos de uso

- Asistente de código local en escritorio: el modelo se sirve con `llama-server` en GGUF Q4_K_M (~4,7 GB) y consume unos 6 GB de memoria con contexto de 8k, lo que permite integrarlo en flujos de desarrollo sin enviar código a la nube.
- Generación de código en producción con verificación: el pipeline de autocorrección realimenta errores de compilador y linter al modelo, de modo que las propuestas se validan antes de integrarse en un repositorio o pipeline de CI/CD.
- Actualización de idiomas sin reentrenar: los archivos `.nsf` en YAML o JSON añaden conocimiento de prompt, pistas de detección, herramientas de verificación y hosts de documentación; por ejemplo, para incorporar convenciones actuales de Rust o TypeScript basta editar la habilidad correspondiente.
- Consulta de documentación y versiones actuales: el agente lee páginas indicadas, busca documentación oficial y obtiene versiones de paquetes desde PyPI, crates.io, npm y NuGet en lugar de depender de la memoria del modelo, útil para resolver dudas sobre APIs recientes.
- Revisión de seguridad de código: el módulo `audit.py` aplica 62 reglas de análisis estático para detectar patrones inseguros en proyectos antes de su despliegue.
- Procesamiento de documentación técnica y ofimática: la lectura de PDF (con OCR), Word, Excel, PowerPoint, EPUB y cuadernos permite resumir o extraer información de manuales y especificaciones junto al código.
- Despliegue en dispositivos con recursos limitados: el proyecto documenta configuración para Termux (Android), portátiles antiguos, servidores domésticos y Docker en `docs/DEPLOY.md`, con el objetivo de ejecutar el modelo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 6 GB de memoria libre con la cuantización Q4_K_M (~4,7 GB de pesos) y contexto de 8.000 tokens.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se realizó en T4 x2 de Kaggle y la inferencia está pensada para ejecución local en CPU o GPU con `llama-server`.
- Compatibilidad con GPU de consumo: el tamaño de 6 GB permite ejecutarlo en tarjetas de consumo con al menos 6-8 GB de memoria, aunque el autor no publica una lista de modelos validados.
- Opciones de despliegue: `llama-server` (llama.cpp) con el GGUF Q4_K_M, descarga directa desde el Hub (`llama-server -hf SSMG4/NylonLLM:Q4_K_M -c 8192`), servidor HTTP propio con endpoint compatible con OpenAI (`nylon/server.py`), y configuración Docker (`configs/nylon.docker.yaml`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NylonLLM C-01 | 7B | 8.000 tokens | nsal-1.0 (propia) | GGUF en Hugging Face |
| Qwen2.5-Coder-7B-Instruct (modelo base) | 7B | 32.768 tokens nativos (no confirmado en la informacion disponible) | Apache-2.0 | Pesos en Hugging Face |
| Alternativas de 7B para código | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con su modelo base, Qwen2.5-Coder-7B-Instruct: C-01 añade el ecosistema de agente, habilidades `.nsf` y verificación, pero cambia la licencia a `nsal-1.0` y documenta una ventana de 8.000 tokens en la configuración de referencia. No se dispone de datos de benchmarks que permitan comparar el rendimiento de C-01 frente al modelo base u otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Qwen2.5-Coder-7B-Instruct hereda los del modelo base, no detallados en la información disponible.
- Riesgo de alucinación: el propio diseño del proyecto lo mitiga con verificación por compiladores, linters y consulta de documentación, pero el modelo puede generar APIs o versiones inexistentes si esas etapas no se ejecutan.
- Limitaciones de contexto e idioma: la ventana documentada es de 8.000 tokens, inferior a la de muchos modelos de código actuales; el soporte de idiomas se limita al inglés según los metadatos.
- Restricciones de licencia: la licencia `nsal-1.0` es propia y distinta de la Apache-2.0 del modelo base; deben revisarse sus términos antes de cualquier uso comercial o redistribución.
- Madurez del proyecto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, con fechas de creación y actualización en diciembre de 2026; no hay evidencia publicada de validación externa ni benchmarks.
- Dependencias de ejecución: el pipeline completo requiere herramientas de compilación y lint instaladas localmente (`nylon doctor` las lista), además de `llama-server` y PyYAML; sin ellas, las etapas de verificación no funcionan.
- Uso en producción: el autor declara ausencia de telemetría y salvaguardas configurables, pero no se documentan garantías de estabilidad, latencia ni soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SSMG4/NylonLLM
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio del proyecto: referenciado en la model card como `NylonLLM/` (sin URL directa en la información disponible)
- Documentación de despliegue: `docs/DEPLOY.md` (sin URL directa en la información disponible)
- Documentación de entrenamiento: `training/README.md` y `kaggle/README.md` (sin URL directa en la información disponible)
