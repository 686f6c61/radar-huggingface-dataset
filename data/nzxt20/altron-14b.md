# nzxt20/altron-14b

## Resumen

Altron 14B es un ajuste fino (LoRA) de Qwen3-14B, desarrollado por el equipo del proyecto Altron (usuario de Hugging Face `nzxt20`), pensado para actuar como el "cerebro" local de un asistente de voz personal para macOS. El modelo responde principalmente en ruso (en uzbeko si la pregunta esta en uzbeko y en ingles si se pregunta en ingles), con un estilo breve y directo propio de un asistente de voz. Cuenta con 14.768.307.200 parametros (14,77 B), una ventana de contexto heredada de Qwen3-14B (no detallada de forma explicita en la model card) y se distribuye en versiones cuantizadas en GGUF (Ollama) y MLX de 4 bits, orientadas a equipos Mac de 16 GB o mas de RAM unificada.

El modelo se entrena unicamente con datos abiertos (BIG-bench, TruthfulQA, Wikipedia en ruso, Tatoeba, datasets de codigo abierto y salidas de modelos docentes abiertos), y excluye explicitamente datos personales o salidas de modelos propietarios. Su relevancia actual radica en que demuestra un flujo de trabajo de ajuste fino completamente local en Apple Silicon (con `mlx_lm lora`), distribuyendo pesos bajo licencia Apache-2.0 en formatos consumibles por Ollama y MLX. El repositorio ocupa 60,4 GB e incluye varias cuantizaciones y artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-14B, ajustado con LoRA) |
| Parametros totales | 14.768.307.200 (14,77 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B; no se especifica en la model card) |
| Tipos de cuantizacion | GGUF (Q6_K en capas de atencion, Q4_K en `ffn_down` en el fichero de 9,2 GB; Q4_K_M en el fichero anterior de 11,6 GB), MLX 4 bits, y version Q8 en repositorio separado |
| Idiomas soportados | Ruso, uzbeko, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B y aplica un ajuste fino LoRA de rango 32 y escala 2,0, aplicado a las proyecciones q/k/v/o y a `mlp.down_proj` en las 40 capas. El entrenamiento se realizo con `mlx_lm lora` sobre Qwen3-14B en cuantizacion Q8, con tasa de aprendizaje 1e-4, programacion coseno, tamano de lote 2 y longitud maxima de 768 tokens. El punto de control seleccionado por menor perdida de validacion se fusiono a la mitad de fuerza (escala 1,0). El script de entrenamiento (`tools/own_brain_public.py`) esta disponible en el repositorio del proyecto Altron.

Los datos de entrenamiento son exclusivamente abiertos y rondan las 4500 filas: tareas de razonamiento derivadas de BIG-bench (~700 filas, resueltas y verificadas con Qwen3-14B local), TruthfulQA (~260), pares de preguntas y respuestas de Wikipedia en ruso (~1800, CC BY-SA 4.0), pares de frases uzbeko-ruso de Tatoeba (~370), instrucciones de codigo de `self-oss-instruct-sc2-exec-filter-50k` y `OpenCodeInstruct` (~370), respuestas de modelos docentes abiertos (~300), preguntas y respuestas generales generadas por Qwen3-8B (~100) y datos de identidad, comandos de voz y plantillas aritmeticas escritas por el proyecto (~550). No se emplearon datos personales ni salidas de Claude, GPT/ChatGPT/Codex, Gemini o Grok.

## Capacidades

- Generacion de texto conversacional con estilo de asistente de voz: respuestas breves y directas.
- Razonamiento logico, aritmetica y critica, evaluados mediante un banco de tareas propio.
- Traduccion y conversacion uzbeko-ruso, con deteccion del idioma de la pregunta.
- Conocimiento enciclopedico en ruso derivado de articulos de Wikipedia.
- Capacidades basicas de codigo por instruccion.
- Soporte de identidad propia del asistente Altron y comandos de voz (datos propios del proyecto).
- Consumo en local mediante Ollama y MLX en macOS.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Asistente de voz personal en macOS: el modelo actua como cerebro local de Altron, gestionando conversaciones breves de comandos y preguntas en ruso, uzbeko o ingles con baja latencia en Apple Silicon (primer token en ~0,3 s en un Mac mini M4).
- Traduccion uzbeko-ruso en tiempo real: los pares de frases de Tatoeba y los datos rusos permiten consultas de traduccion sencillas en contextos de asistencia verbal.
- Consultas enciclopedicas en ruso: el conocimiento derivado de Wikipedia en ruso lo hace util para responder preguntas generales de cultura, geografia o historia en modo conversacional.
- Operacion completamente offline en Mac de 16 GB: las cuantizaciones GGUF de 9,2 GB y MLX-4bit de 8,3 GB caben en la memoria unificada sin uso de swap, lo que permite privacidad total en entornos sin red.
- Evaluacion de ajuste fino local con `mlx_lm lora`: el repositorio sirve como referencia reproducible para investigadores que quieran replicar ajustes finos con datos abiertos en Apple Silicon.
- Respuestas en idioma del usuario en aplicaciones de escritorio: el modelo conmuta entre ruso, uzbeko e ingles segun el idioma de la pregunta, util para interfaces multilingues de escritorio.
- Generacion de respuestas breves para sistemas de voz a texto y texto a voz: el estilo conciso reduce el tiempo de sintesis posterior.

