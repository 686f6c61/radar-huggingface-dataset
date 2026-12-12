# Thox-ai/ThoxIOS-System

## Resumen

ThoxIOS-System es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo Qwen3-1.7B de Alibaba. No se trata de un modelo entrenado por Thox-ai: según la propia model card, los pesos son byte-idénticos al release upstream y el trabajo del autor se limita al perfil de sistema (fichero `THOX_SYSTEM.txt`), un "Knowledge Pack v0.1" con ocho entradas verificadas en formato JSONL y la evaluación del conjunto. El repositorio de Hugging Face contiene únicamente el empaquetado (Modelfile, manifest y knowledge pack), mientras que el modelo ejecutable se distribuye a través de Ollama.

El objetivo declarado es servir como "stand-in" local del perfil de sistema iOS del kit THOX, ya que los pesos de Apple Foundation Models son gestionados por Apple en el dispositivo y no se distribuyen como artefacto descargable. Thox-ai publica este perfil sobre Qwen3-1.7B para que sea inspeccionable y ejecutable en local, dejando explícito que no son pesos de Apple, que no hay afiliación con Apple y que no está cualificado para dispositivo.

Por su naturaleza, es relevante para desarrolladores que quieran prototipar el comportamiento del perfil iOS del kit THOX en portátil o sobremesa antes de integrarlo en el dispositivo real. La arquitectura subyacente es la de Qwen3-1.7B (transformer denso, 1,7 mil millones de parámetros, contexto nativo de 32.768 tokens en el modelo base), con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1,7 B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens verificados en carga según la evaluación del autor; el base Qwen3-1.7B soporta hasta 32.768 tokens nativos |
| Tipos de cuantizacion | No especificados en la model card; Ollama aplica su cuantización por defecto (Q4_K_M) al construir desde el Modelfile |
| Idiomas soportados | Inglés (declarado en la model card); el base Qwen3 soporta multilingüe pero no se declara aquí |
| Licencia | Apache-2.0 (pesos base y empaquetado) |
| Formato de pesos | Ollama Modelfile; pesos descargados por Ollama desde el pin `qwen3:1.7b` (digest sha256:8f68893c...); no hay safetensors ni GGUF en el repo |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3 con atención estándar y ventana de contexto nativa de 32.768 tokens. Thox-ai no ha entrenado, afinado ni modificado los pesos: según la model card, son byte-idénticos al release upstream. Por tanto, no hay datos de entrenamiento propios, ni RLHF/DPO adicional, ni innovaciones arquitectónicas introducidas por el autor.

La aportación de Thox-ai consiste en tres artefactos: un perfil de sistema (`profiles/THOX_SYSTEM.txt`) que fija la disciplina de grounding y la postura de enrutamiento del kit, un Knowledge Pack v0.1 con ocho entradas públicas verificadas en JSONL, y una evaluación empírica del conjunto sobre CPU. El Modelfile fija el base con un digest concreto y aplica el perfil como system prompt, de modo que el comportamiento resultante es el de Qwen3-1.7B condicionado por ese prompt.

## Capacidades

