# OpenDeaf/OpenDeaf1-0.8B-ONNX

## Resumen

OpenDeaf1-0.8B-ONNX es una exportación en formato ONNX del modelo Qwen3.5-0.8B de 0,8 mil millones de parámetros, adaptada por OpenDeaf mediante la fusión de un adaptador destilado de rango 16 (OpenDeaf v2) en las 72 proyecciones MLP del modelo base antes de aplicar cuantización de 4 bits por bloques. El resultado es un grafo de texto únicamente, sin codificador de visión, generador de movimiento ni entrada de vídeo, destinado a ejecutarse en el navegador a través de Transformers.js 4.3.2 con el backend WebGPU.

El caso de uso principal es un "planner" de clasificación de estados deónticos (status6): dado un enunciado en inglés, chino mandarín o cantonés, el modelo debe emitir un único token que clasifica la acción como afirmada (A), negada (B), todavía no producida (C), prohibida (D), sin especificar (E) o no requerida (F), con el modo de razonamiento desactivado. Secundariamente se ha probado la condensación de subtítulos en cantonés y en inglés, aunque el propio autor la califica de experimental.

La relevancia radica en su despliegue ligero: el repositorio ocupa 0,6 GB y el modelo se distribuye bajo licencia Apache 2.0, lo que permite inferencia en cliente (navegador o Node.js) sobre textos multilingües con pesos en 4 bits. No obstante, el modelo no incluye capacidades de generación de lengua de signos pese al nombre del proyecto, y el autor advierte que las pruebas de WebGPU en navegador no se han realizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (el metadata original selecciona dos sesiones de texto) |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (cuantizacion de 4 bits por bloques) |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (repo de 0,6 GB), con tokenizador incluido; dos sesiones de texto |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros. OpenDeaf fusiona el adaptador destilado v2 de rango 16 en las 72 proyecciones MLP del modelo base antes de aplicar cuantización de 4 bits por bloques, produciendo un grafo ONNX con dos sesiones de texto. Los pesos, grafos de texto y tokenizador proceden de onnx-community/Qwen3.5-0.8B-ONNX (revisión 8fe9dbe3fb39fe902e18df9be84b6a0ac77ae0f6), y el adaptador tiene el hash SHA-256 ca5bdc1f3716d7118e0f30762fa609b38282795958a76edc211ba7aa84e8a4d1.

No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La información disponible tampoco indica innovaciones de decodificación (decodificación especulativa, atención lineal u otras); la única técnica destacada es el uso de cuantización q4f16 por bloques para reducir el tamaño a 0,6 GB y permitir ejecución en WebGPU. Se omite cualquier codificador de visión, por lo que no hay capacidades de imagen-texto pese a la etiqueta image-text-to-text del repo.

## Capacidades

- Generación de texto y conversación en inglés, chino mandarín y cantonés.
- Clasificación de estados deónticos (status6): emite un token único que etiqueta una acción como A (afirmada), B (negada), C (todavía no), D (prohibida), E (sin especificar) o F (no requerida), con el modo de razonamiento desactivado.
- Condensación de subtítulos (experimental): resumen de clips en cantonés y en inglés con prompts específicos y decodificación greedy.
- Soporte de flujos "planner" con prompt prellenado, pensado para integración en agentes o pipelines de decisión.
- No soporta visión, audio, entrada de vídeo ni generación de lengua de signos; no hay indicios de tool calling/function calling.
- Ejecución en navegador mediante Transformers.js 4.3.2 y ONNX Runtime, con backend WebGPU (dtype q4f16) o CPU.

## Casos de uso

