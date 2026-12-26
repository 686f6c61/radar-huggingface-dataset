# SWE4ICLR2027/SWE-at-Scale-SFT

## Resumen

SWE-at-Scale SFT es un modelo de agente de programación (coding agent) obtenido mediante ajuste fino supervisado completo (full SFT) sobre Qwen/Qwen3.5-9B. Lo desarrolla el grupo SWE4ICLR2027 y se entrena a partir de trayectorias de reparación exitosas de tareas sintéticas de ingeniería de software generadas por el propio proyecto SWE-at-Scale, publicadas en el dataset SWE4ICLR2027/SWE-at-Scale-Trajectories.

El modelo hereda la arquitectura y el tokenizador de Qwen3.5-9B, con 9.409.813.744 parámetros en los pesos completos y soporte multimodal de tipo image-text-to-text. Su relevancia radica en que mejora de forma medible la resolución de incidencias reales frente al modelo base: del 43,20 % al 57,00 % en SWE-bench Verified y del 47,98 % al 55,45 % en SWE-bench Pro V2, con un repositorio de 19,2 GB en formato safetensors y licencia MITNC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, base Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parámetros totales | 9.409.813.744 (según metadatos del Hub) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo publica pesos safetensors sin cuantizar; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en los metadatos; los benchmarks cubren Python, Go y JS/TS |
| Licencia | MITNC |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de unos 9.400 millones de parámetros con capacidad image-text-to-text, y se somete a un ajuste fino supervisado completo (full SFT) sobre trayectorias de reparación exitosas. La fuente de datos es el dataset SWE4ICLR2027/SWE-at-Scale-Trajectories, compuesto por tareas sintéticas de ingeniería de software generadas por SWE-at-Scale; el entrenamiento se realiza sobre los registros que terminan resolviendo correctamente la incidencia.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, la longitud de contexto utilizada durante el SFT ni si se aplicaron etapas de RLHF, DPO o refuerzo posterior. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La única innovación destacable del proyecto es la generación sintética a escala de trayectorias de resolución de bugs para construir datos de SFT de agentes de código.

## Capacidades

- Generación de texto y razonamiento conversacional, con soporte multi-turno (tag conversational).
- Agente de programación: localización de fallos, edición de código y producción de parches orientados a resolver incidencias de repositorios.
- Soporte de entrada imagen-texto (pipeline image-text-to-text heredado de Qwen3.5-9B).
- Habilidad demostrada en tres ecosistemas de lenguaje: Python, Go y JavaScript/TypeScript.
- Integración con la librería transformers y etiquetado como endpoints_compatible, lo que facilita su despliegue mediante la infraestructura de Inference Endpoints del Hub.
- Capacidades de tool calling, uso de agentes multi-paso, modo de razonamiento extendido o manejo de audio: no disponibles en la información proporcionada.

## Casos de uso

- Resolución automática de incidencias en repositorios Python: el modelo alcanza un 62,87 % en SWE-bench Pro V2 para Python, por lo que puede proponer parches sobre issues reales integrado en un flujo de revisión humana.
- Mantenimiento de código Go en pipelines internos: con un 51,17 % en SWE-bench Pro V2 para Go, es adecuado para tareas de corrección de bugs en servicios backend y bibliotecas.
- Actualización y parcheo de proyectos JavaScript/TypeScript: su 51,01 % en la categoría JS/TS permite asistir en migraciones y correcciones de tipos dentro de un IDE o bot de pull requests.
- Generación de pruebas y reproducción de fallos: a partir de la descripción de un issue, el agente puede escribir tests que reproduzcan el error antes de aplicar la corrección, aprovechando su entrenamiento en trayectorias de depuración.
- Asistente en CI/CD para triaje de fallos: conectado a los logs de una pipeline, el modelo puede identificar el archivo y la función responsables y proponer un cambio, con la ventaja de que el repositorio cabe en una única GPU de gama alta.
- Evaluación comparativa de investigación: como referencia SFT reproducible (dataset público y licencia MITNC), sirve para medir el efecto de los datos sintéticos de SWE-at-Scale frente al Qwen3.5-9B base en SWE-bench Verified y Pro V2.
- Prototipado local de agentes de código: su tamaño de 9,4 mil millones de parámetros lo hace viable en un único acelerador, lo que facilita experimentos sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados como Pass@1 (%) en la model card:

