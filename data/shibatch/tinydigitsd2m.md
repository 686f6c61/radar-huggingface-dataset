# shibatch/tinydigitsd2m

## Resumen

Tiny Digit Stable Diffusion 2.2M (tinydigitsd2m) es un modelo de difusion latente de estilo Stable Diffusion desarrollado por el autor independiente shibatch, entrenado desde cero sobre el dataset MNIST para una tarea muy concreta: generar tiras de imagen en escala de grises, de 32 pixeles de alto y 256 de ancho, que contienen entre uno y ocho digitos ASCII manuscritos. No es un modelo de texto a imagen de proposito general ni un LoRA de SD 1.5 o SDXL; es una miniaturizacion didactica del pipeline completo de Stable Diffusion aplicada a un dominio cerrado.

El modelo reutiliza la clase `StableDiffusionPipeline` de Diffusers sin modificaciones, lo que permite cargarlo con la API estandar, pero todos sus pesos se han entrenado desde cero: no hereda nada de los pesos del modelo de digitos previo del mismo autor ni de Stable Diffusion oficial. Con 1.952.228 parametros registrados en el checkpoint safetensors (2.195.115 segun la model card, que incluye todos los componentes), es dos o tres ordenes de magnitud mas pequeno que un SD convencional.

Su relevancia es fundamentalmente pedagogica y experimental: sirve como banco de pruebas reproducible para estudiar el entrenamiento de un pipeline de difusion latente completo (VAE, text encoder CLIP, U-Net y sampler DDIM) en hardware modesto, y para validar tecnicas de evaluacion automatica mediante una sonda OCR externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente tipo Stable Diffusion (VAE + text encoder CLIP + U-Net + DDIM) |
| Parametros totales | 1.952.228 (safetensors); 2.195.115 segun model card (todos los componentes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: cadena de 1 a 8 digitos ASCII) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precision original) |
| Idiomas soportados | no disponible (dominio limitado a digitos ASCII 0-9) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con Diffusers) |

## Arquitectura y entrenamiento

El pipeline sigue la estructura clasica de Stable Diffusion en miniatura. Un VAE comprime la imagen RGB en escala de grises replicada a un latente de cuatro canales de 8x64. Un pequeno text encoder CLIP representa la cadena de digitos para la atencion cruzada de la U-Net. El muestreo se realiza con DDIM. La salida es una tira de 32x256 pixeles con ranuras centradas para cada digito.

El entrenamiento se realizo desde cero sobre MNIST compuesto (dataset ylecun/mnist), con 4.500 actualizaciones del VAE y 24.000 actualizaciones de denoising latente. El autor documenta los scripts `train_tiny_digit_sd.py` y `evaluate_tiny_digit_sd.py` para reproducir entrenamiento y evaluacion, aunque el estado de entrenamiento no se incluye en el paquete. No se documenta uso de RLHF ni DPO; es un modelo puramente supervisado sobre datos sinteticos compuestos.

## Capacidades

- Generacion de imagenes de digitos manuscritos: produce tiras de 1 a 8 digitos ASCII en escala de grises a 32x256 pixeles.
- Texto a imagen condicionado por cadena de digitos: la cadena de entrada actua como prompt y determina el contenido de la tira.
- Integracion nativa con Diffusers: se carga con `StableDiffusionPipeline.from_pretrained` sin modificaciones.
- Reproducibilidad determinista: admite semilla manual en el generador de PyTorch.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de comprension de lenguaje natural.
- No dispone de modo thinking, vision general, audio ni otras modalidades.
- No es un modelo de texto a imagen de proposito general: no genera escenas, objetos ni texto libre.

## Casos de uso

