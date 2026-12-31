# netprojects/Qwen3.8-27B-super-adapter-MLX-6bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo Qwen3.8-27B de Qwen con el super-adaptador LoRA de harness-hub fusionado en los pesos. Lo publica el usuario netprojects en Hugging Face y está orientado exclusivamente a ejecución local en Apple Silicon (Macs con chip M). El modelo resuelve el problema de desplegar un modelo multimodal de 27B con capacidades de agente de programación en memoria unificada de Mac, sin depender de GPUs dedicadas ni de servicios en la nube.

El valor diferencial del adaptador es que integra en un único LoRA tres especialistas de refuerzo entrenados para tres arneses de agentes de código (pi, Hermes Agent y OpenCode), fusionados a peso ½ cada uno sin entrenamiento adicional. Según los resultados publicados por harness-hub, con el modo de razonamiento activado la tasa media pass@1 pasa del 55,5% al 63,5% en SWE-bench Pro (hard 51) y Terminal-Bench 2.1, con entre un 19% y un 48% menos de llamadas a herramientas por tarea. La cuantización a 6 bits (afín, grupo 64) reduce el peso a 23,1 GB manteniendo un 99,5% de coincidencia en el siguiente token respecto a bf16 y una KL de 0,0014.

Es relevante ahora porque permite ejecutar un agente de programación multimodal de 27B en un Mac de 48 GB o más con memoria de pico de 23,4 GB para un prompt de 8K tokens, y porque el ecosistema MLX (mlx-lm, mlx-vlm, LM Studio) ya ofrece servidores compatibles con la API de OpenAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con capa MTP; conversión MLX con codificador de visión incluido |
| Parámetros totales | 27B (según nombre del modelo base; recuento sin verificar) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor menciona prompts de 8K tokens en sus mediciones y hasta 32.768 tokens de salida por llamada en la evaluación de harness-hub) |
| Tipos de cuantización | 6 bits afín con grupo 64; existen builds MLX de 8, 4, 3 y 2,5 bits y GGUF (IQ2_M, Q3_K_M, Q4_K_M, Q6_K, Q8_0) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); también GGUF en otros repos del mismo autor |
| Modelo base | harness-hub/Qwen3.8-27B-super-adapter (revisión adb00e9) sobre Qwen/Qwen3.8-27B (revisión 3756181) |
| Tipo de pipeline | image-text-to-text |
| Librería | mlx |
| Tamaño del repositorio | 23,1 GB |
| Fecha de creación / actualización | 2026-11-21 / 2026-12-30 |
| Descargas / likes | 153 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal de 27B parámetros con codificador de visión y una capa MTP (multi-token prediction) que se conserva en la conversión. Sobre ese modelo base, harness-hub entrenó tres especialistas de refuerzo, uno por arnés de agente (pi, Hermes Agent y OpenCode), y los fusionó en un único LoRA sumando cada especialista con peso ½, sin entrenamiento posterior. Posteriormente netprojects fusionó ese super-adaptador en los pesos del modelo base y realizó la conversión a MLX con mlx-vlm, cuantizando las capas lineales a 6 bits en formato afín con grupo 64.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el modelo base. La innovación técnica destacable es la fusión de tres políticas de agente en un solo adaptador, que según el autor mantiene ventajas simultáneas sobre el modelo base en los seis pares arnés-banco de prueba con el razonamiento activado, además de reducir las llamadas a herramientas. El autor recomienda usar el arnés especialista correspondiente si se va a operar con un único arnés y con el razonamiento desactivado.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat que admite modo de razonamiento (etiquetas think), activado por defecto.
- Comprensión de imágenes y texto (pipeline image-text-to-text, con codificador de visión incluido en la conversión MLX).
- Agente de programación: resolución de tareas de ingeniería de software y terminal mediante uso de herramientas.
- Soporte de tool calling / function calling a través de la API compatible con OpenAI que sirve mlx-lm.
- Capacidades de agente multi-paso, con reducción de llamadas a herramientas por tarea frente al modelo base.
- Compatible con tres arneses concretos de agentes de código: pi, Hermes Agent y OpenCode.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación locales: servir el modelo con `mlx_lm.server` en el puerto 8000 y conectarlo a pi, Hermes Agent u OpenCode mediante la API de OpenAI. El adaptador está entrenado específicamente para estos arneses y obtiene 66,7% en SWE-bench Pro bajo OpenCode frente al 47,1% del modelo base.
- Resolución de tareas en terminal: el adaptador mejora los resultados en Terminal-Bench 2.1 con un 19% a 48% menos de llamadas a herramientas, lo que reduce el coste de contexto y la latencia en tareas de shell.
- Automatización de flujos de trabajo en Mac: un equipo con 48 GB de memoria unificada puede mantener el modelo cargado (23,4 GB de pico con prompt de 8K) y usarlo como backend local para tareas de desarrollo sin depender de la nube.
- Análisis de capturas de pantalla y documentación técnica: al conservar el codificador de visión, el modelo puede recibir imágenes junto a texto, por ejemplo capturas de errores, diagramas o interfaces.
- Revisión de código en pipelines internos: con tool calling y razonamiento activado, puede encadenar lectura de ficheros, ejecución de comandos y edición para propuestas de parche.
- Desarrollo en entornos aislados o con requisitos de privacidad: al ejecutarse localmente en Apple Silicon no se envía código a servicios externos, lo que resulta adecuado para repositorios confidenciales.
- Experimentación con cuantización: el autor publica builds comparables de 2,5 a 8 bits y GGUF, lo que permite medir el compromiso entre fidelidad y memoria en un mismo flujo de trabajo.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador (los mismos aplicables a esta conversión, según el autor):

