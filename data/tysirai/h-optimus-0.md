# tysirai/H-optimus-0

## Resumen

H-optimus-0 es un modelo de extracción de características de imágenes para histopatología, empaquetado y publicado por TysirAI bajo el identificador `tysirai/H-optimus-0` (versión v1). El modelo subyacente es el H-optimus-0 original de Bioptimus (2024), un ViT-g/14 con 4 tokens de registro y 1.100 millones de parámetros, diseñado para generar embeddings de parches de tejido teñidos con hematoxilina-eosina (H&E).

El paquete de TysirAI es una capa de tipo "hosted" que no copia los pesos, sino que los carga desde el repositorio original `bioptimus/H-optimus-0` en el commit `c0891d98f28e4c6554bae192a6ddd71751e0c03b`, verificando su SHA-256. La tarea declarada es `medical/histopathology/embedding`: recibe imágenes y devuelve un tensor de características de forma `(B, F)`, donde el vector por muestra es el token de clase de 1536 valores.

Es relevante ahora porque ofrece un encoder especializado en tejido histológico con licencia Apache-2.0 en código y pesos, integrable mediante la librería `tysirai`, y pensado para servir de base a sondas lineales (receta `probe/1`) u otros modelos aguas abajo, no como clasificador final ni herramienta diagnóstica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-g/14 con 4 tokens de registro (transformer de visión) |
| Parametros totales | 1,1 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (parte fija por imagen: parches de 224 x 224 píxeles) |
| Tipos de cuantizacion | No disponible; se recomienda autocast en float16 con pesos en float32, o float32 en CPU |
| Idiomas soportados | No disponible (modelo de visión, sin entrada de texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors en el paquete; pesos originales en `pytorch_model.bin` (cargados externamente desde `bioptimus/H-optimus-0`) |

Otros datos relevantes: entrada de imagen con salida `features` de tipo `Tensor(B, F)`; una imagen de entrada, un vector de 1536 características de salida; pipeline `image-feature-extraction`; tamaño del repo 0.0 GB (no aloja pesos).

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de escala g con parche de 14 (ViT-g/14), incrementado con 4 tokens de registro, y suma 1.100 millones de parámetros. La salida de características corresponde al token de clase, un vector de 1536 dimensiones por imagen, tal como documenta el README original de `bioptimus/H-optimus-0`.

El entrenamiento se realizó sobre parches de histopatología H&E de 224 x 224 píxeles a una resolución de 0,5 micrómetros por píxel, normalizados con la media y la desviación estándar indicadas en el README original. Los datos de entrenamiento figuran como no divulgados en la ficha. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del conjunto de datos ni si se emplearon técnicas de ajuste como RLHF o DPO; para un encoder de visión, en cualquier caso, no son de aplicación directa.

La innovación técnica destacable en el empaquetado de TysirAI es la verificación de integridad de los pesos externos (SHA-256) y una prueba de fidelidad: sobre 8 parches sintéticos de 224 x 224, las características coinciden con la implementación de referencia (`timm` con `hf-hub:bioptimus/H-optimus-0` y las transformadas del README) con una diferencia de 0,0e+00 en float32 y 3,0e-03 en float16. El conjunto de fidelidad se generó en float16 con una tolerancia de 0,05 para los productos en float16 en otros dispositivos.

## Capacidades

- Extracción de embeddings de imagen para parches histológicos teñidos con H&E: devuelve un vector de 1536 características por imagen.
- Procesamiento de parches de 224 x 224 píxeles a 0,5 micrómetros por píxel; otras resoluciones se redimensionan de forma bilineal y se recortan al centro a 224.
- Base para clasificación mediante sonda lineal (receta `probe/1` de TysirAI), útil para tareas de clasificación de tejido, detección de patrones o tinción.
- No incluye cabecera de clasificación: es un encoder, no un modelo de clasificación listo para uso.
- Soporte de tool calling y de agentes: no disponible (no aplica a este modelo).
- Capacidades multilingües: no disponibles (sin entrada de texto).
- Capacidades especiales: ejecución con autocast en float16 en GPU, con fidelidad documentada; no se documentan otras modalidades (audio, vídeo, texto).

## Casos de uso

- Extracción de embeddings para búsqueda de similitud de biopsias: el modelo convierte cada parche en un vector de 1536 valores que permite construir índices vectoriales para recuperar muestras morfológicamente similares en un archivo de patología.
- Entrenamiento de sondas lineales para clasificación tisular: con los embeddings congelados, un modelo lineal (receta `probe/1`) puede predecir tipo de tejido, presencia de estructuras o patrones morfológicos sin reentrenar el encoder.
- Detección de patrones anómalos en tejido: usando distancias entre embeddings respecto a referencias, se pueden localizar parches atípicos para revisión manual en un flujo de cribado.
- Agrupamiento no supervisado de muestras: los embeddings sirven para hacer clustering de parches de un mismo estudio o cohorte, facilitando la exploración y la anotación parcial.
- Generación de descriptores para almacenamiento y catalogación: en un archivo digital de patología, cada parche se representa por un vector compacto que agiliza búsquedas, deduplicación y control de calidad.
- Investigación reproducida y comparación de implementaciones: al verificar la integridad de los pesos y comparar con la referencia de `timm`, sirve como punto de partida reproducible para estudios que reutilizan H-optimus-0.
- No adecuado para diagnóstico clínico de pacientes: la ficha lo restringe a research use only; los ejemplos de software no constituyen diagnóstico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.100 millones de parámetros, el peso en float32 ocupa aproximadamente 4,4 GB, y la ejecución recomendada con autocast en float16 suele reducir la memoria de activaciones.
- Ejecución en GPU recomendada: el modelo está pensado para GPU; se documenta que en CPU, el autocast en float16 resultó unas diez veces más lento que float32 (medido con ViT-B/16 de `timm` y torche 2.15).
- GPU concretas (A100, H100, RTX 4090, etc.): no se especifican en la información disponible.
- Adecuación a GPU de consumo: no se confirma; por tamaño, es probable que quepa en tarjetas con memoria suficiente, pero no hay dato oficial.
- Opciones de despliegue: librería `tysirai` (`tysirai.load("hf://tysirai/H-optimus-0@v1")`), y la referencia `timm` con `hf-hub:bioptimus/H-optimus-0`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder ViT).
- Latencia y throughput: no disponibles. Advertencia: en CPU con autocast en float16 puede recibir instrucciones ilegales en algunos procesadores (incidencia #403 de torch); usar float32 en CPU.
- Memoria y acceso: el repositorio original de pesos está restringido (gated): hay que aceptar sus términos en el Hub y configurar un token de Hugging Face para la descarga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/H-optimus-0 (empaquetado) | 1,1 mil millones (ViT-g/14 + 4 registros) | Parches de 224 x 224, salida de 1536 características | Sin benchmarks publicados; fidelidad verificada frente a la referencia | Apache-2.0 (código y pesos); datos no divulgados | Hugging Face, pesos externos gated |
| bioptimus/H-optimus-0 (original) | 1,1 mil millones (ViT-g/14 + 4 registros) | Parches de 224 x 224 | No disponible | Apache-2.0 | Hugging Face, gated |
| Otros modelos de embedding histopatológico | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Restricción de uso: la ficha indica research use only y no debe usarse para diagnóstico; los ejemplos de software no son diagnósticos.
- Repositorio de pesos restringido (gated): requiere aceptar términos en el Hub y disponer de token de Hugging Face; sin ello, la carga falla.
- Datos de entrenamiento no divulgados, lo que impide auditar sesgos de composición de pacientes, tejidos u orígenes.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al tratarse de un encoder sin generación de texto, pero los embeddings pueden confundir morfologías atípicas en sondas aguas abajo.
- Limitaciones de entrada: solo parches de 224 x 224 a 0,5 micrómetros por píxel con la normalización indicada; otras resoluciones se redimensionan bilinealmente y se recortan, lo que puede perder detalle.
- Rendimiento en CPU: el autocast en float16 es aproximadamente diez veces más lento que float32 y puede causar instrucciones ilegales en algunos CPUs; usar float32 en CPU.
- No se documentan límites de uso comercial más allá de Apache-2.0 y la restricción de investigación para diagnóstico.
- No es un clasificador: requiere una sonda o cabecera entrenada para tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/H-optimus-0
- Modelo original: https://huggingface.co/bioptimus/H-optimus-0
- Pesos originales (commit): https://huggingface.co/bioptimus/H-optimus-0/resolve/c0891d98f28e4c6554bae192a6ddd71751e0c03b/pytorch_model.bin
- Código original: https://github.com/bioptimus/releases/tree/main/models/h-optimus/v0
- Ejemplo de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/histo/colon.png
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
