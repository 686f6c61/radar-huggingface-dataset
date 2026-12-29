# rudrajadaun/EdgeIngredientAI

## Resumen
EdgeIngredientAI (v2) es un modelo de reconocimiento de entidades nombradas (NER) para etiquetas de ingredientes alimentarios, desarrollado por rudrajadaun y publicado en Hugging Face. Deriva del discriminador de `google/electra-small-discriminator` y se distribuye como un grafo ONNX cuantizado a INT8 de 13,42 MB (13.487.377 parámetros), pensado para ejecutarse íntegramente en dispositivos móviles y CPU sin conexión a la nube.

El modelo resuelve un problema concreto: extraer ingredientes fiables a partir de texto OCR ruidoso de la parte trasera de los envases, con un clasificador BIO de 17 clases, vocabulario WordPiece de 30.522 tokens y sin dependencias de SentencePiece. Se entrenó con 25.000 listas de ingredientes en inglés de OpenFoodFacts y 5.000 etiquetas sintéticas indias (FSSAI) con ruido OCR simulado 3x.

Es relevante ahora porque demuestra que una pila completa de análisis de etiquetas puede caber en 14,5 MB (modelo + tokenizador + base de conocimiento JSON de 1.065 perfiles de ingredientes) y ejecutarse en unos 37,75 ms en CPU, evitando APIs de LLM en la nube y expresiones regulares frágiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (discriminador), token classification con etiquetado BIO de 17 clases |
| Parametros totales | 13.487.377 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Dynamic INT8 (ONNX); pesos originales en FP32 (safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado INT8 (`model_quantized.onnx`, 13,42 MB) y `safetensors` (51,50 MB) |

## Arquitectura y entrenamiento
El modelo es un clasificador de tokens derivado de `google/electra-small-discriminator`, con vocabulario WordPiece de 30.522 tokens y sin dependencia de SentencePiece. Emite etiquetas BIO sobre 17 clases para segmentar y clasificar ingredientes en texto de etiquetas alimentarias. El artefacto desplegable es un grafo ONNX cuantizado dinámicamente a INT8, que reduce el peso de 51,50 MB en FP32 a 13,42 MB (un 74 % de reducción).

El entrenamiento se realizó sobre 25.000 listas de ingredientes en inglés de OpenFoodFacts más 5.000 etiquetas sintéticas indias FSSAI, aumentadas con ruido OCR de cámara móvil simulado 3x (sustituciones `0/O`, `1/I/l`, `5/S`, fusiones y divisiones de palabras, eliminaciones y prefijos recortados). Se entrenó en NVIDIA A100 con FP32 y TF32 (sin NaN). La validación pasa de 0,9230 de F1 en la época 1 a 0,9473 en la época 2 (checkpoint exportado como v2). El autor no documenta el uso de RLHF ni DPO.

Además del modelo, la pila incluye un motor de posprocesado determinista de FSSAI e INS (filtrado de secciones no-ingrediente como tablas nutricionales o direcciones, resolución estricta de códigos E/INS, expansión de códigos agrupados y un matcher canónico por `token_sort_ratio`) y una base de conocimiento JSON de 1.065 perfiles de ingredientes con nivel de riesgo (`SAFE` / `CAUTION` / `AVOID`) e impacto glucémico.

## Capacidades
- Reconocimiento de entidades de ingredientes en texto alimentario (etiquetado BIO de 17 clases).
- Tolerancia a ruido OCR típico de cámaras móviles (sustituciones de caracteres, fusiones, divisiones, recortes).
- Resolución de aditivos y códigos INS/E, incluidos códigos con paréntesis corruptos por OCR (`Colour 1150d1` -> `INS 150d`).
- Filtrado de secciones no-ingrediente: tablas de nutrición, textos de RDA, direcciones y texto de almacenamiento.
- Expansión de códigos FSSAI agrupados (`Emulsifiers (322(i), 471, 472e)`).
- Clasificación de riesgo dietético y detección de azúcares ocultos, almidones refinados, aceites de semillas industriales, alérgenos, conservantes y edulcorantes artificiales.
- Ejecución offline en CPU y en dispositivos móviles Android/iOS mediante ONNX Runtime.
- No soporta tool calling, modo de razonamiento ni capacidades multimodales (visión o audio).
- Monolingüe en inglés.

## Casos de uso
- Escaneo de etiquetas en aplicación móvil: el modelo procesa el texto OCR de la parte trasera del envase y extrae ingredientes con un F1 de 0,9473 bajo ruido OCR 3x, lo que permite devolver al usuario una lista estructurada sin conexión.
- Evaluación de riesgo dietético en el punto de compra: combinado con la base de conocimiento de 1.065 perfiles, asigna `SAFE` / `CAUTION` / `AVOID` a cada ingrediente y genera explicaciones de una frase para el consumidor.
- Verificación de cumplimiento FSSAI en India: la resolución estricta de códigos INS y la expansión de códigos agrupados permiten comprobar si una etiqueta declara correctamente los aditivos.
- Análisis masivo de catálogos OpenFoodFacts: al ejecutarse en CPU en 37,75 ms por etiqueta, permite procesar lotes grandes de productos en servidor sin GPU.
- Detección de azúcares ocultos y almidones refinados: el modelo identifica ingredientes que el consumidor no percibe como azúcar, útil en herramientas de nutrición.
- Escaneo offline en zonas con conectividad limitada: el paquete completo de 14,5 MB cabe en cualquier aplicación móvil y funciona sin red, adecuado para distribución en regiones con conectividad intermitente.
- Integración en flujos de control de calidad de etiquetado: permite validar de forma automatizada que el texto de un envase contiene los alérgenos y aditivos declarados.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados):

