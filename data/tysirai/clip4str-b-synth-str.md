# tysirai/CLIP4STR-B-Synth-STR

## Resumen

CLIP4STR-B-Synth-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face bajo el identificador `tysirai/CLIP4STR-B-Synth-STR`. Se trata de una conversión de los pesos originales del modelo CLIP4STR (Zhao et al., arXiv:2305.14014) al formato y grafo de ejecución de la librería TysirAI, que empaqueta el modelo como un operador hospedado con una interfaz declarativa de entrada y salida.

El modelo resuelve la tarea de transcribir texto presente en imágenes naturales (carteles, matrículas, señales, capturas) a una secuencia de caracteres. La arquitectura combina un codificador visual CLIP ViT-B/16 preentrenado con un decodificador autorregresivo multimodal (cross-modal decoder) que predice los caracteres uno a uno. La variante "B" corresponde a la base con parches de 16x16 y la variante "Synth" indica que el entrenamiento se realizó únicamente con datos sintéticos: MJSynth y SynthText.

Es relevante en el contexto de pipelines de OCR y visión por computador porque ofrece un baseline sencillo, con licencia Apache-2.0 en pesos y código, y con una interfaz estandarizada que abstrae la carga del checkpoint original. El modelo tiene 158.256.318 parámetros y un tamaño de repositorio de 0,6 GB, lo que lo sitúa en el rango de modelos ligeros desplegables en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language: codificador CLIP ViT-B/16 + decodificador autorregresivo cross-modal |
| Parametros totales | 158.256.318 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento, no de lenguaje; longitud de secuencia de salida limitada por el decodificador) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (reconoce 94 caracteres: letras en mayúscula y minúscula, dígitos y puntuación) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: desconocida |
| Formato de pesos | safetensors (convertidos desde el checkpoint original `.ckpt`) |

## Arquitectura y entrenamiento

CLIP4STR sigue un diseño de dos etapas dentro de un único grafo. El codificador visual es `openai/clip-vit-base-patch16`, cargado desde su repositorio con un commit fijado (`57c216476eefef5ab752ec549e440a49ae4ae5f3`) y bajo licencia MIT. Sobre las representaciones visuales actúa un decodificador autorregresivo que genera la secuencia de caracteres; las leyendas (captions) de este decodificador se tokenizan con el tokenizador lento de CLIP del mismo repositorio. La conversión a TysirAI divide las proyecciones de atención fusionadas de CLIP en sus componentes q, k y v, y el mapa de pesos se define en `configs/str/<name>/weight_map.yaml` del repositorio de TysirAI.

El entrenamiento se realizó exclusivamente con datos sintéticos: MJSynth y SynthText en el split de entrenamiento. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo fases de ajuste fino con RLHF o DPO (no aplicables a esta tarea). La fidelidad de la conversión se verificó contra la implementación original (VL4STR) decodificando con su `test.py` sin el adaptador de charset, con tolerancias `atol=0` y `rtol=0` sobre la salida `text:labels`. El protocolo de evaluación compara palabras en minúscula y sin puntuación, aunque el modelo predice 94 caracteres incluyendo mayúsculas y signos.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripción de palabras y cadenas cortas presentes en imágenes naturales.
- Predicción de 94 caracteres: letras en ambos casos, dígitos y puntuación.
- Entrada de tipo imagen por lotes (`images`, tipo `image`), salida `text:labels` de tipo `Text(B) [text]`.
- Integración como operador hospedado mediante `tysirai.load("hf://tysirai/CLIP4STR-B-Synth-STR@v1")`.
- No soporta tool calling ni function calling: es un modelo de reconocimiento, no un modelo de lenguaje conversacional.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking).
- Capacidades multilingües: no documentadas; el conjunto de 94 caracteres sugiere cobertura limitada a alfabetos latinos y signos ASCII.
- No dispone de capacidades de visión general (VQA, captioning) más allá del reconocimiento de texto.

## Casos de uso