- Generación de texto en inglés condicionada por el perfil de sistema THOX.
- Grounding sobre el Knowledge Pack v0.1: el modelo debe responder a partir de los pasajes verificados suministrados, no de conocimiento paramétrico.
- Enrutamiento de peticiones y razonamiento sobre conceptos de infraestructura (el perfil incluye postura de routing).
- Respuesta a preguntas de humo ("factory smoke questions") definidas en el kit.
- Ejecución local en CPU sin GPU (medida por el autor).
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Prototipado del perfil iOS del kit THOX en portátil: permite iterar sobre el comportamiento del system prompt antes de integrarlo en el dispositivo, ya que el perfil es idéntico y los pesos son inspeccionables.
- Desarrollo de integraciones iOS contra el perfil: los desarrolladores pueden validar cómo responde el perfil a peticiones concretas sin depender de Foundation Models en dispositivo, que no expone pesos descargables.
- Evaluación de disciplina de grounding: útil para comprobar si un modelo de 1,7 B respeta pasajes verificados y rechaza preguntas de topología fabricada, como el "fabricated-topology trap" descrito en la evaluación.
- Referencia de enrutamiento: sirve para estudiar la postura de routing del kit (routing de peticiones frente a paralelismo tensorial) sobre un modelo pequeño y ejecutable en CPU.
- Experimentación local-first sin GPU: con unos 2,43 GB de RAM en carga y 24,37 tok/s en CPU, encaja en flujos de trabajo en máquinas modestas o contenedores sin acelerador.
- Docencia y demos de configuración de modelos: ejemplo didáctico de cómo empaquetar un perfil de sistema y un knowledge pack sobre un base Apache-2.0 sin reentrenar.
- Pruebas de regresión del kit: el Knowledge Pack v0.1 y las preguntas de humo permiten montar un arnés de evaluación reproducible contra el build publicado en Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de evaluación propias del autor:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Throughput long-form | 24,37 tok/s | CPU x86_64, sin GPU, 2.124 tokens evaluados, 2026-10-31 |
| Memoria en carga | 2,43 GB RAM, 0 GB VRAM | Contexto 8.192 |
| Preguntas de humo | 3/3 respondidas | Incluye trampa de topología fabricada |
| Grounding sobre Knowledge Pack | 6/8 temas con hechos requeridos | De los dos fallos, uno fue paráfrasis correcta y otro timeout por contención del host, re-ejecutado con éxito |

## Requisitos de hardware

- VRAM estimada: 0 GB en la evaluación del autor (ejecución CPU-only); en GPU, el base Qwen3-1.7B en Q4_K_M ocupa aproximadamente 1,1-1,4 GB, y en FP16 unos 3,4 GB.
- RAM del sistema: 2,43 GB medidos en carga con contexto de 8.192 tokens.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060) puede alojar el base en cuantización 4-bit. A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, con holgura en cuantización 4-bit u 8-bit.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thox-ios-system`); el base Qwen3-1.7B también puede servirse con llama.cpp, vLLM o TGI, pero el perfil THOX solo se aplica a través del Modelfile.
- Latencia y throughput: 24,37 tok/s en CPU x86_64 según el autor; no hay mediciones en GPU publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxIOS-System | 1,7 B | 8.192 verificado / 32.768 base | Apache-2.0 | Ollama + repo de empaquetado en HF | Perfil THOX sobre Qwen3-1.7B; sin entrenamiento propio |
| Qwen3-1.7B | 1,7 B | 32.768 | Apache-2.0 | HF, Ollama, vLLM | Base upstream; sin perfil THOX ni knowledge pack |
| Llama 3.2 1B | 1,2 B | 128.000 | Llama 3.2 Community | HF, Ollama | Menor, contexto mayor, licencia con restricciones de uso |
| Gemma 3 1B | 1 B | 32.000 | Gemma Terms | HF, Ollama | Multilingüe, requiere aceptar términos |

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son byte-idénticos a Qwen3-1.7B; cualquier mejora atribuible al "perfil THOX" proviene del system prompt y del knowledge pack, no de aprendizaje.
- No son pesos de Apple: el listing es un "stand-in" explícito, sin afiliación con Apple y sin cualificación para dispositivo. No debe presentarse como Foundation Models.
- Idioma: solo se declara inglés; el multilingüe del base Qwen3 no está garantizado bajo este perfil.
- Grounding limitado: el Knowledge Pack v0.1 tiene solo ocho entradas; fuera de ese corpus el modelo recurre a conocimiento paramétrico y puede alucinar.
- Riesgo de alucinación en preguntas de infraestructura: la evaluación incluye una trampa de topología fabricada, lo que sugiere que el perfil está diseñado para resistirla, pero no hay evidencia de robustez general.
- Throughput medido en CPU bajo contención de host: el propio autor lo describe como suelo, no como perfil de estación de trabajo.
- Contexto verificado de 8.192 tokens, inferior al nativo del base; no se documenta el comportamiento más allá de esa ventana.
- Licencia Apache-2.0 permite uso comercial, pero el empaquetado no incluye garantías ni soporte; el modelo base conserva su propia licencia.
- Repositorio de 0,0 GB: no contiene pesos; quien espere safetensors o GGUF descargables no los encontrará.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIOS-System
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Ejecución en Ollama: `ollama run Thox-ai/thox-ios-system`
- Documentación de Ollama: https://ollama.com
