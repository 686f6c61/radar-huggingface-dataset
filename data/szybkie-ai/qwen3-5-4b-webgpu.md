# szybkie-ai/Qwen3.5-4B-WebGPU

## Resumen

Qwen3.5-4B-WebGPU es una version empaquetada del modelo Qwen/Qwen3.5-4B, redistribuida por szybkie-ai para su uso en el navegador mediante el motor WebGPU de szybkie.ai. El modelo base lo desarrolla el equipo Qwen, y esta variante conserva los pesos sin modificaciones de arquitectura respecto al original, pero se presenta con pesos cuantizados a 4 bits y una capa de prediccion multi-token destinada a decodificacion especulativa.

El paquete resuelve un problema concreto: ejecutar un modelo de 4 mil millones de parametros de forma local en navegadores compatibles con WebGPU, sin depender de infraestructura de servidor. Es relevante ahora porque WebGPU permite acelerar la inferencia en el cliente y este empaquetado reduce el peso del repositorio a 2,5 GB, con una tabla de embeddings compartida.

El modelo se usa como modelo de comparacion en la demo de chat de szybkie.ai. La ficha se limita a los datos disponibles: parametros totales y contexto no figuran de forma explicita en la informacion proporcionada, por lo que se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B), con capa de prediccion multi-token para decodificacion especulativa |
| Parametros totales | 4 mil millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (pesos cuantizados a 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de 2,5 GB empaquetado para motor WebGPU) |

## Arquitectura y entrenamiento

El modelo deriva directamente de Qwen3.5-4B y, segun la model card, mantiene el modelo sin cambios respecto al original salvo el empaquetado: pesos cuantizados a 4 bits, una unica tabla de embeddings compartida (tied embedding table) y una capa anadida de prediccion multi-token que habilita decodificacion especulativa en el motor WebGPU de szybkie.ai. El tag `base_model_relation: quantized` confirma que se trata de una cuantizacion del modelo base.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para el modelo base. Tampoco se describe el esquema de cuantizacion concreto (por ejemplo, grupos, escala o metodo numerico). La innovacion destacable es el uso de prediccion multi-token para acelerar la generacion en un entorno de cliente con recursos limitados.

## Capacidades

- Generacion de texto en el navegador mediante WebGPU.
- Decodificacion especulativa gracias a la capa de prediccion multi-token integrada.
- Cuantizacion a 4 bits para reducir la huella de memoria en el cliente.
- Tabla de embeddings compartida para disminuir el tamano del paquete.
- Capacidades adicionales del modelo base (razonamiento, codigo, matematicas, tool calling, agentes o multilingue) no estan detalladas en la informacion proporcionada.

## Casos de uso

- Chat local en el navegador: permite conversar con un modelo de 4 mil millones de parametros sin enviar datos a un servidor, usando WebGPU para acelerar la inferencia en el cliente.
- Demo publica de comparacion: el empaquetado se emplea como modelo de comparacion en la demo de chat de szybkie.ai, por lo que sirve para evaluar calidad y latencia frente a otras opciones.
- Prototipado de aplicaciones web con IA: desarrolladores que quieran integrar generacion de texto en una pagina sin backend pueden cargar los pesos cuantizados desde el navegador.
- Entornos con privacidad estricta: al ejecutarse en el dispositivo, es adecuado para escenarios donde no se pueden enviar prompts a infrastructura externa.
- Evaluacion de WebGPU y decodificacion especulativa: util para medir el rendimiento de motores basados en WebGPU con pesos a 4 bits y prediccion multi-token.
- Educacion y divulgacion: sirve para demostrar el despliegue de modelos cuantizados en cliente y el funcionamiento de la decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos a 4 bits y un modelo de 4 mil millones de parametros, el repositorio ocupa 2,5 GB, lo que orienta el rango de memoria necesaria.
- GPU recomendadas: no disponible. Al ejecutarse con WebGPU, requiere un navegador y controladores compatibles con WebGPU; no se detallan modelos concretos de GPU.
- Cabe en GPU de consumo: no disponible de forma confirmada en la informacion proporcionada.
- Opciones de despliegue: motor WebGPU de szybkie.ai en el navegador. No se indican soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-WebGPU (szybkie-ai) | 4B | no disponible | 4-bit | apache-2.0 | Hugging Face, repo de 2,5 GB |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otras alternativas de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base Qwen/Qwen3.5-4B, del que esta variante es una cuantizacion empaquetada para WebGPU. No se han encontrado en la informacion proporcionada datos de otros modelos comparables.

## Limitaciones y advertencias

- La model card indica que el modelo base es propiedad del equipo Qwen y que todo el credito es suyo; esta variante solo aporta el empaquetado.
- Los pesos estan cuantizados a 4 bits, lo que puede degradar la calidad respecto al modelo base en tareas sensibles.
- La ejecucion depende de WebGPU: navegadores o dispositivos sin soporte no podran usar el paquete.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3.5-4B.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que no se puede verificar el rendimiento real frente al modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/szybkie-ai/Qwen3.5-4B-WebGPU
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Demo de chat: https://www.szybkie.ai/en/skrootlm/play/
