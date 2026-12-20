# roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang

## Resumen

Muse-Glimmer-1.5-30B-qad-mlx-jang es una conversion a formato MLX del modelo Muse Glimmer 1.5 30B de Meta, en su variante cuantizada a 4 bits mediante destilacion con conciencia de cuantizacion (QAD, quantization-aware distillation). Lo publica el usuario roman220220 y toma como base meta-models/Muse-Glimmer-1.5-30B-INT4, un checkpoint oficial de Meta cuyo empaquetado propietario ningun runtime carga directamente. Este repositorio reempaqueta los codigos de 4 bits ya entrenados sin recuantizarlos, de modo que el modelo puede ejecutarse en Apple Silicon a traves de MLX.

El resultado ocupa 16,9 GB (14,8 GB de texto y 2,1 GB de torre de vision) e incluye capacidad de vision: la torre ViT de 50 capas se anade en 8 bits desde la version BF16. La ficha tecnica del autor reporta una divergencia KL media de 0,0013 frente al modelo entrenado original en wikitext-2 y un 98,7 % de coincidencia en el token top-1, lo que indica una fidelidad alta respecto al checkpoint de referencia.

Su relevancia actual es practica: permite ejecutar localmente un modelo multimodal de 30B con cuantizacion de 4 bits en macOS, con servidor compatible con OpenAI, soporte de tool calling y un drafter DFlash 2 opcional para decodificacion especulativa. Es una conversion de terceros, no un modelo entrenado por el autor del repositorio, y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje con torre de vision ViT de 50 capas); detalles internos de atencion/MLP no disponibles |
| Parametros totales | 30B segun la denominacion del modelo base; el recuento no esta verificado en la informacion disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, grupo 128 en el modelo de lenguaje; 8-bit RTN, grupo 64 en la torre de vision; bf16 en normas, adaptador de vision y proyeccion vision-texto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base fue entrenado por Meta con destilacion con conciencia de cuantizacion: los pesos de 4 bits son codigos entrenados, no una cuantizacion posterior. Segun la model card, Meta entreno con activaciones de 8 bits y una cache KV de 4 bits en las 13 capas globales. El reempaquetado a MLX copia los codigos byte a byte, ya que el empaquetado de Meta (dos codigos por byte, nibble bajo primero, leido como uint32 little-endian) coincide con el de MLX. El unico redondeo afecta a las escalas y sesgos, almacenados en bf16. El grupo de 256 de Meta se divide en dos grupos MLX de 128 con la misma escala y desplazamiento.

La torre de vision es un ViT de 50 capas, cuantizado a 8 bits con RTN y grupo 64 a partir de la version BF16, con patch_embedding en bf16. El adaptador de vision y la proyeccion vision-texto se toman en bf16 del release INT4, porque Meta entreno esa proyeccion junto al modelo de lenguaje cuantizado. La model card indica que el modelo soporta razonamiento con niveles de esfuerzo configurables (low, medium, high, xhigh; por defecto xhigh) mediante argumento de plantilla de chat, y que existe un drafter DFlash 2 para decodificacion especulativa, aunque no se detallan innovaciones adicionales de arquitectura ni el volumen o composicion de los datos de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, medium, high, xhigh).
- Comprension de imagenes en modo image-text-to-text: transcripcion de texto en imagenes y descripcion de fotografias, segun las pruebas reportadas por el autor.
- Tool calling / function calling: el autor reporta que a traves de mlx_lm.server una llamada a herramienta devuelve una entrada tool_calls correcta, con y sin drafter.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad de agente y razonamiento multi-paso: no se detalla explicitamente, aunque el soporte de tool calling y los niveles de esfuerzo de razonamiento lo habilitan.
- Video: no soportado en esta conversion a MLX (la ruta de video de Glimmer 1.5 no esta portada; llama.cpp si la tiene).
- Decodificacion especulativa mediante el drafter DFlash 2 opcional.

## Casos de uso

