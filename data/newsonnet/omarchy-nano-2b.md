# NewSonnet/omarchy-nano-2b

## Resumen

Omarchy Nano 2B es un ajuste fino experimental de tipo QLoRA sobre el modelo base Qwen3.5-2B-Base, desarrollado por el usuario independiente NewSonnet. Su propósito es responder preguntas sobre Omarchy, una distribución de escritorio para Arch Linux, así como sobre flujos de trabajo en línea de comandos relacionados con su configuración. Se trata de un modelo de la comunidad, no de una versión oficial del proyecto Omarchy.

El modelo resuelve un problema muy acotado: ofrecer asistencia local y sin conexión sobre la documentación del manual de Omarchy, que comprende 51 documentos Markdown y 296 ejemplos de entrenamiento. Con 1.942.653.248 parámetros totales (aproximadamente 1,94 mil millones) y un corpus de entrenamiento muy reducido, su alcance es deliberadamente estrecho y su utilidad debe entenderse como la de un asistente de referencia local, no como un modelo de propósito general.

Es relevante ahora por su carácter reproducible y ligero: se distribuye en formato GGUF cuantizado Q4_K_M de 1,31 GB, lo que permite ejecutarlo en equipos de bajos recursos mediante llama.cpp, además de ofrecer un adaptador PEFT de 43,7 MB para investigación. Su licencia Apache 2.0 facilita su reutilización, aunque el autor advierte explícitamente de que no se han realizado evaluaciones independientes de calidad ni de seguridad de los comandos generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B-Base); ajuste fino QLoRA de 4 bits |
| Parametros totales | 1.942.653.248 |
| Parametros activos | No aplica (no es MoE); parámetros entrenables del adaptador: 10.911.744 (0,49 %) |
| Longitud de contexto | No disponible (longitud máxima de secuencia en entrenamiento: 512 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,31 GB); proyector F16-mmproj (668 MB); adaptador PEFT LoRA de 43,7 MB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (material fuente de Omarchy bajo licencia MIT) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B-Base, un transformer de aproximadamente 1,94 mil millones de parámetros, sobre el que se aplicó un ajuste fino mediante QLoRA de 4 bits con rango LoRA 16. El entrenamiento se realizó durante 2 épocas, con una longitud máxima de secuencia de 512 tokens, un tamaño de lote efectivo de 8, tasa de aprendizaje de 2e-4 y el optimizador AdamW de 8 bits, todo ello sobre una GPU Tesla T4 de Google Colab. El adaptador resultante contiene 10.911.744 parámetros entrenables, un 0,49 % del total.

El corpus de entrenamiento consta de 296 ejemplos extraídos de 51 documentos Markdown no vacíos del manual de Omarchy, con un reparto a nivel de documento de 259 ejemplos para entrenamiento y 37 para evaluación. La modalidad fue exclusivamente texto: las referencias a imágenes se sustituyeron por el marcador `[image omitted]`. El commit del código fuente de Omarchy utilizado es `d3d23fdd`. Las métricas finales de optimización fueron una pérdida de entrenamiento de 1,6297 y una pérdida de evaluación retenida de 1,6660; el propio autor aclara que estas cifras describen la optimización y no una mejora medida en la calidad de soporte, y que el conjunto de evaluación procede del mismo manual, por lo que no constituye una medida independiente.

## Capacidades

- Generación de texto conversacional en inglés sobre configuración y uso de Omarchy.
- Respuesta a preguntas sobre flujos de trabajo en línea de comandos relacionados con Omarchy (por ejemplo, cambio de fondo de pantalla, listado y aplicación de temas instalados, comprobaciones previas a una actualización del sistema).
- Asistencia de referencia local sin conexión, orientada a documentación técnica acotada.
- Soporte de plantilla de chat embebida para runners compatibles con llama.cpp (opción Jinja o chat-template según el runner).
- Distribución en GGUF para inferencia local y en adaptador PEFT para investigación y reproducibilidad.
- No soporta visión: el proyector F16-mmproj incluido en el repositorio no implica que el ajuste fino haya aprendido comprensión de imágenes.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Consulta local de documentación de Omarchy: el modelo responde preguntas frecuentes sobre configuración del escritorio a partir del manual, ejecutándose en el propio equipo sin enviar datos a servicios externos, gracias a su GGUF Q4_K_M de 1,31 GB.
- Asistente de referencia en terminal: integrado mediante llama.cpp en un flujo de trabajo de línea de comandos, permite resolver dudas sobre comandos de Omarchy mientras se trabaja, con la advertencia de verificar cada comando antes de ejecutarlo.
- Formación y onboarding de nuevos usuarios de Arch Linux y Omarchy: sirve como guía interactiva para explicar conceptos básicos de temas, fondos de pantalla y actualizaciones del sistema.
- Investigación sobre ajuste fino eficiente: el adaptador PEFT de 43,7 MB y el repositorio de reproducibilidad permiten estudiar el proceso completo de QLoRA sobre un corpus documental pequeño y replicarlo con el notebook de Colab incluido.
- Prototipado de asistentes de documentación vertical: el enfoque (extracción de ejemplos desde Markdown, reparto a nivel de documento, QLoRA de rango 16) es reutilizable para otras bases de conocimiento técnicas de tamaño reducido.
- Despliegue en hardware de bajos recursos: al caber en 1,31 GB en cuantización Q4_K_M, puede ejecutarse en equipos sin GPU dedicada, lo que lo hace adecuado para entornos de laboratorio o máquinas antiguas.
- Evaluación de riesgos en asistentes de sistema: útil como caso de estudio de las precauciones necesarias (verificación de comandos, ausencia de acceso sin restricciones al host) antes de dar a un modelo acceso a operaciones del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó ningún benchmark independiente de calidad de respuesta, corrección de comandos o seguridad, y que la ejecución de referencia no comparó el adaptador con el modelo base sin modificar ni con una línea base de recuperación de documentación. Las únicas métricas publicadas son de optimización:

