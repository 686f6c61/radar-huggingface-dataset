# salgr/AgentSalgrAI_v1_Tiny

## Resumen

AgentSalgrAI v1 Tiny es un modelo de lenguaje conversacional y orientado a agentes, desarrollado por Salgr, derivado de `google/gemma-3-1b-it` mediante una poda sin perdida del vocabulario BPE (de 262.144 a 65.536 tokens) que reduce el total de parametros a 773.393.536 (0,77B). Sobre esa base se ha realizado un ajuste especifico para trayectorias agenticas con etiquetas de llamada a herramientas (tool calling) y disciplina de uso de herramientas, asi como una correccion directa en los pesos para evitar respuestas vacias por emision inmediata de fin de turno.

El modelo esta pensado para entornos de recursos muy limitados: con 0,77B de parametros, ventana de contexto de 32.768 tokens (aunque con ventana deslizante local de 512 tokens en 22 de sus 26 capas) y pesos disponibles en BF16 y GGUF (Q8_0 y Q4_K_M), puede ejecutarse en CPU o en GPU de gama baja. Su enfoque principal es la conversacion en ruso (registro informal con "ты") combinada con llamadas a herramientas JSON (`websearch`, `bash`, `read`, `write` y herramientas personalizadas), codigo y preguntas y respuestas.

Su relevancia actual radica en que demuestra que un modelo por debajo de 1B de parametros puede mantener un formato de tool calling valido y una tasa de conversacion alta (90% en la categoria de conversacion de la evaluacion SBKCB V1.0) cuando se ajusta especificamente para ello, a costa de un rendimiento mas bajo en codigo y conocimiento general frente a alternativas de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only tipo Gemma 3 podado: 26 capas, hidden 1.152, 4 cabezas de consulta / 1 cabeza KV (`head_dim=256`), FFN 6.912, ventana deslizante 512 (patron 6), contexto 32.768 |
| Parametros totales | 773.393.536 (0,77B), embeddings atados, `vocab_size = 65.536` |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (ventana deslizante local de 512 tokens en 22 de 26 capas; 4 capas globales de 32K) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso, ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it` y aplica una poda sin perdida del vocabulario BPE de 262.144 a 65.536 tokens, lo que reduce el numero de parametros un 22,7% respecto al 1,00B original. La arquitectura resultante es un transformer decoder-only con 26 capas, atencion con 4 cabezas de consulta y 1 cabeza KV (GQA), y una combinacion de atencion local con ventana deslizante de 512 tokens en la mayoria de capas y atencion global en 4 capas, lo que permite un contexto efectivo de 32.768 tokens.

Sobre la base podada (denominada `SalgrAI v3.5 Pro`) se ha realizado un ajuste adicional con trayectorias agenticas nativas (etiquetas de llamada y respuesta de herramienta) entrenadas sobre un dataset de agentes Muse Ember 1.1, junto con un ajuste quirurgico de disciplina de herramientas anclado en KL. Ademas, se ha aplicado una correccion directa en los pesos para eliminar la emision inmediata de fin de turno (respuestas vacias), de modo que la probabilidad de respuesta vacia es practicamente nula. La plantilla Jinja nativa (`chat_template.jinja`) soporta el formato compatible con OpenAI para `tools`, `tool_calls` y el rol `tool`, inyectando el bloque de herramientas y emitiendo las llamadas en JSON dentro de las etiquetas correspondientes.

## Capacidades

- Generacion de texto conversacional en ruso (registro informal con "ты") e ingles.
- Tool calling / function calling nativo con formato JSON compatible con OpenAI (`tools`, `tool_calls`, rol `tool`), incluyendo herramientas integradas como `websearch`, `bash`, `read` y `write`, y herramientas JSON personalizadas.
- Disciplina de herramientas ajustada: responde directamente en conversacion casual sin llamadas espurias y emite bloques JSON validos cuando la peticion requiere busqueda web, shell o ficheros.
- Razonamiento multi-paso y flujos agenticos dentro de un harness compatible (por ejemplo, `llama-server --jinja` u OpenCode).
- Generacion de codigo y soporte basico de tareas de programacion.
- Preguntas y respuestas sobre conocimiento general, matematicas y logica (con rendimiento limitado por el tamano).
- Capacidad multilingue limitada a ruso e ingles.
- Correccion en pesos contra respuestas vacias por fin de turno inmediato.

## Casos de uso

- Asistente conversacional en ruso para atencion al cliente: el modelo mantiene conversaciones multi-turno con registro informal y responde sin invocar herramientas cuando no son necesarias, gracias a su ajuste de disciplina de herramientas y a una ventana de contexto de 32.768 tokens (util para historiales largos si se mantienen los esquemas de herramientas concisos).
- Agente de automatizacion local con `bash` y ficheros: integrado en un harness como `llama-server --jinja`, el modelo emite llamadas JSON validas para ejecutar comandos de shell, leer y escribir ficheros, lo que permite construir asistentes de automatizacion de bajo coste en equipos sin GPU dedicada.
- Busqueda web asistida: con la herramienta `websearch` declarada en el esquema, el modelo decide cuando buscar y devuelve llamadas estructuradas, adecuado para prototipos de asistentes de investigacion en ruso.
- Generacion de codigo en pipelines ligeros: su soporte de tool calling y su tamano permiten integrarlo en flujos de CI/CD o scripts de revision de codigo donde el coste por inferencia y la latencia importan mas que la calidad maxima; su rendimiento en codigo es moderado (20/70 en SBKCB V2.0), por lo que conviene usarlo en tareas acotadas.
- Despliegue en dispositivos de borde o CPU: con GGUF Q4_K_M (538 MB) o Q8_0 (789 MB) puede ejecutarse en portatiles, mini-PC o entornos sin GPU, cubriendo chat y tool calling basico.
- Prototipado de agentes multi-paso en investigacion: su plantilla Jinja compatible con OpenAI y su formato de trayectorias agenticas lo hacen util para experimentar con bucles de razonamiento y llamadas a herramientas en entornos academicos con recursos limitados.
- Chat de soporte tecnico bilingue ruso/ingles: el modelo alterna entre ambos idiomas y puede gestionar consultas sencillas con contexto medio, siempre que se mantengan los prompts de herramientas por debajo de unos 150-400 tokens para preservar la precision del tool calling.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluacion SBKCB V2.0 (300 tareas no vistas, verificador determinista, sin juez LLM, `bf16`, `temp=0`, `max_new=512`):

| Modelo | Parametros | Total /300 | % | Knowledge /100 | Math & Logic /80 | Coding /70 | Instr/Mem/Safety /50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma 4 E2B (nothink) | ~2,3B eff | 221 | 73,7% | 72 | 62 | 42 | 45 |
| Qwen3-1.7B (no_think) | 1,72B | 180 | 60,0% | 46 | 63 | 40 | 31 |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 150 | 50,0% | 30 | 44 | 40 | 36 |
| Gemma 3 1B IT (sin podar) | 1,00B | 147 | 49,0% | 42 | 38 | 33 | 34 |
| **AgentSalgrAI v1 Tiny (podado)** | **0,77B** | **133** | **44,3%** | **41** | **41** | **20** | **31** |
| SalgrAI v3.3 Ultra (podado) | 0,96B | 132 | 44,0% | 29 | 29 | 40 | 34 |
| SalgrAI v3.5 Pro (podado) | 0,77B | 128 | 42,7% | 38 | 35 | 22 | 33 |
| Qwen3-0.6B (no_think) | 0,60B | 120 | 40,0% | 30 | 50 | 17 | 23 |

Resultados en SBKCB V1.0 (150 tareas, `bf16`, `temp=0`, `max_new=200`):

| Formato | Total /150 | % | Knowledge /90 | Coding /20 | Conv /40 |
|---|---:|---:|---:|---:|---:|
| bf16 (HF) | 103 | 68,7% | 57 (63%) | 10 (50%) | 36 (90%) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en BF16 (pesos de 1,5 GB mas overhead de activaciones y KV cache), unos 0,9 GB en GGUF Q8_0 y unos 0,6 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso integradas con suficientes recursos) y tambien en CPU.
- Opciones de despliegue: `transformers` (safetensors BF16), `llama.cpp` y Ollama mediante los GGUF Q8_0 y Q4_K_M (con plantilla Jinja de tool calling incrustada), `llama-server --jinja` para tool calling, y Text Generation Inference (el modelo declara `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SBKCB V2.0 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| AgentSalgrAI v1 Tiny | 0,77B | 32.768 | 133/300 (44,3%) | Gemma Terms of Use | Hugging Face (safetensors + GGUF) |
| Gemma 3 1B IT | 1,00B | 32.768 | 147/300 (49,0%) | Gemma Terms of Use | Hugging Face |
| Qwen3-0.6B (no_think) | 0,60B | no disponible en la informacion | 120/300 (40,0%) | no disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible en la informacion | 150/300 (50,0%) | no disponible en la informacion | Hugging Face |

