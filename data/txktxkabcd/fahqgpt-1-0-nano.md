# txktxkabcd/fahqgpt-1.0-nano

## Resumen

FahQgpt 1.0 Nano es un modelo de lenguaje de 145,9 millones de parámetros entrenado completamente desde cero por el creador independiente txktxkabcd (Bilibili @一片烂海苔). No parte de ningún peso preentrenado: el autor construyó el tokenizador, el corpus y el pipeline de entrenamiento completo, y lo ejecutó en una única GPU de consumo RTX 5060 Ti de 16 GB durante 13,45 horas para la fase de preentrenamiento. Es, por tanto, un ejercicio de ingeniería reproducible más que un modelo destinado a producción.

La arquitectura es un transformer decoder de estilo LLaMA con 14 capas, dimensión oculta de 896, RMSNorm, RoPE, atención GQA con 14 cabezas de consulta y 2 de clave/valor, activación SwiGLU y weight tying entre embedding y cabeza de salida. El vocabulario es un BPE byte-level de 32.002 tokens entrenado por el propio autor. La ventana de contexto es de 1.024 tokens y el modelo fue preentrenado con aproximadamente 1.900 millones de tokens (83,4 % FineWeb-Edu, con mezcla de Cosmopedia, OpenWebMath y Wikipedia).

Su relevancia es documental y pedagógica: la model card detalla con honestidad los tres hallazgos técnicos del entrenamiento (formato de diálogo en texto plano sin tokens especiales, necesidad de conversación durante el preentrenamiento y mezcla de texto general en el SFT), lo que lo convierte en una referencia útil para quien quiera entrenar modelos pequeños desde cero. El propio autor lo sitúa en el nivel de GPT-2 small (124M) y advierte que no razona, no programa y falla en preguntas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo LLaMA: RMSNorm + RoPE + GQA (14 cabezas Q / 2 KV) + SwiGLU + weight tying |
| Parametros totales | 174.584.704 (safetensors); la model card declara 145,9M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F16 y Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (declarado); chino muy limitado segun el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 1,0 GB |

Otros datos: 14 capas, dimension oculta 896, vocabulario BPE byte-level de 32.002 tokens, entrenamiento en bf16 con torch.compile, 14.495 pasos de preentrenamiento, mejor loss de validacion 3,0143.

## Arquitectura y entrenamiento

El modelo sigue el esquema LLaMA clasico a pequena escala: 14 bloques con RMSNorm pre-norm, RoPE para posiciones, atencion GQA con 14 cabezas de consulta y solo 2 de clave/valor (ratio 7:1, lo que reduce el coste de cache KV), SwiGLU en la MLP y pesos compartidos entre el embedding de entrada y la proyeccion de salida. El tokenizador es un BPE byte-level de 32.002 tokens entrenado especificamente sobre el corpus del proyecto.

El pipeline completo, documentado en la model card, fue: preparacion de datos, entrenamiento del tokenizador, preentrenamiento (14.495 pasos, ~1.900M tokens, 13,45 h en una RTX 5060 Ti), fase de annealing con learning rate decreciente, continued pretraining conversacional (339.389 dialogos, 101M tokens, mezclados al 40 % con el corpus original), SFT con perdida mixta (1.800 pasos, cada batch con 60 % de texto general) y cuantizacion. El autor reporta tres decisiones criticas: (1) abandonar los tokens especiales de chat en favor de dialogo en texto plano (`User:` / `Assistant:`) con perdida sobre la secuencia completa, porque con tokens especiales la loss se estancaba en 10,37 y colapsaba en `:::`; (2) incluir conversaciones ya en el preentrenamiento, ya que un corpus 83,4 % FineWeb-Edu sin dialogo hacia inutil el SFT posterior, en linea con los resultados del trabajo CLASS-IT (COLING 2025) a escala 140M; y (3) mezclar texto general en el SFT para evitar el colapso de la distribucion de salida. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con salida coherente a nivel de frase y parrafo corto.
- Conversacion simple multi-turno en ingles, con formato de dialogo en texto plano.
- Autoidentificacion: conoce su nombre y el de su desarrollador.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula fuera del ingles; el chino es muy debil segun el autor.
- No es fiable en matematicas ni en generacion de codigo.
- Rendimiento factual muy bajo (el autor advierte que puede fallar en `1+1` o en nombres de capitales).

## Casos de uso

