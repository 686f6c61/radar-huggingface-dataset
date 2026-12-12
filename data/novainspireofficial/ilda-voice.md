# novainspireofficial/ilda-voice

## Resumen

ilda-voice es un repositorio de pesos de síntesis de voz (text-to-speech) empaquetados en formato ONNX para su uso offline dentro de la aplicación ilda. No se trata de un modelo entrenado por el autor del repositorio, sino de una recopilación de conversiones de los modelos Pocket TTS desarrollados por Kyutai, organizadas en una carpeta por idioma: inglés, portugués, español, alemán e italiano. El pipeline declarado en Hugging Face es text-to-speech y la librería asociada es pocket-tts.

El modelo inglés es una destilación de 18 millones de parámetros (denominada `english_18m_refl_2026-10`) de unos 35 MB, mientras que las variantes de portugués, español, alemán e italiano son modelos de 100 millones de parámetros de aproximadamente 120 MB cada una. Todos los grafos están exportados a ONNX en int8 para el modelo de lenguaje principal, lo que reduce el peso y permite ejecución en dispositivos modestos, incluidos teléfonos.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de TTS multilingüe de pequeño tamaño y licencia permisiva (CC BY 4.0); por otro, aclara que el repositorio es una conversión de formato de pesos ajenos, con créditos explícitos a Kyutai y a los autores de las conversiones (Maxime Vidal y KevinAHM), y con la restricción de uso de Kyutai sobre la imitación de voces reales sin consentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de Kyutai: condicionador de texto, modelo de lenguaje de flujo (flow LM), cabeza de flujo (flow head) y decodificador Mimi; grafos ONNX |
| Parametros totales | 18M (inglés) y 100M (portugués, español, alemán, italiano) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 en `flow_lm_main.onnx`; el resto de grafos en el formato exportado por el conversor (no se detalla) |
| Idiomas soportados | inglés, portugués, español, alemán, italiano |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`text_conditioner.onnx`, `flow_lm_main.onnx`, `flow_lm_flow.onnx`, `mimi_decoder.onnx`), tokenizador SentencePiece (`tokenizer.model`), metadatos `bundle.json` y voz `frog.voice` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: distribuye los pesos de Pocket TTS de Kyutai convertidos a ONNX. La arquitectura subyacente es la de Pocket TTS, un sistema de síntesis de voz que combina un condicionador de texto que transforma tokens en embeddings, un modelo de lenguaje de flujo que genera latentes acústicos, una cabeza de flujo y el decodificador Mimi, que convierte esos latentes en audio a 24 kHz. El tokenizador es SentencePiece y cada carpeta incluye un `bundle.json` con la descripción de grafos, estados y ajustes.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se documentan en la información disponible. Sí se indica que la variante inglesa es una destilación de 18M de parámetros y que las variantes de portugués, español, alemán e italiano son modelos de 100M. La innovación técnica relevante es la exportación a ONNX con el modelo de lenguaje en int8 y, en las variantes de 100M, con la longitud de caché dejada abierta (solo cambian las formas, no la salida), lo que facilita el despliegue en entornos con recursos limitados y sin conexión.

## Capacidades

- Síntesis de voz a partir de texto en inglés, portugués, español, alemán e italiano, con un modelo independiente por idioma.
- Generación de audio a 24 kHz mediante el decodificador Mimi.
- Ejecución totalmente offline: los grafos ONNX no requieren servicios externos ni conexión de red.
- Inclusión de una voz original de mascota (`frog.voice`) empaquetada con cada modelo, pensada para la aplicación ilda.
- Modelo ligero (18M y 100M de parámetros) apto para dispositivos con poca memoria.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento; el modelo es exclusivamente de texto a voz.
- No se documenta capacidad de clonación de voz a partir de muestras del usuario.

## Casos de uso

- Lectura de notificaciones y mensajes en una aplicación móvil: el modelo inglés de 18M y 35 MB puede integrarse en la app para leer en voz alta mensajes entrantes sin conexión, con un consumo de almacenamiento mínimo.
- Asistente de voz multilingüe en el teléfono: las variantes de 100M permiten atender a usuarios en español, portugués, alemán o italiano con un modelo por idioma, seleccionable según la configuración regional del dispositivo.
- Accesibilidad para personas con discapacidad visual: la síntesis offline garantiza que la lectura de pantalla funcione en entornos sin cobertura o con conectividad intermitente.
- Aprendizaje de idiomas: reproducción de frases y vocabulario en cinco idiomas con una voz consistente y sin depender de servicios en la nube, útil en aplicaciones educativas.
- Integración en sistemas embebidos o de bajo consumo: al estar en ONNX int8 y con modelos de 35 a 120 MB, puede ejecutarse en dispositivos con recursos limitados donde un TTS en la nube no es viable.
- Prototipado de interfaces de voz: los grafos ONNX y el `bundle.json` permiten a un desarrollador montar un pipeline de TTS local para probar interacciones conversacionales antes de pasar a producción.
- Uso en aplicaciones de navegación o conducción: la síntesis local evita la latencia de red y permite dar indicaciones por voz en tiempo real con el modelo del idioma correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (35 MB para el inglés y 120 MB por idioma para el resto) el modelo cabe holgadamente en memoria de cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente, incluidas RTX 3060, RTX 4090 o GPUs integradas.
- Cabe en GPU consumer: sí, en todas las gamas actuales; también es viable en CPU y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime es la vía natural al estar los pesos en formato ONNX; la librería pocket-tts es la referencia del ecosistema. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Contexto |
|---|---|---|---|---|---|
| ilda-voice (Pocket TTS) | 18M / 100M | en, pt, es, de, it | ONNX | CC BY 4.0 | no disponible |
| Pocket TTS original (Kyutai) | 18M / 100M | según variante | pesos originales | CC BY 4.0 | no disponible |
| maxime/pocket-tts-18m-onnx | 18M | inglés | ONNX | CC BY 4.0 | no disponible |
| KevinAHM/pocket-tts-onnx | 100M | pt, es, de, it | ONNX | CC BY 4.0 | no disponible |

La comparativa se limita a las conversiones de las que deriva este repositorio, ya que no se dispone de datos de benchmarks ni de especificaciones de otros sistemas TTS en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una conversión de formato de pesos de Kyutai; no aporta mejoras de calidad ni de entrenamiento respecto a los modelos originales.
- La licencia CC BY 4.0 exige atribución a Kyutai y a los autores de las conversiones (Maxime Vidal y KevinAHM) en cualquier uso o redistribución.
- Kyutai prohíbe usar Pocket TTS para imitar la voz de una persona real sin su consentimiento; esta restricción debe respetarse en producción.
- Al ser modelos pequeños (18M y 100M), la calidad de síntesis y la naturalidad pueden ser inferiores a la de sistemas TTS de mayor tamaño; no se aportan métricas que lo cuantifiquen.
- Cada idioma requiere cargar su propio modelo; no hay un único modelo multilingüe.
- No se documentan sesgos concretos, pero al ser modelos entrenados por terceros pueden heredar sesgos de sus datos de entrenamiento, no detallados.
- No se dispone de información sobre el comportamiento en textos largos, números, siglas o dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/novainspireofficial/ilda-voice
- Pocket TTS de Kyutai (repositorio): https://github.com/kyutai-labs/pocket-tts
- Conversión ONNX del inglés de Maxime Vidal: https://huggingface.co/maxime/pocket-tts-18m-onnx
- Conversión ONNX multilingüe de KevinAHM: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
