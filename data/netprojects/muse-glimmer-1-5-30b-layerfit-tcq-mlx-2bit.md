# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit

## Resumen
Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, desarrollada por el usuario netprojects para equipos Mac con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parametros orientado a programacion y tareas de agente, con una ventana de contexto de 1 millon de tokens y esfuerzo de razonamiento ajustable.

Esta variante emplea TCQ (trellis-coded quantization) junto con el metodo LayerFit: codifica los pesos de todas las capas del lenguaje a lo largo de una retícula a 2 bits por peso y despues ajusta las escalas contra las respuestas del modelo original. El resultado es un paquete de 9,2 GB que conserva entrada de imagen y tool calling, pensado para escenarios con memoria muy ajustada.

Su relevancia radica en que permite ejecutar localmente un modelo de 30B con vision y contexto de 1M en hardware Apple Silicon, a costa de una fidelidad inferior a la del modelo BF16 (83,5% de coincidencia en el siguiente token sobre respuestas propias y 76,6% sobre documentos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (modelo base); recuento del repo sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | 2 bits, LayerFit TCQ (trellis-coded quantization) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors con codigo personalizado (`glimmer_trellis.py`) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 30B parametros disenado por Meta para programacion y flujos de agente, con esfuerzo de razonamiento configurable (`low`, `medium`, `high`, `xhigh`) y contexto de 1M tokens. Esta build se genero a partir de la revision `4bc2b40` de los pesos de Meta y aplica LayerFit TCQ: codificacion trellis de los pesos de todas las capas del lenguaje a 2 bits por peso, seguida de un ajuste fino de las escalas contra las respuestas del modelo original.

La decodificacion requiere codigo personalizado incluido en el repositorio (`glimmer_trellis.py`), por lo que es necesario cargar el modelo con `trust_remote_code=True` en MLX-VLM. El autor recomienda temperatura 1,0, top-p 0,95 y top-k 64, valores sugeridos por Meta. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y razonamiento con esfuerzo ajustable (`low`, `medium`, `high`, `xhigh`).
- Programacion y tareas de agente, segun la orientacion declarada del modelo base.
- Entrada de imagen (pipeline image-text-to-text); el procesador de imagen usa PyTorch y torchvision.
- Tool calling y function calling.
- Conversaciones multi-turno con contexto de hasta 1M tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un entorno sin conexion gracias a su orientacion a programacion y a la ventana de 1M tokens para incluir repositorios completos en el prompt.
- Agentes con tool calling: soporta llamadas a funciones, lo que permite integrarlo en flujos de automatizacion que consultan APIs o ejecutan herramientas encadenadas.
- Analisis de documentos largos: con 1M tokens de contexto puede procesar manuales, informes o bases de codigo extensas en una sola pasada, aunque la fidelidad de esta build a 2 bits es menor (76,6% de coincidencia en el siguiente token sobre documentos).
- Procesamiento de imagenes y texto combinados: al aceptar entrada de imagen, sirve para extraer informacion de capturas, diagramas o documentos escaneados en local.
- Prototipado en memoria limitada: con 9,2 GB de descarga y 10,6 GB de pico de memoria medido, es adecuado para Macs con poca RAM disponible donde no caben builds de 4 u 8 bits.
- Servidor compatible con OpenAI: se puede desplegar con `python -m mlx_vlm server --trust-remote-code` para exponer una API local en el puerto 8000 y consumirla desde otras aplicaciones.
- Evaluacion comparativa de cuantizaciones: util para estudiar el impacto de TCQ a 2 bits frente a builds de 2,5, 3 o 4 bits en tareas de codigo y razonamiento.

## Benchmarks y rendimiento
Datos publicados por el autor de la build, medidos en un MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026 contra la version BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados para crear la build. GSM8K se ejecuto con decodificacion greedy y respuesta directa, sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,220 | 195/200 | 15,3 GB |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 85,6% | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0% | 81,3% | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ (esta build) | 9,2 GB | 83,5% | 76,6% | 0,322 | 187/200 | 10,6 GB |
| 2,5-bit LayerFit TCQ, solo texto | 9,1 GB | igual que 2,5-bit TCQ | igual que 2,5-bit TCQ | igual que 2,5-bit TCQ | igual que 2,5-bit TCQ | 10,7 GB |
| 2-bit LayerFit TCQ, solo texto | 7,5 GB | igual que 2-bit TCQ | igual que 2-bit TCQ | igual que 2-bit TCQ | igual que 2-bit TCQ | 9,1 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware
- Memoria pico medida en las pruebas del autor: 10,6 GB para esta build con vision; 9,1 GB para la variante solo texto.
- Tamano de descarga: 9,2 GB (7,5 GB en la variante solo texto).
- Hardware de referencia: MacBook Pro M5 Max con 128 GB de memoria unificada; no se especifican otros equipos probados.
- Cabe en equipos Apple Silicon con al menos 16 GB de memoria unificada, segun la memoria pico medida; no hay datos para chips anteriores.
- Opciones de despliegue: MLX-VLM (con `trust_remote_code=True` y una version concreta de `mlx-vlm`), servidor compatible con OpenAI de `mlx_vlm`, y oMLX activando Trust Remote Code.
- Las builds solo texto se ejecutan en mlx-lm con menos memoria; para imagenes se usa MLX-VLM con el complemento de vision (1,7 GB) que se descarga al enviar la primera imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit (esta build) | 30B | 1M | 83,5% coincidencia respuestas propias; GSM8K 187/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit | 30B | 1M | 89,0% coincidencia respuestas propias; GSM8K 192/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit | 30B | 1M | 88,2% coincidencia respuestas propias; GSM8K 195/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B | 1M | 94,0% coincidencia respuestas propias; GSM8K 193/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B | 1M | 99,1% coincidencia respuestas propias; GSM8K 193/200 | Apache 2.0 | Hugging Face, MLX |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- Fidelidad reducida: a 2 bits la coincidencia con el modelo BF16 baja al 83,5% en respuestas propias y al 76,6% en documentos, con KL de 0,322; el autor recomienda la build de 2,5 bits si hay 1,6 GB mas de memoria disponible y la de 3 bits con 24 GB o mas.
- Requiere codigo personalizado: es obligatorio cargar con `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`glimmer_trellis.py`); en oMLX hay que activar Trust Remote Code.
- Dependencia de version: se probo con un commit concreto de `mlx-vlm`; otras versiones pueden no soportar el modelo.
- Dependencias adicionales: el procesador de imagen necesita PyTorch y torchvision.
- Solo Apple Silicon: el formato MLX no es portable a GPUs NVIDIA u otros entornos sin conversion.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica sobre sesgos del modelo base en la documentacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el codigo personalizado y las dependencias deben revisarse antes de produccion.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano de pesos o VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2,5-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Complemento de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
