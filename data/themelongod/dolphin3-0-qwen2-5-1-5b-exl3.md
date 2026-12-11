# TheMelonGod/Dolphin3.0-Qwen2.5-1.5B-exl3

## Resumen

Dolphin3.0-Qwen2.5-1.5B-exl3 es una cuantizacion en formato ExLlamaV3 del modelo Dolphin3.0-Qwen2.5-1.5B, publicado por el usuario TheMelonGod. El modelo original lo desarrolla dphn (Cognitive Computations) y se construye sobre Qwen2.5-1.5B de Alibaba, afinado para seguir instrucciones y conversar sin las restricciones de alineamiento tipicas de los modelos comerciales. Esta variante no modifica los pesos de forma sustancial: solo los recomprime en bloques de 2,0 a 8,0 bits por peso (bpw) con distintas combinaciones de bits para las cabezas de atencion, de modo que puedan servirse con el motor ExLlamaV3.

El interes de esta ficha es doble. Por un lado, documenta una de las pocas alternativas de cuantizacion ExLlamaV3 disponibles para un modelo de 1.500 millones de parametros, un tamano que cabe holgadamente en GPUs de consumo y que resulta util para prototipado rapido, generacion local y despliegues con requisitos de latencia bajos. Por otro, sirve como ejemplo de la cadena de dependencias que arrastra una cuantizacion: la licencia, los idiomas y las capacidades reales dependen del modelo base, no del repositorio cuantizado, y conviene tenerlo claro antes de integrarlo en produccion.

El repositorio ocupa 16,2 GB porque aloja todas las variantes de bits en ramas separadas; una sola de ellas pesa una fraccion de esa cifra. El modelo esta pensado para texto en ingles y se distribuye bajo licencia Apache 2.0 heredada de Qwen2.5-1.5B. No se han publicado resultados de benchmarks propios de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado con ExLlamaV3 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, dato no confirmado para esta variante) |
| Tipos de cuantizacion | ExLlamaV3 a 2,0 / 2,25 / 2,5 / 3,0 / 4,0 / 5,0 / 6,0 / 7,0 / 8,0 bpw, con variantes de 6 y 8 bits para las cabezas de atencion (6hb, 8hb) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato ExLlamaV3 (exl3) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B, un transformer decoder-only denso con atencion por rotacion (RoPE), normalizacion RMSNorm, activacion SwiGLU y sesgos de atencion en las proyecciones QKV. Sobre esa base, dphn aplico un ajuste fino supervisado y preferencias para producir Dolphin 3.0, orientado a seguir instrucciones con mayor libertad de respuesta. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion del dataset ni los detalles del pipeline de RLHF/DPO empleado por dphn.

La contribucion de este repositorio es exclusivamente de compresion. TheMelonGod ha generado las variantes con ExLlamaV3 version 1.4.6, una herramienta de turboderp que aplica cuantizacion por bloques con escalas compartidas y permite elegir bits por peso y bits para las cabezas de atencion de forma independiente. Esto explica la nomenclatura "6hb" y "8hb": indican cuantos bits se asignan a las cabezas, un parametro que afecta de forma desproporcionada a la calidad porque concentra la informacion de atencion. No hay innovaciones arquitectonicas propias, ni decodificacion especulativa, ni atencion lineal: es una recompresion del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles, con seguimiento de instrucciones multi-turno.
- Razonamiento basico y resolucion de problemas sencillos, limitado por el tamano de 1.500 millones de parametros.
- Generacion de codigo de complejidad baja a media y explicacion de fragmentos existentes.
- Aritmetica y matematicas elementales; no es fiable en problemas de varios pasos.
- Estilo de respuesta menos restrictivo que los modelos alineados comercialmente, por el ajuste de dphn.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidades multilingues limitadas: la model card declara unicamente ingles.

## Casos de uso