- Asistente local en macOS con vision: ejecutar el modelo en Apple Silicon via MLX para conversaciones que combinan texto e imagenes, con la ventaja de que nada sale del equipo y el servidor es compatible con la API de OpenAI.
- Transcripcion y extraccion de datos de imagenes: el autor verifico que el modelo transcribe exactamente imagenes con texto, por lo que sirve para digitalizar capturas, listas o documentos fotografiados en flujos locales.
- Automatizacion con herramientas: al devolver tool_calls correctos en mlx_lm.server, puede integrarse como backend de agentes que invocan funciones externas en entornos controlados.
- Razonamiento ajustable por coste: los niveles de esfuerzo (low a xhigh) permiten reducir latencia en tareas simples y aumentar el razonamiento en tareas complejas usando el mismo checkpoint.
- Prototipado de aplicaciones multimodales sin GPU: con 16,9 GB de pesos en 4 bits, es viable en equipos Apple con memoria unificada suficiente, evitando infraestructura de servidor.
- Evaluacion y desarrollo de pipelines de cuantizacion: el repositorio incluye scripts (int4_to_mlx.py, kl_mlx.py, vis_check.py) utiles para validar conversiones de pesos cuantizados frente al modelo de referencia.
- Inferencia acelerada con decodificacion especulativa: combinado con el drafter DFlash 2, sirve para reducir la latencia de generacion en modelos de ventana deslizante.

## Benchmarks y rendimiento

Datos medidos por el autor frente al modelo entrenado exacto (formula de dequantizacion de Meta, bf16 denso), sobre 16 ventanas de 1024 tokens:

| Conjunto | PPL modelo entrenado | PPL este repo | KL divergencia (media) | Mismo token top-1 |
|---|---|---|---|---|
| wikitext-2 | 6.930 | 6.924 | 0.0013 | 98.7 % |
| Codigo Python | 1.944 | 1.947 | 0.0012 | 99.3 % |

Similitud coseno de caracteristicas de imagen frente a la torre sin cuantizar (media / minimo sobre tokens de imagen):

| Torre | Foto 640x480 | Texto ancho 1400x300 | Lista vertical 360x1100 |
|---|---|---|---|
| Este repo (8-bit) | 0.998 / 0.89 | 0.9995 / 0.98 | 0.999 / 0.95 |
| Torre del release INT4 (4/8-bit, post-entrenamiento) | 0.953 / 0.24 | 0.992 / 0.68 | 0.975 / 0.36 |

La model card indica que recuantizar los pesos dequantizados con un grupo menor cuesta entre un 3,1 % y un 3,7 % de perplejidad segun medicion de Meta. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 16,9 GB (14,8 GB texto + 2,1 GB vision); se necesita memoria unificada suficiente para pesos mas cache KV en bf16 y activaciones bf16, aunque no se da una cifra exacta de pico.
- GPU recomendadas: Apple Silicon con MLX; no se especifican modelos concretos de chip ni cantidad minima de memoria unificada.
- GPU consumer NVIDIA: no aplica a esta conversion (formato MLX); existe una build GGUF del mismo autor para llama.cpp.
- Opciones de despliegue: mlx_lm.server del fork ipsupport-llc/mlx-lm (requiere PR #78), con drafter opcional roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx; tambien la app LLMTray para macOS.
- Latencia y throughput: no se han publicado mediciones ("Not timed on a Mac yet" segun el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-qad-mlx-jang (este repo) | 30B (no verificado) | no disponible | 4-bit MLX + vision 8-bit | apache-2.0 | Hugging Face, MLX |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | 4-bit QAD, empaquetado propietario | no disponible en la informacion | Hugging Face, requiere conversion |
| roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix | 30B | no disponible | GGUF (imatrix) | no disponible en la informacion | Hugging Face, llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | bf16 | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Video no soportado en esta conversion MLX; solo imagen y texto.
- El mlx-lm estandar lee la tabla de posiciones de imagen con el layout 1.0 (alto y ancho intercambiados), lo que degrada las imagenes (coseno de caracteristicas alrededor de 0,9); es necesario el fork ipsupport-llc/mlx-lm hasta que el arreglo llegue upstream.
- Meta entreno con activaciones de 8 bits y cache KV de 4 bits en las 13 capas globales; MLX ejecuta activaciones y cache en bf16, por lo que el comportamiento no es identico al entorno de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las limitaciones del modelo base.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0 declarada, pero el repositorio es una conversion de terceros distribuida "as is" sin garantia; conviene verificar los terminos del modelo base de Meta antes de uso comercial.
- El recuento de parametros de 30B no esta verificado y no debe inferirse tamano de pesos o VRAM a partir de el.
- Sin mediciones de latencia ni throughput en Mac.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash 2 para MLX: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx
- Build GGUF para llama.cpp: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix
- Fork de mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Codigo y metodo de cuantizacion: https://github.com/rromenskyi/quant-ternary
- LLMTray (app macOS): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
