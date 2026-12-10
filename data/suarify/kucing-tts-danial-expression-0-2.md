# Suarify/kucing-tts-danial-expression-0.2

## Resumen

Kucing TTS: Danial Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, un proyecto independiente. Se distribuye como un único grafo ONNX cuantizado de 8,46 MB, lo que lo sitúa en la categoría de modelos ultraligeros pensados para inferencia en el navegador o en dispositivos con recursos muy limitados. El modelo toma texto en malayo con etiquetas de estilo entre corchetes y genera audio con la voz del hablante "Danial".

La particularidad de esta variante es el control de expresión mediante etiquetas: nueve estilos emocionales (`sedih`, `gembira`, `marah`, `takut`, `terkejut`, `tenang`, `keliru`/`bingung`, `kecewa`, `penat`) y cuatro eventos sonoros (`ketawa`, `hela`, `nangis`, `tercungap`). Según la model card, los estilos no son emociones actuadas sino multiplicadores fijos de tono, volumen y velocidad aplicados antes del vocoder, mientras que los eventos insertan clips cortos pregrabados con la voz de Danial.

La versión 0.2 no modifica los pesos respecto a 0.1: el cambio es un grafo compatible con WebGPU. El modelo es relevante para quien necesite TTS en malayo ejecutable íntegramente en cliente, sin servidor y con licencia Apache-2.0, a costa de renunciar a expresividad real y a métricas de calidad publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline text-to-speech estilo StyleTTS 2, según el tag `style_text_to_speech_2`; no se detalla en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos cuantizados en ONNX (`model_quantized.onnx`); no se especifica el esquema exacto |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento. El único dato técnico es la etiqueta `style_text_to_speech_2`, que apunta a la familia StyleTTS 2, un esquema de TTS con modelado de estilo y vocoder neuronal. El artefacto distribuido es un grafo ONNX cuantizado de 8,46 MB, lo que implica un modelo de muy pocos parámetros y una conversión a ONNX Runtime para inferencia portable.

No se indica el volumen de datos de entrenamiento, la composición del corpus, si hubo ajuste por refuerzo o preferencias, ni el vocoder empleado. La innovación declarada es doble: por un lado, el control de expresión mediante etiquetas de estilo que modifican tono, volumen y velocidad con multiplicadores fijos antes del vocoder; por otro, un grafo "WebGPU-safe" en la versión 0.2, pensado para ejecutarse en navegador con aceleración por GPU. Los pesos son idénticos a los de la versión 0.1.

## Capacidades

- Síntesis de voz en malayo a partir de texto plano.
- Control de estilo mediante nueve etiquetas emocionales: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de cuatro eventos sonoros con la voz del hablante: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Inferencia en ONNX Runtime, con soporte declarado para WebGPU.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de audio.
- No dispone de modo de razonamiento, visión ni audio de entrada.
- Capacidad multilingüe limitada al malayo.

## Casos de uso

- Lectura de contenido en malayo en el navegador: el grafo ONNX de 8,46 MB se carga en cliente y sintetiza texto sin enviar datos a un servidor, útil para lectores de artículos o accesibilidad web.
- Asistentes de voz embebidos en aplicaciones móviles o de escritorio: el tamaño reducido permite empaquetar el modelo en la propia aplicación y funcionar sin conexión.
- Prototipado rápido de interfaces de voz: las etiquetas de estilo permiten variar la entonación sin reentrenar ni cambiar de modelo, lo que acelera la iteración de diseño sonoro.
- Contenido educativo o de divulgación en malayo: la inserción de eventos como `[ketawa]` o `[hela]` aporta naturalidad a diálogos y narraciones breves.
- Pruebas de calidad (QA) de pipelines de audio: sirve como referencia ligera para validar integraciones de ONNX Runtime y WebGPU antes de pasar a modelos mayores.
- Generación de avisos y mensajes cortos con matices emocionales: por ejemplo, un mensaje de `[tenang]` para instrucciones o de `[terkejut]` para alertas, siempre que el texto sea corto y en malayo.
- Demos interactivas en páginas web: al ser compatible con WebGPU, puede ejecutarse en el navegador sin infraestructura de servidor, lo que abarata las demostraciones públicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe una puntuación CER ni una evaluación por escucha publicada para las variantes con expresión.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el artefacto ONNX ocupa 8,46 MB, por lo que la huella de pesos es mínima y el consumo dominante será el del runtime y el búfer de audio.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el modo navegador; en servidor, GPUs de gama baja o incluso CPU son suficientes por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con margen amplio; también en CPU y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (con proveedor WebGPU), y el paquete Python `kucing` mostrado en la model card. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS Danial Expression 0.2 | Malayo | 8,46 MB (ONNX cuantizado) | no disponible | Apache-2.0 | Hugging Face |
| Modelos TTS multilingües de gran tamaño (p. ej. familia XTTS) | Multilingüe | Cientos de MB a GB | no aplica | Varía según modelo | Hugging Face |
| Piper TTS | Varios idiomas | Decenas de MB | no aplica | MIT | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa con alternativas; la comparación anterior se limita a idioma, tamaño y licencia.

## Limitaciones y advertencias

- Los estilos no son emociones actuadas: son multiplicadores fijos de tono, volumen y velocidad, por lo que la expresividad es limitada y predecible.
- Los eventos (`ketahu`, `hela`, `nangis`, `tercungap`) insertan clips pregrabados, no sonido generado de forma condicional al contexto.
- Solo admite malayo; no hay soporte multilingüe.
- No se han publicado métricas de calidad (CER, MOS) para esta variante, lo que impide estimar su fidelidad antes de probarla.
- Riesgo de alucinación no aplica en el sentido textual, pero sí de pronunciación incorrecta o artefactos en palabras fuera del dominio de entrenamiento.
- La model card pide indicar explícitamente que la voz es sintética cuando se use el audio generado.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y de aviso de cambios.
- El repositorio figura con 0,0 GB de tamaño y 46 descargas, lo que sugiere un proyecto muy reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-expression-0.2
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
