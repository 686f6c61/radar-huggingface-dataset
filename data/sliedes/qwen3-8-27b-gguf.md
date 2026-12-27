# sliedes/Qwen3.8-27B-GGUF

## Resumen

Qwen3.8-27B-GGUF es una cuantización GGUF de tipo Q4 del modelo Qwen/Qwen3.8-27B, publicada por el usuario sliedes. El archivo principal, `Qwen3.8-27B-D-Q4_K_XL.gguf`, ocupa 17,66 GB con 5,10 bits por peso y está pensado para llama.cpp estándar (compilación b9180 o posterior), con cuantización dinámica e imatrix calibrada de forma específica para este modelo.

El trabajo destaca por medir su fidelidad frente al modelo original con divergencia KL, comparándose de forma explícita contra la cuantización UD-Q4_K_XL de Unsloth (revisión `4af51b35`). Según los datos del autor, su archivo obtiene una KL un 10 % menor en texto web y en chat con razonamiento desactivado, un 6 % menor en respuestas de código y un rendimiento equivalente en chat con razonamiento activado.

Es relevante porque la cuantización de modelos de 27.000 millones de parámetros para GPUs de consumo es hoy la vía principal para ejecutar estos modelos en local, y este repositorio aporta metodología reproducible (KL con intervalos de confianza, pruebas de agente reales) en lugar de reclamaciones genéricas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; archivo GGUF para llama.cpp) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 16384`) |
| Tipos de cuantizacion | GGUF Q4 dinámico (`Q4_K_XL` dinámico, 5,10 bits por peso); se mencionan también Q8_0 como referencia y Q3/Q2 retenidos por el autor |
| Idiomas soportados | no disponible (la evaluación de KL usa texto web en cinco idiomas, sin especificarlos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base Qwen3.8-27B en la documentación proporcionada. Lo que sí se detalla es el proceso de cuantización del autor: cuantización dinámica (cada tensor recibe su propio tipo), con calibración mediante imatrix ampliada que incluye las propias respuestas del modelo con razonamiento desactivado y prompts de código a nivel de repositorio con las primeras respuestas (habitualmente cortas). No se emplearon transcripciones de agentes en la construcción del archivo.

Una innovación técnica relevante es la preservación de la capa extra de predicción del modelo (MTP, multi-token prediction), lo que obliga a usar llama.cpp b9180 o posterior. El autor verificó que el archivo carga, pero no probó la escritura con la capa MTP (`--spec-type draft-mtp`). El proceso de "healing" apenas aportó mejoras para este archivo: el mejor estado se alcanzó tras unos 0,2 millones de 2 millones de tokens y redujo la KL menos de un 1 %.

## Capacidades

- Generación de texto conversacional y de código, evaluada por el autor en MMLU-Pro, GSM8K e IFEval.
- Modo de razonamiento ("thinking") activado por defecto; etiquetas think gestionadas por la plantilla de chat original del modelo. Se desactiva con `--reasoning off` en el servidor o con `"chat_template_kwargs": {"enable_thinking": false}` por petición.
- Soporte de tool calling nativo, verificado en tareas reales de corrección de errores.
- Uso en agentes: el autor lo probó con OpenHands y SWE-agent (modo texto plano y llamadas a herramientas nativas).
- Capacidad multilingüe indirecta: la evaluación de KL se hizo sobre texto web en cinco idiomas.
- No hay soporte de visión: el autor no publica archivo mmproj ni ha probado imágenes.
- Capa MTP presente en el archivo, aunque no validada para decodificación especulativa.

## Casos de uso

- Corrección de errores en repositorios Python: el autor validó el modelo sobre 200 tareas reales de bug-fixing con llamadas nativas a herramientas, con 117 tareas resueltas por su archivo, igualando a la cuantización de Unsloth. Es un caso de uso directo para agentes de software engineering.
- Agentes en modo texto plano: sobre 50 tareas, resolvió 26 frente a 25 de Unsloth y 26 de Q8_0, lo que lo hace apto para clientes de agentes que esperan comandos en texto, siempre con razonamiento desactivado.
- Inferencia local en GPU de consumo: el archivo ocupa 17,66 GB y el autor reporta unos 47 tokens/s en una RTX 4090, dentro del 1-2 % del archivo de Unsloth; sirve para asistentes de código locales con `llama-server`.
- Análisis de documentos largos: el ejemplo de ejecución usa una ventana de 16.384 tokens (`-c 16384`), suficiente para revisión de documentos técnicos o resúmenes de repositorio.
- Servidor compatible con la API de chat: el repo lleva la etiqueta `endpoints_compatible`, por lo que puede desplegarse como servicio conversacional multi-turno con llama.cpp y conectarse a clientes estándar.
- Evaluación comparativa de cuantizaciones: el repo incluye `calibration-manifest.json`, `DETAILS.md` y `METHOD.md`, útiles para reproducir el pipeline de cuantización de otros modelos del mismo autor.
- Despliegue en entornos con licencia permisiva: al ser Apache-2.0, el archivo puede integrarse en productos comerciales sin restricciones adicionales conocidas del modelo base.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KL vs. original (texto web en cinco idiomas, código y matemáticas), ratio frente a Unsloth | 0,902 (0,860-0,946) |
| KL vs. original (chat propio, thinking on) | 0,990 (0,962-1,018), equivalente |
| KL vs. original (chat propio, thinking off) | 0,900 (0,871-0,929) |
| KL vs. original (respuestas de código, thinking off) | 0,939 (0,923-0,955) |
| KL absoluta en texto web | 0,0061 nats/token frente a 0,0068 de Unsloth |
| MMLU-Pro, GSM8K, IFEval | Sin diferencias superiores al ruido frente a Unsloth; pierde 0,4 puntos en MMLU-Pro frente al original |
| Bug-fixing, tool calls nativas (200 tareas, thinking off) | 117 resueltas (Unsloth: 117; Q8_0: 115) |
| Bug-fixing, agente en texto plano (50 tareas) | 26 resueltas (Unsloth: 25; Q8_0: 26) |
| Turnos cortados prematuramente (480 turnos) | 7,1 % en este archivo; 7,3 % original; 6,0 % Unsloth |
| Transcritos OpenHands (24), ratio de KL | 1,28 (1,14-1,44), peor que Unsloth |
| Transcritos SWE-agent (24) | 1,03 (0,76-1,39), sin diferencia clara |

## Requisitos de hardware

- VRAM estimada: el archivo Q4 ocupa 17,66 GB en disco; con su contexto y buffers de llama.cpp, la VRAM necesaria se sitúa en torno a 18-20 GB, por lo que cabe en GPUs de 24 GB como la RTX 4090.
- GPU recomendadas: el autor reporta ~47 tokens/s en RTX 4090. No se indican mediciones en A100, H100 u otras GPU de centro de datos, aunque por tamaño del archivo un solo A100/H100 (40-80 GB) es suficiente para cargarlo completo.
- Opciones de despliegue: llama.cpp compilación b9180 (16 de mayo de 2026) o posterior, con `llama-server`. No se mencionan vLLM, Ollama ni TGI en la documentación.
- Latencia y rendimiento: ~47 tokens/s en RTX 4090, dentro del 1-2 % del archivo de Unsloth. No hay mediciones de latencia de primera respuesta ni de throughput en otras configuraciones.
- Riesgo de offload parcial: con menos de 18 GB de VRAM habrá que descargar capas a CPU, con la consiguiente caída de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo de cuantizacion | Tamano | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-GGUF (sliedes) | 27,32 M | GGUF Q4_K_XL dinamico (5,10 bpw) | 17,66 GB | Referencia de esta ficha: KL un 10 % menor que Unsloth en texto web y chat sin razonamiento | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.8-27B-GGUF (Unsloth, rev. 4af51b35) | 27,32 M | UD-Q4_K_XL dinamico (5,10 bpw) | 17,66 GB | KL 0,0068 nats/token en texto web; el archivo de sliedes no muestra mejoras significativas en benchmarks ni en agentes | Apache-2.0 (según el modelo base) | Hugging Face, disponible |
| Qwen3.8-27B-GGUF Q8_0 | 27,32 M | GGUF Q8_0 | no disponible | Usado como referencia en pruebas de agente: 115/200 y 26/50, prácticamente igual al Q4 | Apache-2.0 (según el modelo base) | Disponible |

## Limitaciones y advertencias

- Chat con razonamiento activado: el archivo está igualado con el de Unsloth, sin ventaja medible.
- Transcritos de agentes escritos por otros modelos: el archivo es peor que el de Unsloth (ratio de KL 1,28), aunque ambos están muy cerca del original (0,0016 frente a 0,0012).
- Primeros 32 tokens: el archivo reproduce al original durante más tiempo en un conjunto de 700 prompts, pero no en otro de 300; el comportamiento no es consistente.
- Turnos cortados: en agentes en texto plano, el 7,1 % de los turnos termina de forma prematura (frente al 7,3 % del original), lo que puede romper sesiones de agente.
- Evaluación de agentes estrecha: un único programa de agente en dos modos, solo en software engineering, un run por tarea y solo 50 tareas en modo texto plano.
- Plantilla de chat: se usa la original sin modificar y el archivo rechaza un segundo mensaje de sistema, mientras el de Unsloth los fusiona. Puede requerir `--chat-template-file`.
- No hay soporte de visión; el modelo es solo texto.
- No se publican archivos Q3 ni Q2: fueron retenidos por fallar las pruebas de terminación de turnos.
- Archivos Q3/Q2: existieron en pruebas internas pero no se publican en esta versión.
- Calibración: no se usaron transcritos de agentes, lo que podría explicar el peor resultado en transcritos de OpenHands.
- Licencia Apache-2.0 declarada en el repo; conviene verificar la licencia del modelo base Qwen3.8-27B antes de su uso comercial, dado que este archivo es solo una cuantización derivada.
- Riesgo de alucinación: no se ofrecen mediciones específicas de factualidad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sliedes/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización de Unsloth (referencia): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/tree/4af51b3542f775b0a8e4b310bfb3f17e01c306c9
- Documentación interna del repo: `DETAILS.md`, `METHOD.md`, `calibration-manifest.json` (en la raíz del repositorio en Hugging Face)
- Informe técnico e implementación limpia: en preparación, sin enlace disponible
