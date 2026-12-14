# onocloud/onoai-flint-2.5-pro-ONNX-WebGPU

## Resumen

OnoAI Flint 2.5 Pro (ONNX-WebGPU) es una distribución del modelo OnoAI Flint 2.5 Pro, desarrollada por onocloud, empaquetada específicamente para su ejecución en navegador mediante ONNX Runtime GenAI y WebGPU. El repositorio apunta a la familia arquitectónica Qwen2 (según los tags del modelo) y está orientado a generación de texto conversacional, con soporte declarado para inglés y árabe. Su relevancia radica en ser una opción de inferencia local en cliente (transformers.js, in-browser) sin depender de servidores externos, algo poco común en modelos de este tamaño.

El paquete ocupa 3,2 GB en el repositorio, lo que sugiere pesos cuantizados o de precisión reducida compatibles con WebGPU, aunque no se especifica el detalle de cuantización en la información disponible. El acceso está restringido (gated): requiere aceptar las condiciones de la licencia propietaria onocloud-sovereign-license antes de descargar. No hay descargas ni likes registrados en el momento de la consulta, y la ficha se creó y actualizó en noviembre de 2026.

La información pública disponible es escasa: no se detallan parámetros totales, longitud de contexto, dataset de entrenamiento ni resultados de benchmarks. Esta ficha recoge únicamente lo verificable en los metadatos y marca explícitamente como "no disponible" todo lo demás.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (familia declarada en tags); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo de 3,2 GB; cuantización concreta no especificada) |
| Idiomas soportados | inglés (en), árabe (ar) |
| Licencia | onocloud-sovereign-license (propietaria, acceso restringido/gated) |
| Formato de pesos | ONNX (onnxruntime-genai), orientado a WebGPU |

## Arquitectura y entrenamiento

Los tags del repositorio indican que el modelo pertenece a la familia Qwen2, lo que implica una arquitectura transformer decoder-only con atención causal estándar. No obstante, no se publican en la información disponible el número de capas, dimensiones ocultas, cabezas de atención, ni si se aplicaron modificaciones como atención lineal o decodificación especulativa. Tampoco se especifica el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación.

El elemento diferencial del paquete es el runtime: se distribuye como modelo ONNX para onnxruntime-genai con soporte WebGPU, pensado para ejecutarse en el navegador vía transformers.js. El tag "fast-routing" sugiere algún mecanismo de enrutamiento optimizado para la inferencia en cliente, pero no se documenta su funcionamiento. El tamaño de 3,2 GB es coherente con pesos cuantizados para un modelo de tamaño medio, aunque no se confirma la precisión (INT8, INT4, FP16 u otra).

## Capacidades

- Generación de texto conversacional en inglés y árabe.
- Inferencia en navegador mediante WebGPU y ONNX Runtime GenAI (transformers.js).
- Enrutamiento rápido ("fast-routing") declarado en los tags, sin documentación técnica disponible.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multimodales (visión, audio): no disponible en la información.
- Modo thinking explícito: no disponible en la información.

## Casos de uso

- Asistentes conversacionales en navegador sin backend: el modelo puede ejecutarse íntegramente en el cliente vía WebGPU, lo que permite desplegar un chat en una aplicación web sin enviar datos a servidores externos, útil en escenarios de privacidad o entornos con conectividad limitada.
- Aplicaciones web con requisitos de soberanía de datos: la licencia onocloud-sovereign-license y el despliegue local encajan en organizaciones que exigen que el texto del usuario no salga del dispositivo.
- Soporte bilingüe inglés-árabe en interfaces web: el modelo declara ambos idiomas, por lo que puede emplearse en formularios, chats de ayuda o asistentes para usuarios arabófonos dentro de una aplicación web.
- Prototipado rápido de funcionalidades de IA en front-end: al integrarse con transformers.js, un equipo puede añadir generación de texto a una SPA sin montar infraestructura de GPU en servidor.
- Procesamiento de texto en dispositivos con GPU integrada: WebGPU permite aprovechar la GPU del equipo del usuario, reduciendo costes de cómputo en la nube para cargas moderadas.
- Filtrado y enrutamiento de consultas ("fast-routing"): el tag sugiere uso en la clasificación o direccionamiento rápido de peticiones dentro de un pipeline mayor, aunque la capacidad no está documentada y requeriría validación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 3,2 GB, lo que da una cota inferior aproximada del espacio de pesos en memoria, pero se desconoce el overhead de activaciones y del runtime WebGPU.
- GPU recomendadas: no disponible. Al ejecutarse vía WebGPU, depende del soporte del navegador y del driver; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la información; el requisito real es un navegador con WebGPU habilitado (Chrome, Edge u otros) y una GPU compatible.
- Opciones de despliegue: onnxruntime-genai y transformers.js en navegador con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa con alternativas de la misma categoría (modelos Qwen2 cuantizados o modelos ejecutables en navegador).

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar la licencia onocloud-sovereign-license en Hugging Face antes de descargar los pesos.
- Licencia propietaria: no es una licencia open source estándar; las condiciones de uso comercial deben revisarse en el texto de la licencia antes de integrar el modelo en producción.
- Idiomas limitados: solo se declaran inglés y árabe; no hay soporte documentado para castellano ni otros idiomas.
- Ausencia de datos técnicos: no se publican parámetros, contexto, cuantización ni proceso de entrenamiento, lo que dificulta evaluar su idoneidad sin pruebas propias.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos: no documentados.
- Dependencia del navegador y del driver WebGPU: el rendimiento y la compatibilidad pueden variar según el cliente y la GPU del usuario final.
- Sin benchmarks ni métricas de latencia publicadas: no es posible estimar throughput ni calidad frente a alternativas.
- Repositorio sin tracción registrada (0 descargas, 0 likes en el momento de la consulta): ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-flint-2.5-pro-ONNX-WebGPU
