# WANTED-3008/StoryGen-256

## Resumen

StoryGen-256 es un modelo de lenguaje decoder-only de tipo Transformer desarrollado por el usuario WANTED-3008 y publicado en Hugging Face el 24 de diciembre de 2026. Se trata de un modelo experimental de 12,36 millones de parametros y 6 capas, disenado especificamente para generar historias cortas a partir de instrucciones en lenguaje natural. Su ventana de contexto es de solo 256 tokens y emplea un tokenizador BPE personalizado con un vocabulario de 14.036 piezas.

El modelo ha sido preentrenado y posteriormente afinado con super-ajuste supervisado (SFT) sobre los conjuntos de datos TinyStories y TinyStoriesInstruct, dos corpus conocidos por ser sinteticos y de dominio acotado. Su relevancia es fundamentalmente didactica y de investigacion: sirve como ejemplo reproducible de arquitectura Transformer moderna (RoPE, RMSNorm, SwiGLU) construida desde cero en PyTorch con codigo propio, y permite experimentar con generacion de narrativas en entornos de muy bajos recursos, incluso en CPU.

Con 49 MB de pesos en safetensors y licencia MIT, el modelo es facil de inspeccionar y redistribuir, pero no esta pensado para produccion ni para tareas generales fuera del dominio de micro-relatos infantiles o sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm y SwiGLU |
| Parametros totales | 12.358.612 (12,36 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precision de entrenamiento; soporte de cuantizacion no documentado) |
| Idiomas soportados | no disponible (el corpus TinyStories esta mayoritariamente en ingles; no se declara cobertura multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, ~49 MB), tokenizador BPE en `tokenizer-bpe.json` |
| Capas del transformer | 6 |
| Cabezas de atencion | 8 |
| Dimension oculta | 256 |
| Dimension feed-forward | 1024 |
| Tamano de vocabulario | 14.036 |
| Tokenizador | BPE personalizado |
| Codigo de arquitectura | `model_classes.py` (PyTorch) |
| Codigo de inferencia | `inference.py` (funcion `generate_story`) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only de 6 capas con 8 cabezas de atencion, dimension oculta de 256 y dimension feed-forward de 1024, lo que da lugar a los 12,36 millones de parametros declarados. Incorpora componentes modernos habituales en modelos recientes: codificacion posicional rotatoria (RoPE), normalizacion RMSNorm y activacion SwiGLU en la capa feed-forward, siguiendo una configuracion de inspiracion Llama aplicada a una escala muy reducida.

El entrenamiento consta de dos fases: un preentrenamiento de 20.000 pasos y un afinamiento posterior con super-ajuste supervisado (SFT) de 5.000 pasos. Los datos provienen de TinyStories y de TinyStoriesInstruct. La model card no especifica el numero total de tokens procesados, la composicion exacta del dataset, la longitud de secuencia durante el entrenamiento, el tamanio de batch ni si se emplearon tecnicas de alineacion como RLHF o DPO; todos esos datos deben considerarse no disponibles.

Un aspecto destacable es que el repositorio publica no solo los pesos, sino tambien la implementacion de la arquitectura (`model_classes.py`), el codebook del tokenizador BPE y el script de inferencia (`inference.py`), lo que convierte el modelo en una referencia autocontenida y reproducible. No es compatible directamente con `AutoModelForCausalLM` sin integracion adicional.

## Capacidades

- Generacion de texto corto en forma de relato, orientada a historias de longitud reducida (el ejemplo de la model card solicita 100 palabras con hasta 150 tokens nuevos).
- Generacion condicionada por instrucciones estructuradas: la funcion `generate_story` acepta campos como `features`, `summary`, `words` y parametros de decodificacion (`temperature`, `top_k`, `top_p`, `repetition_penalty`).
- Seguimiento basico de consignas en el dominio TinyStories (personajes, escenarios y temas simples), mejorado mediante la fase SFT sobre TinyStoriesInstruct.
- Decodificacion controlable con temperaturas tipicas de 0,8, `top_k` de 50 y `top_p` de 0,9 segun el ejemplo publicado.
- Inferencia en CPU o GPU con PyTorch; soporta CUDA de forma opcional.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento extendido.
- No se declara soporte multilingue ni capacidades de codigo o matematicas mas alla de lo que el corpus de entrenamiento pueda exhibir por accidente.

## Casos de uso

