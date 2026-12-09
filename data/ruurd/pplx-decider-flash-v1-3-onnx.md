# Ruurd/PPLX-Decider-Flash-v1.3-ONNX

## Resumen

PPLX-Decider-Flash-v1.3-ONNX es una conversión a formato ONNX del modelo perplexity-ai/pplx-decider-flash-v1.3, publicada por el usuario Ruurd. No se trata de un modelo generativo, sino de un clasificador de texto especializado: el checkpoint original se ha adaptado para emitir decisiones sobre un conjunto cerrado de opciones (enumeraciones y booleanos) en lugar de generar texto libre. La conversión elimina la torre de visión y la cabeza de vocabulario, conservando únicamente el grafo de decisión.

El paquete está pensado para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web, con pesos INT4 y estados de activación en FP32. Se distribuye como un pack de 2,74 GB que requiere WebGPU por hardware y WebAssembly JSPI en versiones recientes de Chrome o Edge. Su caso de uso declarado es Clinstruct, una herramienta de clasificación de notas clínicas campo a campo.

La relevancia de esta ficha es doble: documenta una técnica poco habitual (clasificación por lectura de opciones sobre un modelo base tipo Qwen) y sirve como ejemplo de despliegue de inferencia local en navegador con cuantización INT4. La licencia es Apache-2.0 y el autor no ha realizado reentrenamiento alguno sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (capas de atención completa no causal y capas de atención lineal causal), sin cabeza de vocabulario; cabeza de decisión de 255 opciones en FP32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens por campo en el límite del navegador (límite de recurso, no del checkpoint original); entradas más largas se rechazan sin truncar |
| Tipos de cuantizacion | Pesos INT4 (MatMul/Gather) con escalas FP32; activaciones, estado recurrente, atención y lectura de decisión en FP32 |
| Idiomas soportados | no disponible (la validación descrita usa notas clínicas sintéticas en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (pack para ONNX Runtime Web / ONNX Runtime GenAI 0.17.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura híbrida: combina capas de atención completa que se mantienen no causales con capas de atención lineal de carácter causal. Esta mezcla permite procesar la pregunta y todas las opciones como una secuencia completa en una sola pasada de prefill, sin generación autoregresiva. La conversión a ONNX elimina la torre de visión y la cabeza de vocabulario generativa; en su lugar se adjunta la cabeza de decisión original de 255 opciones, anclada al marcador final de sufijo FIM y mantenida en FP32 sin cuantizar.

No hay reentrenamiento: la publicación es una derivación cuantizada y adaptada del checkpoint perplexity-ai/pplx-decider-flash-v1.3, fijado a la revisión 3df8d577c17facbdc995536bfb65785f1582a1e6. La exportación se realizó con ONNX Runtime GenAI 0.17.1 y el cuantizador oficial INT4 de ORT, usando el serializador acotado de Clinstruct. El protocolo de inferencia es el de la versión 4 del sistema original, en modo separado: un prefill independiente por cada campo, con estado nuevo para cada campo o coalición, lote de tamaño uno y secuencias completas sin padding. Solo se puntúan las filas de opciones válidas, con una temperatura guardada de 1,3302962111834522. Las puntuaciones reportadas son probabilidades de opción, no la confianza normalizada por azar del modelo original.

## Capacidades

- Clasificación de texto sobre un conjunto cerrado de opciones (enumeraciones y campos booleanos), con una lectura de 255 opciones.
- Clasificación de notas clínicas completas campo a campo, con un prefill independiente por campo.
- Puntuación de opciones válidas con probabilidades calibradas mediante temperatura fija.
- SHAP por permutación opcional: enmascara grupos contiguos de palabras manteniendo fijas la pregunta, las opciones y la etiqueta ganadora original, con cuatro permutaciones deterministas (directa e inversa) para estimar contribuciones con signo respecto a una línea base de puntos suspensivos.
- Visualización de los grupos de origen más influyentes con offsets exactos.
- Procesamiento local en el navegador: ninguna nota de origen sale del cliente.
- Campos de texto libre no enumerados y campos numéricos devuelven null con una nota explícita de campo no soportado.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión (la torre de visión se omite en esta conversión).

## Casos de uso

- Clasificación de notas clínicas SOAP en el navegador: el modelo procesa una nota completa y devuelve la opción ganadora para campos como estado de tabaquismo o consumo de alcohol, con un prefill por campo y sin enviar datos a ningún servidor. Es adecuado por su diseño específico para Clinstruct y su ejecución local.
- Extracción de variables estructuradas en formularios de investigación: dado un conjunto cerrado de opciones por campo, el modelo puntúa cada opción válida y permite mapear texto libre a categorías de un CRF o base de datos clínica.
- Auditoría de decisiones con atribución: activando el SHAP por permutación se obtienen los grupos de palabras que más influyen en la etiqueta elegida, con offsets exactos, útil para revisión humana de clasificaciones sensibles.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en WebGPU dentro del navegador y no requerir backend, encaja en organizaciones que no pueden enviar notas clínicas a la nube.
- Validación de pipelines de cuantización: sirve como referencia para comparar probabilidades entre el checkpoint FP32 original, la versión cuantizada en CPU y la ejecución en WebGPU, con tolerancia declarada de 0,0001.
- Prototipado de clasificadores de decisión sin generación: para equipos que quieran evaluar la técnica de lectura de opciones sobre un modelo base sin montar infraestructura de servidor.
- Clasificación de campos booleanos en documentos administrativos o técnicos: el modelo admite campos booleanos además de enumeraciones, siempre que se definan como opciones válidas.

## Benchmarks y rendimiento

El autor reporta una validación agregada que incluye el checkpoint FP32 original, la versión cuantizada nativa en CPU, WebGPU real en Chrome, comprobaciones de interfaz, exportación, resaltado y cancelación, y un benchmark sintético de notas SOAP en inglés. Los datos concretos publicados son los siguientes:

| Prueba | Resultado |
|---|---|
| Coincidencia de seis decisiones de referencia con el checkpoint original | 6/6, con cadenas de prompt y tokens de entrada exactamente iguales |
| Tolerancia entre probabilidades CPU cuantizada y WebGPU | 0,0001, también en los seis casos de error SOAP más difíciles |
| Estado de tabaquismo en 20 notas SOAP sintéticas en inglés | 18/20 correctas (SHAP desactivado) |
| Consumo de alcohol en las mismas 20 notas | 16/20 correctas (SHAP desactivado) |
| Errores compartidos con el checkpoint FP32 original | 5 de los 6 errores totales |
| Error de alcohol que cambia tras cuantización | Pasa de `14+` correcto en el original a `8-14` en la versión cuantizada; CPU y WebGPU coinciden en esa decisión |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor advierte que este conjunto de 20 ejemplos no constituye validación clínica.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el pack de 2,74 GB se carga en el navegador y requiere memoria de GPU disponible para WebGPU, con pesos INT4 y estados FP32.
- GPU recomendadas: cualquier GPU con soporte de WebGPU por hardware en Chrome o Edge recientes; no se especifican modelos concretos (A100, H100, RTX 4090 u otros).
- GPU de consumo: el requisito es compatibilidad con WebGPU, no una VRAM mínima declarada; el pack de 2,74 GB debe caber en la memoria disponible del adaptador gráfico.
- Opciones de despliegue: ONNX Runtime Web con WebGPU y WebAssembly JSPI, junto con el worker y el manifest.json de Clinstruct. No es un pipeline de Transformers.js ni un pack generativo de ONNX Runtime GenAI.
- Límites operativos: lote de tamaño uno, secuencias completas sin padding, estado nuevo por campo o coalición y un máximo de 2048 tokens por campo (incluyendo pregunta y todas las opciones); las entradas más largas se rechazan sin truncar.
- Latencia y throughput: no disponibles. El autor advierte que el SHAP puede requerir muchas pasadas de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PPLX-Decider-Flash-v1.3-ONNX (este) | Clasificador de decisión, ONNX INT4/FP32 | 2048 tokens por campo (límite de navegador) | Apache-2.0 | ONNX para navegador | Sin generación; torre de visión omitida; validación clínica limitada |
| perplexity-ai/pplx-decider-flash-v1.3 | Modelo base original | no disponible | Apache-2.0 (según la derivada) | no disponible | Checkpoint de referencia FP32; incluye torre de visión según la model card |
| Modelos generativos tipo Qwen | Generativos | variable | variable | safetensors, GGUF, ONNX | No comparables directamente: este pack no genera texto |

No se dispone de datos de benchmarks ni de especificaciones suficientes de los modelos alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, y los campos de texto libre o numéricos devuelven null.
- La torre de visión se omite en esta conversión, por lo que no procesa imágenes.
- El límite de 2048 tokens por campo es una restricción del navegador, no del checkpoint original; las entradas más largas se rechazan sin truncar, lo que puede romper flujos con notas extensas.
- Solo procesa lote de tamaño uno y secuencias completas sin padding; no está pensado para alto throughput.
- La cuantización INT4 altera algunas decisiones: el autor documenta al menos un caso de alcohol que cambia de `14+` a `8-14` respecto al FP32 original.
- El SHAP por permutación es aproximado y dependiente de la máscara; no son spans extraídos, razonamiento causal ni búsqueda de interacciones por pares.
- La validación se limita a 20 notas SOAP sintéticas en inglés y el propio autor indica que no es validación clínica; no hay datos sobre sesgos, alucinación (en el sentido generativo) ni cobertura multilingüe.
- Riesgo de uso indebido en contextos clínicos: las probabilidades son de opción y no deben interpretarse como confianza calibrada del modelo original.
- Requiere navegadores actuales con WebGPU por hardware y WebAssembly JSPI; no funciona en entornos sin esas capacidades.
- Licencia Apache-2.0, que permite uso comercial, pero deben respetarse los avisos LICENSE, NOTICE y UPSTREAM_README.md del paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/PPLX-Decider-Flash-v1.3-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Repositorio Clinstruct: https://github.com/RuurdKuiper/clinstruct
- Revisión del checkpoint base citada: 3df8d577c17facbdc995536bfb65785f1582a1e6
