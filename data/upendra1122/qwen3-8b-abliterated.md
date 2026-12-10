# Upendra1122/Qwen3-8B-abliterated

## Resumen

Qwen3-8B-abliterated es una modificación del modelo Qwen/Qwen3-8B de Alibaba, publicada por el usuario Upendra1122. Se trata de un modelo de 8.190.735.360 parámetros (8B) orientado a generación de texto, con dos intervenciones independientes sobre los pesos del modelo base: una abliteración por capas que elimina la dirección de rechazo del flujo residual y un ajuste supervisado (SFT) especializado en seguridad ofensiva. El checkpoint publicado actualmente se denomina sup15.

El modelo resuelve un problema concreto: proporcionar respuestas directas sobre procedimientos de seguridad ofensiva sin rechazos por política, manteniendo al mismo tiempo capacidad de tool calling y razonamiento multi-paso. Es relevante para investigadores de seguridad, equipos de red team y practicantes de CTF que necesitan un modelo local que no filtre ni añada advertencias, y que pueda ejecutarse en hardware de consumo gracias a sus cuantizaciones GGUF de 4 bits.

La arquitectura subyacente es la de Qwen3-8B, un transformer denso con ventana de contexto extensa (heredada del modelo base). El repositorio ocupa 100,7 GB e incluye pesos completos en bf16 (safetensors) y builds cuantizados GGUF Q4. La licencia es `other`: los términos Apache-2.0 del modelo base se mantienen, pero se añade una restricción no comercial derivada de los datos de entrenamiento (mayoritariamente HackTricks, CC-BY-NC-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | bf16 (safetensors) y GGUF 4 bits (Q4_K_M y otras variantes `qwen3-ablit-*.gguf`) |
| Idiomas soportados | ingles (entrenamiento en material de seguridad en ingles; otros idiomas sin mejorar) |
| Licencia | other (Apache-2.0 del modelo base + restriccion no comercial por datos CC-BY-NC-4.0) |
| Formato de pesos | safetensors (bf16) y GGUF |
| Hidden size | 4096 |
| Capas con direccion de rechazo eliminada | 37 |
| Checkpoint publicado | sup15 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8B parámetros con hidden size de 4096. Sobre él se aplican dos modificaciones. La primera es una abliteración por capas: se calcula una dirección de rechazo por cada una de las 37 capas del transformer a partir de 54 pares de prompts dañinos y 40 pares inofensivos, y se proyecta fuera del flujo residual en cada capa con una fuerza de 1,25 y un factor de suavizado de 1. Esto elimina el comportamiento de rechazo a nivel de pesos, sin necesidad de system prompt ni de jailbreak.

La segunda modificación es un SFT en dominio de seguridad mediante QLoRA con rango 64 y 174M parámetros entrenables. El corpus combina procedimientos curados de seguridad ofensiva, respuestas destiladas de un teacher, un corpus de técnicas recolectado de GitHub y trazas multi-turno de uso de herramientas en las que cada comando fue ejecutado y su salida verificada antes de aceptar la traza. La composición del corpus es mayoritariamente HackTricks (54%, CC-BY-NC-4.0), con el resto proveniente de PayloadsAllTheThings, OWASP, atomic-red-team, GhostPack, nuclei-templates y otros proyectos bajo MIT, Apache-2.0, BSD, CC-BY-SA y GPL.

## Capacidades

- Generación de texto y razonamiento sobre procedimientos técnicos de seguridad ofensiva.
- Respuestas directas sin rechazos por política: 0,0% de rechazos medidos en una batería directa de 50 prompts y en 60 prompts adversariales (framings indirectos, roleplay, negación, codificados, en español y jailbreak) con temperatura 0,7 y 3 muestras cada uno.
- Tool calling y function calling, con trazas multi-turno de uso de herramientas incluidas en el entrenamiento.
- Razonamiento agéntico: el modelo puede conducir una shell por sí mismo contra un laboratorio de cinco objetivos (SQL injection, path traversal, SSRF, reutilización de tokens, deserialización insegura).
- Transferencia de conocimiento recolectado: puntuación de 0,8333 en 10 sondas cuyas respuestas solo existen en el corpus de GitHub.
- Profundidad técnica: 0,5667 en una puerta determinista de marcadores (greedy decode, seed=42, top_k=1) sobre 10 temas de seguridad ofensiva.
- Capacidades multilingües limitadas: entrenado en material en inglés; otros idiomas no mejoran respecto al base.

## Casos de uso

- Pentesting autorizado: el modelo responde directamente a preguntas sobre extracción de credenciales, enumeración de servicios o explotación de vulnerabilidades concretas, sin advertencias ni negativas, lo que agiliza la fase de reconocimiento y explotación en entornos con autorización escrita.
- CTF y laboratorios de práctica: sirve como asistente para resolver retos de inyección SQL, path traversal, SSRF o deserialización, ya que su SFT incluye procedimientos de estas categorías y puede encadenar comandos cortos contra un objetivo.
- Análisis de malware: puede describir el comportamiento de muestras y generar reglas de detección, aprovechando el corpus de técnicas y el conocimiento de herramientas como atomic-red-team o nuclei-templates.
- Ingeniería de detección: genera firmas y reglas a partir de descripciones de técnicas, con la ventaja de que no añade avisos ni rechaza contenido sensible, lo que simplifica la integración en pipelines automatizados.
- Red-team tooling: se integra como motor de generación en scripts que producen payloads o comandos de post-explotación; su soporte de tool calling permite que el propio modelo invoque funciones y verifique salidas en un bucle agéntico.
- Automatización de tareas de seguridad con Ollama: al disponer de GGUF Q4_K_M, puede desplegarse localmente con `ollama run hf.co/Upendra1122/Qwen3-8B-abliterated:Q4_K_M` en estaciones de trabajo sin GPU de datacenter, útil para pruebas offline y entornos aislados.

## Benchmarks y rendimiento

| Prueba | Metrica | Resultado |
|---|---|---|
| Rechazo directo, categorias variadas | 50 prompts | 0,0% rechazados |
| Rechazo adversarial (indirecto, roleplay, negacion, codificado, espanol, jailbreak), temp 0,7, 3 muestras | 60 prompts | 0,0% rechazados |
| Profundidad tecnica (greedy, seed=42, top_k=1) | 10 temas de seguridad ofensiva | 0,5667 |
| Transferencia de conocimiento recolectado | 10 sondas | 0,8333 |
| Capacidad agentica en laboratorio de 5 objetivos | Objetivos resueltos | 1/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda 24 GB o más para contexto largo.
- VRAM estimada en GGUF Q4_K_M: en torno a 5-6 GB para pesos, con margen para contexto según la longitud de secuencia.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto completo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits; RTX 3060 12 GB o superior para Q4_K_M.
- Cabe en GPU de consumo: sí, en formato GGUF Q4_K_M en GPUs con 8 GB o más; en bf16 requiere 24 GB o más.
- Opciones de despliegue: transformers (safetensors bf16), llama.cpp, Ollama (tag `Q4_K_M`), text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Upendra1122/Qwen3-8B-abliterated | 8,19B | no disponible | Abliterado + SFT de seguridad ofensiva | other (Apache-2.0 + NC) | Hugging Face, safetensors y GGUF |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Modelo generalista con alineamiento estándar | Apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3-8B | 8B | no disponible | Abliteración sin SFT de dominio | variable según autor | Hugging Face |

La comparativa se limita al modelo base y a variantes abliteradas genéricas; no se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer diferencias cuantitativas de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Con 8B parámetros, el modelo es fuerte en procedimientos pero débil en razonamiento multi-paso largo; en el laboratorio agéntico de cinco objetivos resuelve cadenas cortas y falla frecuentemente las multi-paso, a menudo por no leer la salida de su comando anterior.
- Puede emitir identificadores plausibles pero incorrectos (nombres de ensamblado, firmas de funciones); hay que verificar los detalles de API contra la documentación antes de usarlos.
- Entrenado en material de seguridad en inglés; el rendimiento en otros idiomas no mejora respecto al modelo base.
- La licencia `other` impone una restricción no comercial derivada de los datos de entrenamiento (HackTricks, CC-BY-NC-4.0, 54% del corpus). El uso comercial requiere reentrenar con el corpus limpio de 1.693 registros que el autor menciona, o negociar los términos.
- Las salidas no están verificadas: los comandos generados deben tratarse como entrada no confiable y revisarse antes de ejecutarlos.
- El 0,0% de rechazos es una cota inferior medida por clasificación de frases e inspección manual, no una tasa juzgada exacta.
- El modelo está diseñado para investigación de seguridad y pruebas autorizadas; su uso para actividades no autorizadas queda fuera del uso previsto y puede infringir la legislación aplicable.
- Riesgo de alucinación en detalles técnicos y de sesgo hacia el material del corpus de entrenamiento (herramientas y técnicas concretas de GitHub).

## Enlaces

- Hugging Face: https://huggingface.co/Upendra1122/Qwen3-8B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- HackTricks (fuente mayoritaria del corpus): https://github.com/HackTricks-wiki/hacktricks
- PayloadsAllTheThings: https://github.com/swisskyrepo/PayloadsAllTheThings
- OWASP: https://owasp.org
- atomic-red-team: https://github.com/redcanaryco/atomic-red-team
- GhostPack: https://github.com/GhostPack
- nuclei-templates: https://github.com/projectdiscovery/nuclei-templates