| Escenario | Modelo base | Super-adaptador | Mejora |
|---|---|---|---|
| Media pass@1, razonamiento activado (SWE-bench Pro hard 51 y Terminal-Bench 2.1) | 55,5% | 63,5% | +8,0 puntos |
| Media pass@1, razonamiento desactivado | 39,5% | 49,0% | +9,5 puntos |
| SWE-bench Pro bajo OpenCode (razonamiento activado) | 47,1% | 66,7% | +19,6 puntos |
| SWE-bench Pro bajo Hermes Agent (razonamiento activado) | 45,1% | 60,8% | +15,7 puntos |
| Llamadas a herramientas por tarea | referencia | 19–48% menos (thinking on), 53–73% menos (thinking off) | — |

Fidelidad de la cuantización y memoria, según la tabla del autor:

| Build | Tamaño | Mismo siguiente token que bf16 | KL frente a bf16 | GSM8K (50 preguntas) | Memoria de pico con prompt de 8K | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| MLX 6bit (este build) | 23,1 GB | 99,5% | 0,0014 | 45/50 | 23,4 GB | 36 GB o más |
| MLX 8bit | 30,0 GB | 99,6% | 0,0005 | 45/50 | 29,7 GB | 48 GB o más |
| MLX 4bit | 16,3 GB | 96,2% | 0,0194 | 45/50 | 17,1 GB | 32 GB o más |
| MLX 3bit | 13,8 GB | 92,2% | 0,0885 | 46/50 | 14,6 GB | 24 GB o más |
| MLX 2.5bit | 11,8 GB | 85,2% | 0,2433 | 41/50 | 13,8 GB | 24 GB o más |
| bf16 de referencia | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB o más |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon exclusivamente; el formato MLX no se ejecuta en GPU NVIDIA ni AMD.
- Memoria de pico de inferencia: 23,4 GB con un prompt de 8K tokens; el tamaño de los pesos es de 23,1 GB.
- Memoria de Mac recomendada: 36 GB o más según el autor; la tabla de selección indica 48 GB para el build de 6 bits recomendado.
- Alternativas para menos memoria: 4 bits (16,3 GB, Mac de 32 GB), 3 bits (13,8 GB, Mac de 24 GB), 2,5 bits solo texto (11,8 GB, Mac de 24 GB) y GGUF IQ2_M (10,2 GB) para 16 GB en modo ajustado.
- Despliegue: mlx-lm (versión 0.32.2 o superior) con `mlx_lm.server` en modo compatible con OpenAI; mlx-vlm para la parte de visión; LM Studio con backend MLX; llama.cpp/Ollama/LM Studio con los builds GGUF del mismo autor.
- Salida larga: harness-hub evaluó con hasta 32.768 tokens de salida por llamada, por lo que hay que permitir respuestas extensas cuando el razonamiento está activado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Build | Tamaño | Contexto | Licencia | Plataforma | Comentario |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-super-adapter-MLX-6bit | 23,1 GB | no disponible | Apache 2.0 | Apple Silicon MLX | Recomendado por el autor por equilibrio tamaño/fidelidad |
| netprojects/Qwen3.8-27B-super-adapter-MLX-8bit | 30,0 GB | no disponible | Apache 2.0 | Apple Silicon MLX | Más cercano a bf16 (KL 0,0005), requiere 48 GB o más |
| netprojects/Qwen3.8-27B-super-adapter-MLX-4bit | 16,3 GB | no disponible | Apache 2.0 | Apple Silicon MLX | Cabe en 32 GB; 96,2% de coincidencia de token |
| harness-hub/Qwen3.8-27B-super-adapter | no disponible | no disponible | Apache 2.0 | no especificada | Adaptador original sin cuantizar; sin resultados de cuantización publicados |
| Qwen/Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Modelo base sin adaptador; media pass@1 de 55,5% con razonamiento activado según harness-hub |

