# YunusTAS13/ATLAS-AI

## Resumen

ATLAS-AI es un ajuste fino del modelo Qwen3-8B desarrollado por YunusTAS13, orientado específicamente al idioma turco y al uso como agente con capacidad de tool calling. El modelo parte de los 8.190.735.360 parámetros de Qwen3-8B y se ha entrenado mediante QLoRA, un método de ajuste eficiente en parámetros que congela los pesos originales y entrena adaptadores de bajo rango. Su propuesta principal no es tanto el rendimiento bruto como la combinación de un modelo conversacional en turco con un host de agente que opera dentro de un sandbox de seguridad.

El proyecto se distribuye principalmente en formato GGUF con cuantización Q4_K_M, pensado para ejecutarse con Ollama y llama.cpp en hardware de consumo, incluyendo inferencia en CPU. Incluye además un agente en Python (`atlas_agent.py`) que permite al modelo listar, leer y escribir archivos, gestionar directorios y ejecutar comandos de terminal seguros, todo ello restringido al directorio `~/atlas-workspace` y con registro de auditoría.

Es relevante ahora porque cubre un nicho poco atendido: asistentes agénticos en turco con despliegue local sencillo y una capa explícita de seguridad. La licencia GPL-3.0, sin embargo, condiciona seriamente su uso comercial, por lo que conviene evaluarlo con cuidado antes de integrarlo en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B), ajuste fino con QLoRA |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (distribución principal); pesos base en safetensors |
| Idiomas soportados | Turco (tr) |
| Licencia | GPL-3.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-8B, con 8.190 millones de parámetros totales. Sobre esa base se aplicó un ajuste fino con QLoRA, técnica que cuantiza el modelo base a baja precisión y entrena adaptadores LoRA de rango reducido, lo que permite ajustar un modelo de 8B con requisitos de memoria notablemente inferiores a un fine-tuning completo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible.

La innovación diferencial del proyecto no reside en la arquitectura del modelo, sino en la capa de agente que lo acompaña. El host del agente implementa un sandbox con tres niveles de protección: el propio modelo rechaza peticiones dañinas por entrenamiento conductual, el host filtra todas las llamadas a herramientas a nivel de sistema y cada acción se registra en un archivo `audit.log`. Las restricciones bloquean rutas del sistema como `/etc`, `/usr`, `/bin`, `/boot`, `/proc`, `/sys`, `/dev`, `/var` y `/root`, prohíben operaciones con sudo y vetan comandos peligrosos como `rm -rf /`, `dd`, `mkfs`, `shutdown`, `reboot` o `kill`. El modelo se presenta con una identidad propia ("ATLAS") y un comportamiento orientado a la seguridad.

## Capacidades

- Generación de texto conversacional en turco, con conocimiento y redacción orientados a ese idioma.
- Tool calling para listar, leer y escribir archivos, gestionar directorios y ejecutar comandos de terminal seguros.
- Operación como agente dentro de un sandbox restringido a `~/atlas-workspace`, con registro de auditoría de todas las acciones.
- Identidad propia: el modelo se presenta como "ATLAS" con una personalidad definida.
- Comportamiento seguro: rechaza peticiones dañinas como parte de su entrenamiento conductual.
- Compatibilidad con Ollama y llama.cpp para despliegue local multiplataforma (Linux, macOS, Windows).
- Host de agente en Python con modos de petición única, chat interactivo y ejecución sin confirmación (`--no-confirm`).
- Capacidades de razonamiento y código heredadas de Qwen3-8B, aunque no documentadas explícitamente para este ajuste.

## Casos de uso