| Modelo | SWE-bench Verified (500) | SWE-bench Pro V2 (642) |
|---|---:|---:|
| Qwen3.5-9B Base | 43,20 % | 47,98 % |
| SWE-at-Scale SFT | 57,00 % | 55,45 % |

Desglose de SWE-bench Pro V2 por lenguaje:

| Lenguaje | Instancias | Qwen3.5-9B Base | SWE-at-Scale SFT |
|---|---:|---:|---:|
| Python | 237 | 51,05 % | 62,87 % |
| Go | 256 | 47,27 % | 51,17 % |
| JS/TS | 149 | 44,30 % | 51,01 % |

JS/TS agrupa JavaScript y TypeScript. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16) con pesos de 9,4 mil millones de parámetros: aproximadamente 19 GB solo para pesos, más caché KV y activaciones, por lo que se recomienda un mínimo de 24 GB.
- Cuantización a 8 bits: alrededor de 10-12 GB de VRAM; a 4 bits: alrededor de 6-7 GB, aunque el autor no publica variantes cuantizadas y habría que generarlas.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servicio en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 en un único acelerador.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como RTX 4090/3090 en bf16; en 16 GB solo con cuantización, no disponible de forma oficial.
- Opciones de despliegue: transformers (librería declarada), Inference Endpoints (etiqueta endpoints_compatible), y opciones derivadas como vLLM o TGI tras conversión; llama.cpp/Ollama requerirían generar versiones GGUF no publicadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | SWE-bench Pro V2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SWE-at-Scale SFT | 9,41 B | No disponible | 57,00 % | 55,45 % | MITNC | Hugging Face (28 descargas) |
| Qwen3.5-9B (base) | 9,41 B | No disponible | 43,20 % | 47,98 % | No disponible en esta ficha | Hugging Face |
| Alternativas de agentes de código de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible es contra su propio modelo base: la mejora es de +13,80 puntos en SWE-bench Verified y +7,47 puntos en SWE-bench Pro V2.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada; al derivar de Qwen3.5-9B hereda los sesgos del modelo base.
- Riesgo de alucinación: los agentes de código pueden generar parches plausibles pero incorrectos; los porcentajes de acierto (57,00 % y 55,45 %) implican que en torno a un 43-45 % de los casos falla, por lo que requiere validación con tests y revisión humana.
- Cobertura de lenguajes: los benchmarks solo cubren Python, Go y JS/TS; el comportamiento en otros lenguajes no está evaluado.
- Idiomas naturales soportados: no disponibles; no se documenta evaluación multilingüe de la salida conversacional.
- Licencia MITNC: se trata de una variante con condiciones no comerciales; conviene revisar el texto completo antes de cualquier uso en producción comercial.
- Entrenamiento limitado a trayectorias exitosas sintéticas de SWE-at-Scale, lo que puede reducir la robustez ante tipos de incidencia ausentes de esa distribución.
- Longitud de contexto efectiva del ajuste fino no documentada, lo que dificulta planificar tareas sobre repositorios muy grandes.
- Adopción muy baja en el momento de la ficha (28 descargas, 0 likes), por lo que existe poco soporte comunitario o experiencia acumulada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE4ICLR2027/SWE-at-Scale-SFT
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de trayectorias: https://huggingface.co/datasets/SWE4ICLR2027/SWE-at-Scale-Trajectories
- Logo del proyecto: https://huggingface.co/SWE4ICLR2027/SWE-at-Scale-SFT/resolve/main/assets/SWE-at-Scale_logo.png
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
