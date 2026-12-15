# TechnoBaptist/UniRig

## Resumen

UniRig es un framework de rigging esquelético automático para modelos 3D desarrollado por la Universidad de Tsinghua y Tripo (VAST AI Research). El objetivo es eliminar el cuello de botella que supone el rigging manual en pipelines de animación 3D, generando jerarquías de esqueleto y pesos de skinning de alta calidad para mallas muy diversas: humanos, animales, personajes ficticios e incluso estructuras inorgánicas.

Esta release de Hugging Face contiene únicamente el componente de predicción de esqueleto del framework, entrenado sobre el dataset Articulation-XL2.0. El modelo combina un codificador de forma que procesa la malla como nube de puntos con un transformer basado en OPT que predice de forma autorregresiva una secuencia de tokens que codifica la estructura jerárquica del esqueleto y las coordenadas de las articulaciones.

Es relevante porque el rigging automático sigue siendo un problema abierto en gráficos por computador: la mayoría de enfoques previos están especializados en una categoría de malla (humanoides, cuadrúpedos), mientras que UniRig aspira a un modelo único para dominios diversos. El repositorio ocupa 11,5 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de forma (nube de puntos) + transformer autorregresivo basado en OPT |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseño en dos etapas dentro del pipeline de UniRig. Primero, un codificador de forma procesa la malla de entrada representada como nube de puntos para extraer características geométricas. Después, un transformer basado en OPT predice autorregresivamente una secuencia de tokens que representa la estructura del esqueleto. La pieza técnica clave es la tokenización del árbol de esqueleto, un método descrito en el paper que codifica de forma eficiente tanto la jerarquía como las coordenadas de las articulaciones en una secuencia apta para el transformer.

El checkpoint publicado está entrenado específicamente sobre el dataset Articulation-XL2.0. Los modelos de predicción de pesos de skinning y los checkpoints entrenados sobre Rig-XL y VRoid (que corresponden a los resultados completos del paper) se publicarán por separado más adelante. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el modelo no es de lenguaje, por lo que estas técnicas no son directamente aplicables.

## Capacidades

- Predicción autorregresiva de jerarquías de esqueleto topológicamente válidas a partir de una malla 3D.
- Generación de coordenadas de articulaciones codificadas en la secuencia de tokens del esqueleto.
- Generalización a categorías diversas de mallas: humanos, animales, personajes ficticios y estructuras inorgánicas.
- Actúa como primera etapa del pipeline UniRig; la salida alimenta el modelo de predicción de pesos de skinning (pendiente de publicación).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No incluye visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Rigging automático de personajes en pipelines de animación: el modelo genera el esqueleto de una malla de personaje sin intervención manual, reduciendo el tiempo de preparación de assets antes de la fase de animación.
- Prototipado rápido de assets 3D: en estudios pequeños o proyectos indie, permite obtener un esqueleto funcional en segundos para validar una idea antes de invertir en rigging manual.
- Generación de esqueletos para mallas procedentes de generadores text-to-3D: las mallas sintéticas suelen carecer de rigging; UniRig aporta la jerarquía necesaria para animarlas.
- Preprocesado para datasets de animación: permite riggear de forma masiva mallas de un corpus para construir datasets de movimiento o entrenar modelos posteriores de skinning.
- Integración en herramientas de DCC mediante el repositorio de código: el checkpoint puede invocarse desde scripts que automaticen la importación de mallas y la exportación de esqueletos a formatos de animación.
- Investigación en rigging automático: sirve como baseline reproducible sobre Articulation-XL2.0 para comparar nuevos métodos de tokenización de esqueletos o codificadores de forma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el autor indica que se requiere una GPU con CUDA y más de 8 GB de VRAM para la inferencia.
- GPU recomendadas: no disponible; el requisito declarado es CUDA-capable GPU (>8 GB VRAM), lo que incluye tarjetas consumer como RTX 3060 12 GB, RTX 4070 o superiores.
- Cabe en GPU consumer: sí, según el requisito de más de 8 GB de VRAM.
- Opciones de despliegue: no disponible; el uso se documenta a través del repositorio de GitHub de VAST-AI-Research, no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas (parámetros, contexto, rendimiento, licencia y disponibilidad de otros modelos de auto-rigging). No disponible.

## Limitaciones y advertencias

- Esta release solo incluye el modelo de predicción de esqueleto; el modelo de pesos de skinning y los checkpoints de Rig-XL y VRoid no están disponibles todavía, por lo que el pipeline completo de UniRig no puede ejecutarse solo con este repositorio.
- Entrenado únicamente sobre Articulation-XL2.0; el comportamiento fuera de la distribución de ese dataset no está documentado.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- El repositorio ocupa 11,5 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datasets subyacentes (Articulation-XL2.0) antes de uso en producción.
- Riesgo de esqueletos topológicamente inválidos o mal alineados en mallas con geometría atípica; no se documentan tasas de fallo.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta, por lo que no hay evidencia comunitaria de su robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/TechnoBaptist/UniRig
- Paper: https://zjp-shadow.github.io/works/UniRig/static/supp/UniRig.pdf
- Código: https://github.com/VAST-AI-Research/UniRig
- Página del proyecto: https://zjp-shadow.github.io/works/UniRig/
- Dataset Articulation-XL2.0: https://huggingface.co/datasets/Seed3D/Articulation-XL2.0
- Organización VAST AI Research: https://github.com/orgs/VAST-AI-Research
- Tripo: https://www.tripo3d.ai