- Digitalización de documentos escaneados: el modelo transcribe líneas de texto recortadas de facturas, formularios o recibos, siempre que se le pasen como imágenes individuales y se respete el protocolo de comparación en minúsculas.
- Lectura de matrículas y señalización: útil en sistemas de control de acceso o inventario de vehículos donde la cadena a reconocer es corta y alfanumérica, aprovechando la cobertura de dígitos y letras.
- Extracción de texto en capturas de pantalla: para pipelines de accesibilidad o indexación de imágenes de interfaz, alimentando el modelo con recortes de la región de texto.
- Preprocesado en sistemas de OCR de dos etapas: como detector-recortador previo seguido de CLIP4STR para la fase de reconocimiento, ya que su naturaleza de modelo STR encaja en arquitecturas cascada.
- Análisis de imágenes de producto y catálogo: lectura de etiquetas, precios y marcas en fotos de e-commerce, con la salvedad de que el entrenamiento sintético puede degradar el rendimiento en dominios muy distintos.
- Evaluación comparativa de baselines STR: al estar convertido y verificado contra la implementación original, sirve como referencia reproducible en experimentos académicos sobre reconocimiento de texto.
- Prototipado rápido con la librería TysirAI: la carga en una línea y la interfaz declarativa permiten integrar el reconocimiento en demos sin gestionar checkpoints ni dependencias del repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la verificación de fidelidad de la conversión (salida idéntica a la implementación original con `atol=0`, `rtol=0`), pero no incluye métricas de precisión sobre conjuntos de evaluación estándar como IIIT5K, SVT, IC13 o CUTE80.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,63 GB solo para pesos (158 M parámetros × 4 bytes); en FP16, unos 0,32 GB. Con activaciones y el codificador CLIP incluido, un presupuesto de 2-4 GB es holgado para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Para lotes grandes conviene una GPU de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo con 4 GB o más (GTX 1650, RTX 3050 en adelante).
- Opciones de despliegue: la vía documentada es la librería TysirAI (`tysirai.load`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no son adecuadas para un modelo de reconocimiento visual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP4STR-B-Synth-STR (este) | 158,3 M | no disponible | STR | Apache-2.0 | Hugging Face (TysirAI) |
| CLIP4STR original (VL4STR, checkpoint oficial) | no disponible en la informacion | no disponible | STR | según repositorio VamosC/CLIP4STR | GitHub releases |
| CLIP ViT-B/16 (openai/clip-vit-base-patch16) | ~150 M (codificador visual) | 77 tokens de texto | Vision-language general | MIT | Hugging Face |

La comparación con otros reconocedores STR (PARSeq, TrOCR, ABINet) no está disponible en la información proporcionada, por lo que no se incluyen cifras de rendimiento comparado.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos (MJSynth y SynthText): el rendimiento en imágenes reales puede ser inferior al de modelos ajustados con datos reales, y no se aportan métricas que lo cuantifiquen.
- La licencia de los datos de entrenamiento es desconocida (`training_data: unknown`), lo que introduce incertidumbre sobre la procedencia y posibles restricciones de uso comercial de los pesos derivados.
- El tokenizador se carga desde `openai/clip-vit-base-patch16`, repositorio que no declara licencia en el Hub; el código de CLIP del que proviene es MIT, pero conviene verificar la cadena de licencias antes de un despliegue comercial.
- El modelo predice 94 caracteres, pero el protocolo de evaluación compara en minúsculas y sin puntuación; las mayúsculas y signos generados pueden no ser fiables.
- Cobertura idiomática no documentada: no es adecuado para alfabetos no latinos (cirílico, árabe, CJK) sin verificación previa.
- Riesgo de alucinación en el sentido de transcripciones incorrectas: al ser un decodificador autorregresivo, puede generar secuencias plausibles pero erróneas en imágenes borrosas o con texto ocluido.
- No es un modelo conversacional ni de propósito general: no admite tool calling, agentes ni razonamiento multi-paso.
- Dependencia de la librería TysirAI y del commit fijado de CLIP: cambios en esos repositorios pueden romper la carga del modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del funcionamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-Synth-STR
- Paper: https://arxiv.org/abs/2305.14014
- Código original: https://github.com/VamosC/CLIP4STR
- Pesos originales: https://github.com/VamosC/CLIP4STR/releases/download/1.0.0/clip4str_base16x16_synth_a5e3386222.ckpt
- Codificador CLIP: https://huggingface.co/openai/clip-vit-base-patch16