- Docencia y formacion en entrenamiento de LLM: el valor principal del modelo es su pipeline completamente documentado (tokenizador, preentrenamiento, annealing, continued pretraining conversacional, SFT mixto), replicable en una GPU de 16 GB; sirve como material de estudio paso a paso.
- Prototipado de infraestructura de inferencia: al ser un GGUF de 137-350 MB, es util para validar despliegues con llama.cpp, LM Studio u Ollama antes de pasar a modelos mayores, con tiempos de carga de segundos.
- Pruebas de integracion en aplicaciones moviles o embebidas: el archivo Q4_K_M de 137 MB cabe en telefonos y dispositivos de bajos recursos, lo que permite probar flujos de UI conversacional sin coste de API.
- Generacion de texto de relleno y demostraciones: para maquetas, pruebas de UX o demos donde se necesita texto ingles continuo y no se requiere correccion factual.
- Investigacion sobre formatos de dialogo: permite reproducir y contrastar el hallazgo del autor sobre texto plano frente a tokens especiales en modelos pequenos, util para experimentos academicos sobre SFT a escala reducida.
- Benchmark de referencia "suelo": como baseline de 146M entrenado desde cero, sirve para medir la mejora marginal de tecnicas de datos o arquitectura en experimentos controlados.
- Chatbot de juguete o easter egg en proyectos personales: el modelo se presenta a si mismo y mantiene charla trivial en ingles, adecuado para demos informales con temperatura ~0,5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la loss de validacion (3,0143) y una comparacion cualitativa con GPT-2 small (124M) como referencia de nivel.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en F16 (350 MB de pesos) y alrededor de 200-300 MB en Q4_K_M (137 MB de pesos), mas la cache KV (pequena gracias a GQA con 2 cabezas KV y contexto de 1.024).
- GPU recomendadas: cualquier GPU moderna, incluida una RTX 3060, RTX 4060 o superior; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU de consumo e incluso en telefonos moviles.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99` y stop string `User:`), LM Studio, Ollama y aplicaciones moviles compatibles con GGUF; el template de chat esta embebido en los metadatos del archivo.
- Latencia y throughput: no disponibles; por tamano se espera generacion muy rapida en GPU y aceptable en CPU, pero no hay cifras publicadas.
- Entrenamiento: el autor lo realizo en una unica RTX 5060 Ti de 16 GB en 13,45 horas para el preentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FahQgpt 1.0 Nano | 145,9M (card) / 174,6M (safetensors) | 1.024 | Apache-2.0 | GGUF en HF | Entrenado desde cero, solo ingles, sin benchmarks |
| GPT-2 small | 124M | 1.024 | MIT (pesos) | Muy extendido | Referencia citada por el autor; base solida, sin instruccion nativa |
| SmolLM-135M | 135M | 2.048 | Apache-2.0 | HF, GGUF, transformers | Entrenado con corpus web grande; buen rendimiento para su tamano |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | HF, GGUF, vLLM | Cuatro veces mayor; multilingue y con tool calling |

Los datos de GPT-2 small, SmolLM-135M y Qwen2.5-0.5B provienen de sus model cards publicas; no hay benchmarks de FahQgpt que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Rendimiento factual muy bajo: el autor reconoce fallos en aritmetica basica y preguntas de conocimiento general.
- Sin capacidad de razonamiento, codigo ni matematicas; no debe usarse para tareas que requieran exactitud.
- Contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Practicamente monolingue en ingles; el chino es muy debil y el espanol no esta soportado.
- El modelo continua generando turnos `User:` tras responder si no se configura el stop string, lo que puede producir salidas erroneas en produccion.
- Riesgo alto de alucinacion: al ser un modelo de 146M entrenado con ~1.900M tokens, su conocimiento del mundo es minimo.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse mayoritariamente con FineWeb-Edu puede heredar sesgos de ese corpus.
- Licencia Apache-2.0 permite uso comercial, pero el rendimiento no lo hace apto para aplicaciones reales de cara al usuario.
- Discrepancia de parametros: la model card indica 145,9M y el recuento de safetensors da 174,584,704; conviene verificar antes de citar cifras.
- Proyecto individual sin mantenimiento garantizado ni evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/txktxkabcd/fahqgpt-1.0-nano
- Paper CLASS-IT (COLING 2025), citado en la model card: https://aclanthology.org/2025.babylm-main.30/
- FineWeb-Edu (dataset de preentrenamiento): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Cosmopedia (dataset): https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- OpenWebMath (dataset): https://huggingface.co/datasets/open-web-math/open-web-math
- SmolTalk (dataset de dialogo): https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
