# tpeek/Falcon-H1-Tiny-90M-Instruct-web

## Resumen

Falcon-H1-Tiny-90M-Instruct-web es una conversión no oficial del modelo Falcon-H1-Tiny-90M-Instruct de TII (Technology Innovation Institute), adaptada por el usuario tpeek para ejecutarse en navegadores mediante WebAssembly con Transformers.js 4. Se trata de un modelo de generación de texto de 90 millones de parámetros, derivado de la familia Falcon-H1, empaquetado en formato ONNX con pesos cuantizados a int8 y un tamaño de repositorio de aproximadamente 0,1 GB (95 MB según la model card).

El principal valor de esta versión reside en su portabilidad: al emplear operaciones ONNX estándar y evitar operadores que el runtime WebAssembly no puede cargar (como `GatherBlockQuantized`), permite ejecutar inferencia local en el navegador sin servidor ni GPU dedicada. La ventana de contexto se ha recortado a 4.096 tokens, que es la longitud máxima de conversación soportada en esta conversión.

Es relevante ahora como ejemplo de despliegue edge de modelos conversacionales pequeños en entornos web, aunque su tamaño de 90M parámetros implica capacidades muy limitadas y una fiabilidad baja en conocimiento factual. No está avalado ni producido por TII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | falcon_h1 (transformer, segun tag de arquitectura de la libreria) |
| Parametros totales | 90 millones (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (pesos almacenados como int8 y expandidos a float32 al cargar); calculo en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | falcon-llm-license (TII Falcon License) |
| Formato de pesos | ONNX (compatible con Transformers.js 4) |

## Arquitectura y entrenamiento

El modelo base es Falcon-H1-Tiny-90M-Instruct, de la familia Falcon-H1 de TII. La conversión conserva la arquitectura del modelo original (etiquetada como `falcon_h1` en la libreria) y no ha sido reentrenada: los cambios realizados por tpeek en diciembre de 2026 afectan únicamente al formato de almacenamiento de los pesos y a la configuración. Concretamente, las matrices de pesos se guardan como int8 y se expanden a float32 durante la carga, todas las operaciones se ejecutan en float32, la capa de embedding utiliza operaciones ONNX estándar en lugar de `GatherBlockQuantized`, y las tablas de posición se recortan a 4.096 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. El script `convert.py` incluido en el repositorio reproduce el archivo del modelo.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`).
- Formato de conversación por roles (mensajes `user`/`assistant`), como muestra el ejemplo de uso con `pipeline` de Transformers.js.
- Ejecución en navegador mediante WebAssembly con Transformers.js 4 (probado con la versión 4.3.2).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Asistentes conversacionales embebidos en páginas web: el modelo puede ejecutarse íntegramente en el navegador del usuario con WebAssembly, sin enviar datos a un servidor, gracias a su tamaño de 95 MB y a su contexto de 4.096 tokens.
- Demostraciones educativas de inferencia en el navegador: permite ilustrar el ciclo completo de carga de un modelo ONNX y generación de texto con Transformers.js 4 en un entorno cliente.
- Prototipado de interfaces de chat con IA local: útil para validar flujos de conversación multi-turno en aplicaciones web antes de escalar a modelos mayores.
- Respuestas a preguntas simples de formato y estructura: puede generar borradores de texto cortos o completar plantillas en inglés, siempre con supervisión humana por su tendencia a afirmar datos erróneos con seguridad.
- Pruebas de integración de pipelines ONNX/WASM en CI: el modelo sirve como caso de prueba ligero para verificar compatibilidad de Transformers.js y operadores ONNX en entornos de integración continua.
- Aplicaciones offline o con restricciones de privacidad: al no requerir conexión a un servidor de inferencia, encaja en escenarios donde los datos del usuario no deben salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo se ejecuta en CPU mediante WebAssembly. El repositorio ocupa aproximadamente 0,1 GB (95 MB según la model card) y los pesos se expanden a float32 en memoria al cargar.
- GPU recomendadas: no aplica para el caso de uso previsto (navegador con WASM); no se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no aplica; el objetivo es ejecución en cliente web sin aceleración dedicada.
- Opciones de despliegue: Transformers.js 4 con `device: 'wasm'` y `dtype: 'q8'` (probado con 4.3.2); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para esta conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tpeek/Falcon-H1-Tiny-90M-Instruct-web | 90M | 4.096 tokens | ONNX (int8/float32) | falcon-llm-license | Hugging Face (conversion no oficial) |
| tiiuae/Falcon-H1-Tiny-90M-Instruct | 90M | no disponible | safetensors (original) | falcon-llm-license | Hugging Face (oficial TII) |
| onnx-community/Falcon-H1-Tiny-90M-Instruct-ONNX | 90M | no disponible | ONNX | falcon-llm-license | Hugging Face (fuente de la conversion) |

Las tres variantes comparten el mismo modelo base de 90M parámetros; la diferencia principal de la versión web es el recorte de contexto a 4.096 tokens y el uso de operaciones ONNX compatibles con WebAssembly. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo muy pequeño (90M parámetros): según la model card, a menudo afirma hechos incorrectos con confianza y puede ser prolijo; no debe confiarse en sus respuestas.
- Riesgo elevado de alucinación en conocimiento factual.
- Contexto limitado a 4.096 tokens, recortado respecto al modelo original.
- Soporte únicamente en inglés.
- Licencia falcon-llm-license: el uso y la distribución están sujetos a la Acceptable Use Policy de TII; si se comparte el modelo o trabajos derivados, deben transmitirse las mismas condiciones y una copia de la licencia, y no puede usarse para fines que contravengan dicha política.
- Conversión no oficial: no está producida ni avalada por TII.
- Requiere Transformers.js 4 (probado con 4.3.2); versiones anteriores no están verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/tpeek/Falcon-H1-Tiny-90M-Instruct-web
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-Tiny-90M-Instruct
- Fuente ONNX: https://huggingface.co/onnx-community/Falcon-H1-Tiny-90M-Instruct-ONNX
- Terminos de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Acceptable Use Policy de TII: https://falconllm.tii.ae/falcon-acceptable-use-policy.html