| Metrica | Valor |
|---|---|
| Pérdida de entrenamiento | 1,6297 |
| Pérdida de evaluación retenida | 1,6660 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,31 GB con la cuantización GGUF Q4_K_M, más el overhead del runner y del contexto.
- El adaptador PEFT requiere cargar el modelo base Qwen3.5-2B-Base completo, lo que eleva los requisitos de memoria muy por encima de la versión GGUF.
- GPU recomendadas: el entrenamiento de referencia se realizó en una Tesla T4 de Google Colab; para inferencia basta con CPU, aunque una GPU consumer modesta acelera la generación.
- Cabe en GPU consumer: sí, en modelos con al menos 2-4 GB de VRAM libre en cuantización Q4_K_M; también es viable en CPU.
- Opciones de despliegue: llama.cpp (llama-cli con modo conversacional `-cnv`), runners compatibles con GGUF y Qwen3.5, y Transformers más PEFT para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omarchy Nano 2B | 1,94 mil millones | No disponible (entrenamiento a 512 tokens) | Asistente documental de Omarchy | Apache 2.0 | Hugging Face (GGUF y adaptador) |
| Qwen3.5-2B-Base | 2 mil millones (aproximado) | No disponible | Modelo base de propósito general | Apache 2.0 | Hugging Face |
| Alternativas de asistencia documental de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con su propio modelo base, Qwen3.5-2B-Base, del que hereda arquitectura y licencia; el ajuste fino especializa el comportamiento hacia el dominio de Omarchy a costa de un corpus de entrenamiento muy reducido. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Modelo pequeño y de alcance muy estrecho: la cobertura puede quedar desactualizada a medida que Omarchy evoluciona.
- Puede generar comandos o detalles de configuración incorrectos; deben inspeccionarse todos los comandos antes de ejecutarlos, especialmente en cambios sensibles para el sistema o la seguridad.
- No se realizó ningún benchmark independiente de calidad de respuesta, corrección de comandos o seguridad en esta versión.
- No debe concedérsele acceso sin restricciones al sistema anfitrión ni a herramientas externas.
- Entrenado solo con texto: no interpreta entrada visual, pese a incluir un proyector en el repositorio.
- El conjunto de evaluación procede del mismo manual que el entrenamiento, por lo que no mide calidad real de soporte.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación en comandos y rutas de configuración no cubiertos por el corpus de 296 ejemplos.
- Licencia Apache 2.0 para el modelo y los artefactos derivados, con atribución al material fuente de Omarchy bajo licencia MIT; conviene revisar los términos de ambos antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewSonnet/omarchy-nano-2b
- Modelo base Qwen3.5-2B-Base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de Omarchy: https://github.com/omacom/omarchy
- Commit de origen de Omarchy utilizado: https://github.com/omacom/omarchy/commit/d3d23fdddef846ebb98b52122a6ece66211c0daf
- Repositorio de reproducibilidad: https://github.com/EF-Code/omarchy-nano
- Notebook de reproducción: https://github.com/EF-Code/omarchy-nano/blob/main/omarchy-nano.ipynb
- Requisitos para Colab: https://github.com/EF-Code/omarchy-nano/blob/main/requirements-colab.txt
- Script de preparación de datos: https://github.com/EF-Code/omarchy-nano/blob/main/scripts/prepare_omarchy_data.py
- Procedencia de los datos: https://github.com/EF-Code/omarchy-nano/blob/main/data/PROVENANCE.json
- Resultados de evaluación: https://github.com/EF-Code/omarchy-nano/blob/main/evaluation/results.json
- Guía del adaptador: https://huggingface.co/NewSonnet/omarchy-nano-2b/blob/main/adapter/README.md
- Resumen de entrenamiento: https://huggingface.co/NewSonnet/omarchy-nano-2b/blob/main/adapter/training_summary.json
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
