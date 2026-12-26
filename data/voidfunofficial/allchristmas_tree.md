# VoidFunOfficial/allchristmas_tree

## Resumen

Allchristmas_tree es un modelo de generacion de imagenes texto-a-imagen desarrollado por VoidFunOfficial, disenado especificamente para producir arboles de Navidad de 1024x1024 pixeles a partir de una frase, un conjunto de etiquetas, la fusion de dos arboles o una fotografia convencional. El sistema se construye sobre SANA 0.6B, un transformer de difusion ligero, reentrenado con un esquema de "ADN" de 512 digitos que codifica 64 genes (material, aspecto, ubicacion, estilo y semilla de ruido), de modo que la misma cadena produce siempre la misma imagen.

La propuesta resulta relevante por su enfoque de generacion controlable y verificable: cada imagen incorpora en una banda espectral inferior una copia esteganografica de su ADN completo (1536 bits) mas un CRC32 de 32 bits, recuperable incluso tras compresion JPEG de calidad 60. Ademas, el modelo permite fusionar rasgos de dos progenitores y leer el ADN de imagenes nuevas mediante un modulo Reader basado en DINOv2, lo que lo convierte en una herramienta experimental de exploracion de control condicionado y trazabilidad de contenido generado.

El repositorio ocupa 1,1 GB y combina pesos en safetensors y checkpoints .pt; la licencia es Apache 2.0. El modelo se publica el 26 de diciembre de 2026 sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion basada en SANA 0.6B con autoencoder DC-AE f32c32 y modulos auxiliares Writer (1370 M params), Reader (DINOv2-small) y Ribosome |
| Parametros totales | Aproximadamente 0,6 B en el generador SANA (int8 empaquetado); 13,7 M en Writer; DINOv2 with registers small sin modificar |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion texto-a-imagen, no de texto) |
| Tipos de cuantizacion | int8 empaquetado en el checkpoint evotree2.pt; decoder en f32c32; no se documentan otras cuantizaciones GGUF o similares |
| Idiomas soportados | No disponible (la model card esta en chino; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (decoder.safetensors) y checkpoints .pt (evotree2.pt, writer2.pt) |

## Arquitectura y entrenamiento

El sistema es un pipeline de generacion condicionada por ADN estructurado. La entrada textual pasa por Qwen3-Embedding-0.6B y luego por un Writer de 13,7 M de parametros que produce una cadena de 512 digitos en {0..7}, organizada en 64 genes: 16 para material, 16 para aspecto, 16 para ubicacion, 15 para estilo y 1 para la semilla de ruido. El modulo Ribosome traduce esa cadena a condicionamiento para el backbone SANA 0.6B, que genera en 8 pasos de difusion y decodifica con el DC-AE f32c32 en imagenes de 1024x1024. Para entrada de imagen, DINOv2-with-registers-small y un modulo Reader extraen el ADN de la fotografia. La fusion de dos progenitores mezcla bit a bit la region de material y hereda completas las regiones de aspecto, ubicacion y estilo.

El entrenamiento se realizo sobre datos de destilacion sintetizados con FLUX.2-klein-4B: 4200 imagenes de 1024 y 15000 de 512. No se documentan fases de RLHF o DPO, ni el numero de tokens equivalente. Como innovaciones destacables figuran la representacion discreta en ADN de 64 genes que permite edicion y herencia determinista, la esteganografia cromatica en la banda inferior de cada imagen (1024x1216) con 1536 bits de ADN y CRC32 recuperable tras JPEG a calidad 60, y la inferencia en 8 pasos de difusion compatible con GPU de consumo.

## Capacidades

- Generacion texto-a-imagen de arboles de Navidad a 1024x1024 a partir de una frase o de un conjunto de etiquetas.
- Fusión de dos arboles progenitores: mezcla por genes de material y herencia integra de aspecto, ubicacion y estilo.
- Lectura de ADN a partir de fotografias convencionales mediante DINOv2 y el modulo Reader.
- Reconstruccion determinista: la misma cadena de ADN genera siempre la misma imagen.
- Esteganografia: emision de una banda espectral bajo la imagen que codifica 1536 bits de ADN y un CRC32 de 32 bits, legible tras recompresion JPEG.
- Generacion en 8 pasos de difusion, lo que reduce el coste de inferencia frente a modelos de difusion tradicionales de 20 a 50 pasos.
- No soporta tool calling, razonamiento multi-paso ni agentes; es un modelo puramente generativo de imagen.
- Capacidad multilingue de texto: no documentada explicitamente; la model card esta en chino y la evaluacion se realizo sobre vocabulario en chino.

## Casos de uso

- Generacion de tarjetas navidenas personalizadas: a partir de una frase descriptiva ("arbol de cristal en un bosque nevado") el modelo produce la imagen en 1024x1024 en 8 pasos, adecuado para produccion bajo demanda con poca VRAM.
- Exploracion creativa con herencia controlada: combinando dos ADN de arboles progenitores se obtienen variantes que heredan el estilo y la ubicacion de uno y mezclan el material de ambos, util para diseno iterativo o tests de percepcion de atributos.
- Verificacion y trazabilidad de imagenes generadas: la banda espectral con ADN y CRC32 permite comprobar autoria y parametros de generacion incluso tras recompresion JPEG, lo que resulta aplicable a flujos de control de contenido.
- Clasificacion o recuperacion basada en atributos: el modulo Reader extrae ADN de imagenes reales, permitiendo indexar o recuperar imagenes por las 64 caracteristicas definidas (material, aspecto, ubicacion, estilo).
- Investigacion en modelos de difusion controlables: el condicionamiento discretizado en 64 genes hace del pipeline un banco de pruebas para estudiar control de atributos y destilacion desde un modelo mayor (FLUX.2-klein-4B).
- Educacion y divulgacion sobre generacion de imagenes y esteganografia: el codigo y el Space asociados permiten ejecutar el pipeline completo en local y experimentar con cada modulo.
- Demostraciones en GPU de consumo: al ocupar el generador unos 639 MB en int8 y estar disenado para 8 pasos de difusion, puede integrarse en aplicaciones de escritorio o notebooks con GPU de gama media.

## Benchmarks y rendimiento

Evaluacion con SigLIP2 (no visto en entrenamiento) sobre tasa de acierto Top-5 en vocabulario por atributo:

| Evaluacion | Material | Aspecto | Ubicacion | Estilo |
|---|---|---|---|---|
| Imagen original del profesor | 76% | 74% | 90% | 68% |
| Redibujado desde ADN | 44% | 57% | 85% | 48% |
| Reemplazo de atributo: termino nuevo reconocible | 26% | 52% | 88% | 43% |
| Adivinacion aleatoria | 1% | 4% | 4% | 6% |

Resultados adicionales:

- Recuperacion de 360 imagenes no vistas redibujadas desde su ADN: 94% de coincidencia con la imagen original.
- Generacion de arboles desde texto sobre palabras no vistas: Top-1 del 39% y Top-5 del 77% en una tarea de seleccion entre 30 opciones (linea base aleatoria: 3% y 17%).
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el generador SANA 0.6B int8 ocupa 639 MB, el decoder safetensors 318 MB, Writer 27 MB, DINOv2 84 MB y Qwen3-Embedding 0.6B 1,1 GB; en conjunto se estima entre 3 y 6 GB de VRAM incluyendo activaciones a 1024x1024, aunque no se documentan cifras oficiales.
- GPU recomendadas: no hay datos publicados; por el tamano del backbone, cabria en GPUs de consumo como RTX 3060 12 GB o superiores, asi como en A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: previsiblemente si, aunque la model card no lo confirma explicitamente.
- Opciones de despliegue: el autor proporciona un servidor de inferencia propio (`server.py`) en el Space `VoidFunOfficial/allchristmas_tree`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la generacion en 8 pasos de difusion sugiere tiempos reducidos respecto a modelos de 20-50 pasos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| allchristmas_tree | ~0,6 B (SANA 0.6B int8) | No aplica | Top-5 77% texto-a-imagen en palabras no vistas; 94% recuperacion desde ADN | Apache 2.0 | Hugging Face, 0 descargas en el momento de la consulta |
| SANA 0.6B | 0,6 B | No aplica | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base publico |
| FLUX.2-klein-4B | 4 B | No aplica | No disponible en la informacion proporcionada | Apache 2.0 | Modelo base publico, usado aqui como profesor |
| Stable Diffusion XL u otros modelos de difusion generalistas | ~2,6 B (UNet) | No aplica | No disponible en la informacion proporcionada | Distintas | Publicos |

La comparacion es limitada porque allchristmas_tree es un modelo de dominio restringido (arboles de Navidad) entrenado sobre destilacion de FLUX.2-klein-4B; no dispone de evaluaciones estandar comparables con modelos generalistas como SDXL, SD3 o FLUX. No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo genera arboles de Navidad con atributos codificados en el ADN; no es un modelo de difusion general.
- El atributo "material" es el mas debil segun el autor: al reemplazarlo en una fusion el cambio suele ser poco visible (26% de reconocimiento de termino nuevo).
- Sesgos de interpretacion del texto: ciertos terminos se desvian, como "parecido a un tanque" que tiende a producir un coche pequeno o "te de leche luminoso" que tiende a parecerse a una campana luminosa.
- Riesgo de alucinacion en el sentido de que la imagen generada puede no reflejar con precision el texto solicitado, como indican los datos de Top-5 (77%) y Top-1 (39%) en palabras no vistas.
- Idiomas soportados no documentados: la evaluacion es sobre vocabulario en chino y no hay datos para espanol u otros idiomas.
- El pipeline completo depende de Qwen3-Embedding-0.6B (1,1 GB, no incluido en el repositorio), DINOv2-with-registers-small y DC-AE f32c32; hay que descargar modelos adicionales de Hugging Face.
- No se documenta soporte para cuantizaciones GGUF ni integracion con servidores de inferencia estandar; el unico servidor publicado es el propio del Space.
- Licencia Apache 2.0: permite uso comercial, pero las dependencias upstream (SANA, DC-AE, DINOv2, Qwen3-Embedding, FLUX.2-klein-4B) tienen sus propias licencias, que son Apache 2.0 o MIT segun la model card; conviene verificarlas antes de produccion.
- El repositorio tenia 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion externa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/VoidFunOfficial/allchristmas_tree
- Space con codigo y demo: https://huggingface.co/spaces/VoidFunOfficial/allchristmas_tree
- Text encoder Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
