# rakeenarya/ingredient-reader

## Resumen

Ingredient Reader es un conjunto de pesos de OCR publicado por Rakeen Aria Alireza (usuario `rakeenarya` en Hugging Face) que implementa un pipeline de dos etapas para leer listas de ingredientes en etiquetas de alimentos a partir de una fotografia. No es un modelo de lenguaje: combina un detector de texto CRAFT (pretrained de Clova AI, sin modificar) con un reconocedor CRNN de la familia TPS-ResNet-BiLSTM-Attn, afinado especificamente sobre recortes de palabras de etiquetas alimentarias. El resultado es un sistema de image-to-text que devuelve la transcripcion de la lista de ingredientes.

El modelo nace de un trabajo de fin de grado (tesis undergraduate) titulado *Pengembangan Sistem OCR Berbasis CRAFT dan CRNN untuk Pengenalan Teks Daftar Bahan pada Label Makanan*, y es la pieza de inferencia que alimenta la aplicacion Ingredient Facts desplegada en Streamlit. Su relevancia practica esta en el dominio acotado: el reconocedor generico TPS-ResNet-BiLSTM-Attn baja su precision sobre texto de etiquetas (fuentes pequenas, superficies curvas y brillantes, terminologia quimica), y este fine-tuning recupera unos 4,3 puntos porcentuales de word accuracy en el split de test del autor.