- Generacion de micro-relatos sinteticos para experimentacion: el modelo puede producir historias cortas a partir de un resumen y unas etiquetas de caracteristicas, lo que permite construir pipelines de datos sinteticos para tareas de investigacion en narrativa infantil o en entrenamiento de modelos mayores.
- Prototipado de interfaces de escritura asistida: con 256 tokens de contexto y 49 MB de pesos, puede ejecutarse localmente en un portatil para generar sugerencias de parrafos cortos en aplicaciones de demostracion.
- Docencia y formacion en arquitecturas Transformer: el repositorio incluye `model_classes.py` e `inference.py`, lo que facilita estudiar de principio a fin un modelo decoder-only con RoPE, RMSNorm y SwiGLU, incluyendo tokenizacion BPE propia.
- Pruebas de conceptos de inferencia en CPU: al soportar CPU sin requisitos especiales, es adecuado para validar pipelines de generacion en entornos sin GPU, como servidores de integracion continua o contenedores ligeros.
- Experimentos de decodificacion y ajuste de hiperparametros: permitir comparar rapidamente el efecto de `temperature`, `top_k`, `top_p` y `repetition_penalty` en un modelo pequeno antes de trasladar configuraciones a modelos mayores.
- Evaluacion de tecnicas de SFT en modelos reducidos: al publicar pesos antes y despues de la fase SFT (segun la descripcion de la model card), sirve como base para medir el impacto del super-ajuste instruccional en un corpus acotado.
- Generacion de contenido de prueba en tests automatizados: la ventana de 256 tokens y el tamanio del modelo permiten generar respuestas deterministas y baratas para validar aplicaciones en desarrollo, siempre que no se requiera calidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 49 MB de pesos en `model.safetensors`, el modelo cabe holgadamente en cualquier GPU; incluso en su precision de entrenamiento (probablemente float32 o bfloat16) la huella ronda las decenas de megabytes, mas el coste de las activaciones para secuencias de hasta 256 tokens.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA puede ejecutarlo, incluidas RTX 3060, RTX 4090, A100 o H100; la eleccion no condiciona el rendimiento por lo pequeno del modelo.
- GPU de consumo: si, funciona en cualquier GPU integrada de portatil o tarjeta graficas de gama baja.
- CPU: soportado explicitamente segun la model card. Es el escenario natural para esta escala.
- Opciones de despliegue: el repositorio esta pensado para PyTorch puro mediante `inference.py` y `model_classes.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni conversiones a GGUF.
- Latencia y throughput estimados: no disponibles. No hay mediciones publicadas de tokens por segundo ni de latencia en ningun hardware concreto.
- Instalacion: `uv run hf download WANTED-3008/StoryGen-256 --local-dir StoryGen-256` o `hf download`, seguido de `pip install -r requirements.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StoryGen-256 | 12,36 M | 256 tokens | TinyStories y TinyStoriesInstruct | MIT | Hugging Face con codigo propio |
| Modelos TinyStories tarball (~1-33 M) | ~10-33 M | suele ser 256-512 tokens | TinyStories | variable, segun cada publicacion (no disponible para cada caso concreto) | Hugging Face, codigo base variable |
| Modelos de generacion de cuentos mas grandes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmark que permitan comparar el rendimiento cuantitativo de StoryGen-256 con alternativas. Las principales diferencias cualitativas con los modelos TinyStories habituales son la licencia MIT explicita, la publicacion del codigo de arquitectura y de inferencia, y el uso de RoPE y SwiGLU en lugar de otras configuraciones.

## Limitaciones y advertencias

- Modelo experimental de muy pequena escala: la model card advierte explicitamente de narraciones incoherentes, errores factuales, repeticiones e instrucciones mal seguidas.
- Ventana de contexto de solo 256 tokens, insuficiente para mantener coherencia en cuentos medianos y para conversaciones multi-turno.
- Riesgo elevado de alucinacion: al estar entrenado sobre datos sinteticos de dominio acotado, no dispone de conocimiento factual fiable.
- Conteo de palabras poco fiable: la propuesta de `words=100` en el ejemplo no garantiza cumplir el objetivo, segun la propia model card.
- Idiomas soportados no declarados; el corpus de entrenamiento (TinyStories) es predominantemente en ingles, por lo que el rendimiento en castellano no esta caracterizado.
- Licencia MIT: permite uso comercial y redistribucion con atribucion, pero la calidad del modelo no es apta para aplicaciones criticas en produccion.
- Incompatibilidad con `AutoModelForCausalLM`: requiere integrar la clase personalizada y la logica de `inference.py`, lo que aniadade friccion a despliegues estandar.
- No hay datos de sesgos, evaluaciones de seguridad ni resultados de red teaming publicados.
- Riesgo de que el modelo genere contenido repetitivo o con bucles si no se aplica `repetition_penalty` (valor sugerido 1,15 en el ejemplo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WANTED-3008/StoryGen-256
- Model card (README del repositorio): https://huggingface.co/WANTED-3008/StoryGen-256/blob/main/README.md
- Configuracion: https://huggingface.co/WANTED-3008/StoryGen-256/blob/main/config.json
- Pesos: https://huggingface.co/WANTED-3008/StoryGen-256/blob/main/model.safetensors
- Tokenizador: https://huggingface.co/WANTED-3008/StoryGen-256/blob/main/tokenizer-bpe.json
- Arquitectura: https://huggingface.co/WANTED-3008/StoryGen-256/blob/main/model_classes.py
- Inferencia: https://huggingface.co/WANTED-3008/StoryGen-256/blob/main/inference.py
- Paper y demos: no disponibles en la informacion proporcionada.
