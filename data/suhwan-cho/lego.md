# suhwan-cho/lego

## Resumen

LEGO (Lifting-Free Approach for Exocentric-to-Egocentric Video Generation) es un método de investigación para generar vídeo en primera persona (egocéntrico) a partir de un único vídeo grabado en tercera persona (excéntrico). Lo desarrolla un equipo de cinco autores encabezado por Suhwan Cho, y se distribuye con licencia MIT desde el repositorio de Hugging Face `suhwan-cho/lego`. El problema que aborda es la conversión de perspectiva en vídeo: dado un vídeo de una escena con una persona visible, producir lo que esa persona vería desde su punto de vista.

La innovación central es que evita el proceso habitual de "lifting": no estima profundidad ni construye una nube de puntos 3D intermedia para reproyectar la escena. Esto simplifica el pipeline y elimina una fuente importante de errores acumulados. El trabajo se publica como preprint en arXiv (2610.12442) y cuenta con página de proyecto y repositorio de código públicos.

Es relevante ahora porque la generación de vídeo egocéntrico tiene aplicaciones directas en robótica, aprendizaje por imitación y análisis de comportamiento, donde disponer de datos en primera persona es caro. Sin embargo, en el momento de redactar esta ficha **los pesos del modelo no están publicados**: la model card indica explícitamente "Coming soon". No se dispone de arquitectura, número de parámetros, contexto ni datos de entrenamiento detallados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos no publicados; "coming soon") |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. La model card solo describe el enfoque de alto nivel: un método "lifting-free" que, a partir de un vídeo excéntrico, genera el vídeo egocéntrico correspondiente sin estimar profundidad ni construir una nube de puntos. Se desconoce si se trata de un modelo de difusión de vídeo, un transformer autorregresivo sobre tokens de vídeo u otra familia.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la propia eliminación del paso de lifting. No se han publicado resultados de benchmarks en la información disponible.

## Capacidades

- Generación de vídeo egocéntrico a partir de un vídeo excéntrico de entrada.
- Novel view synthesis en el dominio del vídeo (síntesis de una nueva vista desde la perspectiva del sujeto).
- Conversión de perspectiva sin estimación de profundidad ni reconstrucción 3D explícita.
- Aplicable a escenas con una persona visible cuyo punto de vista se quiere reconstruir.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- **Robótica y aprendizaje por imitación**: convertir demostraciones grabadas en tercera persona en trayectorias egocéntricas para entrenar políticas de manipulación, sin necesidad de un rig de cámara en la cabeza del operador.
- **Análisis de comportamiento en vídeo**: reconstruir qué ve un sujeto en un vídeo de vigilancia o de estudio para analizar atención y toma de decisiones.
- **Generación de datos sintéticos para datasets egocéntricos**: ampliar corpus de primera persona (por ejemplo, para modelos de asistencia en gafas inteligentes) a partir de vídeos ya existentes en tercera persona.
- **Producción audiovisual y realidad virtual**: crear tomas subjetivas a partir de material rodado en plano general, útil en narrativa inmersiva o experiencias de VR.
- **Entrenamiento de asistentes de navegación**: generar vistas subjetivas de un entorno para validar sistemas de guiado visual antes de desplegarlos con hardware real.
- **Investigación en percepción egocéntrica**: disponer de pares excéntrico/egocéntrico alineados para estudiar correspondencia de vistas y evaluación de modelos de síntesis.
- **Simulación y previsualización**: previsualizar el punto de vista de un actor o personaje en un set virtual a partir de metraje existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se conocen parámetros ni arquitectura).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (los pesos no están publicados).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre parámetros, contexto o rendimiento del modelo, ni de alternativas concretas documentadas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- **Pesos no publicados**: la model card indica "Coming soon"; no es posible ejecutar el modelo actualmente.
- **Falta de especificaciones**: sin arquitectura, parámetros ni contexto documentados, no se puede evaluar su viabilidad en producción.
- **Sesgos conocidos**: no disponible.
- **Riesgo de alucinación**: no disponible; en generación de vídeo el riesgo análogo sería la invención de contenido no presente en la escena de entrada, pero no hay evidencia documentada.
- **Limitaciones de contexto o idioma**: no disponible.
- **Licencia**: MIT, permisiva para uso comercial, pero conviene verificar las condiciones de los pesos y del código una vez se publiquen.
- **Madurez**: se trata de un preprint de investigación (arXiv 2610.12442) sin validación independiente conocida en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/suhwan-cho/lego
- Paper (arXiv): https://arxiv.org/abs/2610.12442
- Página del proyecto: https://suhwan-cho.github.io/LEGO/
- Código: https://github.com/suhwan-cho/LEGO