- Prototipado local de asistentes conversacionales: con una variante de 4,0 o 5,0 bpw el modelo cabe en GPUs de consumo y permite iterar sobre prompts y flujos de dialogo sin coste de API.
- Generacion de texto en lote sobre corpus en ingles: tareas de resumen, reescritura o clasificacion de documentos donde el throughput importa mas que la precision fina.
- Educacion y demostraciones: explicar conceptos basicos de programacion o matematicas en un entorno controlado y sin dependencia de servicios externos.
- Evaluacion de infraestructura de inferencia: al ofrecer nueve niveles de cuantizacion, sirve para medir el compromiso entre calidad, VRAM y velocidad antes de escalar a modelos mayores.
- Generacion de codigo asistida en editores locales: autocompletado y explicacion de funciones en proyectos pequenos, con la salvedad de que no hay soporte documentado de tool calling.
- Investigacion sobre alineamiento y seguridad: el ajuste de dphn produce respuestas menos filtradas, lo que lo hace util para estudiar comportamiento de modelos sin RLHF agresivo, siempre con supervision humana.
- Chat de bajo consumo en hardware modesto: las variantes de 2,0 a 3,0 bpw permiten ejecutar el modelo en GPUs con 4-6 GB de VRAM para tareas de baja exigencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye mediciones de MMLU, HumanEval, GSM8K ni de perplejidad comparativa entre variantes de bits.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB a 2,0 bpw; 5-6 GB a 3,0 bpw; 6,5-8 GB a 4,0-5,0 bpw; 10-12 GB a 6,0-8,0 bpw. Son estimaciones a partir del tamano de pesos mas el coste de cache KV; no se han verificado experimentalmente en la informacion disponible.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070 para las variantes de 2,0 a 5,0 bpw; RTX 4080, RTX 4090 y A100/H100 para las variantes de 6,0 a 8,0 bpw con contextos largos.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando variantes de 4,0 bpw o inferiores.
- Opciones de despliegue: ExLlamaV3 es el motor nativo para este formato. No es compatible directamente con llama.cpp, Ollama ni vLLM; para esos motores habria que recurrir al modelo base en safetensors o a una cuantizacion GGUF independiente.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia por token muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dolphin3.0-Qwen2.5-1.5B-exl3 (este) | 1,5 B | no disponible | exl3 (safetensors) | Apache 2.0 | Hugging Face, 2 descargas |
| dphn/Dolphin3.0-Qwen2.5-1.5B | 1,5 B | no disponible | safetensors | Apache 2.0 | Hugging Face (modelo original) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente desplegado |
| Llama-3.2-1B-Instruct | 1,2 B | 131.072 tokens | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, requiere aceptar licencia |

La comparativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada. La diferencia practica de este repositorio frente al modelo original es el formato exl3 y la eleccion de bpw; frente a Qwen2.5-1.5B-Instruct, el ajuste de dphn cambia el estilo de respuesta, no la arquitectura.

## Limitaciones y advertencias

- Modelo de 1.500 millones de parametros: propenso a errores en razonamiento complejo, matematicas de varios pasos y codigo de cierta extension. No debe usarse como sustituto de modelos mayores en tareas criticas.
- Riesgo de alucinacion elevado en preguntas factuales, especialmente con cuantizaciones agresivas de 2,0 a 3,0 bpw, donde la perdida de calidad es mayor.
- Idioma: solo se declara ingles. El rendimiento en castellano no esta garantizado ni documentado.
- El ajuste de dphn reduce los filtros de seguridad; es necesario aplicar moderacion externa si se despliega de cara al publico.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- El formato exl3 limita las opciones de despliegue a ExLlamaV3; no hay compatibilidad con llama.cpp, Ollama o vLLM sin reconvertir.
- El repositorio ocupa 16,2 GB por acumular nueve variantes; conviene descargar solo la rama necesaria para no consumir disco innecesariamente.
- Repositorio con muy poca traccion (2 descargas, 0 likes): no hay validacion comunitaria de la calidad de las cuantizaciones.
- No hay informacion sobre la longitud de contexto efectiva de esta variante; conviene verificar el limite del modelo base antes de disenar flujos con contextos largos.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/TheMelonGod/Dolphin3.0-Qwen2.5-1.5B-exl3
- Modelo base original: https://huggingface.co/dphn/Dolphin3.0-Qwen2.5-1.5B
- Modelo Qwen2.5-1.5B (arquitectura de partida): https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Herramienta ExLlamaV3 (turboderp): https://huggingface.co/turboderp
- Perfil del autor de la cuantizacion: https://huggingface.co/TheMelonGod
