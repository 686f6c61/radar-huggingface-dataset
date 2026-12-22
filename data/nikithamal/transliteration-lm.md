# NikitHamal/transliteration-lm

## Resumen

Transliteration LM es un conjunto de modelos especializados en transliteración de nepalí romanizado (escrito con alfabeto latino) a escritura devanagari, desarrollado por NikitHamal bajo el paraguas de Consica Labs. El proyecto no es un modelo de lenguaje generativo generalista, sino una familia de modelos compactos de transliteración con componentes auxiliares de puntuación por contexto de frase y léxicos para nepalí e hindi.

La relevancia del proyecto radica en su enfoque de despliegue en el navegador: los modelos se distribuyen en formato ONNX con cuantización INT8 y ocupan entre 3,3 MB y 6,6 MB, lo que permite ejecutarlos íntegramente en cliente mediante ONNX Runtime Web sin depender de infraestructura de servidor. El repositorio incluye varios perfiles (`v8_compact`, `v8_pro`, `v7_ultra_tiny` y versiones anteriores) para comparación y compatibilidad.

El modelo `v8_compact` se presenta como el perfil por defecto, destilado de tres profesores ("3-teacher distilled") con una estrategia declarada de "zero-leakage" y cuantización INT8. No se especifican en la información disponible el número de parámetros, la arquitectura interna ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transliteracion; se menciona destilacion de 3 profesores en `v8_compact`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (existe un scorer de contexto de frase `ctx.int8.onnx`) |
| Tipos de cuantizacion | INT8 (ONNX); `v7_ultra_tiny` usa INT8 selectivo |
| Idiomas soportados | ne (nepali), hi (hindi), en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (no se confirma si es un transformer, un modelo secuencial o una combinación). El perfil `v8_compact` se describe como un modelo ONNX INT8 destilado de tres profesores con "zero-leakage", lo que sugiere un proceso de destilación de conocimiento desde modelos mayores hacia un modelo compacto, aunque no se especifican los profesores ni la metodología exacta.

El sistema se complementa con un scorer de contexto de frase (`ctx.int8.onnx`) y léxicos en formato TSV (`direct_ne.tsv`, `lex_ne.tsv`, `lex_hi.tsv`, `subword_lm.tsv`), lo que indica un enfoque híbrido que combina el modelo neuronal con recursos léxicos y un componente de desambiguación contextual. El perfil `v8_pro` es un ensamblado declarativo que pondera `v8_compact` con peso 0,75 y `v6_pro` con peso 0,25. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Transliteración de nepalí romanizado a devanagari.
- Soporte de léxicos específicos para nepalí e hindi (`direct_ne.tsv`, `lex_ne.tsv`, `lex_hi.tsv`).
- Puntuación de contexto de frase mediante un scorer dedicado (`ctx.int8.onnx`) para desambiguar transliteraciones.
- Modelo de lenguaje a nivel de subpalabras (`subword_lm.tsv`) como componente auxiliar.
- Ejecución en navegador mediante ONNX Runtime Web.
- Perfiles alternativos para distintos compromisos de tamaño y precisión (`v8_compact`, `v8_pro`, `v7_ultra_tiny`).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Entrada de texto en aplicaciones web para usuarios nepaleses: el modelo permite que un usuario escriba nepalí en caracteres latinos y obtenga devanagari en tiempo real, ejecutándose en el navegador con ONNX Runtime Web sin enviar datos a un servidor.
- Teclados y métodos de entrada (IME) para dispositivos con recursos limitados: el perfil `v7_ultra_tiny` (3,3 MB) es adecuado para integrarse en teclados móviles o extensiones de navegador donde el espacio y la latencia son críticos.
- Normalización de datos para procesamiento de lenguaje natural: convertir corpus de nepalí romanizado (redes sociales, chats, formularios) a devanagari antes de alimentar pipelines de NLP o motores de búsqueda.
- Búsqueda y recuperación de información multilingüe: indexar documentos en devanagari y permitir consultas en nepalí romanizado mediante la transliteración previa de la consulta.
- Sistemas de atención al cliente en nepalí: normalizar mensajes de usuarios escritos en romanización informal a devanagari para su posterior procesamiento por modelos de lenguaje o sistemas de clasificación.
- Procesamiento de formularios y registros: convertir nombres y direcciones escritos en nepalí romanizado a devanagari para bases de datos oficiales o documentos administrativos.
- Desambiguación contextual en traducción: el scorer `ctx.int8.onnx` y los léxicos permiten resolver ambigüedades de transliteración (por ejemplo, palabras con múltiples representaciones posibles) antes de pasar el texto a un sistema de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para `v8_compact` (6,6 MB de pesos ONNX INT8) y `v7_ultra_tiny` (3,3 MB); el scorer de contexto y los léxicos añaden una huella mínima.
- GPU recomendadas: no son necesarias; el modelo está diseñado para ejecución en CPU y en navegador mediante ONNX Runtime Web. Cualquier GPU moderna (A100, H100, RTX 4090) puede ejecutarlo, pero resulta sobredimensionada.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (CPU/GPU), integración en aplicaciones de escritorio o móviles mediante el runtime de ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El proyecto se posiciona como una solución específica de transliteración nepalí-devanagari con despliegue en navegador, sin que se citen alternativas directas.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en transliteración nepalí romanizado a devanagari; no es un modelo de propósito general y no debe usarse para generación de texto, razonamiento ni otras tareas.
- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado sobre datos lingüísticos concretos puede presentar sesgos en la cobertura de variantes dialectales o de romanización informal.
- Riesgo de alucinación en el sentido de transliteraciones incorrectas para palabras fuera del vocabulario o con romanizaciones ambiguas; el scorer de contexto y los léxicos mitigan parcialmente este riesgo.
- La cobertura de idiomas se limita a nepalí, hindi e inglés según las etiquetas; no se garantiza el rendimiento en otras lenguas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales destacables.
- El repositorio tiene un tamaño declarado de 0,0 GB y 30 descargas, lo que sugiere un proyecto reciente y con poca validación comunitaria; conviene evaluar su robustez antes de usarlo en producción.
- No se especifican la arquitectura ni el proceso de entrenamiento, lo que dificulta auditar el comportamiento del modelo.
- La fecha de creación del repositorio (2026-12-21) es posterior a la fecha actual en algunos contextos; verificar la vigencia y procedencia de los artefactos antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/transliteration-lm
- Repositorio fuente: https://github.com/NikitHamal/transliteration
- Playground en vivo: https://ai.consicalabs.com/playground/?model=translit
- Página de Consica Labs: https://ai.consicalabs.com/models/transliteration