| Checkpoint | Training Loss | Validation Loss | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Epoca 1 (`google/electra-small-discriminator`) | 0,1518 | 0,1672 | 91,14 % | 93,49 % | 92,30 % |
| Epoca 2 (v2 exportado) | 0,0930 | 0,1155 | 94,10 % | 95,36 % | 94,73 % |

Evaluación oficial en el dataset "OpenFoodFacts + Synthetic Indian FSSAI (3x OCR Noise)": F1 0,9473, precision 0,9410, recall 0,9536 (verificado: false).

Ablación del pipeline sobre un envase real de fideos instantáneos indios (`Maggi Veg Atta Noodles`) con OCR ruidoso sin recortar:

| Etapa del pipeline | Latencia CPU local | Falsos positivos | Ingredientes reales detectados | Resolucion de `Colour 1150d1` |
|---|---:|---:|---:|---|
| OCR sin filtrar + fallback `WRatio` | 146,16 ms | 11 | 3 / 4 | Mal clasificado como `Tartrazine` |
| v2 + filtro de sección y motor INS estricto | 37,75 ms | 0 | 4 / 4 | `Caramel Color Class IV` (`INS 150d`, 99,37 %) |

## Requisitos de hardware
- VRAM para inferencia: mínima. El modelo INT8 ocupa 13,42 MB, por lo que cabe en memoria de cualquier dispositivo; el bundle completo es de 14,5 MB.
- GPU recomendadas: no requiere GPU. Se ejecuta en CPU; el autor reporta 37,75 ms de latencia en CPU local. El entrenamiento se realizó en NVIDIA A100.
- GPU de consumo: cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y, de hecho, ni siquiera es necesaria.
- Despliegue: ONNX Runtime en Android, iOS y CPU de escritorio. No se indica soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 37,75 ms por etiqueta en CPU local (pipeline v2 con filtro y motor INS); 146,16 ms en la versión sin filtrar. El throughput no está disponible.

## Comparativa con modelos similares
No se han documentado comparaciones con otros modelos en la información disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| EdgeIngredientAI v2 | 13.487.377 | No disponible | NER de ingredientes (inglés, tolerante a OCR) | Apache 2.0 | Hugging Face |
| Modelos NER genéricos (no disponible comparación) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo inglés: las etiquetas FSSAI indias en hindi u otros idiomas regionales no están cubiertas por el modelo.
- La evaluación con F1 0,9473 proviene de datos sintéticos aumentados y no está verificada de forma independiente (`verified: false`).
- La longitud máxima de contexto no está documentada; el comportamiento con etiquetas conspicuas es incierto.
- Los resultados de benchmarks del autor no han sido reproducidos por terceros.
- El modelo depende estrechamente del pipeline de posprocesado (filtro de secciones y motor INS estricto) para alcanzar los resultados reportados; usarlo de forma aislada sin esos componentes reduce la precisión (11 falsos positivos y 3/4 ingredientes en la ablación sin filtrar).
- Las etiquetas BIO de 17 clases y la base de conocimiento de 1.065 perfiles tienen cobertura limitada a productos envasados y aditivos comunes; ingredientes no catalogados pueden clasificarse de forma errónea.
- Aunque la licencia es Apache 2.0, el autor no ha declarado advertencias legales adicionales para uso comercial; la base de conocimiento incluida es de origen propio y no cuenta con validación regulatoria oficial.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/rudrajadaun/EdgeIngredientAI
- Modelo base: https://huggingface.co/google/electra-small-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/openfoodfacts/product-database
