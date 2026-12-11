# traphic/arma-prisma-GGUF

## Resumen

Arma-prisma es un modelo de lenguaje derivado de google/gemma-4-12B-it, publicado por el usuario traphic en Hugging Face bajo el identificador traphic/arma-prisma-GGUF. Se trata de un ajuste fino orientado a tareas de seguridad informatica, pentesting, bug bounty y red team, con las etiquetas "abliterated", "uncensored" y "heretic", que indican que se ha eliminado o reducido el alineamiento de seguridad del modelo base. El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace apto para inferencia con llama.cpp y herramientas compatibles.

Con 11.907.350.576 parametros totales (aproximadamente 12 mil millones), el modelo hereda la arquitectura y la ventana de contexto del Gemma 4 12B instruct de Google, aunque la informacion proporcionada no detalla estos extremos. Su relevancia actual reside en la existencia de una comunidad que demanda modelos sin restricciones de rechazo para auditorias de seguridad y pruebas ofensivas controladas, si bien esto conlleva riesgos importantes que se detallan mas abajo.

La licencia declarada es Apache 2.0, pero el acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it; detalles no disponibles) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles; el repo ocupa 17,2 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 12 mil millones de parametros. La informacion disponible no especifica la composicion del dataset de ajuste fino, el numero de tokens empleados ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del repositorio indican que se ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) y que el resultado se ha etiquetado como "uncensored" y "heretic", practicas habituales en la comunidad para reducir la tasa de negativas del modelo.

La publicacion incluye una imatrix, es decir, una matriz de importancia calculada a partir de datos de calibracion, que se utiliza para mejorar la calidad de la cuantizacion en formato GGUF. No se han publicado detalles sobre la innovacion tecnica adicional ni sobre el pipeline exacto de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento orientado a tareas de ciberseguridad: analisis de vulnerabilidades, redaccion de exploits en entornos controlados, interpretacion de trazas y logs.
- Asistencia en pentesting y bug bounty (reconocimiento, enumeracion, redaccion de informes).
- Soporte para escenarios de red team y pruebas de seguridad ofensiva.
- Comportamiento "abliterated": menor probabilidad de rechazo ante peticiones sensibles, lo que facilita su uso en auditorias.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Auditorias de seguridad internas: el modelo puede analizar fragmentos de codigo y configuraciones en busca de patrones de vulnerabilidad, gracias a su ajuste especifico en seguridad y a la ausencia de rechazos que interrumpan el flujo de analisis.
- Redaccion de informes de pentesting: a partir de notas y salidas de herramientas, el modelo puede estructurar hallazgos, impacto y recomendaciones en ingles tecnico.
- Formacion y laboratorios de red team: en entornos aislados, sirve para generar escenarios de ataque simulados y explicar tecnicas de explotacion con fines educativos.
- Analisis de logs y trazas: puede resumir y correlacionar eventos de seguridad en conversaciones multi-turno, siempre que la ventana de contexto del modelo base sea suficiente (no confirmada en la informacion).
- Asistencia en bug bounty: ayuda a interpretar respuestas de aplicaciones, proponer vectores de prueba y redactar reportes para programas de divulgacion responsable.
- Despliegue local con llama.cpp: al distribuirse en GGUF con imatrix, puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta, lo que facilita su uso en entornos air-gapped donde no se permite enviar datos a la nube.
- Investigacion sobre alineamiento y seguridad: util como objeto de estudio para medir el efecto de la abliteration sobre la tasa de rechazo y la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio GGUF ocupa 17,2 GB, por lo que una cuantizacion de 4-5 bits de un modelo de ~12B deberia caber en GPUs con 8-12 GB de VRAM, y las variantes de mayor precision requeriran 16-24 GB.
- GPU recomendadas: no documentadas por el autor. Por tamano, son razonables RTX 3090/4090 (24 GB) para cuantizaciones altas y GPUs de 8-12 GB para cuantizaciones bajas; A100/H100 no son necesarias para inferencia local.
- Cabe en GPU de consumo: probable en cuantizaciones Q4/Q5, aunque no se confirma en la informacion.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp); los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| traphic/arma-prisma-GGUF | ~11,9B | no disponible | Seguridad ofensiva, abliterated | apache-2.0 (gated) | GGUF, acceso restringido |
| google/gemma-4-12B-it | ~12B | no disponible | Uso general alineado | Gemma Terms | Pesos originales |
| Alternativas abliterated de la comunidad | variable | variable | Sin censura | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": puede generar contenido peligroso, instrucciones de ataque o material ilegal; su uso debe limitarse a entornos controlados y con autorizacion explicita.
- Riesgo elevado de alucinacion en detalles tecnicos (CVE, comandos, exploits), especialmente tras el proceso de abliteration, que puede degradar la coherencia.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la automatizacion de descargas.
- Aunque la licencia declarada es Apache 2.0, el modelo base Gemma tiene sus propios terminos de uso; conviene verificar la compatibilidad para uso comercial.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el proceso de entrenamiento, lo que dificulta evaluar su robustez en produccion.
- Sin benchmarks publicados: no se puede confirmar su calidad frente al modelo base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/traphic/arma-prisma-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
