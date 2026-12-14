# SkyWorldAI/Sky-Mini-GGUF

## Resumen

Sky Mini es un modelo de lenguaje de 3.000 millones de parámetros publicado por SkyWorldAI como un *merge* de pesos iguales (0,5 / 0,5) entre Qwen2.5-3B-Instruct y Qwen2.5-Coder-3B-Instruct. El objetivo declarado por el autor es ofrecer una alternativa más ligera que su modelo Sky v1.2 (7B), manteniendo en un único modelo capacidades de conversación y de generación de código para ejecutarse en un PC convencional. Se distribuye exclusivamente en formato GGUF con cuantización Q8_0 (3.285.475.968 bytes), pensado para su uso con Ollama, llama.cpp, LM Studio, Jan y GPT4All.

El modelo hereda la arquitectura y el contexto nativo de 128K tokens de la familia Qwen2.5, aunque el autor recomienda un ajuste práctico de 8192 tokens en el Modelfile para PC. La licencia es Apache 2.0, y los idiomas declarados son inglés y urdu (en, ur). El propio autor advierte de que Sky Mini es más débil que Sky v1.2, especialmente en matemáticas y programación compleja, y que su principal ventaja es el tamaño reducido y la velocidad en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-3B-Instruct y Qwen2.5-Coder-3B-Instruct, fusionados mediante *merge* de pesos 0,5/0,5) |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K nativo; 8192 recomendado en el Modelfile-PC |
| Tipos de cuantizacion | GGUF Q8_0 (única versión publicada) |
| Idiomas soportados | en, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Sky Mini no es un modelo entrenado desde cero, sino un *model merge* por media aritmética de pesos (0,5 / 0,5) entre Qwen2.5-3B-Instruct y Qwen2.5-Coder-3B-Instruct. Al compartir ambos modelos base la misma arquitectura y tamaño (3B), la fusión de pesos es directa: se combinan los tensores de ambos checkpoints, heredando de uno las capacidades de instrucción y conversación, y del otro las de generación de código. El autor no documenta datos de entrenamiento propios, número de tokens, ni fases de RLHF o DPO adicionales; todo el conocimiento proviene de los modelos Qwen2.5 originales.

El resultado se exporta a GGUF con cuantización Q8_0, descrita por el autor como de calidad casi sin pérdida, con un tamaño de fichero de 3.285.475.968 bytes y hash SHA256 `f1aa943a044de47bbf184eddb5dd9db90e40c9a11cca856b073473cf869600d1`. Los Modelfiles incluyen un *system prompt* de seguridad. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y urdu.
- Generación de código, heredada del componente Qwen2.5-Coder-3B-Instruct, aunque el autor advierte de que es más débil que Sky v1.2 en programación compleja.
- Razonamiento general y matemáticas básicas, con rendimiento limitado según el propio autor.
- Soporte de *chat* con plantilla conversacional (pipeline text-generation, tag conversational).
- Ejecución local mediante Ollama, llama.cpp, LM Studio, Jan y GPT4All.
- No se documenta soporte de *tool calling*, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional local en PC: con 3B parámetros y cuantización Q8_0 necesita unos 4 GB de RAM libre, por lo que puede ejecutarse en equipos sin GPU dedicada para chat general en inglés.
- Autocompletado y generación de código en el editor: al incorporar Qwen2.5-Coder en el *merge*, puede usarse para sugerencias de código y explicaciones de fragmentos en flujos de desarrollo locales con llama.cpp o LM Studio.
- Prototipado rápido de aplicaciones de IA: su formato GGUF y su integración directa con Ollama permiten levantar un endpoint de chat en minutos sin infraestructura de GPU.
- Educación y pruebas de concepto: útil para experimentar con *model merging* y comparar el comportamiento de un modelo fusionado frente a sus bases Qwen2.5-3B.
- Atención al cliente en inglés con contexto moderado: el contexto práctico de 8192 tokens permite gestionar conversaciones multi-turno de longitud media en entornos de bajo coste.
- Despliegue en entornos con recursos limitados (edge, portátiles, Raspberry Pi con RAM suficiente): al requerir solo ~4 GB de RAM, es viable en dispositivos donde un modelo de 7B no cabe.
- Traducción y asistencia básica inglés-urdu: es uno de los pocos modelos pequeños que declara soporte de urdu junto con inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 4 GB o más de RAM libre para la cuantización Q8_0 (fichero de ~3,29 GB).
- GPU recomendadas: no se especifican; el autor indica que funciona mejor en PC y no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060), aunque no se dan cifras oficiales.
- Opciones de despliegue: Ollama (con `Modelfile-PC`), llama.cpp, LM Studio, Jan, GPT4All.
- Latencia y throughput: no disponibles; el autor solo afirma que es más rápido que Sky v1.2 (7B) en un PC normal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Sky Mini (este modelo) | 3B | 128K nativo / 8192 práctico | Apache 2.0 | GGUF Q8_0 | Merge de Qwen2.5-3B-Instruct y Qwen2.5-Coder-3B-Instruct; idiomas en, ur |
| Qwen2.5-3B-Instruct | 3B | 128K | Apache 2.0 | safetensors, GGUF | Modelo base original de instrucción; sin componente Coder |
| Qwen2.5-Coder-3B-Instruct | 3B | 128K | Apache 2.0 | safetensors, GGUF | Modelo base original orientado a código |
| Sky v1.2 (7B) | 7B | no disponible | no disponible | no disponible | Modelo anterior del mismo autor, más potente según el autor |

Los datos de benchmarks comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce explícitamente que Sky Mini es más débil que Sky v1.2, especialmente en matemáticas y programación difícil.
- Al ser un *merge* de pesos sin entrenamiento adicional, puede heredar sesgos y errores de ambos modelos Qwen2.5 base.
- Riesgo de alucinación propio de modelos de 3B parámetros; no se han publicado evaluaciones de fiabilidad.
- Soporte multilingüe limitado a inglés y urdu; no se garantiza un buen rendimiento en castellano.
- Contexto práctico recomendado de 8192 tokens, muy inferior al contexto nativo de 128K, por limitaciones de memoria en PC.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene verificar las condiciones de los modelos base Qwen2.5 y del *system prompt* de seguridad incluido en los Modelfiles.
- No se documenta soporte de *tool calling* ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/SkyWorldAI/Sky-Mini-GGUF
- Modelo base 1: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base 2: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