- Asistencia conversacional en turco: el modelo está ajustado específicamente para conversación, conocimiento y redacción en turco, lo que lo hace adecuado para atención al usuario o asistentes personales en ese idioma.
- Automatización de tareas de sistema de archivos: mediante tool calling puede listar, leer y escribir archivos dentro del workspace, útil para scripts de organización documental o generación de informes a partir de ficheros locales.
- Agente local de escritorio con sandbox: el host `atlas_agent.py` permite controlar el ordenador de forma acotada, con filtrado de llamadas y auditoría, apropiado para entornos donde se requiere trazabilidad de acciones.
- Despliegue en hardware de consumo: al distribuirse en GGUF Q4_K_M y funcionar en CPU con 8 GB de RAM mínimos, sirve para prototipos y demos en portátiles sin GPU dedicada.
- Procesamiento por lotes de texto en turco: integrable vía Ollama para tareas de resumen, reescritura o clasificación de documentos en turco en pipelines locales.
- Entornos educativos y de investigación: la combinación de modelo abierto, sandbox documentado y registro de auditoría lo hace útil para estudiar comportamiento agéntico seguro y ajuste QLoRA sobre Qwen3.
- Asistente de terminal con confirmación humana: el modo interactivo con confirmación de comandos permite usar el agente como copiloto de operaciones acotadas, reduciendo el riesgo de ejecuciones accidentales.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| ARC-Challenge (test) | acc_norm | 0,5862 |
| ARC-Challenge (test) | acc | 0,5794 |

No se han publicado en la información disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones directas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con cuantización Q4_K_M; el autor recomienda una GPU NVIDIA con 6 GB o más de VRAM.
- GPU recomendadas: cualquier NVIDIA con 6 GB o más de VRAM; no se especifican modelos concretos como A100, H100 o RTX 4090 en la documentación.
- Cabe en GPU de consumo: sí, con 6 GB o más de VRAM; también funciona en CPU sin GPU.
- RAM mínima: 8 GB (16 GB recomendados); almacenamiento: 5 GB libres (10 GB en SSD recomendados).
- CPU: x86-64 moderno con AVX2; se recomienda 8 núcleos o más.
- Opciones de despliegue: Ollama (principal, con Modelfile incluido), llama.cpp y transformers (librería declarada); no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; el autor indica que sin GPU la inferencia es más lenta pero funcional, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| ATLAS-AI | 8,19B | no disponible | Turco | GPL-3.0 | Turco + agente con sandbox |
| Qwen3-8B (base) | 8,19B | no disponible en esta ficha | Multilingüe | Apache-2.0 (según el modelo base) | Propósito general |
| Otros ajustes QLoRA de Qwen3-8B | 8,19B | variable | variable | variable | Especialización por dominio |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. La diferencia principal frente a Qwen3-8B es el ajuste en turco, la identidad propia y la capa de agente con sandbox; el coste es una licencia GPL-3.0 más restrictiva que la del modelo base.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con productos propietarios; revisar antes de cualquier uso comercial.
- Idioma: el modelo está orientado exclusivamente al turco; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- Contexto: la longitud de contexto no está especificada en la información disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Alucinación: no se documentan evaluaciones de fidelidad factual; como todo modelo generativo, puede producir información incorrecta, especialmente fuera del dominio turco.
- Benchmarks limitados: solo se declara ARC-Challenge, con resultados no verificados y por debajo del 60 % de precisión; no hay evidencia publicada sobre código, matemáticas o tool calling.
- Sandbox con alcance limitado: el host del agente solo funciona en Linux y macOS; en Windows requiere WSL, y la adaptación nativa está pendiente.
- Sesgos: no se documentan análisis de sesgos ni de seguridad más allá del rechazo de peticiones dañinas.
- Madurez del proyecto: 294 descargas y ningún "like" en el momento de la consulta; el ecosistema de soporte y validación independiente es reducido.
- El modo `--no-confirm` elimina la confirmación humana de comandos, lo que aumenta el riesgo operativo aunque el sandbox filtre llamadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YunusTAS13/ATLAS-AI
- Descarga directa del GGUF: https://huggingface.co/YunusTAS13/ATLAS-AI/resolve/main/atlas-q4km.gguf
- Repositorio GitHub y releases: https://github.com/YunusTAS13/ATLAS-AI/releases
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Ollama: https://ollama.com
- Descarga de Ollama: https://ollama.com/download
