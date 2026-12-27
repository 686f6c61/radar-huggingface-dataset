# TobiasLogic/cagliostro-v4-phaseB-ckpts

## Resumen

Cagliostro v4 phaseB ckpts es un repositorio de checkpoints de investigación publicados por el usuario TobiasLogic en Hugging Face. Se trata de una colección de pesos intermedios (checkpoints) de un modelo de lenguaje de categoría small-language-model, tal y como indican sus etiquetas, orientada a experimentación y no a un lanzamiento final de producto. El repositorio está bajo licencia Apache 2.0 y tiene acceso restringido (gated), por lo que requiere aceptar condiciones antes de descargar.

El interés del repositorio reside en su naturaleza de material de investigación: reúne checkpoints de la fase B del entrenamiento del modelo Cagliostro v4, lo que permite a investigadores analizar la evolución del entrenamiento, reanudar experimentos o realizar fine-tuning desde puntos intermedios. El tamaño del repositorio es de 129,8 GB, lo que sugiere checkpoints de un modelo de escala media con múltiples puntos de guardado, aunque la distribución exacta por checkpoint no está detallada en la información disponible.

No se dispone de datos públicos sobre arquitectura, número de parámetros, longitud de contexto, idiomas de entrenamiento ni resultados de benchmarks. Toda la documentación técnica deberá consultarse en la model card del repositorio en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo checkpoints de investigación) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (tamaño del repo: 129,8 GB) |

## Arquitectura y entrenamiento

No hay información pública en la documentación proporcionada sobre la arquitectura del modelo (transformer, MoE, SSM o híbrida), el número de parámetros ni la composición del dataset de entrenamiento. Las etiquetas del repositorio lo clasifican como `small-language-model` y `research-checkpoints`, y la nomenclatura `phaseB` sugiere una fase intermedia de un plan de entrenamiento multi-fase, aunque esta interpretación no está confirmada por documentación técnica.

Tampoco se ha detallado el uso de técnicas de alineación (RLHF, DPO), datos de instrucción ni innovaciones técnicas como decodificación especulativa o atención lineal. La información debe verificarse en la model card del repositorio antes de cualquier uso.

## Capacidades

- Generación de texto: capacidades presumibles por su categoría de modelo de lenguaje, pero sin especificaciones verificadas en la información disponible.
- Razonamiento, código y matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Análisis de la dinámica de entrenamiento: investigadores pueden comparar checkpoints de la fase B para estudiar la estabilidad de la pérdida, la formación de capacidades y el sobreajuste a lo largo del entrenamiento.
- Reanudación de experimentos: el repositorio permite continuar el entrenamiento desde un punto intermedio sin repetir cómputo previo, útil en entornos de investigación con presupuesto limitado.
- Fine-tuning desde checkpoints intermedios: los checkpoints pueden servir como inicialización para experimentos de ajuste con datasets específicos, evaluando si un checkpoint temprano generaliza mejor en dominios concretos.
- Estudios de representación interna: la disponibilidad de múltiples puntos de guardado facilita el análisis de embeddings y activaciones por capa a lo largo del tiempo de entrenamiento.
- Reproducibilidad de experimentos: al publicar con licencia Apache 2.0 y acceso controlado, el repositorio permite reproducir resultados de la línea de investigación Cagliostro v4.
- Material docente: los checkpoints intermedios son útiles para demostraciones sobre cómo evoluciona un modelo de lenguaje durante el entrenamiento en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 129,8 GB en total, correspondientes presumiblemente a varios checkpoints; el tamaño de un checkpoint individual no está especificado.
- VRAM estimada: no disponible (depende del número de parámetros y de la precisión de los pesos, ambos desconocidos).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al tratarse de checkpoints de investigación no se garantiza su compatibilidad directa con estos motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no permite identificar modelos comparables de la misma categoría ni el tamaño exacto del modelo, por lo que no es posible construir una comparativa fiable.

## Limitaciones y advertencias

- Es un repositorio de checkpoints de investigación, no un modelo final afinado para producción: no cabe esperar comportamiento estable ni alineado con instrucciones.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado; al ser checkpoints intermedios de entrenamiento, la probabilidad de salidas incoherentes o incompletas es alta.
- Idiomas y contexto: no declarados; no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Acceso restringido: la descarga requiere aceptar condiciones en Hugging Face, por lo que el acceso está controlado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar la model card para condiciones adicionales del autor.
- Tamaño de descarga elevado (129,8 GB), que exige capacidad de almacenamiento y ancho de banda significativos.
- No existe confirmación de que los pesos estén en formatos estándar (safetensors, GGUF); verificar antes de integrar en pipelines de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TobiasLogic/cagliostro-v4-phaseB-ckpts
