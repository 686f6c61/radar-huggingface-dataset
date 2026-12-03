# Suarify/kucing-tts-gita-expression-0.2

## Resumen

Kucing TTS Gita Expression 0.2 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo especializado en malayo (código de idioma `ms`) que incorpora etiquetas de expresión emocional en el propio texto de entrada, lo que permite modular parámetros prosódicos como la frecuencia fundamental (F0), la velocidad y la energía antes de la etapa de vocoder. Forma parte de la familia Kucing TTS y utiliza el pipeline `style_text_to_speech_2` de Hugging Face.

El modelo se distribuye como un grafo ONNX cuantizado de tan solo 8,46 MB, lo que lo convierte en una opción extremadamente ligera para despliegue en entornos con recursos limitados, incluidos navegadores mediante WebGPU. La versión 0.2 mantiene los pesos de la 0.1 pero introduce un grafo compatible con WebGPU, eliminando operaciones en float64 y acotando los índices de slice en int64.

Su relevancia radica en la combinación de un tamaño reducido con control expresivo explícito mediante etiquetas en malayo, algo poco habitual en modelos TTS de código abierto para lenguas del sudeste asiático. No se dispone de información sobre arquitectura interna, número de parámetros ni datos de entrenamiento en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con etapa de vocoder; grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado (ONNX quantized); no se detallan los esquemas |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. La model card indica que se trata de un sistema TTS con una etapa de vocoder, y que las etiquetas de estilo modifican F0, velocidad y energía antes de dicha etapa, mientras que las etiquetas de evento insertan clips cortos con la voz de Gita. El paquete se distribuye como un grafo ONNX cuantizado de 8,46 MB, lo que sugiere un modelo compacto orientado a inferencia ligera.

Respecto al entrenamiento, no se han publicado datos sobre el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La versión 0.2 no modifica los pesos respecto a la 0.1: los cambios se limitan al grafo, eliminando operaciones en float64 y acotando los límites de slice en int64 para garantizar compatibilidad con WebGPU.

## Capacidades

- Síntesis de voz en malayo a partir de texto.
- Control expresivo mediante etiquetas de estilo insertadas en el texto: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (asustado), `[terkejut]` (sorprendido), `[tenang]` (tranquilo), `[keliru]`/`[bingung]` (confundido), `[kecewa]` (decepcionado) y `[penat]` (cansado).
- Etiquetas de evento que insertan clips cortos con la voz del personaje: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto) y `[tercungap]` (jadeo).
- Modulación automática de F0, velocidad y energía según la etiqueta de estilo.
- Inferencia mediante ONNX, con compatibilidad declarada para WebGPU.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Doblaje y locución de contenido en malayo: el modelo permite generar narraciones con carga emocional explícita insertando etiquetas de estilo en el guion, útil para audiolibros, pódcast o vídeos.
- Asistentes de voz para atención al cliente en malayo: al ser un modelo de 8,46 MB en ONNX, puede desplegarse en servidores modestos o en el propio navegador, reduciendo la latencia y el coste de infraestructura.
- Aplicaciones web interactivas con WebGPU: el grafo de la versión 0.2 está diseñado para ejecutarse en el navegador, lo que habilita interfaces de voz sin backend dedicado.
- Videojuegos y experiencias interactivas: las etiquetas de evento (`[ketawa]`, `[nangis]`, `[hela]`) permiten dotar a personajes de reacciones vocales breves sin necesidad de grabar clips adicionales.
- Accesibilidad y lectura de textos: conversión de texto a voz en malayo con control de tono emocional para usuarios con discapacidad visual o dificultades de lectura.
- Prototipado rápido de productos de voz: el tamaño reducido y la licencia Apache-2.0 facilitan la integración en pruebas de concepto y entornos de desarrollo sin costes de licencia.
- Sistemas embebidos o de borde: la huella de 8,46 MB permite ejecución en dispositivos con recursos limitados, siempre que se disponga de un runtime ONNX compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria es muy reducida en comparación con modelos TTS convencionales.
- GPU recomendadas: no se especifican; cualquier GPU con soporte para ONNX Runtime debería ser suficiente. La compatibilidad con WebGPU amplía el despliegue a navegadores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna e incluso en iGPU, dado el tamaño del artefacto; no se dispone de cifras oficiales de consumo de memoria en ejecución.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU); el ejemplo de la model card usa la librería `kucing` con `Kucing('onnx/model_quantized.onnx')`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo soporta malayo (`ms`); no se documenta soporte multilingüe.
- No se han publicado datos sobre sesgos, composición del dataset ni evaluación de calidad de la voz generada.
- Riesgo de alucinación o artefactos en la síntesis no evaluado en la documentación disponible.
- Las etiquetas de estilo y evento deben escribirse con la sintaxis exacta entre corchetes; un uso incorrecto puede producir una locución sin la expresividad esperada o leer la etiqueta como texto.
- La versión 0.2 no cambia los pesos respecto a la 0.1, por lo que las limitaciones de calidad de la 0.1 se mantienen.
- Aunque la licencia es Apache-2.0 y permite uso comercial, no se detallan las condiciones de atribución ni posibles restricciones adicionales sobre la voz del personaje Gita.
- El modelo tiene muy pocas descargas (35) y ningún "like", lo que indica una validación comunitaria escasa; conviene evaluarlo en el caso de uso concreto antes de llevarlo a producción.
- No se documentan requisitos de hardware ni latencias, por lo que el rendimiento real en producción debe medirse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
