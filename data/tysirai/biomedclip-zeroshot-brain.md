# tysirai/BiomedCLIP-ZeroShot-Brain

## Resumen

BiomedCLIP-ZeroShot-Brain es un clasificador de imagenes medicas en modo zero-shot publicado por TysirAI sobre Hugging Face. Deriva de BiomedCLIP, el modelo multimodal de vision-lenguaje biomedico de Microsoft descrito en Zhang et al. (arXiv:2303.00915), preentrenado con 15 millones de pares imagen-texto extraidos de articulos de PubMed Central (PMC-15M). La variante publicada aqui reutiliza sin cambios el codificador de imagenes de BiomedCLIP y anade tres embeddings de prompt fijos para clasificar imagenes de resonancia magnetica cerebral en tres clases: meningioma, glioma y tumor pituitario.

El modelo pesa 86.193.408 parametros en formato safetensors y ocupa 0,3 GB en el repositorio. Es un modelo hosted dentro del ecosistema TysirAI, con interfaz de carga via `tysirai.load("hf://...")` y salidas directas de logits, probabilidades y etiqueta. Su interes practico es que demuestra un flujo de clasificacion zero-shot sin reentrenamiento: no se ha entrenado con las clases de destino y la decision se obtiene por similitud coseno entre la imagen y los embeddings de texto de cada clase. La licencia de los pesos es MIT (codigo Apache-2.0) y la model card restringe explicitamente su uso a investigacion, no a diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje contrastiva tipo CLIP: codificador de imagenes ViT-B/16 (BiomedCLIP) + embeddings de prompt precomputados (el codificador de texto no forma parte del modelo) |
| Parametros totales | 86.193.408 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica (entrada de imagen en resolucion 224x224, segun el checkpoint ViT-B/16 base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (los prompts estan en ingles) |
| Licencia | MIT para pesos; Apache-2.0 para codigo; licencia de datos de entrenamiento desconocida |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura contrastiva de CLIP en su variante biomedica BiomedCLIP. La torre de vision es un ViT-B/16, mientras que la torre de texto del modelo original utiliza PubMedBERT con una longitud de 256 tokens; en esta publicacion la torre de texto no se incluye: los pesos contienen directamente los tres embeddings de prompt calculados con open_clip 2.23.0. La clasificacion se realiza calculando la similitud coseno entre el embedding de la imagen y cada embedding de prompt, escalandola por el logit scale del modelo original y aplicando softmax sobre las tres clases.

El preentrenamiento se realizo sobre PMC-15M, 15 millones de pares de figura y pie de foto procedentes de articulos de PubMed Central. La model card advierte que no se sabe si alguna porcion del dataset Figshare (usado para las clases de destino) formaba parte de PMC-15M. Los prompts se fijaron antes de observar ninguna puntuacion sobre Figshare y emplean la plantilla `"this is a photo of "` del README de BiomedCLIP seguida de `meningioma`, `glioma` o `pituitary tumor`. En un conjunto de fidelidad de 8 imagenes sinteticas las probabilidades difieren menos de 0,001 respecto al modelo original en open_clip; el conjunto de fidelidad fija tolerancias de 0,0001 (rtol 0) para `cls:probs`, 0,001 (rtol 0) para `cls:logits` y 0 exacto para `cls:label`.

## Capacidades

- Clasificacion de imagenes medicas en modo zero-shot: puntua cada imagen contra prompts de texto y devuelve logits, probabilidades (opcional) y etiqueta (opcional).
- Clasificacion multiclase cerrada sobre tres categorias de tumor cerebral: meningioma, glioma y tumor pituitario.
- Inferencia por lotes: la salida `cls:logits` tiene forma `Tensor(B, C)`, con un numero de clases C igual a 3.
- Extraccion implicita de embedding de imagen a traves del codificador ViT-B/16 heredado de BiomedCLIP.
- Integracion directa en el runtime `tysirai` mediante `tysirai.load("hf://tysirai/BiomedCLIP-ZeroShot-Brain@v1")`.
- No dispone de codificador de texto: no acepta prompts arbitrarios en tiempo de inferencia; las clases estan fijadas a los tres embeddings almacenados.
- No soporta generacion de texto, tool calling, agentes, audio ni razonamiento multilingue.

## Casos de uso

- Triaje preliminar de imagenes de RM cerebral en investigacion: el modelo asigna una de tres etiquetas a cada imagen en pasada unica, sin necesidad de fine-tuning sobre el dataset objetivo, lo que permite montar un baseline reproducible antes de invertir en anotacion.
- Seleccion y filtrado de cohortes en estudios retrospectivos: procesando lotes de imagenes (`Tensor(B, C)`) se puede agrupar un archivo por probable tipo tumoral y revisar manualmente los casos de mayor probabilidad.
- Validacion de pipelines clinicos de investigacion: sus tolerancias de fidelidad documentadas (<0,001 en probabilidades frente a open_clip) permiten usarlo como referencia en pruebas de equivalencia numerica de despliegues.
- Control de calidad de datasets de imagen medica: detectar imagenes atipicas o mal etiquetadas comparando la etiqueta sugerida por el modelo con la etiqueta existente.
- Prototipado educativo de clasificacion zero-shot: sirve como ejemplo didactico de clasificacion contrastiva en el ambito biomedico con interfaz minima de imagen a clase.
- Sistemas de preetiquetado en entornos de investigacion con pocos recursos: al ocupar 0,3 GB y 86 millones de parametros cabe en hardware modesto, lo que lo hace util para anotadores asistidos en entornos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad numerica frente al modelo original de open_clip 2.23.0 (diferencia de probabilidades inferior a 0,001 en 8 imagenes sinteticas).

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 1-2 GB en precision de 32 bits (0,3 GB de pesos mas activaciones de ViT-B/16 a 224x224 con lotes moderados); no se han publicado mediciones exactas.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. En tarjetas de centro de datos (A100, H100) el modelo estaria fuertemente infrautilizado por una sola instancia; tendria sentido con lotes grandes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU dedicada moderna y previsiblemente tambien en CPU con latencias mayores.
- Opciones de despliegue: el runtime `tysirai` es la via documentada. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no ser un modelo generativo, esos servidores no aplican de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tysirai/BiomedCLIP-ZeroShot-Brain | 86,2 M | Imagen 224x224, 3 clases fijas | MIT (pesos), Apache-2.0 (codigo) | Hugging Face, runtime tysirai | Clasificacion zero-shot cerrada a tres tumores cerebrales |
| microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224 | Del orden de 150 M (torres de vision y texto) | Imagen 224x224 + texto hasta 256 tokens | MIT segun el repositorio original | Hugging Face, open_clip | Modelo base completo con codificador de texto; permite prompts arbitrarios |
| CLIP general (OpenAI ViT-B/16) | No disponible en la informacion | Imagen 224x224 + texto 77 tokens | Licencia propia de OpenAI, no disponible aqui | Hugging Face | No especializado en imagen biomedica |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decision clinica.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de PMC-15M hereda la distribucion y los sesgos de las publicaciones de PubMed Central.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe sobreseguridad en la clasificacion: el softmax fuerza siempre una de las tres clases aunque la imagen no corresponda a ninguna.
- Clases fijas: no se puede redefinir la taxonomia sin recomputar los embeddings de prompt fuera del modelo; las salidas estan limitadas a meningioma, glioma y tumor pituitario.
- Incertidumbre sobre datos: no se sabe si imagenes de Figshare estan presentes en el preentrenamiento de PMC-15M, lo que impide considerar la evaluacion completamente libre de fuga.
- Restricciones de licencia: pesos MIT y codigo Apache-2.0, pero la licencia de los datos de entrenamiento figura como desconocida, lo que hay que tener en cuenta para usos comerciales.
- Idiomas: los prompts estan en ingles y los idiomas soportados no estan documentados.
- Adopcion practica: el repositorio no tiene descargas ni likes en el momento de la consulta y usa una libreria propia (`tysirai`), lo que anade una dependencia de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/BiomedCLIP-ZeroShot-Brain
- Paper de BiomedCLIP: https://arxiv.org/abs/2303.00915
- Modelo original de Microsoft: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224
- Pesos originales: https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224/resolve/9f341de24bfb00180f1b847274256e9b65a3a32e/open_clip_pytorch_model.bin