## Limitaciones y advertencias

- Exclusividad de plataforma: los pesos MLX solo funcionan en Apple Silicon; para otras plataformas hay que usar el adaptador original o los builds GGUF.
- Recuento de parámetros sin verificar: la ficha de Hugging Face advierte explícitamente de que no se debe inferir el tamaño de los pesos ni la VRAM a partir del recuento; los datos de memoria proceden de las mediciones del autor.
- Ausencia de datos: no hay información sobre idiomas soportados, longitud de contexto máxima, latencia, throughput, sesgos conocidos ni riesgo de alucinación.
- Cuantización: la 6 bits pierde un 0,5% de coincidencia en el siguiente token respecto a bf16 (KL 0,0014); en 4 bits y menos el degradado crece de forma apreciable (KL 0,0194 y 0,0885).
- Razonamiento activado por defecto: puede generar respuestas muy largas; harness-hub permitió hasta 32.768 tokens de salida por llamada. Desactivarlo cambia el comportamiento y el autor recomienda entonces usar el especialista de un solo arnés.
- Recomendación condicionada: si se opera con un único arnés y con el razonamiento desactivado, harness-hub aconseja usar el especialista correspondiente en lugar de este super-adaptador.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, cuya licencia no figura en la información disponible.
- Uso en producción: los resultados publicados provienen de dos bancos de prueba concretos (SWE-bench Pro hard 51 y Terminal-Bench 2.1) con hasta 32.768 tokens de salida; no hay datos sobre estabilidad en otras tareas ni sobre costes de memoria con contextos mayores de 8K.
- El repositorio tiene 153 descargas y 0 likes, lo que refleja una adopción muy limitada y pocas validaciones independientes de la conversión.

## Enlaces

- Página de Hugging Face de este build: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Builds alternativos del mismo autor:
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-2.5bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-3bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
  - https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
  - https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Perfil del autor: https://huggingface.co/netprojects
- Arneses compatibles:
  - https://github.com/earendil-works/pi
  - https://github.com/NousResearch/hermes-agent
  - https://opencode.ai
- Otros enlaces no disponibles (no se encontraron papers, blogs ni demos específicos del modelo en la búsqueda web; los resultados devueltos correspondían a un supermercado Sherpa en Méribel y no guardan relación).
