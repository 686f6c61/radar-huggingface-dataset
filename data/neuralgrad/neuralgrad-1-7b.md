# neuralgrad/NeuralGrad-1.7B

## Resumen

NeuralGrad-1.7B es una variante del modelo Qwen3-1.7B del equipo Qwen, derivada por el usuario neuralgrad para funcionar como tutor en el navegador dentro de su curso sobre IA para principiantes (neuralgrad.com). La adaptacion se apoya en WebLLM y WebGPU: el modelo se ejecuta integramente en el equipo del usuario, de modo que las preguntas no salen del dispositivo. La descarga del repositorio ocupa aproximadamente 916 MB.

Tecnicamente es la version cuantizada en 4 bits para navegadores preparada por MLC (Qwen3-1.7B-q4f16_1-MLC), con un unico cambio: el vocabulario se recorto a 98.304 entradas, conservando piezas de ingles y codigo y eliminando muchas de otros idiomas. No hubo entrenamiento adicional ni ajuste fino. Se publica bajo licencia Apache 2.0 y con 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un modelo recien creado y sin adopcion publica.

Su relevancia es practica: demuestra como reducir el tamano de un modelo de 1,7B para inferencia local en navegador con privacidad por diseno y un coste de descarga inferior a 1 GB, a cambio de sacrificar cobertura multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3 (base Qwen/Qwen3-1.7B), cuantizado para WebLLM/MLC |
| Parametros totales | 1,7 mil millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en formato q4f16_1-MLC |
| Idiomas soportados | Ingles (el vocabulario recortado degrada el resto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (para web-llm) con libreria lib.wasm de WebLLM 0.2.89 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del Qwen3-1.7B publicado por el equipo Qwen, sin modificaciones estructurales ni entrenamiento posterior. La transformacion aplicada por el autor de la ficha se limita a dos elementos: el vocabulario se reduce a 98.304 entradas, manteniendo las piezas orientadas a ingles y a codigo y descartando muchas correspondientes a otros idiomas, y se genera una libreria wasm (lib.wasm) derivada del programa de MLC para este modelo, compatible con WebLLM 0.2.89.

Los datos de entrenamiento, el numero de tokens, la composicion del dataset y si hubo etapas de RLHF o DPO corresponden al modelo base Qwen3-1.7B y no se detallan en la informacion proporcionada. Tampoco se documenta ninguna innovacion adicional (decodificacion especulativa, atencion linear o modos de razonamiento) mas alla de la cuantizacion a 4 bits y del recorte de vocabulario.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (pipeline text-generation, tag conversational).
- Generacion y comprension de fragmentos de codigo, dado que las piezas de codigo del vocabulario se conservaron.
- Ejecucion local en el navegador mediante WebLLM y WebGPU, sin envio de datos a servidores externos.
- Funcion de tutor en el curso neuralgrad.com, orientado a preguntas de introduccion a la IA.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles; el resto de idiomas funciona peor que en el original.
- Vision, audio y modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Tutor interactivo en cursos de IA para principiantes: el modelo responde preguntas dentro del navegador del alumno con WebLLM y WebGPU, manteniendo las preguntas en el equipo; es adecuado por su tamano reducido (descarga de 916 MB) y por la naturaleza acotada del dominio del curso.
- Formacion y demo educativa de inferencia en navegador: permite mostrar en clase como se carga un modelo cuantizado a 4 bits y se ejecuta en el cliente sin backend, usando el repositorio tal cual con WebLLM 0.2.89.
- Asistente de documentacion tecnica en ingles: puede integrarse en una pagina web para resolver dudas sobre APIs o fragmentos de codigo, aprovechando la conservacion de piezas de codigo en el vocabulario.
- Correccion basica de ejercicios de programacion introductoria: el modelo puede revisar y comentar fragmentos de codigo en ingles dentro de una interfaz web, aunque sus respuestas deben contrastarse con el material del curso.
- Prototipado de aplicaciones web con privacidad por diseno: util como primera version de un chatbot local en entornos donde no se permite salida de datos, al ejecutarse todo en el cliente.
- Evaluacion comparativa de recorte de vocabulario: sirve como caso de estudio para medir el impacto de reducir el vocabulario a 98.304 entradas sobre el tamano del binario y la calidad en ingles frente al Qwen3-1.7B-q4f16_1-MLC original.
- Chat de apoyo en ingles para principiantes en entornos con conectividad limitada: al no depender de una API remota tras la descarga inicial, funciona una vez cargado el modelo en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador: requiere un navegador con WebGPU y soporte de `shader-f16`; el modelo esta cuantizado a 4 bits (q4f16_1-MLC).
- Descarga: aproximadamente 916 MB para el repositorio completo.
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; por el tamano del repositorio (unos 0,9 GB) y la cuantizacion a 4 bits de un modelo de 1,7B, el uso de memoria deberia situarse en el orden de 1 a 2 GB, aunque no se confirma en la model card.
- GPU recomendadas: no disponible; el requisito documentado es WebGPU con `shader-f16`, sin lista de GPUs validada.
- Compatibilidad con GPU de consumo: no se especifican modelos concretos (RTX, Apple Silicon u otros) en la informacion disponible.
- Opciones de despliegue: WebLLM con el paquete lib.wasm ajustado al vocabulario reducido, version 0.2.89; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| neuralgrad/NeuralGrad-1.7B | 1,7B (base Qwen3-1.7B) | no disponible | 4 bits, q4f16_1-MLC | Ingles | Apache 2.0 | Publicado en HF, 0 descargas, 0 likes |
| mlc-ai/Qwen3-1.7B-q4f16_1-MLC | 1,7B | no disponible | 4 bits, q4f16_1-MLC | Multilingue (original Qwen3) | Apache 2.0 (heredada de Qwen3) | Referencia de MLC; vocabulario completo |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Peso completo y variantes cuantizadas | Multilingue | Apache 2.0 | Modelo base oficial del equipo Qwen |

La diferencia de NeuralGrad-1.7B frente al q4f16_1-MLC de MLC y frente a Qwen3-1.7B es el recorte del vocabulario a 98.304 entradas y la libreria wasm adaptada, sin reentrenamiento; el contexto y el rendimiento no constan en la informacion proporcionada.

## Limitaciones y advertencias

- Vocabulario reducido: otros idiomas distintos del ingles funcionan peor que en Qwen3-1.7B original; el modelo esta orientado al ingles.
- Sin entrenamiento adicional: no se ha ajustado para la tarea de tutor; sus respuestas pueden contener errores y deben compararse con la leccion del curso.
- Requisito de entorno: necesita navegador con WebGPU y soporte de `shader-f16`; sin ello no funciona.
- Modelo pequeno: con 1,7B de parametros y cuantizacion a 4 bits es propenso a alucinaciones y a errores en razonamiento o calculos.
- Dependencia de WebLLM 0.2.89: la libreria lib.wasm esta ajustada a esa version, por lo que cambios de version de WebLLM pueden romper la integracion.
- Licencia: Apache 2.0 permite uso comercial, pero la informacion no incluye avisos adicionales del autor ni garantiza la coherencia con los terminos del modelo base Qwen3-1.7B.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes.
- No se documentan datos sobre sesgos ni sobre calidad en tareas fuera del ambito educativo del curso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neuralgrad/NeuralGrad-1.7B
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Version MLC de referencia: https://huggingface.co/mlc-ai/Qwen3-1.7B-q4f16_1-MLC
- WebLLM: https://github.com/mlc-ai/web-llm
- Curso del autor: https://neuralgrad.com
