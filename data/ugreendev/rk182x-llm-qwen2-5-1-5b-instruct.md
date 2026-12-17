# UGREENDEV/RK182X-LLM-Qwen2.5-1.5B-Instruct

## Resumen

UGREENDEV/RK182X-LLM-Qwen2.5-1.5B-Instruct es una conversion a formato RKNN del modelo Qwen/Qwen2.5-1.5B-Instruct, orientada a la ejecucion de un LLM de 1.5B parametros sobre los chips NPU RK1820 y RK1828 de Rockchip. El repositorio, publicado por UGREENDEV, incluye pesos cuantizados en w4a16 y una configuracion preparada para 8 nucleos NPU con una longitud de contexto de 10752 tokens (10,5k) y KVCache en fp16.

El interes practico de esta ficha radica en que no es un modelo entrenado desde cero: es un derivado cuantizado y empaquetado para hardware especifico, lo que condiciona por completo su despliegue. Frente a las distribuciones GGUF o safetensors habituales de Qwen2.5-1.5B-Instruct, esta version solo es utilizable con el runtime RKNN v1.1.0 y los drivers correspondientes, y no con vLLM, llama.cpp u Ollama.

La relevancia actual esta en el creciente ecosistema de inferencia en el borde (edge) con aceleradores NPU integrados en SoCs, donde un modelo de 1.5B en w4a16 con 10,5k de contexto permite asistentes conversacionales locales sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10752 tokens (10,5k) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache en fp16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | RKNN (runtime v1.1.0); tags adicionales gguf y rknn en el repositorio |
| Chips soportados | RK1820, RK1828 |
| Nucleos NPU | 8 |
| Version de runtime | RKNN Runtime v1.1.0 |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del transformer denso Qwen2.5-1.5B-Instruct. La cuantizacion aplicada es w4a16, es decir, pesos en 4 bits y activaciones en 16 bits, con una KVCache mantenida en fp16 para preservar la precision durante la generacion. La configuracion publicada (directorio `Qwen2.5-1.5B-Instruct-w4a16-8-10752`) fija 8 nucleos NPU y una ventana de contexto de 10752 tokens.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base en la documentacion proporcionada: no se detallan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas de la conversion RKNN mas alla de la propia cuantizacion w4a16 y el empaquetado para el runtime.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno, con plantilla de chat heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones, limitado por el tamano de 1.5B parametros.
- Generacion de codigo y matematicas basicas, con el nivel esperable en un modelo de 1.5B.
- Capacidad multilingue heredada del modelo base (el repositorio no enumera idiomas explicitamente).
- Longitud de contexto de 10752 tokens, suficiente para conversaciones largas o documentos cortos.
- Inferencia en el dispositivo sobre NPU RK1820/RK1828 mediante RKNN Runtime v1.1.0.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en dispositivos con SoC Rockchip RK1820 o RK1828: el modelo cabe en el NPU con cuantizacion w4a16 y 10,5k de contexto, permitiendo dialogos multi-turno sin conexion a la nube.
- Generacion de texto en el borde para electrodomesticos o equipos industriales: respuestas a instrucciones en lenguaje natural sobre el propio dispositivo, con latencia determinada por el NPU de 8 nucleos.
- Automatizacion de resumenes y extraccion de informacion de documentos cortos: la ventana de 10752 tokens permite procesar correos, notas o informes breves en local.
- Prototipado de aplicaciones de IA en hardware Rockchip: el repositorio incluye checksums SHA-256 y configuracion lista para usar, lo que simplifica la validacion en fase de desarrollo.
- Educacion y demostraciones de LLM en el borde: modelo pequeno y de licencia Apache 2.0, adecuado para ensenar inferencia cuantizada sobre NPU.
- Asistencia a la escritura y generacion de codigo en editores o herramientas locales: el modelo base Qwen2.5-1.5B-Instruct tiene capacidades razonables de codigo para su tamano, utiles en autocompletado o generacion de fragmentos.
- Chat de bajo consumo en dispositivos alimentados por bateria: la cuantizacion w4a16 reduce el ancho de banda de memoria y el consumo frente a pesos en fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo se ejecuta en el NPU del chip, no en GPU; el repositorio ocupa 1,5 GB en disco. Con cuantizacion w4a16, el peso de los parametros ronda los 0,75 GB, mas la KVCache en fp16 para 10752 tokens.
- GPU recomendadas: no aplica; el modelo esta empaquetado para NPU RK1820 y RK1828.
- Compatibilidad con GPU de consumo: no disponible; no es un formato ejecutable en GPU convencional.
- Opciones de despliegue: RKNN Runtime v1.1.0 con el driver correspondiente; verificacion de version en dispositivo con `rknn-smi -v`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato RKNN.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| UGREENDEV/RK182X-LLM-Qwen2.5-1.5B-Instruct | 1.5B | 10752 | RKNN (w4a16) | Apache 2.0 | NPU RK1820/RK1828 |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32768 (segun modelo base) | safetensors | Apache 2.0 | GPU/CPU, vLLM, llama.cpp |
| Qwen/Qwen2.5-1.5B-Instruct (GGUF) | 1.5B | 32768 | GGUF | Apache 2.0 | llama.cpp, Ollama |

La diferencia principal frente al modelo base es el formato y el hardware objetivo: esta version sacrifica portabilidad (solo NPU Rockchip) y reduce el contexto a 10752 tokens, a cambio de inferencia eficiente en el chip. Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- El modelo solo funciona en chips RK1820 y RK1828 con RKNN Runtime v1.1.0 y el driver correspondiente; no es portable a GPU ni a otros formatos sin reconversion.
- La cuantizacion w4a16 puede degradar la calidad respecto al modelo base en fp16/bf16, especialmente en tareas de razonamiento y codigo.
- La longitud de contexto se reduce a 10752 tokens frente a los 32768 del modelo base.
- Al ser un modelo de 1.5B parametros, presenta mayor riesgo de alucinacion y menor fidelidad en tareas complejas que modelos de mayor tamano.
- La licencia Apache 2.0 permite uso comercial, pero se aplican tambien los terminos de licencia del RKNN Toolkit y RKNN Runtime, que deben revisarse.
- El repositorio incluye un archivo `Notice` con requisitos de uso y atribucion que conviene consultar antes de desplegar.
- No se documentan sesgos conocidos especificos en la informacion proporcionada; los sesgos del modelo base Qwen2.5-1.5B-Instruct son aplicables.
- Los idiomas soportados no se detallan en el repositorio; deben verificarse contra la documentacion del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-Qwen2.5-1.5B-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentacion de configuracion (ingles): `Qwen2.5-1.5B-Instruct-w4a16-8-10752/README.md` dentro del repositorio
- Documentacion de configuracion (chino): `Qwen2.5-1.5B-Instruct-w4a16-8-10752/README_CN.md` dentro del repositorio
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
