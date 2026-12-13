# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto de pequeno tamano (155 millones de parametros, segun el identificador del repositorio) publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC: Research Division. El modelo se distribuye a traves de Hugging Face con la libreria transformers, licencia Apache 2.0 y un unico idioma declarado, el ingles. El repositorio ocupa 0,4 GB y ha acumulado 1744 descargas desde su creacion en septiembre de 2025.

La model card es practicamente un esqueleto autogenerado por Hugging Face: la mayoria de las secciones (arquitectura, datos de entrenamiento, hiperparametros, evaluacion) aparecen marcadas como "More Information Needed". Los unicos datos tecnicos concretos que se pueden extraer son los metadatos del repositorio: los datasets declarados (TIGER-Lab/MathInstruct y yahma/alpaca-cleaned) y la adscripcion del autor al marco teorico "Discrepancy Calculus" (DISC), una propuesta de caracterizacion medida-teorica del error de un modelo.

Por tanto, esta ficha debe leerse con cautela: el modelo es relevante principalmente como artefacto de investigacion de un autor independiente, no como una alternativa lista para produccion. No hay evidencia publica de resultados de benchmarks, de la arquitectura exacta ni del proceso de entrenamiento mas alla de los datasets citados. Las etiquetas "moa" y "moa_metric" sugieren algun tipo de mixture-of-adapters o mezcla de expertos, pero no se confirma en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas sugieren "moa"; sin confirmar) |
| Parametros totales | 155M (segun identificador del repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato transformers; cuantizacion GGUF no publicada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / pytorch (libreria transformers) |
| Tamano del repositorio | 0,4 GB |
| Datasets de entrenamiento declarados | TIGER-Lab/MathInstruct, yahma/alpaca-cleaned |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. Las etiquetas del repositorio incluyen "moa" y "moa_metric", lo que podria indicar una arquitectura de mezcla de adaptadores o de expertos, pero la model card no lo confirma ni detalla numero de capas, dimension oculta, cabezas de atencion ni mecanismo de atencion. Tampoco se especifica la longitud de contexto maxima soportada.

Respecto al entrenamiento, los unicos datos disponibles son los dos datasets declarados: TIGER-Lab/MathInstruct (instrucciones matematicas) y yahma/alpaca-cleaned (instrucciones generales en ingles, version limpiada de Alpaca). No se indica el numero de tokens, la composicion exacta del dataset, si hubo RLHF, DPO o simplemente ajuste supervisado, ni los hiperparametros utilizados. La seccion de entrenamiento de la model card esta vacia. El autor menciona un marco teorico propio (Discrepancy Calculus) con conceptos como "operador de discrepancia", "conjuntos de salto" y "ghost imprinting", pero sin detallar como se aplican a este modelo concreto.

## Capacidades

- Generacion de texto en ingles: el pipeline declarado es text-generation y el unico idioma soportado es el ingles.
- Ajuste por instrucciones: los datasets declarados (MathInstruct y alpaca-cleaned) indican entrenamiento para seguir instrucciones y resolver problemas matematicos basicos.
- Razonamiento matematico elemental: presencia de MathInstruct en el entrenamiento sugiere cierta capacidad para problemas aritmeticos y algebraicos sencillos, aunque sin benchmarks publicados no se puede cuantificar.
- Tool calling / function calling: no disponible; no se menciona en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: al ocupar solo 0,4 GB y tener licencia Apache 2.0, el modelo se puede cargar en cualquier entorno con transformers para validar extremo a extremo un flujo de inferencia antes de sustituirlo por un modelo mayor.
- Experimentacion academica con modelos pequenos: util para estudiar el comportamiento de modelos de 155M parametros ajustados por instrucciones en tareas acotadas, o para reproducir el marco Discrepancy Calculus propuesto por el autor.
- Generacion de respuestas cortas en ingles: adecuado para tareas de formato fijo (resumenes de una frase, clasificacion con salida textual, reescritura breve) donde el contexto necesario es minimo.
- Educacion y demos: por su tamano reducido, se puede ejecutar en CPU o en GPU de gama baja para demostraciones docentes de ajuste por instrucciones.
- Filtrado o preprocesado de datos: puede emplearse como generador auxiliar para aumentar o etiquetar datasets en ingles, siempre con revision humana posterior.
- Pruebas de integracion con la libreria transformers: sirve como modelo de referencia para validar versiones de la libreria, plantillas de chat o wrappers de inferencia antes de desplegar modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB (155M parametros x 4 bytes) mas overhead de activaciones y cache KV, en torno a 1 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 0,3-0,5 GB, holgadamente por debajo de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso GPUs integradas o CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (libreria nativa), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no publicados). vLLM y TGI son compatibles en teoria con arquitecturas transformer estandar, pero no hay confirmacion para este modelo concreto.
- Latencia y throughput estimados: no disponibles. Por tamano, se espera inferencia en tiempo real incluso en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| MoA-155M | 155M | no disponible | Apache 2.0 | en | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | en (multilingue parcial) | Hugging Face, ampliamente documentado |
| Qwen2.5-0.5B | 494M | 32 768 tokens | Apache 2.0 | multilingue | Hugging Face, benchmarks publicados |
| TinyLlama-1.1B | 1,1B | 2048 tokens | Apache 2.0 | en | Hugging Face, benchmarks publicados |

La comparacion es orientativa: MoA-155M carece de documentacion tecnica y de evaluacion publica, mientras que las alternativas citadas cuentan con model cards detalladas, benchmarks reproducibles y comunidades activas. Para cualquier uso en produccion, las alternativas son preferibles salvo que se busque especificamente el marco teorico del autor.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card es un esqueleto autogenerado sin datos de arquitectura, entrenamiento ni evaluacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que impide comparar su rendimiento con alternativas.
- Riesgo elevado de alucinacion: al ser un modelo de 155M parametros ajustado sobre datasets pequenos, la fiabilidad factografica es baja.
- Solo ingles: no soporta castellano ni otros idiomas de forma fiable.
- Contexto desconocido: no se puede garantizar el manejo de conversaciones largas ni de documentos extensos.
- Sesgos potenciales: los datasets de origen (alpaca-cleaned y MathInstruct) arrastran sesgos de sus fuentes; no se documenta ningun proceso de mitigacion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Adscripcion a un marco teorico no revisado por pares de forma independiente: el "Discrepancy Calculus" es una propuesta del propio autor; conviene tratarla como material de investigacion, no como estandar consolidado.
- Sin garantia de mantenimiento: el repositorio tiene 0 likes y un unico autor; la actualizacion mas reciente es de diciembre de 2026, pero no hay hoja de ruta ni issues atendidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento del marco Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Sc
- Dataset MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
