# shebxyd/kofu-gemma-2b-edge

## Resumen
Kofu 2B Edge (`shebxyd/kofu-gemma-2b-edge`) es un ajuste fino instruccional del modelo `google/gemma-2b-it`, desarrollado por alex minerva (usuario de Hugging Face `shebxyd`) y orientado a inferencia 100 % on-device en dispositivos ARM64, principalmente telefonos Android. Forma parte del ecosistema Kofu Mobile Assistant, una aplicacion que integra un motor nativo en C++20 con mapeo de memoria zero-copy (`mmap`) para cargar los pesos sin copias intermedias.

El modelo resuelve el problema de disponer de un asistente conversacional privado y sin conexion en hardware con menos de 2,5 GB de RAM disponible. Para ello se distribuye en dos formatos: pesos completos en bfloat16 (unos 5 GB) y una cuantizacion GGUF Q4_K_M de aproximadamente 1,4 GB, que es la variante recomendada para movil.

La arquitectura es la de Gemma 2B original: un transformer causal decoder-only con 2.506.172.416 parametros totales (2,5 mil millones). El ajuste se realizo con LoRA (r=16, alpha=32) sobre las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y posterior fusion de pesos. La licencia es Gemma Terms of Use, con las obligaciones de atribucion y uso prohibido que impone Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Gemma) |
| Parametros totales | 2.506.172.416 (2,5 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (valor usado en los ejemplos de la model card; no se especifica contexto nativo ampliado) |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF Q4_K_M |
| Idiomas soportados | Espanol (`es`) e ingles (`en`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo parte de `google/gemma-2b-it`, un transformer decoder-only denso de 2,5 mil millones de parametros con tokenizer de vocabulario de 256k tokens y formato de chat basado en turnos (`<start_of_turn>user ... <end_of_turn>`, `<start_of_turn>model ... <end_of_turn>`). Sobre esa base se aplico un ajuste supervisado con LoRA de rango 16 y alpha 32 en las cuatro proyecciones de atencion, seguido de la fusion completa de los adaptadores en pesos bfloat16. No se documenta el uso de RLHF ni DPO adicionales.

El conjunto de datos de ajuste consta de mas de 5.000 ejemplos de alta calidad centrados en cuatro areas: logica de programacion y algoritmos (C++, Java, Python, web), ciberseguridad defensiva y principios eticos, razonamiento multidisciplinario en espanol (matematicas, ciencias, historia, etica) y respuestas concisas orientadas a interfaces conversacionales moviles. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion principal no esta en la arquitectura sino en el empaquetado: cuantizacion Q4_K_M para caber en menos de 2,5 GB de RAM y compatibilidad con el motor C++ nativo de Kofu Mobile y con `llama.cpp`.

## Capacidades
- Generacion de texto conversacional multi-turno en espanol e ingles.
- Razonamiento paso a paso en matematicas, ciencias, historia y etica.
- Programacion en C++, Java, Python y desarrollo web, con explicaciones didacticas.
- Explicacion conceptual de ciberseguridad defensiva: vulnerabilidades, mitigaciones y buenas practicas de red.
- Respuestas concisas optimizadas para baja latencia y bajo consumo de bateria en movil.
- Inferencia offline completa, sin llamadas a red ni telemetria.
- Compatibilidad con el formato de chat oficial de Gemma y con `llama.cpp`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Asistente de programacion offline en Android: el usuario consulta dudas de C++ o Python y el modelo responde con explicaciones paso a paso desde el propio telefono, sin enviar codigo a servidores externos.
- Tutor de matematicas y ciencias en entornos sin conectividad: aulas rurales, transporte publico o zonas con cobertura intermitente, usando la variante Q4_K_M de 1,4 GB.
- Formacion en ciberseguridad defensiva: explicacion de conceptos como inyeccion SQL, desbordamiento de buffer o segmentacion de red, con enfasis en mitigacion y etica.
- Atencion al cliente de proximidad en kioscos o terminales embebidos ARM64: conversaciones cortas multi-turno con contexto de 2048 tokens y latencia local.
- Prototipado rapido de asistentes de voz o texto en dispositivos IoT con ARM64 y menos de 2,5 GB de RAM, integrando el GGUF en un motor C++ propio.
- Evaluacion de tecnicas de cuantizacion y despliegue movil: el par safetensors BF16 / GGUF Q4_K_M permite comparar calidad y consumo en el mismo modelo.
- Base para fine-tuning adicional en espanol: los pesos fusionados en safetensors sirven como punto de partida para nuevos adaptadores LoRA sobre dominios especificos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 1,4 GB para el GGUF Q4_K_M y unos 5 GB para los pesos safetensors en BF16; la model card indica que la variante cuantizada funciona con menos de 2,5 GB de RAM disponible.
- GPU recomendadas: no se especifican; el objetivo principal es CPU ARM64 en moviles Android. En escritorio puede ejecutarse en CPU con `llama.cpp` o en GPU consumer con suficiente memoria para el formato BF16.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM para BF16; la variante Q4_K_M cabe en practicamente cualquier GPU consumer moderna y en la mayoria de telefonos de gama media-alta.
- Opciones de despliegue: `llama.cpp` (documentado en la model card), motor nativo C++20 de Kofu Mobile con `mmap`, y `transformers` para los pesos safetensors. No se documenta soporte explicito de vLLM, TGI u Ollama, aunque el formato GGUF es compatible con el ecosistema de `llama.cpp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Kofu 2B Edge | 2,5 mil millones | 2048 tokens (segun ejemplos) | es, en | Gemma Terms | safetensors, GGUF | On-device Android ARM64 |
| google/gemma-2b-it | 2,5 mil millones | No disponible en esta ficha | Multilingue | Gemma Terms | safetensors | Base generalista instruccional |
| Qwen2.5-1.5B-Instruct | 1,5 mil millones | 32k tokens (segun documentacion publica) | Multilingue | Apache 2.0 | safetensors, GGUF | Edge y movil con licencia permisiva |
| Phi-3-mini (3,8B) | 3,8 mil millones | 4k tokens (segun documentacion publica) | Multilingue | MIT | safetensors, GGUF | Razonamiento en dispositivos con mas memoria |

La ventaja diferencial de Kofu 2B Edge frente a la base Gemma 2B es el ajuste en espanol y el empaquetado Q4_K_M listo para movil; frente a Qwen2.5-1.5B-Instruct pierde la licencia permisiva y algo de contexto, pero gana especializacion en programacion y ciberseguridad en castellano.

## Limitaciones y advertencias
- Alucinacion: como todo modelo de 2,5 mil millones de parametros, puede inventar APIs, funciones o hechos, especialmente en codigo y matematicas.
- Sesgos: no se documenta ninguna evaluacion de sesgos; el ajuste con 5.000 ejemplos puede sobrerrepresentar los estilos y temas de ese corpus.
- Contexto limitado: 2048 tokens restringen conversaciones largas y el analisis de documentos extensos.
- Idiomas: solo espanol e ingles declarados; el rendimiento en otros idiomas no esta garantizado.
- Licencia: Gemma Terms of Use impone obligaciones de atribucion, aviso de modificaciones y cumplimiento de la Politica de Uso Prohibido de IA Generativa de Google; revisar antes de uso comercial.
- Atribucion de marcas: el modelo no esta afiliado ni respaldado por Google LLC; Gemma es marca de Google LLC.
- Produccion: no hay benchmarks publicados ni evaluacion independiente de calidad; validar en el dominio concreto antes de desplegar.
- Capacidades ausentes: sin tool calling, sin agentes, sin vision ni audio documentados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shebxyd/kofu-gemma-2b-edge
- Modelo base: https://huggingface.co/google/gemma-2b-it
- Repositorio Kofu Mobile: https://github.com/Kineyo/Kofu_Mobile
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de IA generativa de Google: https://policies.google.com/terms/generative-ai/use-policy
- Perfil del autor: https://huggingface.co/shebxyd
