# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit

## Resumen

OpenInline Go FIM 1.5B MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16, un ajuste fino del Qwen2.5-Coder-1.5B Base de Alibaba especializado en autocompletado de codigo Go mediante la tarea fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto experimental (version v0.1.0) que publica el adaptador LoRA, el checkpoint fusionado en BF16 y varias cuantizaciones (MLX 4-bit, MLX 8-bit, GGUF). El modelo resuelve un problema concreto: completar huecos de codigo Go en editores y herramientas de desarrollo, usando los tokens especiales de FIM de la familia Qwen.

La arquitectura subyacente es un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parametros (aproximadamente 1,5 mil millones). El contexto heredado del modelo base Qwen2.5-Coder-1.5B es de 32.768 tokens, aunque la model card no lo declara explicitamente para este checkpoint. Esta version concreta usa cuantizacion afina en grupos de 64 pesos y pesa 1,7 GB en el repositorio, con el archivo `model.safetensors` de 1.640,4 MB.

Su relevancia es practica para desarrolladores que trabajan en Apple Silicon: permite ejecutar un modelo de autocompletado Go especializado de forma local con MLX-LM, sin depender de servicios en la nube. Los datos de evaluacion publicados por el autor muestran mejoras medibles frente al modelo base sin ajuste en reconstruccion exacta de huecos y latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino FIM |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-Coder-1.5B: 32.768 tokens) |
| Tipos de cuantizacion | MLX 8-bit con cuantizacion afina en grupos de 64 pesos; existen variantes MLX 4-bit, GGUF Q8_0 y Q4_K_M, y BF16 sin cuantizar |
| Idiomas soportados | no disponible (orientado a codigo Go; el base soporta multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con index de pesos y tokenizer reserializado con MLX-LM 0.32.3.dev8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base congelado en BF16. Sobre el se entreno un adaptador LoRA en FP32 con rango 16, alpha 32 y una sola pasada, aplicado a las proyecciones Q, K, V y output de las capas 16 a 27. El paso 320 fue seleccionado por menor perdida sobre 453 ejemplos de validacion. Posteriormente se fusionaron los pesos y se cuantizaron en MLX con cuantizacion afina en grupos de 64 pesos.

El dataset de entrenamiento es Go Fix SFT (G06): 20.000 huecos extraidos de 16.024 archivos de 1.213 proyectos. Se excluyeron 73 archivos marcados y sus grupos duplicados, se reemplazaron 100 ejemplos y se entreno desde el base original. Las licencias de repositorio registradas fueron Apache-2.0, MIT, ISC y BSD 2 y 3 clausulas. La tarea es fill-in-the-middle puro con los tokens especiales de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), sin plantilla de chat y con decodificacion greedy recomendada. La innovacion principal es la especializacion estrecha en Go con un adaptador pequeno y la publicacion de metricas de latencia y reconstruccion exacta sobre conjuntos de evaluacion propios.

## Capacidades

- Autocompletado de codigo Go mediante fill-in-the-middle: completa expresiones, sentencias y fragmentos entre un prefijo y un sufijo dados.
- Generacion de texto y codigo en general, heredada del base Qwen2.5-Coder-1.5B.
- Razonamiento basico de codigo y sintaxis Go, con soporte de los tokens FIM de la familia Qwen.
- Sin soporte documentado de tool calling ni function calling en esta model card.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas para este checkpoint; el base Qwen2.5-Coder soporta multiples lenguajes de programacion y lenguajes naturales, pero el ajuste esta orientado a Go.
- Sin modo thinking, vision ni audio.

## Casos de uso

- Autocompletado en editores para Apple Silicon: integrado via MLX-LM, el modelo completa huecos en archivos Go con latencia mediana de 83 ms y p95 de 180 ms en un Mac Studio, adecuado para sugerencias en linea en IDEs.
- Relleno de expresiones incompletas: dado un prefijo y un sufijo, el modelo genera el operando o sentencia que falta, como en el ejemplo de la model card (`return a + [hueco]`).
- Herramientas de refactorizacion asistida: completar firmas de funciones, cuerpos de metodos o expresiones repetitivas en bases de codigo Go.
- Generacion de tests unitarios: a partir de una firma de funcion y su contexto, producir el cuerpo del test o completar aserciones.
- Prototipado local sin conexion: al ejecutarse con MLX en hardware Apple, permite autocompletado en entornos sin acceso a servicios externos.
- Evaluacion comparativa de cuantizaciones: sirve como caso de estudio para medir el impacto de 8 bits frente a 4 bits y BF16 en tareas de codigo, con datos publicados de reconstruccion exacta y latencia.
- Pipelines de CI para generacion de codigo Go: integrado con MLX-LM o llama.cpp (variante GGUF) para generar fragmentos en scripts de automatizacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Mac Studio, oMLX local y llama.cpp v1.1.1 para GGUF):

