# Quantumbraid/nsfw.qwen.2.1.18000.step

## Resumen

`Quantumbraid/nsfw.qwen.2.1.18000.step` es un adaptador LoRA para generación de imágenes publicado por el usuario Quantumbraid sobre el modelo base `Qwen/Qwen-Image-2.1`. El repositorio contiene exclusivamente los pesos del adaptador (2,7 GB), no un modelo completo, y su propósito declarado es la generación de contenido para adultos sin censura, con etiquetas que cubren figuras femeninas, masculinas y transgénero. Se trata de un fine-tune de la familia Qwen-Image, el modelo de difusión texto-a-imagen de Alibaba, orientado a eliminar las restricciones de seguridad del modelo original.

La relevancia de esta ficha es limitada desde el punto de vista técnico: no hay documentación de entrenamiento, no se especifican hiperparámetros del LoRA (rango, alpha, capas objetivo), no se declara licencia y el repositorio no tiene descargas ni interacciones en el momento de la consulta. La model card es prácticamente vacía y se limita a metadatos YAML. Cualquier evaluación rigurosa de calidad, sesgos o rendimiento es imposible con la información disponible.

El modelo se publica bajo la etiqueta `not-for-all-audiences` y está pensado para entornos controlados de generación de imágenes para adultos. Su uso comercial, redistribución y despliegue en producción plantean incertidumbres legales y éticas que se detallan en la sección de limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusión texto-a-imagen (base Qwen-Image-2.1); detalles del adaptador no disponibles |
| Parámetros totales | no disponible (repo de 2,7 GB; tamaño del adaptador no desglosado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene 2,7 GB de pesos; formato concreto no declarado) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) pensado para inyectarse sobre el modelo base `Qwen/Qwen-Image-2.1`, un modelo de difusión para generación de imágenes a partir de texto. No se dispone de información sobre el rango del LoRA, el valor de alpha, las capas objetivo (atención, MLP o proyecciones específicas del UNet/DiT), la resolución de entrenamiento ni el número de pasos. El nombre del repositorio sugiere 18.000 pasos de entrenamiento, pero esto es una inferencia a partir del identificador y no un dato confirmado por el autor.

No hay información sobre el dataset de entrenamiento, la composición de las imágenes, el uso de regularización, técnicas de captions, ni si se empleó algún método de mitigación de olvido catastrófico. Tampoco se documenta si el adaptador se entrenó con DreamBooth, fine-tuning estándar de LoRA o alguna variante específica para modelos de difusión. La ausencia total de documentación impide reproducir el entrenamiento o auditar su procedencia.

## Capacidades

- Generación de imágenes texto-a-imagen para contenido para adultos (NSFW), según las etiquetas del autor.
- Representación de figuras femeninas, masculinas y transgénero, de acuerdo con los tags declarados.
- Funciona únicamente como adaptador: requiere cargar el modelo base `Qwen/Qwen-Image-2.1` para generar imágenes.
- No se documentan capacidades de edición de imagen, inpainting, control de pose, tool calling, agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingües; los prompts se procesarán con el codificador de texto del modelo base.
- No se documenta ningún modo especial (thinking, visión, audio) más allá de la generación de imágenes.

## Casos de uso

- Generación de ilustraciones para adultos en entornos privados: el adaptador permite producir imágenes NSFW con el modelo base Qwen-Image-2.1, útil para proyectos personales de ilustración erótica donde el usuario controla el contenido.
- Prototipado de pipelines de generación de contenido para plataformas de suscripción para adultos: se puede integrar en un servicio de generación de imágenes siempre que se cumplan los requisitos legales de verificación de edad y consentimiento.
- Investigación sobre alineación y seguridad en modelos de difusión: permite estudiar cómo un LoRA sin censura modifica el comportamiento del modelo base y qué salvaguardas se pierden, en un entorno de laboratorio controlado.
- Creación de datasets sintéticos de imágenes para adultos con fines de investigación en visión por computador (detección de contenido, moderación automática), asumiendo las obligaciones éticas y legales correspondientes.
- Pruebas de robustez de filtros NSFW: generar imágenes con el adaptador para evaluar la eficacia de clasificadores de contenido y sistemas de moderación.
- Fine-tuning adicional sobre el adaptador para estilos artísticos concretos: al ser un LoRA, puede combinarse con otros adaptadores o continuar su entrenamiento para un estilo específico, siempre que la licencia del modelo base lo permita (la del adaptador no está declarada).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen-Image-2.1, no del adaptador. El adaptador añade 2,7 GB de pesos que se suman a los del base; no se dispone de cifras exactas del base en esta ficha.
- GPU recomendadas: no disponible. Para modelos de difusión de gran tamaño se suele requerir GPU con 16-24 GB de VRAM o más, pero no hay confirmación para este caso.
- ¿Cabe en GPU de consumo? No disponible. El adaptador por sí solo no es suficiente; el modelo base condiciona el requisito.
- Opciones de despliegue: no disponible. Al ser un LoRA, requeriría el pipeline de difusión del modelo base (por ejemplo, Diffusers) más la carga del adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a LLM, no a difusión).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA NSFW comparables sobre Qwen-Image-2.1 ni alternativas documentadas con especificaciones verificables. Cualquier comparación sería especulativa.

## Limitaciones y advertencias

- Contenido para adultos: el modelo está diseñado explícitamente para generar material NSFW; su uso requiere verificación de edad y cumplimiento normativo en la jurisdicción correspondiente.
- Licencia no declarada: no se especifica la licencia del adaptador, lo que impide determinar si se permite uso comercial, redistribución o modificación. El modelo base Qwen-Image-2.1 tiene su propia licencia, que también aplica.
- Sin documentación de entrenamiento: no se puede auditar el dataset, los hiperparámetros ni las técnicas empleadas, lo que impide evaluar sesgos, calidad o reproducibilidad.
- Riesgo de alucinación visual y artefactos: al ser un LoRA sobre un modelo de difusión, puede producir anatomías incorrectas, artefactos y resultados inconsistentes, especialmente en poses complejas.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden identificar sesgos de género, etnia, cuerpo o edad en las imágenes generadas.
- Posible olvido catastrófico: el fine-tuning NSFW puede degradar la capacidad del modelo base para generar contenido no adulto; no se documenta ninguna mitigación.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- Riesgo legal y de reputación: el despliegue en producción de contenido NSFW generado por IA conlleva obligaciones de consentimiento, derechos de imagen y moderación que deben evaluarse cuidadosamente.
- Idiomas no declarados: no se especifica qué idiomas acepta el codificador de texto del pipeline; los prompts en castellano pueden funcionar peor que en inglés si el base no está entrenado para ello.

## Enlaces

- Hugging Face: https://huggingface.co/Quantumbraid/nsfw.qwen.2.1.18000.step
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
