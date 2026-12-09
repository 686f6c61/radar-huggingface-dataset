# Ruurd/GLiNER2.5-multi-v1-ONNX

## Resumen

GLiNER2.5-multi-v1-ONNX es una conversión a formato ONNX del modelo fastino/gliner2.5-multi-v1, publicada por Ruurd para su uso en Clinstruct, una herramienta de extracción de información clínica que se ejecuta íntegramente en el navegador. No se trata de un modelo generativo, sino de un modelo de reconocimiento de entidades (NER) basado en la familia GLiNER, que permite extraer spans de texto con sus offsets exactos y puntuaciones de candidatos condicionadas por span. La conversión está optimizada para ejecutarse sobre WebGPU en Chrome mediante onnxruntime-web.

El modelo resuelve un problema concreto: ejecutar extracción de entidades de forma local en el navegador, sin enviar datos a un servidor, algo especialmente relevante en el ámbito clínico donde la privacidad es crítica. La arquitectura subyacente es un encoder único con cabezas separadas para la detección de límites (boundary encoder) y la puntuación de candidatos (span scorer). Los pesos se almacenan en FP16 pero la aritmética se mantiene en FP32 para preservar la compatibilidad con WebGPU de Chrome.

Es relevante ahora porque demuestra un patrón de despliegue de modelos de extracción de información en el edge (navegador), con paridad verificada frente al checkpoint original de PyTorch. Sin embargo, no es un pipeline estándar de Transformers: requiere el adaptador específico de Clinstruct (`gliner.worker.ts` y `gliner.ts`) y no funciona con cargadores genéricos de ONNX para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con cabezas separadas de boundary y span scoring (familia GLiNER2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (incluye el esquema; las peticiones más largas fallan en lugar de truncarse) |
| Tipos de cuantizacion | Almacenamiento FP16 con aritmética FP32; no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingüe (según el nombre "multi"); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0.6 GB) |

## Arquitectura y entrenamiento

La arquitectura hereda de GLiNER2: un único paso de encoder que alimenta por un lado un boundary encoder (detección de límites de spans) y por otro un span scorer aprendido que puntúa etiquetas candidatas condicionadas por el span. El decodificador determinista incluye pooling de candidatos y planificación de intervalos, portado desde el modelo original. El preprocesamiento (word splitter y marcadores de esquema) se reproduce en JavaScript.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La conversión mantiene las operaciones del modelo (encoder, clasificador, boundary encoder, marginales y scorer) y no añade reglas de normalización clínica. La validación de paridad (`parity-validation.json`) verifica IDs de token idénticos, enrutamiento, spans y etiquetas exactos, con tolerancias de 0,003 en clasificación y 0,005 en spans y atributos frente al checkpoint original de PyTorch.

## Capacidades

- Extracción de entidades con offsets exactos de span (offsets UTF-16 half-open para `text.slice(start,end)` en navegador).
- Puntuación de etiquetas candidatas condicionada por span (clasificación multietiqueta por candidato).
- Soporte de candidatos de tipo enum y booleano; los campos sin candidatos devuelven spans literales.
- Modo multitarea: distintos campos del esquema se resuelven en una sola pasada.
- Inspección de resultados con puntuaciones de etiqueta, menciones de soporte y evidencias en JSON.
- Ejecución local en navegador sobre WebGPU (Chrome) mediante onnxruntime-web.
- No incluye: chunking automático, extracción de relaciones, salida multietiqueta, registros ni interfaz de decodificación restringida.
- No soporta aritmética arbitraria ni reescritura de diagnósticos (requiere un modelo generativo o etiquetas candidatas explícitas).

## Casos de uso

- Extracción de entidades clínicas en el navegador: procesar notas o informes médicos localmente sin enviar datos a un servidor, usando los spans con offsets exactos para resaltar menciones en la interfaz.
- Anonimización previa a envío: detectar menciones de pacientes, fármacos o hábitos (tabaco, alcohol) en texto clínico antes de exportar o compartir el documento.
- Etiquetado asistido con candidatos controlados: pasar listas cerradas de valores (enum) o booleanos para clasificar menciones y reducir la ambigüedad en la extracción.
- Herramientas de investigación clínica offline: procesar corpus de notas en una aplicación web sin backend, aprovechando la ventana de 4096 tokens para documentos cortos.
- Validación de pipelines de extracción: usar el JSON de evidencias y decisiones para auditar qué menciones respaldan cada resultado y comparar con anotaciones humanas.
- Prototipado de sistemas de información en el edge: integrar el modelo en aplicaciones web con WebGPU para demostrar extracción de entidades sin infraestructura de servidor.
- Extracción de campos estructurados en formularios: mapear texto libre a campos definidos en un esquema multitarea con candidatos explícitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta validaciones de paridad frente al checkpoint original de PyTorch (tolerancias de 0,003 en clasificación y 0,005 en spans/atributos) y ejecuciones sintéticas en Chrome WebGPU (`browser-validation.json`). No se aportan métricas de precisión, recall o F1 sobre datasets clínicos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 0,6 GB con almacenamiento FP16; el consumo en WebGPU dependerá del backend y del tamaño de los buffers, no disponible con precisión.
- GPU recomendadas: cualquier GPU compatible con WebGPU en Chrome; no se documentan modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU integrada o dedicada con soporte WebGPU, dado el tamaño del repo.
- Opciones de despliegue: onnxruntime-web con WebGPU en navegador (Chrome); requiere el adaptador de Clinstruct, no un cargador genérico de ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| GLiNER2.5-multi-v1-ONNX (este) | NER/extracción con spans y candidatos | 4096 tokens | Apache 2.0 | Navegador (WebGPU, onnxruntime-web) |
| fastino/gliner2.5-multi-v1 (original) | NER/extracción con spans y candidatos | no disponible | Apache 2.0 (según base) | PyTorch |
| Otros modelos GLiNER de la familia | NER zero-shot | no disponible | no disponible | PyTorch, ONNX |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un pipeline estándar de Transformers: requiere el adaptador específico de Clinstruct (`gliner.worker.ts` y `gliner.ts`); un cargador genérico de ONNX para generación de texto no funcionará.
- Límite estricto de 4096 tokens que incluye el esquema; las peticiones más largas fallan en lugar de truncarse, sin chunking automático.
- No incluye extracción de relaciones, salida multietiqueta, registros ni decodificación restringida.
- Las puntuaciones son preferencias del modelo, no certeza clínica calibrada ni una traza de razonamiento verbal.
- En los ejemplos de validación, tanto el modelo original como el convertido pierden algunas menciones de tabaco y clasifican mal algunas referencias de alcohol no cuantificadas; revisar el rendimiento en la tarea antes de confiar en las salidas.
- La validación de paridad demuestra equivalencia de conversión, no precisión clínica.
- No se documentan sesgos conocidos ni lista concreta de idiomas soportados.
- Licencia Apache 2.0 permite uso comercial, pero debe revisarse el NOTICE y la atribución del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Ruurd/GLiNER2.5-multi-v1-ONNX
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1/tree/7b005274e82da37dcf1f5fd9d6a2ef413c6a004c
- Repositorio Clinstruct: https://github.com/RuurdKuiper/clinstruct
- Exportador de referencia: Clinstruct `tools/gliner`
