# Vinmac2201/altimeter-cpl-tutor

## Resumen

Altimeter CPL tutor es un modelo de generación de texto derivado de SmolLM2-135M-Instruct, publicado por el usuario Vinmac2201 en Hugging Face. No se distribuye como un repositorio autónomo de Transformers.js, sino como un grafo ONNX fusionado (dialogue.onnx, 138.002.450 bytes) que consume una aplicación web llamada Altimeter, la cual aporta el tokenizador y la configuración desde la revisión fijada de onnx-community/SmolLM2-135M-Instruct-ONNX-MHA. El modelo está afinado sobre material de cursos de aviación y se presenta explícitamente como una ayuda de estudio para la licencia CPL (Commercial Pilot Licence), no como una herramienta para decisiones operacionales de vuelo.

Por su tamaño (135 millones de parámetros, heredados íntegramente del modelo base) y su empaquetado ONNX orientado a ONNX Runtime Web, el interés técnico del artefacto no está en la capacidad bruta del modelo sino en el patrón de despliegue: inferencia en el navegador del cliente, descarga bajo demanda, verificación de integridad por tamaño y SHA-256, y caché local. Es un ejemplo de modelo de dominio muy pequeño y especializado que se ejecuta sin backend.

La relevancia actual es doble: por un lado, muestra cómo un modelo de 135M puede empaquetarse para uso educativo con coste de infraestructura cero; por otro, ilustra los límites de esa aproximación, ya que la propia model card advierte de que las comprobaciones de la aplicación pueden no detectar errores. La licencia no está declarada en el repositorio y el autor remite a los términos del modelo upstream y a los derechos del material fuente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2), exportado a ONNX; el modelo base usa atención multi-cabeza (variante MHA según la revisión referenciada) |
| Parámetros totales | 135 millones (heredados de SmolLM2-135M-Instruct) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende de la configuración fijada del modelo base) |
| Tipos de cuantización | no disponible; el artefacto distribuido es un grafo ONNX cuyo tamaño (138 MB) es coherente con pesos en precisión original, no cuantizados |
| Idiomas soportados | no disponible (no declarados en el repositorio) |
| Licencia | no disponible |
| Formato de pesos | ONNX (dialogue.onnx, grafo fusionado); tokenizador y configuración se toman de onnx-community/SmolLM2-135M-Instruct-ONNX-MHA |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 135M de parámetros procedente de SmolLM2-135M-Instruct, que se distribuye aquí como un único grafo ONNX fusionado de 138.002.450 bytes con SHA-256 e4278a477ae9ba6ae3dbe61220012bae2b8e10ff80e74a592fcd6a209be04f6e. El repositorio no contiene el tokenizador ni la configuración: la aplicación Altimeter los toma de una revisión fijada de onnx-community/SmolLM2-135M-Instruct-ONNX-MHA y los combina con un manifiesto propio (tutor-model.json). La inferencia se ejecuta con Transformers.js sobre ONNX Runtime Web en el navegador.

Según la model card, el modelo fue afinado sobre material de cursos de aviación. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se publican los PDF de origen, los escaneos, el texto extraído ni los checkpoints de entrenamiento, lo que impide reproducir el ajuste o auditar la calidad de los datos. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, modos de razonamiento) más allá de la propia optimización de despliegue en el navegador.

## Capacidades

- Generación de texto autoregresiva en el navegador, sin backend, mediante Transformers.js y ONNX Runtime Web.
- Respuestas de ayuda al estudio sobre contenido de cursos de aviación (materia CPL), presumiblemente en formato de diálogo multi-turno.
- Verificación de integridad del artefacto en el cliente: la aplicación comprueba tamaño y SHA-256 antes de cachear el modelo.
- Capacidad de razonamiento, código y matemáticas: no documentada específicamente para este ajuste; la herencia de SmolLM2-135M-Instruct sugiere capacidades muy limitadas en estas áreas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el artefacto es exclusivamente de texto.

## Casos de uso