Frente a Gemma 3 1B IT sin podar, AgentSalgrAI v1 Tiny pierde 14 puntos totales en SBKCB V2.0 (principalmente en codigo: 20 frente a 33), pero gana en math & logic (41 frente a 38) y reduce el tamano un 22,7%. Frente a Qwen3-0.6B, gana en conocimiento, instrucciones y seguridad, pero pierde en math & logic (41 frente a 50). Frente a Qwen2.5-Coder-1.5B-Instruct, pierde en codigo (20 frente a 40) y conocimiento (41 frente a 30 en la tabla, aunque el total es inferior).

## Limitaciones y advertencias

- Rendimiento en codigo bajo (20/70 en SBKCB V2.0; 10/20 en SBKCB V1.0): no es adecuado para tareas de programacion complejas.
- Conocimiento general limitado por el tamano (41/100 en SBKCB V2.0), con riesgo de alucinacion en preguntas factuales fuera de dominio.
- Idiomas limitados a ruso e ingles; no hay soporte declarado para castellano ni otros idiomas.
- La ventana deslizante local de 512 tokens en 22 de 26 capas implica que los prompts largos de agentes pueden degradar la precision del tool calling; el autor recomienda mantener los esquemas de herramientas en torno a 150-400 tokens.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de Google para la familia Gemma, que deben revisarse antes de desplegar en produccion.
- Modelo muy pequeno (0,77B): no apto para tareas que requieran razonamiento profundo o generacion de codigo de calidad.
- El modelo esta podado respecto a la base; aunque la poda del vocabulario se describe como sin perdida, puede afectar a la cobertura de tokens raros o de otros idiomas.
- Los benchmarks publicados son del propio autor (SBKCB V1.0 y V2.0, verificador determinista), no evaluaciones independientes; conviene validar en el caso de uso concreto.
- El modelo se creo en diciembre de 2026 (segun metadatos del Hub) y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/AgentSalgrAI_v1_Tiny
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Repositorio y ficheros del modelo (safetensors, GGUF, `chat_template.jinja`, `eval/`, `chat_example.py`, `SHA256SUMS.txt`): disponibles en la misma pagina de Hugging Face del modelo.
