# VisualInference/Matilda-Quokka-1-40B-MLX-8bit

## Resumen

Matilda-Quokka-1-40B-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo de texto Maincode/Matilda-Quokka-1-40B, publicada por VisualInference para su ejecucion en Apple Silicon mediante MLX-LM. El modelo original emplea una arquitectura hibrida con 72 bloques Gated DeltaNet y 24 bloques de atencion completa, lo que reduce el coste del cache de atencion frente a un transformer denso equivalente y habilita ventanas de contexto muy largas.

Esta variante concreta pesa 38,80 GiB en pesos (8,52 bits por parametro incluyendo metadatos de cuantizacion) y aplica cuantizacion afina por grupos de 64, dejando sin cuantizar el modulo Relay, las proyecciones a/b pequenas de DeltaNet, convoluciones y parametros de normalizacion. Su relevancia radica en que permite ejecutar un modelo de 40B con soporte de razonamiento configurable y tool calling en equipos Apple Silicon de gama alta, algo inviable con los pesos en BF16.

La ficha se centra en la build de 8 bits, la mas fiel al modelo original segun las metricas de divergencia KL publicadas por el autor de la conversion, aunque el mismo repositorio enlaza builds de 3, 4, 5 y 6 bits con distintos compromisos de memoria y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 72 bloques Gated DeltaNet + 24 bloques de atencion completa (transformer hibrido) |
| Parametros totales | 40B (segun nombre del modelo; recuento sin verificar en la ficha de HF) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens segun el modelo original; el autor advierte que no es una recomendacion de memoria |
| Tipos de cuantizacion | 8 bits (MLX affine, grupos de 64); el repo ofrece tambien 3-bit Mixed, Agent Mixed, 4-bit, 5-bit y 6-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 38,80 GiB, 8,52 bits por parametro |
| Libreria | mlx / mlx-lm (requiere custom code: quokka.py) |
| Modelo base | Maincode/Matilda-Quokka-1-40B |
| Tamano del repo | 41,7 GB |

## Arquitectura y entrenamiento

El modelo original combina 72 bloques Gated DeltaNet con 24 bloques de atencion completa. Gated DeltaNet es una variante de atencion lineal con estado recurrente que sustituye a la atencion cuadratica en la mayoria de capas, manteniendo solo unas pocas capas con atencion completa para preservar capacidad de recuperacion exacta. El puerto MLX aplica el modulo Relay original en FP32 despues de la capa 43 (indexacion base cero), un componente que el loader quokka.py debe reproducir fielmente para que la inferencia sea correcta.

La conversion a MLX usa cuantizacion afina con grupos de 64. El Relay, las proyecciones a/b pequenas de DeltaNet, las convoluciones y los parametros de normalizacion permanecen sin cuantizar. El conversor transpone los filtros de convolucion depthwise y pliega los offsets unitarios en las escalas de RMSNorm en FP32. Se incluyen el tokenizer, la plantilla de chat, la licencia y los avisos originales. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat y soporte de modo pensamiento (etiquetas think) con niveles de esfuerzo configurables (por defecto xhigh; se puede reducir con reasoning_effort low o desactivar con enable_thinking=False).
- Tool calling y function calling estructurado, con argumentos en forma de diccionario y retorno de resultados mediante el rol tool.
- Razonamiento multi-paso y uso en agentes: el autor verifico en pruebas de humo una sesion de seis turnos con 14 llamadas a herramientas, seguimiento de ficheros renombrados y reintento de objetivos fallidos.
- Generacion de codigo y tareas de edicion sobre repositorios (el diagnostico de herramientas usa una sesion simulada de 16.522 tokens).
- Aritmetica basica y resolucion de problemas cortos (verificado en pruebas de humo).
- Traduccion (verificada en pruebas de humo con saludo a espanol y chino).
- Capacidades multilingues: no hay lista oficial de idiomas; las pruebas solo cubren espanol y chino de forma puntual.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de codigo sobre repositorios: el modelo puede mantener sesiones largas con multiples llamadas a herramientas y contexto de decenas de miles de tokens; la arquitectura DeltaNet reduce el crecimiento del cache de atencion, lo que abarata el coste por token en contextos extensos.
- Asistentes de edicion en local para desarrolladores en macOS: con MLX-LM se ejecuta directamente sobre Apple Silicon sin GPU dedicada, integrable en flujos de trabajo de edicion de ficheros y ejecucion de tests mediante tool calling.
- Automatizacion de tareas de shell y CI: el soporte de tool calling con argumentos estructurados permite emitir comandos y consumir sus resultados, util en pipelines que requieran un modelo local sin dependencia de la nube.
- Razonamiento con presupuesto controlado: la plantilla permite ajustar reasoning_effort (low, xhigh, o desactivar el pensamiento) para equilibrar latencia y calidad en funcion de la tarea.
- Traduccion y reescritura de texto: util como componente de pipelines multilingues ligeros, aunque la cobertura de idiomas no esta documentada.
- Prototipado de agentes en portatiles: con la build Agent Mixed (19 GiB) el autor demuestra una simulacion de seis turnos en un M5 Max de 36 GiB con 15,8 tokens/s en decodificacion; la build de 8 bits exige mas memoria pero ofrece mayor fidelidad.
- Evaluacion de fidelidad de cuantizacion: el repositorio publica metricas KL frente a BF16, lo que permite comparar builds y elegir el compromiso adecuado para un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al modelo en BF16:

