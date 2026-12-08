# pacer12321/F2Edit

## Resumen

F²Edit es un adaptador LoRA para edición de vídeo en streaming sobre el modelo base MiniMax-H3. Lo desarrollan Zhonghao Dai, Yunfeng Wu y Songhua Liu, y resuelve un problema concreto: editar un vídeo conforme llega el flujo de fotogramas, siguiendo una instrucción de texto, en lugar de procesar el clip completo de forma offline. El repositorio publicado contiene únicamente los pesos del adaptador (1,3 GB en `f2edit.pt`), no un modelo autónomo.

Técnicamente, F²Edit combina un LoRA de rango 64 sobre las proyecciones de atención, una cabeza de predicción de región de edición y el ajuste fino de las compuertas y la rama de atención lineal del backbone. La inferencia en streaming no utiliza la rama de atención lineal. Los pesos se ejecutan sobre MiniMax-H3 Ref2VA, los pesos de ocho pasos de OpenVDN y el LoRA de streaming RAVEN.

Su relevancia es doble: por un lado, ataca la edición de vídeo en tiempo real, un régimen con requisitos de latencia y memoria mucho más estrictos que la edición offline; por otro, el autor advierte de que el código público no se ha ejecutado todavía con los pesos completos en GPU, solo se ha comparado con los scripts originales en CPU usando un modelo aleatorio pequeño. El modelo se desarrolló para dos A100 de 80 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64) sobre proyecciones de atención de MiniMax-H3, más cabeza de región de edición y ajuste de compuertas y rama de atención lineal |
| Parámetros totales | no disponible (el adaptador ocupa 1,3 GB en `f2edit.pt`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (excluye la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos de América) |
| Formato de pesos | `.pt` (PyTorch) |
| Modelo base | MiniMaxAI/MiniMax-H3 (Ref2VA) |
| Dependencias adicionales | Pesos de ocho pasos de OpenVDN y LoRA de streaming RAVEN |
| Pipeline | video-to-video |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

F²Edit no es un transformer completo, sino un conjunto de pesos adaptadores sobre MiniMax-H3. La pieza central es un LoRA de rango 64 aplicado a las proyecciones de atención del backbone, acompañado de una cabeza específica que predice la región del fotograma que debe editarse y del ajuste fino de las compuertas y de la rama de atención lineal del modelo base. Según la model card, la ruta de streaming prescinde de la rama de atención lineal, lo que sugiere que esa rama se ajusta para otras rutas de ejecución y no para el modo en tiempo real.

El entrenamiento se orienta a la edición incremental: el modelo recibe fotogramas conforme llegan y aplica una instrucción de texto, en lugar de esperar al vídeo completo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificación especulativa.

## Capacidades

- Edición de vídeo guiada por instrucción de texto (video-to-video), aplicando cambios locales sobre el flujo de entrada.
- Procesamiento en streaming: edita el vídeo mientras se recibe, sin requerir el clip completo.
- Predicción de región de edición mediante una cabeza dedicada, lo que permite localizar espacialmente el cambio solicitado.
- Integración con el pipeline de MiniMax-H3 Ref2VA y con los pesos de ocho pasos de OpenVDN y el LoRA RAVEN.
- Soporte de instrucciones en lenguaje natural del tipo "cierra la tapa del portátil para que la pantalla deje de verse".
- Capacidades multilingües: no disponibles.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles.
- Modo thinking, visión o audio más allá del propio vídeo: no disponibles.

## Casos de uso

- Edición de vídeo en directo para retransmisiones: el adaptador puede aplicarse sobre el flujo de entrada para modificar elementos concretos (por ejemplo, ocultar una pantalla o un objeto) mientras el vídeo se emite, gracias a su naturaleza de streaming.
- Postproducción rápida de clips largos: al procesar el vídeo conforme llega, se reduce la necesidad de almacenar el clip completo antes de editarlo, lo que encaja en pipelines con recursos de memoria limitados.
- Prototipado de efectos de edición instruccionales: investigadores pueden probar instrucciones textuales sobre vídeo y evaluar la cabeza de región de edición sin entrenar un modelo desde cero, reutilizando los pesos de MiniMax-H3.
- Anonimización o censura selectiva en flujos de vigilancia o grabación: la predicción de región permite limitar la edición a zonas concretas del fotograma, útil para ocultar información sensible en tiempo real.
- Generación de variantes editadas para conjuntos de datos de vídeo: se pueden producir versiones modificadas de clips para aumentar datasets de entrenamiento o evaluación de modelos de vídeo.
- Investigación en edición de vídeo eficiente: sirve como referencia para estudiar cómo un LoRA de rango 64 y una cabeza de región afectan al coste computacional de la edición en streaming frente a enfoques offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador se desarrolló para dos GPU A100 de 80 GB cada una; ese es el entorno de referencia declarado por los autores.
- VRAM estimada para inferencia: no disponible de forma desagregada; depende del modelo base MiniMax-H3, de los pesos de ocho pasos de OpenVDN y del LoRA RAVEN, además de F²Edit.
- GPU recomendadas: A100 80 GB (entorno de desarrollo). No se indica compatibilidad con otras GPU.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del adaptador (1,3 GB) es pequeño, pero el modelo base y las dependencias condicionan el requisito real.
- Opciones de despliegue: el repositorio de código indica `edit.py` con descarga previa vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor señala que el código público no se ha ejecutado con los pesos completos en GPU, solo se ha comparado en CPU con un modelo aleatorio pequeño.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de edición de vídeo en streaming con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Los pesos no constituyen un modelo completo: requieren MiniMax-H3 Ref2VA, los pesos de ocho pasos de OpenVDN y el LoRA de streaming RAVEN.
- El código público es una versión limpiada de los scripts del paper y no se ha ejecutado con los pesos completos en GPU; solo se validó en CPU con un modelo aleatorio pequeño. La reproducibilidad en producción no está garantizada.
- Licencia restrictiva: la MiniMax H3 Community License Agreement excluye expresamente la Unión Europea, el Reino Unido, la República de Corea y los Estados Unidos de América. Debe leerse antes de su descarga y uso.
- Riesgo de representación engañosa de personas: los autores advierten de que los vídeos editados pueden tergiversar a las personas y piden etiquetarlos como editados.
- Idiomas soportados no documentados.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto.
- La rama de atención lineal no se usa en streaming, lo que limita las rutas de ejecución documentadas.
- No hay datos de latencia ni de throughput, pese a que el objetivo declarado es la edición en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/pacer12321/F2Edit
- Página del proyecto: https://pacer12321.github.io/F2Edit/
- Código: https://github.com/pacer12321/F2Edit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: LICENSE (incluida en el repositorio de Hugging Face)