- Docencia sobre difusion latente: permite recorrer paso a paso el pipeline completo (VAE, CLIP, U-Net, DDIM) con un modelo que entrena y ejecuta en CPU o en una GPU consumer, sin necesidad de infraestructura grande.
- Investigacion de reproducibilidad: los scripts de entrenamiento y evaluacion permiten replicar el experimento y comparar variantes de hiperparametros con coste computacional minimo.
- Pruebas de integracion con Diffusers: util como smoke test para validar versiones de la libreria, cambios en la API de `StableDiffusionPipeline` o pipelines de CI que necesitan un modelo pequeno y rapido.
- Evaluacion de sondas OCR: el modelo sirve como generador controlado de digitos para medir la precision de sistemas OCR en condiciones conocidas (el autor reporta 99,9% de digitos y 99,4% de cadenas con una sonda externa).
- Generacion de datos sinteticos de digitos: puede producir tiras de digitos para aumentar datasets de entrenamiento de clasificadores u OCR en dominios donde MNIST resulte insuficiente en formato de secuencia.
- Benchmarking de hardware y frameworks: al ser un modelo de ~2M parametros, permite medir latencia y throughput de frameworks de inferencia (Diffusers nativo, ONNX, etc.) sin que el cuello de botella sea el modelo.
- Demostraciones educativas de generacion condicionada: ilustra como un text encoder minimo puede condicionar una U-Net para una tarea discreta y verificable.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Precision por digito (sonda OCR) | 2157/2160 (99,9%) | 480 cadenas generadas |
| Precision por cadena completa (sonda OCR) | 477/480 (99,4%) | 480 cadenas generadas |
| Precision de la sonda OCR | 98,7% | split de test de MNIST reservado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a este modelo. Las metricas anteriores son proxies automaticos, no juicios humanos, y dependen de la sonda OCR utilizada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoria de configuraciones; el checkpoint completo ocupa menos de 10 MB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona tambien en CPU.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en entornos integrados.
- Opciones de despliegue: Diffusers nativo (recomendado por el autor), con posibilidad de exportacion a ONNX u otros runtimes; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de decenas o cientos de milisegundos por imagen en GPU y de segundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shibatch/tinydigitsd2m | ~1,95M (safetensors) | Cadena de 1-8 digitos, salida 32x256 | Digitos MNIST | MIT | Hugging Face |
| shibatch/tinydigitdiffusion3m | no disponible | Digitos MNIST | Digitos MNIST | no disponible | Hugging Face |
| Stable Diffusion 1.5 | ~860M (U-Net) | Texto libre, salida 512x512 | Texto a imagen general | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion XL | ~2,6B (U-Net) | Texto libre, salida 1024x1024 | Texto a imagen general | CreativeML OpenRAIL++-M | Hugging Face |

La comparacion con SD 1.5 y SDXL es solo estructural: tinydigitsd2m no compite en calidad ni en generalidad, sino en coste y en foco de dominio. Frente a tinydigitdiffusion3m, del mismo autor, comparte tarea pero difiere en tamano y en el enfoque de pipeline (este ultimo usa el pipeline completo de Diffusers).

## Limitaciones y advertencias

- Dominio extremadamente cerrado: solo genera digitos ASCII 0-9 en tiras de 1 a 8 caracteres; cualquier otro prompt producira resultados sin sentido.
- No es un modelo de texto a imagen general ni un LoRA de SD 1.5 o SDXL; no puede sustituir pesos de esas arquitecturas.
- Riesgo de alucinacion visual: la sonda OCR reporta un 0,6% de cadenas incorrectas y un 0,1% de digitos incorrectos, por lo que puede generar digitos malformados o con forma ambigua.
- Sesgos conocidos: hereda los sesgos de estilo de escritura de MNIST, que no representa la diversidad de caligrafias reales.
- Limitaciones de idioma: no procesa lenguaje natural; el "prompt" es una cadena de digitos, no texto libre.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias; conviene revisar los terminos del dataset MNIST si se redistribuye.
- Para produccion: el estado de entrenamiento no se incluye en el paquete, lo que dificulta el ajuste fino; la evaluacion se basa en proxies automaticos y no en juicios humanos.
- No apto para tareas de OCR real ni para generar documentos; su uso previsto es experimental y educativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shibatch/tinydigitsd2m
- Modelo previo del mismo autor (Tiny Digit Diffusion 3M): https://huggingface.co/shibatch/tinydigitdiffusion3m
- Dataset MNIST en Hugging Face: https://huggingface.co/datasets/ylecun/mnist
- Documentacion de Diffusers `StableDiffusionPipeline`: https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion
- Metadatos de evaluacion del autor: https://huggingface.co/shibatch/tinydigitsd2m/blob/main/artifact_metadata.json
- Script de generacion: https://huggingface.co/shibatch/tinydigitsd2m/blob/main/generate_tiny_digits.py
