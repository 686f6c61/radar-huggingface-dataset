# zelusmeetai/DR-Tulu2-4B-Q4_0-GGUF

## Resumen

DR-Tulu2-4B-Q4_0-GGUF es una cuantización pura en Q4_0 del modelo allenai/DR-Tulu2-4B, publicada por el usuario zelusmeetai. El modelo base es un transformer denso de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) desarrollado por el Allen Institute for AI (AI2), empaquetado en formato GGUF para su uso con llama.cpp.

La particularidad de esta publicación es que mantiene todos los pesos de bloque en Q4_0 sin mezclar otros tipos de cuantización, algo poco habitual en los GGUF publicados habitualmente. El autor justifica esta decisión por la necesidad del backend Qualcomm Hexagon (NPU) de llama.cpp y de sus propias pruebas de autodiagnóstico en GPU, que requieren bloques Q4_0 homogéneos.

El resultado es un archivo de 2.380.006.592 bytes (unos 2,4 GB) que ocupa aproximadamente la mitad que el Q8_0 del que deriva, lo que lo hace adecuado para despliegue en dispositivo (on-device) y en entornos con memoria limitada. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base allenai/DR-Tulu2-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos de bloque en Q4_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo DR-Tulu2-4B-Q4_0.gguf) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del archivo | 2.380.006.592 bytes (~2,4 GB) |
| SHA-256 del archivo | 6cf4c72251d333fa0d824e4c6d7886bad1a9e3eb6a394d441a7cf01d28d6fe62 |
| Modelo base | allenai/DR-Tulu2-4B |
| Origen de la cuantizacion | allenai_DR-Tulu2-4B-Q8_0.gguf de bartowski/allenai_DR-Tulu2-4B-GGUF @ 71847f39f71b2c9efa2eb76676c599f008e8fd22 |
| Herramienta | llama-quantize de llama.cpp release b13042 |
| Comando | llama-quantize --allow-requantize --pure allenai_DR-Tulu2-4B-Q8_0.gguf DR-Tulu2-4B-Q4_0.gguf Q4_0 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base allenai/DR-Tulu2-4B mas alla de su caracter denso y su numero de parametros. Esta publicacion concreta no aporta datos sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO), por lo que esos aspectos deben consultarse en la model card del modelo base de AI2.

Lo que si documenta esta ficha es el proceso de cuantizacion: se parte del GGUF Q8_0 generado por bartowski, se aplica `llama-quantize` con las opciones `--allow-requantize` y `--pure` para forzar que todos los tensores de bloque queden en Q4_0, y se obtiene un unico archivo. La opcion `--pure` es la innovacion tecnica relevante aqui: evita la mezcla de tipos (por ejemplo, tensores de atencion o de embeddings en Q5_K o Q6_K) que suelen introducir las cuantizaciones hibridas, garantizando compatibilidad con el backend Hexagon de llama.cpp y con pruebas de GPU que asumen bloques Q4_0 uniformes.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica un uso previsto de dialogo multi-turno.
- Razonamiento y respuesta a instrucciones: heredadas del modelo base allenai/DR-Tulu2-4B, si bien esta publicacion no documenta capacidades especificas.
- Inferencia en dispositivo: disenado para ejecutarse en llama.cpp, incluido el backend Qualcomm Hexagon (NPU).
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere uso a traves de APIs compatibles con el formato de llama.cpp.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision, audio o modo thinking: no documentado en la informacion disponible para esta cuantizacion.

## Casos de uso

- Despliegue en dispositivo movil o embebido: el archivo de 2,4 GB en Q4_0 encaja en telefonos de gama alta y placas con NPU Qualcomm, donde el backend Hexagon de llama.cpp puede acelerar la inferencia sin depender de la nube.
- Asistente conversacional local: gracias al tag `conversational` y a un tamano manejable, puede integrarse en aplicaciones de escritorio o moviles que requieran privacidad total, sin enviar datos a servidores externos.
- Prototipado rapido en portatil: un modelo de 4,2 mil millones de parametros en Q4_0 se ejecuta en CPU con llama.cpp en equipos de consumo, lo que permite validar prompts y flujos antes de pasar a produccion.
- Pruebas de autodiagnostico de GPU: el autor menciona explicitamente que este archivo sirve para su GPU self-test, por lo que es util como referencia de bloques Q4_0 homogeneos en pipelines de validacion de hardware.
- Inferencia en el borde con requisitos de memoria estrictos: en escenarios de IoT industrial o automocion donde el presupuesto de RAM/VRAM es limitado, la cuantizacion Q4_0 reduce el peso a la mitad respecto a Q8_0.
- Servicio de chat de bajo coste autoalojado: con llama.cpp server o endpoints compatibles, puede desplegarse en una unica GPU de consumo para dar servicio a un volumen moderado de usuarios con latencia aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GB solo para los pesos en Q4_0; con overhead de contexto y cache KV, el consumo real ronda los 3-4 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060). Para mayor throughput, RTX 4090 o A100/H100 si se sirven varias peticiones concurrentes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo con 4 GB o mas; tambien en CPU con 4-6 GB de RAM libre.
- Opciones de despliegue: llama.cpp (CLI, llama-server), Ollama (mediante importacion del GGUF), y cualquier runtime compatible con GGUF. El backend Hexagon esta disponible en las builds de llama.cpp que lo soportan.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DR-Tulu2-4B-Q4_0-GGUF (esta ficha) | 4,2 B | No disponible | Q4_0 puro | Apache-2.0 | GGUF en HF |
| allenai/DR-Tulu2-4B (base) | 4,2 B | No disponible | Safetensors (original) | Apache-2.0 | HF |
| bartowski/allenai_DR-Tulu2-4B-GGUF | 4,2 B | No disponible | Q8_0 y otras mezcladas | Apache-2.0 | GGUF en HF |

La comparativa con modelos de otras familias (por ejemplo, Llama 3.2 3B, Qwen2.5 3B o Phi-3.5-mini) no esta disponible en la informacion proporcionada; no se dispone de datos de rendimiento del modelo base para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision respecto al modelo original en safetensors y al Q8_0 intermedio; puede degradar tareas sensibles como matematicas o codigo.
- El repositorio no incluye resultados de evaluacion que permitan cuantificar esa degradacion.
- No se documentan sesgos conocidos, pero al heredarse del modelo base, los sesgos de este aplican sin cambios.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4 B de parametros; no hay datos especificos de esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de que el repositorio original declara Apache-2.0 sin incluir archivo LICENSE; el archivo incluido aqui es el texto canonico de apache.org.
- No se especifican los idiomas soportados; se desconoce el rendimiento en castellano.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre la calidad de la cuantizacion.
- El tag `endpoints_compatible` no garantiza compatibilidad con APIs de terceros; conviene verificar el formato concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/DR-Tulu2-4B-Q4_0-GGUF
- Modelo base: https://huggingface.co/allenai/DR-Tulu2-4B
- GGUF de origen (bartowski): https://huggingface.co/bartowski/allenai_DR-Tulu2-4B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
