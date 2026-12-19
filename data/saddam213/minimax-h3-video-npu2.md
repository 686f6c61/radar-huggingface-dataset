# saddam213/MiniMax-H3-Video-NPU2

## Resumen

MiniMax-H3-Video-NPU2 es una conversión del modelo de generación de vídeo MiniMax-H3 (en su variante ClipProj 4B) para ejecutarse sobre las NPU AMD XDNA2 integradas en los procesadores Ryzen AI 300 y posteriores. El repositorio, publicado por el usuario saddam213, no contiene un modelo nuevo ni reentrenado: empaqueta los pesos originales en los formatos de bloque que leen los kernels de la NPU, junto con los pesos del codificador de texto y del decodificador que operan a su lado.

La relevancia de esta ficha es acotada pero útil: permite ejecutar generación texto-a-vídeo en hardware de consumo con NPU integrada, sin GPU dedicada, mediante el paquete .NET `TensorStack.FastFlowLM`. El repositorio ocupa 39,1 GB repartidos en 10 ficheros y depende por completo del runtime citado; no funciona en otros motores de inferencia.

Conviene señalar desde el principio que la licencia heredada del modelo original (MiniMax H3 Community License Agreement) no concede derechos en Estados Unidos, la Unión Europea, el Reino Unido ni Corea del Sur sin aprobación expresa de MiniMax, lo que condiciona seriamente su uso comercial en España.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (conversión de MiniMax-H3 ClipProj 4B; arquitectura del original no detallada en la información disponible) |
| Parámetros totales | 4B (según la denominación "ClipProj 4B" del repositorio) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos reempaquetados en formatos de bloque para kernels NPU XDNA2 (no se detallan niveles de bits) |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-community-license-agreement (licencia de comunidad de MiniMax H3) |
| Formato de pesos | ficheros de pesos propios del runtime TensorStack.FastFlowLM, más `model.config` y tokenizer |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original MiniMax-H3 en la documentación proporcionada. La model card indica únicamente que se trata de una conversión de pesos: los tensores se reempaquetan en los formatos de bloque que leen los kernels de la NPU AMD XDNA2, e incluye los pesos del codificador de texto y del decodificador necesarios para la inferencia. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF, DPO).

El modelo base declarado es una combinación de tres repositorios: MiniMaxAI/MiniMax-H3, lightx2v/Minimax-h3-Turbo y NicoLab28/ClipProj-MiniMax-H3. La relación con el modelo base es "quantized". No se documenta ninguna innovación técnica propia más allá del reempaquetado para NPU.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según indica la model card.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI 300 series y posteriores) mediante `TensorStack.FastFlowLM`.
- Incluye codificador de texto y decodificador empaquetados en el mismo repositorio.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Generación de vídeo en portátiles con Ryzen AI 300: el modelo se ejecuta en la NPU integrada, lo que permite crear clips de vídeo a partir de prompts de texto sin GPU dedicada, útil en entornos de demostración y prototipado sobre hardware portátil.
- Prototipado de pipelines texto-a-vídeo en .NET: al integrarse mediante el paquete `TensorStack.FastFlowLM`, encaja en aplicaciones de escritorio o servicios .NET que necesiten generación de vídeo local sin depender de APIs en la nube.
- Evaluación de modelos de vídeo en entornos con restricciones de privacidad: al ejecutarse localmente en la NPU, los prompts y el contenido generado no salen del dispositivo, lo que resulta adecuado para pruebas con material sensible.
- Investigación sobre aceleración en NPU: el repositorio sirve como referencia para estudiar cómo se reempaquetan pesos de modelos de difusión de vídeo en formatos de bloque para XDNA2.
- Educación y experimentación: permite a desarrolladores familiarizarse con la inferencia de modelos de vídeo en hardware AMD sin adquirir GPU de gama alta.
- Integración en flujos de creación de contenido de baja escala: generación de clips cortos para maquetas, storyboards o pruebas de concepto en un equipo de escritorio con NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD XDNA2 integrada en procesadores Ryzen AI 300 series o posteriores (requisito explícito de la conversión).
- VRAM estimada: no disponible (la ejecución es sobre NPU, no sobre GPU; el repositorio ocupa 39,1 GB en disco).
- GPU recomendadas: no aplica; el modelo no está pensado para GPU y no funciona en otros runtimes.
- Compatibilidad con GPU de consumo: no disponible; la model card indica que no se ejecuta en otros motores distintos de `TensorStack.FastFlowLM`.
- Opciones de despliegue: exclusivamente `TensorStack.FastFlowLM` (.NET), configurando la carpeta del repositorio como `FastFlowLMOptions.ModelPath`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de los modelos base (MiniMaxAI/MiniMax-H3, lightx2v/Minimax-h3-Turbo, NicoLab28/ClipProj-MiniMax-H3) que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia restrictiva: la MiniMax H3 Community License Agreement no concede derechos en Estados Unidos, la Unión Europea, el Reino Unido ni Corea del Sur sin aprobación de MiniMax. En España (UE) esto bloquea el uso comercial sin autorización expresa.
- Dependencia total del runtime: el modelo solo funciona con `TensorStack.FastFlowLM`; no es portable a vLLM, llama.cpp, Ollama, TGI ni otros motores.
- Es una conversión, no un modelo nuevo: no hay mejoras de calidad respecto al original; todos los derechos pertenecen a los autores originales.
- Requiere hardware específico: NPU AMD XDNA2 (Ryzen AI 300 o superior); no se ejecuta en GPU ni en CPU convencional.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto; deben asumirse las del modelo original, no documentadas aquí.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de funcionamiento ni soporte.
- Tamaño de 39,1 GB en disco: requiere espacio de almacenamiento considerable y tiempos de carga elevados en equipos portátiles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/saddam213/MiniMax-H3-Video-NPU2
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base lightx2v/Minimax-h3-Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- Modelo base NicoLab28/ClipProj-MiniMax-H3: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