- Ayuda de estudio para la licencia CPL: el modelo responde preguntas sobre el temario de aviación con el que fue afinado, integrado en la aplicación Altimeter como tutor de repaso; su tamaño permite ejecutarlo en el dispositivo del estudiante sin coste de servidor.
- Demo educativa de inferencia en navegador: sirve como referencia técnica para equipos que quieran desplegar un modelo pequeño con Transformers.js, incluyendo el patrón de descarga bajo demanda, verificación SHA-256 y caché en el cliente.
- Prototipado de tutores de dominio acotado: el flujo (ajuste de un modelo de 135M sobre material propio, exportación a ONNX y consumo desde una app web) es replicable para otros dominios con presupuesto de infraestructura nulo.
- Generación de preguntas de repaso: en un contexto de estudio, el modelo puede producir cuestionarios o explicaciones breves sobre el material del curso, siempre con revisión humana del resultado.
- Aplicaciones sin conectividad o con requisitos de privacidad: al ejecutarse en el navegador y cachearse localmente, no requiere enviar las consultas del usuario a un servidor, lo que resulta adecuado para entornos con restricciones de red.
- Pruebas de integración de ONNX Runtime Web: útil como artefacto de prueba para validar pipelines de carga, verificación de hashes y gestión de caché en aplicaciones web que distribuyan modelos.
- No se recomienda su uso en asistencia operacional de vuelo, planificación de combustible, navegación ni ninguna decisión con implicaciones de seguridad, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni métricas específicas del dominio de aviación, ni comparaciones con el modelo base. Tampoco se documentan latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario previsto; el modelo se ejecuta en el navegador mediante ONNX Runtime Web y consume memoria del dispositivo del cliente. El artefacto pesa 138 MB, por lo que la huella en memoria es del orden de cientos de MB incluyendo el runtime y las activaciones.
- GPU recomendadas: no disponible. Al ejecutarse en el navegador, el rendimiento depende de la aceleración disponible en el cliente (WebGPU o WebGL en navegadores modernos) o de la CPU en caso contrario.
- ¿Cabe en GPU de consumo? Sí, con amplia holgura: 135M de parámetros ocupan menos de 1 GB en fp16/fp32. Cualquier GPU de consumo reciente puede alojarlo si se sirve con un backend tradicional.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (escenario documentado). Para un despliegue servidor, el modelo base SmolLM2-135M-Instruct es compatible con llama.cpp, Ollama, vLLM y TGI, aunque el grafo ONNX de este repositorio está pensado para el runtime web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Altimeter CPL tutor (este modelo) | 135M | no disponible | no disponible | ONNX (grafo fusionado) | Repositorio de 0,1 GB, sin tokenizador ni config; requiere app externa |
| SmolLM2-135M-Instruct (base) | 135M | no disponible en esta ficha | Apache 2.0 (según el modelo upstream) | safetensors, GGUF, ONNX | Repositorio completo y autónomo |
| SmolLM2-360M-Instruct | 360M | no disponible en esta ficha | Apache 2.0 (según el modelo upstream) | safetensors, GGUF, ONNX | Repositorio completo y autónomo |
| Qwen2.5-0.5B-Instruct | 500M | no disponible en esta ficha | Apache 2.0 (según el modelo upstream) | safetensors, GGUF | Repositorio completo y autónomo |

La comparación relevante es con el propio modelo base: este artefacto no añade capacidad de contexto ni de idioma documentada, sino un ajuste de dominio y un empaquetado específico para una aplicación. Frente a alternativas algo mayores (360M, 500M), pierde en capacidad general pero gana en tamaño de descarga y en el flujo de verificación e integración en navegador. Los datos de contexto y licencia de los modelos comparados deben confirmarse en sus respectivas model cards.

## Limitaciones y advertencias

- El autor declara explícitamente que es una ayuda de estudio de aviación y no debe usarse para decisiones operacionales de vuelo.
- Las respuestas se contrastan con evidencia del curso y comprobaciones del lado de la aplicación, pero esas comprobaciones pueden pasar por alto errores.
- Con 135M de parámetros, la tasa de alucinación en preguntas técnicas es un riesgo alto; no hay evaluación publicada que la cuantifique.
- Sesgos conocidos: no documentados; al no publicarse la composición del dataset de ajuste, no es posible evaluar sesgos de dominio ni de idioma.
- Idiomas soportados no declarados; el rendimiento fuera del idioma del material de entrenamiento es incierto.
- Licencia no disponible: antes de redistribuir o reutilizar el modelo hay que verificar los términos del modelo upstream y los derechos del material fuente, tal como indica el autor.
- El repositorio no es autónomo: sin el tokenizador y la configuración fijados por la aplicación, el grafo no es directamente utilizable con Transformers.js estándar.
- No se publican checkpoints, datos de entrenamiento ni scripts, lo que impide reproducir el ajuste y auditar su calidad.
- Uso comercial: sin licencia declarada, no puede asumirse permiso de uso comercial.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Vinmac2201/altimeter-cpl-tutor
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio ONNX de referencia para tokenizador y configuración: https://huggingface.co/onnx-community/SmolLM2-135M-Instruct-ONNX-MHA
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