El repositorio ocupa 0,3 GB y contiene tres ficheros: `best_accuracy.pth` (reconocedor afinado), `opt.txt` (configuracion de entrenamiento del reconocedor) y `craft_mlt_25k.pth` (detector CRAFT original). La licencia es Apache 2.0, heredada de la cadena de dependencias de Clova AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector CRAFT (VGG16-BN con ramas de region y afinidad) + reconocedor CRNN TPS-ResNet-BiLSTM-Attn |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el reconocedor acepta imagenes de 32 x 100 px y cadenas de hasta 60 caracteres |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth` en precision de entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (reconocedor); el detector CRAFT se distribuye bajo MIT |
| Formato de pesos | `.pth` (checkpoints PyTorch), mas un `opt.txt` con la configuracion del reconocedor |

## Arquitectura y entrenamiento

El pipeline tiene dos componentes independientes. El detector es CRAFT (Character Region Awareness for Text Detection), una red basada en VGG16-BN que predice mapas de region de caracter y de afinidad entre caracteres para localizar palabras en escena; se usan los pesos `craft_mlt_25k.pth` originales de Clova AI sin ningun reentrenamiento. El reconocedor es la arquitectura TPS-ResNet-BiLSTM-Attn de `deep-text-recognition-benchmark`: un modulo de transformacion de perspectiva fina (TPS) que rectifica el recorte, un backbone ResNet, una capa BiLSTM para modelar secuencia y un decodificador de atencion. La entrada es en escala de grises de 32 x 100 px, con caracteres case-sensitive, sin padding y longitud maxima de 60.

El fine-tuning se hizo sobre 6.081 imagenes de palabras curadas a partir del dataset de Kaggle *Ingredients Image from Food Label*, con particion 80:10:10 (entrenamiento, validacion, test) y ejecucion identificada como `FT_801010_off`. El autor no documenta el numero de pasos, la tasa de aprendizaje ni si hubo aumentacion de datos; esos hiperparametros solo estarian en el codigo del repositorio de GitHub. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo discriminativo de OCR.

## Capacidades

- Deteccion de texto en escena sobre fotografias de etiquetas de alimentos (CRAFT).
- Reconocimiento de palabras impresas en ingles, case-sensitive, con salida de texto plano.
- Transcripcion de listas de ingredientes completas mediante el pipeline end-to-end `OCREngine.process()`.
- Manejo de terminologia propia del dominio alimentario (nombres de aditivos, conservantes, alérgenos) gracias al fine-tuning.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta otros idiomas distintos del ingles.
- No soporta escritura manual, solo texto impreso.
- No tiene modo thinking, vision general, audio ni ninguna capacidad generativa.

## Casos de uso

- Digitalizacion de etiquetas para apps de nutricion: el pipeline convierte la foto de una lista de ingredientes en texto estructurado que luego se puede parsear y cruzar con una base de datos de aditivos. El detector CRAFT localiza las lineas y el CRNN las transcribe, lo que evita introducir manualmente listas de 20 a 40 ingredientes.
- Deteccion de alérgenos en punto de venta: un movil fotografia la etiqueta y el OCR extrae el texto para buscar terminos como "milk", "soy" o "gluten". Es adecuado por la precision del 92,2 % en fotos reales end-to-end, aunque el propio autor advierte de que hay que verificar la etiqueta fisica.
- Control de calidad en industria alimentaria: verificacion automatica de que la lista de ingredientes impresa coincide con la receta registrada, comparando la salida del OCR con el texto maestro. El proceso batch sobre lotes de fotos es viable con el `OCREngine` del repositorio.
- Investigacion en vision por computador: punto de partida reproducible para experimentos de fine-tuning de CRNN sobre dominios acotados, con un baseline publicado (90,381 % sin fine-tuning frente a 94,693 % con fine-tuning) y los SHA-256 de cada checkpoint.
- Prototipado rapido de apps de escaneo: al ser Apache 2.0 y pesar 0,3 GB, se puede integrar en un backend Python con OpenCV sin dependencias de GPU de gran tamano; la inferencia CRNN sobre recortes de 32 x 100 es ligera.
- Educacion y demos: la aplicacion Streamlit publica sirve como referencia de como encadenar deteccion y reconocimiento en un flujo completo, util para cursos de OCR o de deep learning aplicado.
- Extraccion de texto en entornos con conectividad limitada: el modelo cabe en un contenedor modesto y no requiere llamadas a APIs externas, lo que permite desplegarlo en el borde (edge) para escanear etiquetas sin enviar imagenes a la nube.

## Benchmarks y rendimiento

| Metrica | Sin fine-tuning | Con fine-tuning (este modelo) |
|---|---|---|
| Word accuracy en split de test (imagenes de palabras) | 90,381 % | 94,693 % |
| CER en split de test | no disponible | 0,015 |
| WER en split de test | no disponible | 0,053 |
| Word accuracy end-to-end en 5 fotos reales de producto | no disponible | 92,248 % |

El split de test contiene el 10 % de 6.081 imagenes de palabras curadas. La comparacion "sin fine-tuning" corresponde al checkpoint pretrained `TPS-ResNet-BiLSTM-Attn-case-sensitive`. No se han publicado resultados en benchmarks estandar de OCR (ICDAR, SVT, IIIT5K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0,3 GB) y la arquitectura ResNet + BiLSTM, la inferencia cabe holgadamente en GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU para volumentes bajos, aunque con mayor latencia por imagen.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte CUDA de los ultimos anos.
- Opciones de despliegue: el codigo de referencia es Python con PyTorch y OpenCV, invocado a traves de `OCREngine`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| Ingredient Reader (este) | CRAFT + CRNN afinado | en | Apache 2.0 | OCR de etiquetas alimentarias |
| TPS-ResNet-BiLSTM-Attn (Clova AI, pretrained) | CRNN generico | en | Apache 2.0 | OCR de escena generico |
| EasyOCR | Deteccion + reconocimiento | 80+ | Apache 2.0 | OCR multi-idioma de proposito general |
| PaddleOCR | Deteccion + reconocimiento | 80+ | Apache 2.0 | OCR multi-idioma con modelos ligeros y de servidor |
| Tesseract | OCR clasico (no neuronal) | 100+ | Apache 2.0 | OCR de documento escaneado |

Frente a EasyOCR y PaddleOCR, este modelo pierde cobertura multilingue y versatilidad general, pero gana en el dominio especifico: el fine-tuning sobre 6.081 recortes de etiquetas eleva la word accuracy de 90,381 % a 94,693 % en su propio split. Frente a Tesseract, la ventaja esta en el manejo de texto en escena (superficies curvas, iluminacion irregular), terreno donde los motores clasicos rinden peor. No hay datos publicados que permitan una comparacion directa con EasyOCR o PaddleOCR sobre el mismo conjunto de etiquetas.

## Limitaciones y advertencias

- Solo soporta listas de ingredientes impresas en ingles; la escritura manual y otros idiomas no estan contemplados.
- El texto pequeno, borroso, brillante o curvado reduce la precision de forma notable.
- El propio autor advierte de que el OCR puede equivocarse y de que hay que comprobar siempre la etiqueta fisica, especialmente en casos de alergia. No debe usarse como unica fuente para decisiones de seguridad alimentaria.
- El conjunto de evaluacion es pequeno (6.081 imagenes de palabras, 5 fotos reales end-to-end), por lo que las metricas publicadas tienen un intervalo de confianza amplio y pueden no generalizar a otras marcas, tipografias o condiciones de captura.
- No se documentan sesgos especificos, pero al entrenarse solo con etiquetas en ingles y con la composicion del dataset de Kaggle, el rendimiento puede degradarse en productos de mercados no anglosajones o con tipografias no representadas.
- La licencia Apache 2.0 permite uso comercial, pero el detector CRAFT se distribuye bajo MIT y el reconocedor deriva de `deep-text-recognition-benchmark` (Apache 2.0); conviene conservar los avisos de atribucion de Clova AI Research, NAVER.
- No hay soporte de cuantizacion documentado ni pesos en GGUF/ONNX, lo que limita el despliegue en entornos sin PyTorch.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no publica hiperparametros de entrenamiento en la model card; la reproducibilidad depende del codigo de GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/rakeenarya/ingredient-reader
- Repositorio de codigo: https://github.com/rakeenaria/food-ingredient-ocr-craft-crnn
- Demo (Streamlit): https://ingredient-facts.streamlit.app
- Deep Text Recognition Benchmark (Clova AI): https://github.com/clovaai/deep-text-recognition-benchmark
- CRAFT-pytorch (Clova AI): https://github.com/clovaai/CRAFT-pytorch