- Clasificación de enunciados en un asistente de traducción o accesibilidad: el modelo recibe un prompt status6 con la cláusula objetivo y devuelve una etiqueta A–F, permitiendo filtrar frases afirmadas, negadas, prohibidas o no requeridas antes de mostrarlas al usuario.
- Detección de negaciones en subtítulos automáticos de cantonés: usar la etiqueta B para marcar segmentos negados y evitar errores de polaridad en resúmenes o traducciones.
- Moderación ligera en el navegador: comprobar si una frase contiene una prohibición (D) o una acción no requerida (F) en tiempo real sin enviar texto a un servidor.
- Condensación de subtítulos para clips cortos en cantonés: aplicar el prompt "請以繁體中文簡短概括以下字幕。" con prellenado "摘要：" y decodificación greedy para generar un resumen de una línea, manteniendo el subtítulo original para validación.
- Condensación de subtítulos en inglés hacia cantonés: usar el prompt "濃縮以下字幕，用一句廣東話概括重點。" con prellenado "廣東話：" en clips cortos de una o dos frases.
- Pruebas de integración en aplicaciones web con Transformers.js: cargar el modelo con `AutoModelForCausalLM.from_pretrained` en `device: 'webgpu'` y `dtype: 'q4f16'` para prototipar clasificadores de estado en cliente.
- Validación de pipelines de agentes: usar el modelo como planificador de bajo coste que decide si una acción está permitida, negada o pendiente antes de invocar una herramienta externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas pruebas reportadas en la model card son "smoke tests" en Transformers.js 4.3.2 con ONNX Runtime Node 1.30.0 en CPU:

| Prueba | Entrada | Salida esperada | Resultado reportado |
|---|---|---|---|
| Smoke test CPU | "我今日食咗飯。" | A (afirmada) | A |
| Smoke test CPU | "I did not drink water." | B (negada) | B |
| Smoke test CPU | "唔准喺度食嘢！" | D (prohibida) | D |

No hay datos de latencia, throughput ni evaluación en WebGPU de navegador; la model card indica que la ejecución en WebGPU no ha sido probada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,6 GB con pesos en q4f16.
- GPU recomendadas: no disponible; el autor solo confirma ejecución en CPU con ONNX Runtime Node 1.30.0 y declara soporte de WebGPU sin haberlo probado en navegador.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio (0,6 GB) el modelo es apto para equipos con pocos recursos, pero no se aportan mediciones.
- Opciones de despliegue: Transformers.js 4.3.2 con `AutoModelForCausalLM` y `AutoTokenizer`, ONNX Runtime 1.30.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparativas en la información proporcionada. Como referencia estructural, el modelo deriva de Qwen/Qwen3.5-0.8B, pero no se han publicado cifras que permitan compararlo con alternativas de la misma categoría (0,8B, multilingüe, ONNX/WebGPU) en parámetros, contexto, rendimiento o licencia. No disponible.

## Limitaciones y advertencias

- El resultado status6 debe validarse antes de usarse: una etiqueta de estado no puede generar lengua de signos ni confirmar la intención de una persona.
- La condensación de subtítulos es experimental: una instrucción genérica produjo un único cero en un clip coloquial en cantonés, y otros prompts perdieron horas o localizaciones.
- Los ejemplos que funcionan requieren prompts concretos, prellenado del asistente, decodificación greedy y modo de razonamiento desactivado; el autor advierte que no establecen precisión general.
- Se debe conservar el subtítulo original y verificar nombres, horas, localizaciones y negaciones.
- WebGPU en navegador no está probado; la única evidencia es en CPU con ONNX Runtime Node 1.30.0.
- Riesgo de alucinación y sesgos lingüísticos: el modelo solo cubre yue, zh y en; no hay evaluación de sesgos ni de precisión fuera de los tres casos de humo.
- Licencia Apache 2.0: permite uso comercial, pero no exime de las advertencias anteriores ni de los términos del modelo base Qwen3.5-0.8B.
- No equiparar las etiquetas de estado con decisiones automáticas sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-0.8B-ONNX
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX/tree/8fe9dbe3fb39fe902e18df9be84b6a0ac77ae0f6
- Hash SHA-256 del adaptador v2: ca5bdc1f3716d7118e0f30762fa609b38282795958a76edc211ba7aa84e8a4d1