| Build MLX | Pesos (GiB) | Bits por peso | Short KL ↓ | Tool KL ↓ | Tool top-1 agreement |
|---|---:|---:|---:|---:|---:|
| 3-bit Mixed | 17,11 | 3,76 | 0,054597 | 0,007247 | 99,5% |
| Agent Mixed | 19,00 | 4,17 | 0,026180 | 0,001857 | 100,0% |
| 4-bit | 20,62 | 4,53 | 0,015411 | 0,001755 | 100,0% |
| 5-bit | 25,17 | 5,53 | 0,003243 | 0,000770 | 99,7% |
| 6-bit | 29,71 | 6,53 | 0,000912 | 0,000108 | 100,0% |
| 8-bit | 38,80 | 8,52 | 0,000300 | 0,000017 | 100,0% |

KL es la divergencia media sobre todo el vocabulario frente a BF16 en nats por posicion muestreada. El diagnostico corto usa 136 posiciones de respuestas de codigo, matematicas, Git y JSON; el de herramientas muestrea 384 posiciones de asistente en una sesion simulada de 16.522 tokens. Ambos son teacher-forced y no miden exito real de tareas.

Rendimiento medido por el autor para la build Agent Mixed en un M5 Max de 36 GiB (una simulacion greedy de seis turnos, sin pensamiento):

| Cache KV | Contexto final | Pico de asignacion MLX | Tokens/s en decodificacion |
|---|---:|---:|---:|
| BF16 | 19.343 | 22,11 GiB | 15,8 |
| 8-bit | 19.343 | 21,31 GiB | 13,7 |

## Requisitos de hardware

- VRAM/memoria unificada para la build de 8 bits: 38,80 GiB solo de pesos; el autor recomienda dejar margen adicional para el sistema operativo, aplicaciones, cache y buffers temporales. En la practica exige equipos Apple Silicon con 64 GiB o mas de memoria unificada.
- Cache de atencion: a batch 1, el cache en BF16 anade 96 KiB por token (1,5 GiB a 16.384 tokens; 3 GiB a 32.768). El estado recurrente de DeltaNet anade unos 216 MiB mas buffers de convolucion. Son estimaciones aritmeticas.
- Para equipos con 36 GiB, el autor recomienda la build Agent Mixed y empezar con 8K-16K de contexto total, monitorizando la presion de memoria; en sus pruebas macOS ya estaba usando swap.
- GPU recomendadas: Apple Silicon (M-series) con MLX-LM. El autor indica que otros frontends pueden requerir soporte nativo de Quokka. Las pruebas de humo se realizaron en una NVIDIA H200 usando MLX, pero el caso de uso previsto es Apple Silicon.
- Despliegue: MLX-LM (version 0.32.2), mlx 0.32.5 y transformers 5.27.1, con --trust-remote-code obligatorio por el loader quokka.py. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 15,8 tokens/s en decodificacion con la build Agent Mixed en un M5 Max de 36 GiB (sin incluir procesamiento de prompt). No hay datos para la build de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Matilda-Quokka-1-40B-MLX-8bit (este) | 40B | 262.144 (original) | Apache 2.0 | MLX en Apple Silicon | 38,80 GiB, 8,52 bits/peso, KL 0,0003 |
| Matilda-Quokka-1-40B-MLX-Agent-Mixed | 40B | 262.144 (original) | Apache 2.0 | MLX en Apple Silicon | 19,00 GiB, 4,17 bits/peso, KL 0,0262; cabe en 36 GiB |
| Matilda-Quokka-1-40B (Maincode, BF16) | 40B | 262.144 | Apache 2.0 | Transformers / MLX con loader | Referencia de fidelidad; requiere mucha mas memoria |
| Maincode/Matilda-Quokka-1-40B-MLX-4bit | 40B | 262.144 (original) | Apache 2.0 | MLX en Apple Silicon | 20,62 GiB, KL 0,0154 |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otros laboratorios (p. ej. Llama o Qwen de tamano similar); la comparativa se limita a las builds del mismo modelo publicadas por VisualInference.

## Limitaciones y advertencias

- Las pruebas de humo del autor no establecen paridad con benchmarks ni fiabilidad sostenida en agentes; son verificaciones basicas de funcionamiento.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula frente a BF16 (KL 0,0003 en el diagnostico corto); para tareas muy sensibles conviene validar contra el modelo original.
- El modelo requiere codigo personalizado (quokka.py) con --trust-remote-code; el autor recomienda revisar el loader antes de habilitarlo. Otros frontends pueden no soportar la arquitectura Quokka.
- El limite de contexto de 262.144 tokens es el del modelo original y no una recomendacion de memoria; con 8 bits y cache BF16 el coste crece 96 KiB por token.
- En equipos de 36 GiB la build de 8 bits no es viable; el autor sugiere Agent Mixed y contextos de 8K-16K.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados oficialmente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el codigo personalizado deben cumplir sus propios terminos.
- Riesgo de alucinacion no evaluado en la informacion disponible; en tareas de codigo y agentes conviene verificar resultados con tests.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit
- Modelo base: https://huggingface.co/Maincode/Matilda-Quokka-1-40B
- Loader quokka.py: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-8bit/blob/main/quokka.py
- Build 3-bit Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-3bit-Mixed
- Build Agent Mixed: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-Agent-Mixed
- Build 4-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-4bit
- Build 5-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-5bit
- Build 6-bit: https://huggingface.co/VisualInference/Matilda-Quokka-1-40B-MLX-6bit