## Benchmarks y rendimiento

Los resultados publicados provienen de evaluaciones propias del autor con un juez local `qwen3:14b` (puntuacion de 0 a 10 por respuesta), sin incluir preguntas del conjunto de entrenamiento.

| Modelo | Banco general (232 preguntas, /2320) | Banco de logica (114 tareas, /1140) |
|---|---|---|
| Qwen3-14B base (Ollama `qwen3:14b`) | — | 968 (85 %) |
| altron-14b (compilacion privada del autor, r2h) | 1742 | 969 (85 %) |
| altron-14b Q8 | — | 982 (86 %), 94/114 resueltas |
| altron-14b Q4_K_M (fichero anterior de 11,6 GB) | 1754 | 997 (87 %) — aritmetica 34/35, logica 26/28, critica 23/26, creatividad 11/25 |
| altron-14b-16gb.gguf (9,2 GB, Q6_K/Q4_K) | — | 1006/1140 en primera ejecucion; ~999 de media en repeticiones (contra ~978 del Q4_K_M en el mismo banco) |

En un Mac mini M4 de 16 GB con Ollama (GPU): 9,05 GB en memoria GPU, sin crecimiento de swap, 0,3 s hasta el primer token y ~11,7 tokens/s.

## Requisitos de hardware

- VRAM/RAM unificada: ~9,2 GB para `altron-14b-16gb.gguf`, ~8,3 GB para MLX-4bit y ~11,6 GB para el antiguo `altron-14b-Q4_K_M.gguf`.
- Mac recomendados: equipos Apple Silicon con 16 GB o mas de RAM unificada (version Q4); 32 GB o mas para la version Q8 (repositorio separado).
- Referencia medida: Mac mini M4 (16 GB) con Ollama consumiendo 9,05 GB de memoria GPU, 0,3 s de latencia hasta el primer token y ~11,7 tokens/s.
- Referencia medida: Mac M2 Max ejecutando el banco de logica en CPU.
- GPU NVIDIA: no hay requisitos documentados en la model card; el formato GGUF permite su uso con llama.cpp u Ollama en GPU compatibles, pero no se aportan cifras.
- Opciones de despliegue: Ollama (via `Modelfile-16gb`), MLX (`mlx_lm`), y presumiblemente llama.cpp para GGUF; no se documenta vLLM ni TGI.
- El autor indica que la version MLX-4bit tambien sirve para aprendizaje nocturno local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| altron-14b | 14,77 B | no disponible | Apache-2.0 | GGUF, MLX safetensors | Ajuste LoRA de Qwen3-14B orientado a asistente de voz ruso/uzbeko/ingles |
| Qwen3-14B (base) | 14 B aprox. | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base; en banco de logica propio obtiene 968/1140 (85 %) frente a los 997/1140 del altron Q4_K_M (87 %) |
| Qwen3-8B | 8 B aprox. | no disponible | Apache-2.0 | safetensors, GGUF | Usado como generador de datos de entrenamiento; menor numero de parametros |
| altron-14b Q8 | 14,77 B | no disponible | Apache-2.0 | GGUF | Misma familia, version de mayor precision en repositorio separado; 982/1140 (86 %) en banco de logica |

## Limitaciones y advertencias

- Modelo de 14 B con riesgo claro de alucinacion: puede inventar detalles personales (ciudad, telefono) si se le pregunta sobre el usuario, ya que no tiene acceso a datos externos salvo que Altron aporte memoria.
- Puede equivocarse especialmente en eventos recientes y cifras exactas.
- El estilo de respuesta es breve por diseno (asistente de voz), lo que limita la profundidad en tareas que requieren explicaciones largas.
- Cobertura idiomatica limitada a ruso, uzbeko e ingles; no hay garantia de rendimiento en otros idiomas.
- Los datos de conocimiento derivados de Wikipedia estan bajo CC BY-SA 4.0: si se redistribuye el conjunto de datos, hay que mantener atribucion y la misma licencia; los pesos del modelo son Apache-2.0.
- Las cifras de rendimiento provienen de evaluaciones propias con un juez local (`qwen3:14b`) y no de benchmarks estandar publicos (MMLU, HumanEval, GSM8K no aparecen en la model card).
- Las cuantizaciones GGUF de 9,2 GB requieren al menos 16 GB de RAM unificada en Mac; para 32 GB se recomienda la version Q8.
- No se documenta soporte de tool calling, function calling, agentes ni vision.
- El repositorio ocupa 60,4 GB en total, incluyendo versiones antiguas y artefactos; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nzxt20/altron-14b
- Version Q8: https://huggingface.co/nzxt20/altron-14b-q8
- Repositorio del proyecto Altron: https://github.com/Nzxt20/altron
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- google/BIG-bench: https://github.com/google/BIG-bench
- sylinrl/TruthfulQA: https://github.com/sylinrl/TruthfulQA
- Tatoeba: https://tatoeba.org
- bigcode/self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- nvidia/OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Wikipedia en ruso: https://ru.wikipedia.org