| Modelo | Fresh exact /200 | Regression exact /582 | Behavioral /107 | Pasa en 250 ms /107 | HumanEval-X Go /146 | Mediana / p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| Base Q8 | 100 | 221 | 48 | 45 | 129 | 157 / 462 |
| Base Q8 + LoRA | 118 | 280 | 53 | 53 | 129 | 85 / 185 |
| Fused BF16 | 114 | 275 | 53 | 53 | 129 | 95 / 229 |
| MLX 8-bit | 117 | 279 | 54 | 54 | 130 | 83 / 180 |
| MLX 4-bit | 101 | 252 | 49 | 49 | 126 | 78 / 160 |
| GGUF Q8_0 | 116 | 294 | 54 | 54 | 129 | 126 / 237 |
| GGUF Q4_K_M | 113 | 289 | 50 | 50 | 131 | 114 / 227 |

El conjunto fresh usa dos huecos por proyecto de 100 repositorios Go adicionales sin solapamiento con el fine-tuning. El conjunto de regresion de 582 huecos cubre 184 proyectos y se uso repetidamente durante el desarrollo. HumanEval-X incluye 146 tareas Go elegibles; los pases confirmados son cotas inferiores.

## Requisitos de hardware

- VRAM estimada: el checkpoint MLX 8-bit ocupa 1,7 GB en disco (1.640,4 MB de safetensors); en memoria unificada de Apple Silicon requiere aproximadamente 2 GB.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX-LM; el autor midio en un Mac Studio.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; no esta pensado para GPUs NVIDIA (para ello existe la variante GGUF con llama.cpp).
- Opciones de despliegue: MLX-LM (libreria `mlx_lm`), llama.cpp para la variante GGUF, huggingface-hub para descarga.
- Latencia y throughput: mediana de 83 ms y p95 de 180 ms sobre 512 casos de editor Go en Mac Studio; 54 de 107 casos conductuales pasan en menos de 250 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B MLX-8bit | 1,54 B | no declarado (base 32k) | FIM especializado en Go, MLX | Apache-2.0 | Hugging Face, MLX + GGUF |
| Qwen2.5-Coder-1.5B Base | 1,54 B | 32.768 | Codigo general multilingue | Apache-2.0 | Hugging Face, amplio ecosistema |
| OpenInline Go FIM 1.5B BF16 | 1,54 B | no declarado | FIM Go sin cuantizar | Apache-2.0 | Hugging Face |
| OpenInline Go FIM 1.5B MLX-4bit | 1,54 B | no declarado | FIM Go, cuantizacion 4 bits | Apache-2.0 | Hugging Face |

Frente al base Qwen2.5-Coder-1.5B, este checkpoint mejora la reconstruccion exacta de huecos en Go (117 frente a 100 sobre 200 en MLX 8-bit) y reduce la latencia mediana (83 frente a 157 ms), a costa de especializarse y perder generalidad multilingue.

## Limitaciones y advertencias

- El modelo puede duplicar rutas o delimitadores, inventar APIs y producir codigo incorrecto que compila; el autor recomienda inspeccionar las inserciones y ejecutar tests.
- En una comprobacion separada del adaptador BF16, 57 de 1.818 salidas coincidieron con una ventana de entrenamiento de al menos 50 caracteres consecutivos, lo que indica riesgo de memorizacion parcial.
- El conjunto fresh usa huecos cortos y seleccionados que pueden ser mas faciles que tareas reales de edicion; no hay medicion de aceptacion por parte de desarrolladores.
- La cuantizacion a 4 bits degrada el rendimiento: MLX 4-bit recupera 101 de 200 frente a 117 de MLX 8-bit, con un intervalo del 95 % de -5 a +6 puntos respecto al base.
- El ajuste esta orientado a Go; no se documentan capacidades multilingues ni de otros lenguajes para este checkpoint.
- El modelo esta marcado como experimental (v0.1.0); el LoRA solo es compatible con el base 1.5B sin adaptar, y los checkpoints Instruct y 7B son incompatibles.
- La licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento proviene de repositorios con licencias MIT, ISC y BSD; el filtrado automatizado puede pasar por alto terminos de terceros.
- Requiere decodificacion greedy sin plantilla de chat y preservar espacios en blanco al insertar la respuesta; el streaming por defecto de MLX-LM recorta espacios iniciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft
- Licencias de terceros del dataset: https://huggingface.co/datasets/sumpterc/go-fix-sft/blob/2437eac046ed6318d9b42d332b54ca516bdb5959/third_party/THIRD_PARTY_LICENSES.txt
- Modelo base original Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
